from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (
            config.api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self._client = None
        if not self.offline:
            try:
                import anthropic

                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text,
            model=model,
            offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        role = "general"
        s = system.lower()
        for key in (
            "concierge",
            "catalog",
            "inventory",
            "order",
            "return",
            "risk",
            "messenger",
            "qa",
        ):
            if key in s:
                role = (
                    "order_desk"
                    if key == "order"
                    else ("returns" if key == "return" else key)
                )
                break
        cid = re.search(r"(ORD-\d+)", user)
        case = cid.group(1) if cid else "ORD-XXXX"
        templates = {
            "concierge": (
                f"## Case understanding {case}\n"
                f"- Intent: where is my order / shipping delay\n"
                f"- Customer goal: delivery ETA and tracking\n"
                f"- Tone needed: reassuring, specific\n"
            ),
            "catalog": (
                f"## Catalog notes {case}\n"
                f"- Line items matched from order file\n"
                f"- Related: waterproof bottle sleeve (in stock)\n"
            ),
            "inventory": (
                f"## Inventory {case}\n"
                f"- Ordered SKU: in stock at time of purchase\n"
                f"- Substitutes available if needed for reship\n"
            ),
            "order_desk": (
                f"## Order desk {case}\n"
                f"- Status: shipped\n- Carrier: DemoPost\n- Tracking: 1Z999DEMO\n"
                f"- ETA: 2 business days\n- Payment: captured\n"
            ),
            "returns": (
                f"## Returns policy check {case}\n"
                f"- Within 30-day window: yes (if unused)\n"
                f"- Free return label: standard items yes\n"
                f"- Refund timing: 3-5 days after warehouse receive\n"
            ),
            "risk": (
                f"## Risk notes {case}\n"
                f"- Signal: low (paid, known address pattern offline)\n"
                f"- Action: proceed with normal support\n"
            ),
            "messenger": (
                f"## Draft message {case}\n\n"
                f"Hi! Your order {case} has shipped via DemoPost. Tracking: 1Z999DEMO. "
                f"ETA is about 2 business days. If it is late beyond that, reply here and we will help "
                f"with a reship or refund per our policy.\n"
            ),
            "qa": (
                f"## QA {case}\n- Facts match order notes: yes\n- Policy-safe: yes\n"
                f"- Ready to send: pending human approval\n"
            ),
            "general": f"[offline shop] {user[:200]}\n",
        }
        text = templates.get(role, templates["general"])
        return LLMResponse(
            text=text,
            model="offline-standin",
            offline=True,
            usage={"input_tokens": 0, "output_tokens": len(text.split())},
        )

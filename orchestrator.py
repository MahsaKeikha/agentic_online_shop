from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import ShopMemory
from llm_client import LLMClient
from agents.concierge_agent import ConciergeAgent
from agents.catalog_agent import CatalogAgent
from agents.inventory_agent import InventoryAgent
from agents.order_desk_agent import OrderDeskAgent
from agents.returns_agent import ReturnsAgent
from agents.risk_agent import RiskAgent
from agents.messenger_agent import MessengerAgent
from agents.qa_agent import QAAgent


@dataclass
class CaseRunReport:
    case_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[online-shop] {msg}")


class ShopOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = ShopMemory()
        self.llm = LLMClient(self.config)
        self.concierge = ConciergeAgent(self.config, self.memory, self.llm)
        self.catalog = CatalogAgent(self.config, self.memory, self.llm)
        self.inventory = InventoryAgent(self.config, self.memory, self.llm)
        self.order_desk = OrderDeskAgent(self.config, self.memory, self.llm)
        self.returns = ReturnsAgent(self.config, self.memory, self.llm)
        self.risk = RiskAgent(self.config, self.memory, self.llm)
        self.messenger = MessengerAgent(self.config, self.memory, self.llm)
        self.qa = QAAgent(self.config, self.memory, self.llm)

    def run(self, case_id: str, *, ship: bool = False) -> CaseRunReport:
        report = CaseRunReport(case_id=case_id)
        pipeline = [
            ("concierge", lambda: self.concierge.run(case_id)),
            ("catalog", lambda: self.catalog.run(case_id)),
            ("inventory", lambda: self.inventory.run(case_id)),
            ("order_desk", lambda: self.order_desk.run(case_id)),
            ("returns", lambda: self.returns.run(case_id)),
            ("risk", lambda: self.risk.run(case_id)),
            ("messenger", lambda: self.messenger.run(case_id)),
            ("qa", lambda: self.qa.run(case_id)),
        ]
        for name, fn in pipeline:
            r = fn()
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(
                f"{case_id}_APPROVED_TO_SEND.txt",
                f"Human approved customer message for {case_id}.\n",
            )
            report.log("APPROVED TO SEND — connect to email/helpdesk only after human OK")
        else:
            report.log("HUMAN SEND GATE: review message + QA, then re-run with --ship")
        return report

from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

SHOP_ROOT = Path(__file__).resolve().parent / "examples" / "sample_shop"
ORDERS_DIR = SHOP_ROOT / "orders"
CATALOG_DIR = SHOP_ROOT / "catalog"
CUSTOMERS_DIR = SHOP_ROOT / "customers"
NOTES_DIR = SHOP_ROOT / "notes"
DRAFTS_DIR = SHOP_ROOT / "drafts"
EXPORTS_DIR = SHOP_ROOT / "exports"
POLICY_PATH = SHOP_ROOT / "shop_policy.md"
CHECKLISTS_DIR = Path(__file__).resolve().parent / "checklists"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TEMPERATURE = 0.3


@dataclass
class AgentConfig:
    shop_root: Path = field(default_factory=lambda: SHOP_ROOT)
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = TEMPERATURE
    offline: bool = True
    api_key: Optional[str] = None

    def ensure_dirs(self) -> None:
        for d in (ORDERS_DIR, CATALOG_DIR, CUSTOMERS_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR):
            d.mkdir(parents=True, exist_ok=True)

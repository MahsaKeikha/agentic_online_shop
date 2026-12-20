from __future__ import annotations
from pathlib import Path
from typing import List
from config import (
    ORDERS_DIR,
    CATALOG_DIR,
    NOTES_DIR,
    DRAFTS_DIR,
    EXPORTS_DIR,
    POLICY_PATH,
)


class ShopMemory:
    def read_policy(self) -> str:
        return POLICY_PATH.read_text(encoding="utf-8") if POLICY_PATH.exists() else ""

    def read_order(self, case_id: str) -> str:
        path = ORDERS_DIR / f"{case_id}.md"
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_order(self, case_id: str, content: str) -> Path:
        ORDERS_DIR.mkdir(parents=True, exist_ok=True)
        path = ORDERS_DIR / f"{case_id}.md"
        path.write_text(content, encoding="utf-8")
        return path

    def list_catalog(self) -> List[str]:
        CATALOG_DIR.mkdir(parents=True, exist_ok=True)
        return sorted(p.name for p in CATALOG_DIR.glob("*.md"))

    def read_catalog_item(self, name: str) -> str:
        path = CATALOG_DIR / (name if name.endswith(".md") else f"{name}.md")
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_note(self, name: str, content: str) -> Path:
        NOTES_DIR.mkdir(parents=True, exist_ok=True)
        path = NOTES_DIR / (name if name.endswith(".md") else f"{name}.md")
        path.write_text(content, encoding="utf-8")
        return path

    def read_note(self, name: str) -> str:
        path = NOTES_DIR / (name if name.endswith(".md") else f"{name}.md")
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_draft(self, name: str, content: str) -> Path:
        DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
        path = DRAFTS_DIR / (name if name.endswith(".md") else f"{name}.md")
        path.write_text(content, encoding="utf-8")
        return path

    def read_draft(self, name: str) -> str:
        path = DRAFTS_DIR / (name if name.endswith(".md") else f"{name}.md")
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_export(self, name: str, content: str) -> Path:
        EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
        path = EXPORTS_DIR / name
        path.write_text(content, encoding="utf-8")
        return path

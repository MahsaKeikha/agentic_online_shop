from __future__ import annotations
from typing import List, Tuple
from config import CATALOG_DIR


def search_catalog(query: str, limit: int = 5) -> List[Tuple[str, int, str]]:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    terms = [t.lower() for t in query.split() if len(t) > 2]
    scored = []
    for path in CATALOG_DIR.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        low = text.lower()
        score = sum(low.count(t) for t in terms) or (1 if terms and any(t in path.stem.lower() for t in terms) else 0)
        if score:
            scored.append((path.name, score, text[:350]))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:limit]

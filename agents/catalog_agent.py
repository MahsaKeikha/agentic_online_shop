from agents.base import BaseAgent, AgentResult
from tools.catalog_tools import search_catalog

SYSTEM = """You are the Catalog agent.
Match products from catalog search hits to the case. Include SKU, price, variant notes. No invented SKUs.
"""


class CatalogAgent(BaseAgent):
    name = "catalog"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        order = self.memory.read_order(case_id)
        hits = search_catalog(order)
        hit_text = "\n\n".join(f"### {n}\n{snip}" for n, _, snip in hits) or "(no hits)"
        user = f"Case {case_id}\n\n## Order\n{order}\n\n## Catalog hits\n{hit_text}\n\nSummarize matched products."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{case_id}_catalog", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result

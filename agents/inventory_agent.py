from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Inventory agent.
Comment on availability and sensible substitutes using catalog notes. Demo may use order file stock fields.
"""


class InventoryAgent(BaseAgent):
    name = "inventory"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Case {case_id}\n\n## Order\n{self.memory.read_order(case_id)}\n\n"
            f"## Catalog\n{self.memory.read_note(f'{case_id}_catalog')}\n\nInventory assessment."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{case_id}_inventory", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result

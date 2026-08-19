from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Order desk agent.
Summarize payment, fulfillment, shipping, tracking, and ETA strictly from the order file. Mark missing fields.
"""


class OrderDeskAgent(BaseAgent):
    name = "order_desk"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = f"Case {case_id}\n\n## Order file\n{self.memory.read_order(case_id)}\n\nOrder desk summary."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{case_id}_order_desk", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result

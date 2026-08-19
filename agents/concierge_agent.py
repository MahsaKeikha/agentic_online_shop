from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Concierge agent for an online shop.
Read the case/order message and state intent, customer goal, and constraints. Do not invent order facts.
"""


class ConciergeAgent(BaseAgent):
    name = "concierge"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_order(case_id)
        if not raw:
            result.ok = False
            result.output = f"Case {case_id} not found"
            return result
        resp = self._complete(SYSTEM, f"Case {case_id}:\n\n{raw}\n\nUnderstand the request.")
        path = self.memory.write_note(f"{case_id}_concierge", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result

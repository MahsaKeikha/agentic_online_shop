from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Risk agent (lightweight).
Flag obvious abuse patterns from the case text only (rapid refund demands, mismatched stories). Heuristic, not a fraud system of record.
"""


class RiskAgent(BaseAgent):
    name = "risk"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = f"Case {case_id}\n\n## Order\n{self.memory.read_order(case_id)}\n\nRisk notes."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{case_id}_risk", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result

from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Returns agent.
Apply shop returns policy to this case. State eligibility, conditions, and customer steps. No exceptions beyond policy.
"""


class ReturnsAgent(BaseAgent):
    name = "returns"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Case {case_id}\n\n## Policy\n{self.memory.read_policy()}\n\n"
            f"## Order\n{self.memory.read_order(case_id)}\n\n"
            f"## Concierge\n{self.memory.read_note(f'{case_id}_concierge')}\n\nReturns assessment."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{case_id}_returns", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result

from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Messenger agent for shop customers.
Draft a clear, friendly reply using order desk + policy. No promises beyond policy. Include tracking if available.
"""


class MessengerAgent(BaseAgent):
    name = "messenger"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Case {case_id}\n\n## Policy\n{self.memory.read_policy()}\n\n"
            f"## Concierge\n{self.memory.read_note(f'{case_id}_concierge')}\n\n"
            f"## Order desk\n{self.memory.read_note(f'{case_id}_order_desk')}\n\n"
            f"## Returns\n{self.memory.read_note(f'{case_id}_returns')}\n\n"
            f"Draft customer message."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{case_id}_message", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result

from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are the QA agent for shop customer messages.
Verify facts against order notes, policy safety, and clarity. Recommend send or revise.
"""


class QAAgent(BaseAgent):
    name = "qa"

    def run(self, case_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Case {case_id}\n\n## Message\n{self.memory.read_draft(f'{case_id}_message')}\n\n"
            f"## Order desk\n{self.memory.read_note(f'{case_id}_order_desk')}\n\n"
            f"## Risk\n{self.memory.read_note(f'{case_id}_risk')}\n\nQA review."
        )
        resp = self._complete(SYSTEM, user)
        items = load_checklist("send_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{case_id}_qa_report.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        result.add("QA complete — human send gate required")
        return result

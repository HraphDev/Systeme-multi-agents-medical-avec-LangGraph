from typing import Literal
from langgraph.types import Command
from ..state import MedicalState

def supervisor_node(state: MedicalState) -> Command[Literal["diagnostic_agent", "physician_review", "report_agent", "__end__"]]:
    if state["question_count"] < 5:
        return Command(goto="diagnostic_agent")
    elif state["physician_treatment"] == "":
        return Command(goto="physician_review")
    elif state["final_report"] == "":
        return Command(goto="report_agent")
    else:
        return Command(goto="__end__")
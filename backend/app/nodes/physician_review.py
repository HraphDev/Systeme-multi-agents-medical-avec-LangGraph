from langgraph.types import interrupt, Command
from ..state import MedicalState

def physician_review(state: MedicalState) -> Command:
    summary = state["diagnostic_summary"]
    interim = state["interim_care"]
    
    treatment = interrupt(
        f"PHYSICIAN_REVIEW:\n\n"
        f"Clinical summary: {summary}\n"
        f"Interm care recommendation: {interim}\n\n"
        f"Please enter treatment or further instructions:"
    )
    return Command(goto="supervisor", update={"physician_treatment": treatment})
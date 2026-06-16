from typing import Annotated, Literal, List, Dict, Optional
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class MedicalState(TypedDict):
    messages: Annotated[list, add_messages]
    next: Literal["diagnostic_agent", "physician_review", "report_agent", "FINISH"]
    question_count: int
    patient_answers: Dict[str, str]
    initial_patient_info: str
    diagnostic_summary: str
    interim_care: str
    physician_treatment: str
    final_report: str
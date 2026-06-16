from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import MemorySaver
from .state import MedicalState
from .nodes.supervisor import supervisor_node
from .nodes.diagnostic_agent import diagnostic_agent
from .nodes.physician_review import physician_review
from .nodes.report_agent import report_agent

def build_graph():
    builder = StateGraph(MedicalState)
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("diagnostic_agent", diagnostic_agent)
    builder.add_node("physician_review", physician_review)
    builder.add_node("report_agent", report_agent)
    
    builder.add_edge(START, "supervisor")
    
    checkpointer = MemorySaver()
    graph = builder.compile(checkpointer=checkpointer)
    return graph

medical_graph = build_graph()
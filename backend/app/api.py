from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from langgraph.types import Command
from .graph import medical_graph
import os
from dotenv import load_dotenv

env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=env_path)

app = FastAPI(title="Medical Multi-Agent System")

class StartSessionRequest(BaseModel):
    patient_info: str

class ResumeRequest(BaseModel):
    thread_id: str
    user_response: str  
sessions = {}  

@app.post("/sessions/start")
async def start_session(req: StartSessionRequest):
    thread_id = f"thread_{len(sessions)+1}"
    initial_state = {
        "messages": [],
        "next": "diagnostic_agent",
        "question_count": 0,
        "patient_answers": {},
        "initial_patient_info": req.patient_info,
        "diagnostic_summary": "",
        "interim_care": "",
        "physician_treatment": "",
        "final_report": ""
    }
    config = {"configurable": {"thread_id": thread_id}}
    await medical_graph.ainvoke(initial_state, config=config)
    state = await medical_graph.aget_state(config)
    sessions[thread_id] = state
    return {"thread_id": thread_id, "next_interrupt": extract_interrupt(state)}

def extract_interrupt(state):
    if state.tasks and state.tasks[0].interrupts:
        return state.tasks[0].interrupts[0].value
    return None

@app.post("/consultation/resume")
async def resume_consultation(req: ResumeRequest):
    config = {"configurable": {"thread_id": req.thread_id}}
    await medical_graph.ainvoke(Command(resume=req.user_response), config=config)
    state = await medical_graph.aget_state(config)
    sessions[req.thread_id] = state
    interrupt_val = extract_interrupt(state)
    return {"thread_id": req.thread_id, "next_interrupt": interrupt_val, "final_report": state.values.get("final_report")}

@app.get("/consultation/{thread_id}/report")
async def get_report(thread_id: str):
    config = {"configurable": {"thread_id": thread_id}}
    state = await medical_graph.aget_state(config)
    report = state.values.get("final_report")
    if not report:
        raise HTTPException(status_code=404, detail="Report not ready")
    return {"report": report}

@app.get("/consultation/{thread_id}/pending")
async def get_pending_interrupt(thread_id: str):
    config = {"configurable": {"thread_id": thread_id}}
    state = await medical_graph.aget_state(config)
    interrupt_val = extract_interrupt(state)
    return {"pending": interrupt_val}
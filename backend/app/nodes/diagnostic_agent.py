import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.types import interrupt, Command
from ..state import MedicalState
from ..tools.mcp_client import get_mcp_recommendation

load_dotenv()

from ollama import Client
ollama_client = Client(
    host="https://ollama.com",
    headers={'Authorization': 'Bearer ' + os.environ.get('OLLAMA_API_KEY')}
)
MODEL_NAME = "gpt-oss:120b" 
def llm_invoke(prompt: str) -> str:
    """Appel synchrone au cloud Ollama (sans streaming)"""
    messages = [{'role': 'user', 'content': prompt}]
    response = ollama_client.chat(model=MODEL_NAME, messages=messages, stream=False)
    return response['message']['content']

def diagnostic_agent(state: MedicalState) -> Command:
    count = state["question_count"]
    answers = state["patient_answers"]
    
    if count < 5:
        history = "\n".join([f"Q{i+1}: {q}\nA: {a}" for i, (q, a) in enumerate(answers.items())])
        prompt = f"""You are a medical diagnostic assistant. The patient initial info: {state['initial_patient_info']}
        Previous conversation:
        {history}
        Ask exactly one short, clear medical question (no numbering, just the question). Question {count+1} of 5."""
        
        next_question = llm_invoke(prompt)
        
        user_answer = interrupt(f"PATIENT_QUESTION: {next_question}")
        
        answers[f"q{count+1}"] = user_answer
        return Command(goto="supervisor", update={"question_count": count+1, "patient_answers": answers})
    
    else:
        history = "\n".join([f"Q: {q}\nA: {a}" for q, a in answers.items()])
        summary_prompt = f"""Patient initial info: {state['initial_patient_info']}
        Answers:
        {history}
        Produce a concise clinical preliminary summary (2-3 sentences)."""
        diagnostic_summary = llm_invoke(summary_prompt)
        
        interim_care = get_mcp_recommendation(diagnostic_summary)
        
        return Command(goto="supervisor", update={
            "diagnostic_summary": diagnostic_summary,
            "interim_care": interim_care
        })
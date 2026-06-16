import os
from dotenv import load_dotenv
from langgraph.types import Command
from ..state import MedicalState

load_dotenv()

from ollama import Client
ollama_client = Client(
    host="https://ollama.com",
    headers={'Authorization': 'Bearer ' + os.environ.get('OLLAMA_API_KEY')}
)
MODEL_NAME = "gpt-oss:120b"

def llm_invoke(prompt: str) -> str:
    messages = [{'role': 'user', 'content': prompt}]
    response = ollama_client.chat(model=MODEL_NAME, messages=messages, stream=False)
    return response['message']['content']

def report_agent(state: MedicalState) -> Command:
    prompt = f"""
    Generate a final structured medical report from the following:
    
    Patient initial info: {state['initial_patient_info']}
    Diagnostic summary: {state['diagnostic_summary']}
    Interim care: {state['interim_care']}
    Physician treatment: {state['physician_treatment']}
    
    Format:
    **FINAL REPORT**
    1. Patient presentation
    2. Clinical synthesis
    3. Proposed interim care (system suggestion)
    4. Physician's final instructions
    5. Disclaimer: Ce système ne remplace pas une consultation médicale.
    """
    report = llm_invoke(prompt)
    return Command(goto="supervisor", update={"final_report": report})
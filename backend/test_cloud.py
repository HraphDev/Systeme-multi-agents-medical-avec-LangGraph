import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("8f5738f04a8d4f27b11a05d4762351c1.HoMLK9CPsp9yKtBdFDW9b0kY")
base_url = os.getenv("OLLAMA_BASE_URL", "https://ollama.ai/v1")

if not api_key:
    print("❌ Clé API manquante dans .env")
    exit(1)

url = f"{base_url}/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
data = {
    "model": "llama3.2",
    "messages": [{"role": "user", "content": "Dis 'Bonjour' en une phrase."}]
}

try:
    response = requests.post(url, headers=headers, json=data)
    print("Status:", response.status_code)
    print("Réponse:", response.json())
except Exception as e:
    print("Erreur:", e)
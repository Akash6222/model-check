import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

r = requests.get(
    f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"
)

models = r.json()["models"]

for m in models:
    if "generateContent" in m.get("supportedGenerationMethods", []):
        print(m["name"])
import requests

API_KEY = "AQ.YOUR_GEMINI_KEY_HERE"

r = requests.get(
    f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"
)

models = r.json()["models"]

for m in models:
    if "generateContent" in m.get("supportedGenerationMethods", []):
        print(m["name"])

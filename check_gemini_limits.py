import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

r = requests.get(
    f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"
)

for m in r.json()["models"]:
    if "generateContent" not in m.get("supportedGenerationMethods", []):
        continue

    name = m["name"].split("/")[-1]
    res = requests.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/{name}:generateContent?key={API_KEY}",
        json={
            "contents": [{"parts": [{"text": "hi"}]}],
            "generationConfig": {"maxOutputTokens": 1},
        },
    )

    print("\nmodel:", name)
    print("  input tokens: ", m.get("inputTokenLimit"))
    print("  output tokens:", m.get("outputTokenLimit"))

    if res.status_code == 200:
        print("  quota: OK")
    else:
        print("  quota:", res.json()["error"]["message"][:150])
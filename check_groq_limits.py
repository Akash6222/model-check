import os
import re
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/models"

r = requests.get(url, headers={"Authorization": f"Bearer {API_KEY}"})

for m in r.json()["data"]:
    model = m["id"]
    if any(x in model for x in ("whisper", "tts", "guard", "embed", "orpheus")):
        continue

    res = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": model,
            "messages": [{"role": "user", "content": "hi"}],
            "max_tokens": 1,
        },
    )

    h = res.headers
    print("\nmodel:", model)
    print("  requests:", h.get("x-ratelimit-remaining-requests"), "/", h.get("x-ratelimit-limit-requests"), "resets", h.get("x-ratelimit-reset-requests"))
    print("  tokens:  ", h.get("x-ratelimit-remaining-tokens"), "/", h.get("x-ratelimit-limit-tokens"), "resets", h.get("x-ratelimit-reset-tokens"))

    # TPD (tokens per day) is not in headers — only shown when the daily cap is hit.
    if res.status_code == 429:
        msg = res.json()["error"]["message"]
        tpd = re.search(r"tokens per day \(TPD\): Limit (\d+), Used (\d+)", msg)
        if tpd:
            limit, used = int(tpd.group(1)), int(tpd.group(2))
            print(f"  TPD:     {limit - used} / {limit} remaining (used {used})")
        else:
            print("  TPD:     429 (daily limit reached)")
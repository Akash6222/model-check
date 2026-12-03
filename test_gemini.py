import requests

API_KEY = "AQ.YOUR_GEMINI_KEY_HERE"

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemma-4-31b-it:generateContent?key={API_KEY}"

payload = {
    "contents": [
        {
            "parts": [
                {
                    "text": "Hello"
                }
            ]
        }
    ]
}

r = requests.post(url, json=payload)

print(r.status_code)
print(r.text)

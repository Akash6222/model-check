import requests

API_KEY = "AQ.YOUR_GEMINI_KEY_HERE"

url = f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"

response = requests.get(url)

print(response.status_code)
print(response.json())

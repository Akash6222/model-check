# model-check

Small scripts to check the rate limits / quota of models from **Groq** and **Gemini** using your API keys.

## Scripts

- `check_groq_limits.py` — lists Groq chat models and prints live `x-ratelimit-*` headers (requests + tokens remaining/limit/reset). If a model hits its daily cap (429), it also prints the TPD (tokens per day) remaining.
- `check_gemini_limits.py` — lists Gemini text models, prints input/output token limits, and probes each for quota availability.

## Setup

1. Copy `.env.example` to `.env` and fill in your keys, **or** paste your key into the `API_KEY` constant at the top of each script.
2. Install the only dependency:

   ```bash
   pip install requests
   ```

3. Run:

   ```bash
   python check_groq_limits.py
   python check_gemini_limits.py
   ```

## Note on Groq TPD

Groq exposes per-minute limits via response headers, but the **tokens-per-day (TPD)** cap is only returned inside a `429` error body. The Groq script therefore shows TPD only when a model is actually over its daily limit.

## Security

`.env` is gitignored. Never commit real API keys.
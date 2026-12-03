# model-check

Small scripts to check models from **Groq** and **Gemini** using your API keys — rate limits / quota, a quick model test, and listing available models.

## Scripts

### Groq
- `check_groq_limits.py` — lists Groq chat models and prints live `x-ratelimit-*` headers (requests + tokens remaining/limit/reset). If a model hits its daily cap (429), it also prints the TPD (tokens per day) remaining.

### Gemini
- `check_gemini_limits.py` — lists Gemini text models, prints input/output token limits, and probes each for quota availability.
- `test_gemini_models.py` — lists the available Gemini models (that support `generateContent`).
- `test_gemini.py` — quick single-model generation test.
- `test.py` — raw models endpoint dump.

## Setup

1. Copy `.env.example` to `.env` and fill in your keys:

   ```
   GROQ_API_KEY=...
   GEMINI_API_KEY=...
   ```

2. Install dependencies:

   ```bash
   pip install requests python-dotenv
   ```

3. Run any script:

   ```bash
   python check_groq_limits.py
   python check_gemini_limits.py
   python test_gemini_models.py
   python test_gemini.py
   ```

## Note on Groq TPD

Groq exposes per-minute limits via response headers, but the **tokens-per-day (TPD)** cap is only returned inside a `429` error body. The Groq script therefore shows TPD only when a model is actually over its daily limit.
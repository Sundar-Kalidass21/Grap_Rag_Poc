import json
import requests
from app.config import GROQ_API_KEY, GROQ_MODEL

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"


def extract_fact(chunk: str) -> dict:
    if not chunk or len(chunk.strip()) < 10:
        return {}

    prompt = (
        "Extract ONE factual relationship for a Knowledge Graph.\n\n"
        "Rules:\n"
        "- Extract EXACTLY ONE fact\n"
        "- Identify source entity, relation, target entity\n"
        "- Relation MUST be an uppercase verb (e.g., USES, STORES)\n"
        "- Do NOT guess\n"
        "- Output ONLY valid JSON\n\n"
        f"Text:\n\"{chunk}\"\n\n"
        "Output JSON:\n"
        "{"
        "\"source\":\"string\","
        "\"source_type\":\"string\","
        "\"relation\":\"STRING\","
        "\"target\":\"string\","
        "\"target_type\":\"string\""
        "}"
    )

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": "You output strict JSON only."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0,
        "max_tokens": 512,
    }

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    response = requests.post(
        GROQ_API_URL,
        headers=headers,
        json=payload,
        timeout=60,
    )

    if response.status_code != 200:
        print("Groq error:", response.text)
        return {}

    try:
        content = response.json()["choices"][0]["message"]["content"]
        fact = json.loads(content)

        required = {
            "source",
            "source_type",
            "relation",
            "target",
            "target_type",
        }

        if not required.issubset(fact):
            return {}

        return fact
    except Exception:
        return {}

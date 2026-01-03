import json
import requests
from app.config import GROQ_API_KEY, GROQ_MODEL

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"


def llm_semantic_chunk(sentences: list[str]) -> list[str]:
    if not sentences:
        return []

    prompt = (
        "You are preparing text for building a Knowledge Graph.\n\n"
        "Rules:\n"
        "- Each output chunk must describe EXACTLY ONE fact or relationship\n"
        "- Merge sentences if they describe the same fact\n"
        "- Split sentences if multiple facts exist\n"
        "- Keep chunks short and factual\n"
        "- Do NOT add new information\n"
        "- Return ONLY valid JSON\n\n"
        "Input sentences:\n"
        f"{json.dumps(sentences, indent=2)}\n\n"
        "Output format:\n"
        "[{ \"chunk\": \"string\" }]"
    )

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": "You output JSON only."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0,
        "max_tokens": 1024,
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
        return sentences

    try:
        content = response.json()["choices"][0]["message"]["content"]
        parsed = json.loads(content)
        return [item["chunk"] for item in parsed if "chunk" in item]
    except Exception:
        return sentences

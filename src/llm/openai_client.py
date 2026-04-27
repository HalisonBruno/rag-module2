"""
OpenAI chat completion client.
"""
from openai import OpenAI

from config2 import OPENAI_API_KEY, OPENAI_CHAT_MODEL
from src.llm.prompts import SYSTEM_PROMPT, build_user_prompt

_client = OpenAI(api_key=OPENAI_API_KEY)


def ask_openai(question: str, chunks: list[dict]) -> dict:
    """
    Sends a question + retrieved context to OpenAI and returns the answer.

    Returns:
        {
            "answer":   "...",
            "provider": "openai",
            "model":    "gpt-4o-mini",
            "chunks_used": 3
        }
    """
    user_prompt = build_user_prompt(question, chunks)

    response = _client.chat.completions.create(
        model=OPENAI_CHAT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": user_prompt},
        ],
        temperature=0.2,
    )

    return {
        "answer":      response.choices[0].message.content.strip(),
        "provider":    "openai",
        "model":       OPENAI_CHAT_MODEL,
        "chunks_used": len(chunks),
    }

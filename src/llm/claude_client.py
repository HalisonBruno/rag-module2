"""
Anthropic (Claude) chat completion client.
"""
import anthropic

from config2 import ANTHROPIC_API_KEY, ANTHROPIC_CHAT_MODEL
from src.llm.prompts import SYSTEM_PROMPT, build_user_prompt

_client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def ask_claude(question: str, chunks: list[dict]) -> dict:
    """
    Sends a question + retrieved context to Claude and returns the answer.

    Returns:
        {
            "answer":   "...",
            "provider": "claude",
            "model":    "claude-sonnet-4-5",
            "chunks_used": 3
        }
    """
    user_prompt = build_user_prompt(question, chunks)

    response = _client.messages.create(
        model=ANTHROPIC_CHAT_MODEL,
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": user_prompt},
        ],
    )

    return {
        "answer":      response.content[0].text.strip(),
        "provider":    "claude",
        "model":       ANTHROPIC_CHAT_MODEL,
        "chunks_used": len(chunks),
    }

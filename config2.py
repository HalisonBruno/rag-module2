import os
from dotenv import load_dotenv

load_dotenv()

# --- OpenAI ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_CHAT_MODEL = "gpt-4o-mini"  # swap to gpt-4o for higher quality

# --- Anthropic (Claude) ---
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
ANTHROPIC_CHAT_MODEL = "claude-sonnet-4-5"

# --- Default LLM provider ---
# Options: "openai" | "claude"
DEFAULT_PROVIDER = os.getenv("DEFAULT_PROVIDER", "claude")

# --- RAG settings ---
RAG_TOP_K = int(os.getenv("RAG_TOP_K", "5"))
RAG_THRESHOLD = float(os.getenv("RAG_THRESHOLD", "0.3"))

# --- API server ---
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# --- Module 1 path (sibling directory) ---
import sys
from pathlib import Path
MODULE1_PATH = os.getenv("MODULE1_PATH", str(Path(__file__).parent.parent / "rag-module1"))
if MODULE1_PATH not in sys.path:
    sys.path.insert(0, MODULE1_PATH)

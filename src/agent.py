"""
Agent orchestrator with embedded RAG search.
"""
import os
from dotenv import load_dotenv
from openai import OpenAI
from supabase import create_client

load_dotenv()

# OpenAI client for embeddings
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Supabase client for vector search
supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_SERVICE_KEY")
)

from config2 import DEFAULT_PROVIDER, RAG_TOP_K, RAG_THRESHOLD
from src.llm.openai_client import ask_openai
from src.llm.claude_client import ask_claude


def rag_search(query: str, top_k: int = 5, threshold: float = 0.3):
    """Embedded RAG search - no external module dependency."""
    # Generate query embedding
    response = openai_client.embeddings.create(
        model="text-embedding-3-small",
        input=[query],
        dimensions=1536,
    )
    query_embedding = response.data[0].embedding
    
    # Search in Supabase
    result = supabase.rpc(
        "search_documents",
        {
            "query_embedding": query_embedding,
            "match_threshold": threshold,
            "match_count": top_k,
        },
    ).execute()
    
    return result.data or []


def ask(
    question: str,
    provider: str | None = None,
    top_k: int = RAG_TOP_K,
    threshold: float = RAG_THRESHOLD,
    source_filter: str | None = None,
) -> dict:
    selected = (provider or DEFAULT_PROVIDER).lower()
    
    chunks = rag_search(question, top_k, threshold)
    
    if selected == "openai":
        result = ask_openai(question, chunks)
    elif selected == "claude":
        result = ask_claude(question, chunks)
    else:
        raise ValueError(f"Unknown provider: '{selected}'. Use 'openai' or 'claude'.")
    
    return {
        "question":    question,
        "answer":      result["answer"],
        "provider":    result["provider"],
        "model":       result["model"],
        "chunks_used": result["chunks_used"],
        "chunks":      chunks,
    }
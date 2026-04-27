"""
FastAPI REST API for the RAG agent.

Endpoints:
    POST /ask           — ask a question (uses default provider)
    POST /ask/openai    — force OpenAI
    POST /ask/claude    — force Claude
    GET  /health        — health check
    GET  /stats         — index statistics from Module 1
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

from src.agent import ask

app = FastAPI(
    title="RAG Agent API — Module 2",
    description="Semantic document search + LLM answer generation (OpenAI & Claude)",
    version="1.0.0",
)


# --- Request / Response models ---

class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, example="What are the transfer pricing rules?")
    top_k: Optional[int] = Field(5, ge=1, le=20)
    threshold: Optional[float] = Field(0.3, ge=0.0, le=1.0)
    source_filter: Optional[str] = Field(None, example="local_pdf")


class ChunkInfo(BaseModel):
    content: str
    similarity: float
    metadata: dict


class AskResponse(BaseModel):
    question: str
    answer: str
    provider: str
    model: str
    chunks_used: int
    chunks: list[ChunkInfo]


# --- Endpoints ---

@app.get("/health")
def health():
    return {"status": "ok", "module": "rag-module2"}


@app.get("/stats")
def stats():
    try:
        from src.retriever import search as rag_search
        from src.vectordb.supabase_client import get_stats
        return get_stats()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask", response_model=AskResponse)
def ask_default(body: AskRequest):
    """Ask a question using the default LLM provider (set in .env)."""
    try:
        result = ask(
            question=body.question,
            top_k=body.top_k,
            threshold=body.threshold,
            source_filter=body.source_filter,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask/openai", response_model=AskResponse)
def ask_with_openai(body: AskRequest):
    """Ask a question forcing OpenAI as the LLM provider."""
    try:
        result = ask(
            question=body.question,
            provider="openai",
            top_k=body.top_k,
            threshold=body.threshold,
            source_filter=body.source_filter,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask/claude", response_model=AskResponse)
def ask_with_claude(body: AskRequest):
    """Ask a question forcing Claude as the LLM provider."""
    try:
        result = ask(
            question=body.question,
            provider="claude",
            top_k=body.top_k,
            threshold=body.threshold,
            source_filter=body.source_filter,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

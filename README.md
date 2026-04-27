# RAG Module 2 — LLM Query Agent

REST API that receives a question, retrieves relevant context from Module 1, and generates an answer using OpenAI or Claude.

## What this module does

Takes a question via HTTP POST, searches the vector index (Module 1), builds a prompt with the retrieved chunks, and calls the selected LLM to generate a grounded answer.

## Stack

- Python 3.11+
- FastAPI + Uvicorn
- OpenAI `gpt-4o-mini`
- Anthropic `claude-sonnet-4-20250514`
- Depends on Module 1 for vector search

## Structure

```
rag-module2/
├── config.py               # centralized configuration
├── server.py               # API entry point
├── test_agent.py           # quick terminal test (no server needed)
├── requirements.txt
├── .env.example
└── src/
    ├── agent.py            # orchestrator: RAG → LLM
    ├── api/
    │   └── routes.py       # FastAPI endpoints
    └── llm/
        ├── prompts.py      # system prompt + context builder
        ├── openai_client.py
        └── claude_client.py
```

## Setup

### 1. Install dependencies

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate.bat

# Linux/Mac
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure environment variables

```bash
cp .env.example .env
# fill in your keys
```

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | platform.openai.com → API Keys |
| `ANTHROPIC_API_KEY` | console.anthropic.com → API Keys |
| `DEFAULT_PROVIDER` | `claude` or `openai` |
| `MODULE1_PATH` | path to the rag-module1 folder |

### 3. Make sure Module 1 is configured

Module 2 imports `src.retriever.search` directly from Module 1.  
Set `MODULE1_PATH` in `.env` to point to your `rag-module1` folder.

## Running the server

```bash
python server.py
```

The API will be available at `http://localhost:8000`.  
Interactive docs at `http://localhost:8000/docs`.

## Endpoints

### `POST /ask`
Ask a question using the default provider.

```json
// Request
{
  "question": "What are the transfer pricing rules?",
  "top_k": 5,
  "threshold": 0.3
}

// Response
{
  "question": "What are the transfer pricing rules?",
  "answer": "According to the documents...",
  "provider": "claude",
  "model": "claude-sonnet-4-20250514",
  "chunks_used": 4,
  "chunks": [...]
}
```

### `POST /ask/openai`
Force OpenAI as the provider.

### `POST /ask/claude`
Force Claude as the provider.

### `GET /health`
```json
{ "status": "ok", "module": "rag-module2" }
```

### `GET /stats`
Returns chunk count from Module 1's vector index.

## Quick test (no server)

```bash
python test_agent.py "what are the transfer pricing rules?"
python test_agent.py "your question" --provider openai
python test_agent.py "your question" --provider claude
```

## n8n integration (Module 3 preview)

In n8n, use an **HTTP Request** node:

```
Method: POST
URL:    http://localhost:8000/ask
Body:   { "question": "{{ $json.question }}" }
```

## Part of a larger project

- Module 1 — Ingestion and RAG
- **Module 2 — LLM Query Agent** ← you are here
- Module 3 — n8n workflow automation
- Module 4 — External integrations (CRM, ERP, APIs)
- Module 5 — Agent with memory and orchestration
- Final project — Unified system

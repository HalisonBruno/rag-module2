"""
Prompt templates for the RAG agent.
"""

SYSTEM_PROMPT = """You are a helpful assistant that answers questions based exclusively on the provided document excerpts.

Rules:
- Answer only based on the context provided below.
- If the context does not contain enough information to answer, say clearly: "I could not find this information in the available documents."
- Do not invent or assume information that is not in the context.
- Be objective and concise.
- When relevant, mention which document the information came from.
- Answer in the same language the user asked the question in.
"""

def build_user_prompt(question: str, chunks: list[dict]) -> str:
    """
    Builds the user prompt with retrieved context chunks.

    Args:
        question: the user's question
        chunks:   list of dicts from Module 1 search(), each with 'content' and 'metadata'

    Returns:
        Formatted prompt string
    """
    if not chunks:
        context_block = "No relevant excerpts found."
    else:
        parts = []
        for i, chunk in enumerate(chunks, 1):
            filename = chunk.get("metadata", {}).get("filename", "unknown")
            score = chunk.get("similarity", 0)
            parts.append(
                f"[Excerpt {i} | source: {filename} | relevance: {score:.2f}]\n"
                f"{chunk['content']}"
            )
        context_block = "\n\n---\n\n".join(parts)

    return f"""Context excerpts:

{context_block}

---

Question: {question}

Answer:"""

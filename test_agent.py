"""
Quick terminal test for the agent (without starting the API server).

Usage:
    python test_agent.py "what are the transfer pricing rules?"
    python test_agent.py "your question" --provider openai
    python test_agent.py "your question" --provider claude
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agent import ask


def main():
    parser = argparse.ArgumentParser(description="Test the RAG agent")
    parser.add_argument("question", type=str, help="Question to ask")
    parser.add_argument("--provider", choices=["openai", "claude"], default=None)
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--threshold", type=float, default=0.3)
    args = parser.parse_args()

    print(f"\nQuestion: {args.question}")
    print(f"Provider: {args.provider or 'default'}")
    print("-" * 60)

    result = ask(
        question=args.question,
        provider=args.provider,
        top_k=args.top_k,
        threshold=args.threshold,
    )

    print(f"\nAnswer [{result['provider']} / {result['model']}]:")
    print(result["answer"])
    print(f"\n({result['chunks_used']} chunks used)")

    print("\n--- Chunks retrieved ---")
    for i, chunk in enumerate(result["chunks"], 1):
        meta = chunk.get("metadata", {})
        print(f"[{i}] score: {chunk['similarity']:.3f} | {meta.get('filename', '?')}")
        print(f"    {chunk['content'][:150]}...")


if __name__ == "__main__":
    main()

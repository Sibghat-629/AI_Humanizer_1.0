"""Agentic RAG retriever — queries ChromaDB for relevant human-writing patterns
and lets the agent decide which patterns to apply."""
from typing import List
from app.rag.vectorstore import get_chroma_client, get_or_create_collection


def retrieve_humanization_patterns(text: str, top_k: int = 5) -> List[str]:
    """Retrieve the most relevant human writing patterns for the given text.

    Uses ChromaDB's built-in embedding + similarity search so we don't
    duplicate the LLM's job — the LLM later *uses* these patterns.
    """
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[text],
        n_results=min(top_k, collection.count()),
    )

    patterns = []
    if results and results["documents"]:
        for doc in results["documents"][0]:
            patterns.append(doc)

    return patterns

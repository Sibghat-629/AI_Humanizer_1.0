"""ChromaDB vector store setup and management for human writing patterns."""
import json
import os
import chromadb
from chromadb.config import Settings


DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
CHROMA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "chroma_db")


def get_chroma_client():
    """Return a persistent ChromaDB client."""
    os.makedirs(CHROMA_DIR, exist_ok=True)
    return chromadb.PersistentClient(path=CHROMA_DIR)


def get_or_create_collection(client=None):
    """Get or create the human-patterns collection."""
    if client is None:
        client = get_chroma_client()
    return client.get_or_create_collection(
        name="human_writing_patterns",
        metadata={"description": "Human writing style patterns for RAG-based humanization"},
    )


def seed_patterns():
    """Load human_patterns.json into ChromaDB (idempotent)."""
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    # Skip if already seeded
    if collection.count() > 0:
        return collection.count()

    patterns_path = os.path.join(DATA_DIR, "human_patterns.json")
    with open(patterns_path, "r", encoding="utf-8") as f:
        patterns = json.load(f)

    ids = []
    documents = []
    metadatas = []

    for idx, pattern in enumerate(patterns):
        ids.append(f"pattern_{idx}")
        documents.append(
            f"Category: {pattern['category']}\n"
            f"Pattern: {pattern['pattern']}\n"
            f"Example: {pattern['example']}"
        )
        metadatas.append({"category": pattern["category"]})

    collection.add(ids=ids, documents=documents, metadatas=metadatas)
    return len(ids)

# backend/services/chroma_client.py

import torch
from transformers import AutoTokenizer, AutoModel
from chromadb import PersistentClient
from backend.config import CHROMADB_SETTINGS, EMBEDDING_MODEL

# ------------------------
# Load HuggingFace model
# ------------------------
tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_MODEL)
model = AutoModel.from_pretrained(EMBEDDING_MODEL)


def embed(text: str) -> list[float]:
    """
    Generate embeddings using HuggingFace model (no sentence-transformers).
    """
    inputs = tokenizer(text, return_tensors="pt", truncation=True)

    with torch.no_grad():
        outputs = model(**inputs)

    # Mean pooling
    embeddings = outputs.last_hidden_state.mean(dim=1).squeeze()

    return embeddings.tolist()


# ------------------------
# ChromaDB client
# ------------------------
def get_chroma_client():
    persist_dir = CHROMADB_SETTINGS["persist_dir"]
    return PersistentClient(path=persist_dir)


def get_collection(name: str = "items"):
    client = get_chroma_client()
    return client.get_or_create_collection(
        name=name,
        metadata={"hnsw:space": "cosine"}
    )


# ------------------------
# Add item to index
# ------------------------
def add_item_to_index(item_id: str, text: str, metadata: dict = None):
    col = get_collection()
    vector = embed(text)

    col.add(
        ids=[item_id],
        embeddings=[vector],
        documents=[text],
        metadatas=[metadata or {}]
    )


# ------------------------
# Query similar items
# ------------------------
def query_similar(query_text: str, top_k: int = 5):
    col = get_collection()
    vector = embed(query_text)

    return col.query(
        query_embeddings=[vector],
        n_results=top_k
    )


# ------------------------
# Test
# ------------------------
if __name__ == "__main__":
    print("✅ HuggingFace embedding system ready!")
    print("✅ Using model:", EMBEDDING_MODEL)
    print("✅ Chroma storage:", CHROMADB_SETTINGS["persist_dir"])

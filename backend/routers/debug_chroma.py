from fastapi import APIRouter
from backend.services.chroma_client import get_collection

router = APIRouter(prefix="/debug", tags=["debug"])

@router.get("/chroma")
def debug_chroma():
    col = get_collection("items")  # or "business_embeddings"
    data = col.get()

    return {
        "total_items": len(data["ids"]),
        "ids": data["ids"],
        "documents": data["documents"],
        "metadata": data["metadatas"],
    }

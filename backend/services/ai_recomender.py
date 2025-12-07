# backend/services/ai_recommender.py

from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session

from backend.models import Item, Recommendation, User
from backend.services.chroma_client import (
    add_item_to_index,
    query_similar,
)


# ---------------------------------------------------------
# Build text for embedding
# ---------------------------------------------------------
def build_item_text(item: Item) -> str:
    """
    Combine item fields into a single text string for embedding.
    """
    parts = [item.name or ""]
    if item.description:
        parts.append(item.description)
    return " - ".join(parts)


# ---------------------------------------------------------
# Index all items into ChromaDB
# ---------------------------------------------------------
def index_all_items(db: Session) -> int:
    """
    Read all items from MariaDB and index them into ChromaDB.
    Returns the number of indexed items.
    """
    items = db.query(Item).all()
    count = 0

    for item in items:
        text = build_item_text(item)
        metadata = {
            "item_id": item.id,
            "name": item.name,
            "description": item.description,
        }
        add_item_to_index(item_id=str(item.id), text=text, metadata=metadata)
        count += 1

    return count


# ---------------------------------------------------------
# Index a single item
# ---------------------------------------------------------
def index_single_item(db: Session, item_id: int) -> bool:
    """
    Index or re-index a single item into ChromaDB.
    """
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        return False

    text = build_item_text(item)
    metadata = {
        "item_id": item.id,
        "name": item.name,
        "description": item.description,
    }
    add_item_to_index(item_id=str(item.id), text=text, metadata=metadata)
    return True


# ---------------------------------------------------------
# Recommend items based on a free-text query
# ---------------------------------------------------------
def recommend_items_by_query(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """
    Recommend items purely based on a text query.
    """
    results = query_similar(query_text=query, top_k=top_k)

    formatted = []
    ids = results.get("ids", [[]])[0]
    distances = results.get("distances", [[]])[0]
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    for i in range(len(ids)):
        formatted.append({
            "id": ids[i],
            "score": distances[i],
            "document": documents[i],
            "metadata": metadatas[i],
        })

    return formatted


# ---------------------------------------------------------
# Recommend items for a specific user
# ---------------------------------------------------------
def recommend_items_for_user(
    db: Session,
    user_id: int,
    query: Optional[str] = None,
    top_k: int = 5,
    log_to_db: bool = False,
) -> List[Dict[str, Any]]:
    """
    Recommend items for a specific user.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return []

    if query is None:
        query = f"Items that {user.username} might like"

    results = query_similar(query_text=query, top_k=top_k)

    formatted = []
    ids = results.get("ids", [[]])[0]
    distances = results.get("distances", [[]])[0]
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    for i in range(len(ids)):
        item_id = int(ids[i])
        score = float(distances[i])

        formatted.append({
            "user_id": user_id,
            "item_id": item_id,
            "score": score,
            "document": documents[i],
            "metadata": metadatas[i],
        })

        if log_to_db:
            rec = Recommendation(
                user_id=user_id,
                item_id=item_id,
                score=score,
            )
            db.add(rec)

    if log_to_db:
        db.commit()

    return formatted

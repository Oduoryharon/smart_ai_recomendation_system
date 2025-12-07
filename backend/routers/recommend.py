# backend/routers/recommend.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from backend.database import get_db
from backend.services.ai_recomender import (
    recommend_items_by_query,
    recommend_items_for_user,
    index_all_items,
)

router = APIRouter(prefix="/recommend", tags=["recommendation"])


# ------------------------
# Schemas
# ------------------------
class QueryRecommendRequest(BaseModel):
    query: str
    top_k: int = 5


class UserRecommendRequest(BaseModel):
    user_id: int
    query: str | None = None
    top_k: int = 5
    log_to_db: bool = False


# ------------------------
# Recommend by free-text query
# ------------------------
@router.post("/by-query")
def recommend_by_query(payload: QueryRecommendRequest):
    results = recommend_items_by_query(
        query=payload.query,
        top_k=payload.top_k
    )
    return {"query": payload.query, "results": results}


# ------------------------
# Recommend for a specific user
# ------------------------
@router.post("/for-user")
def recommend_for_user(
    payload: UserRecommendRequest,
    db: Session = Depends(get_db),
):
    results = recommend_items_for_user(
        db=db,
        user_id=payload.user_id,
        query=payload.query,
        top_k=payload.top_k,
        log_to_db=payload.log_to_db,
    )
    return {"user_id": payload.user_id, "results": results}


# ------------------------
# Reindex all items into ChromaDB
# ------------------------
@router.post("/reindex")
def reindex_items(db: Session = Depends(get_db)):
    count = index_all_items(db)
    return {"indexed_items": count}

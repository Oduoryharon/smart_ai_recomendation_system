# backend/routers/items.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from backend.database import get_db
from backend.models import Item
from backend.services.ai_recomender import index_single_item

router = APIRouter(prefix="/items", tags=["items"])


# ------------------------
# Pydantic Schemas
# ------------------------
class ItemCreate(BaseModel):
    name: str
    description: str | None = None


class ItemResponse(BaseModel):
    id: int
    name: str
    description: str | None = None


# ------------------------
# Create Item
# ------------------------
@router.post("/", response_model=list[ItemResponse])
def create_item(payload: list[ItemCreate], db: Session = Depends(get_db)):

    created_items = []

    for item_data in payload:
        item = Item(
            name=item_data.name,
            description=item_data.description
        )
        db.add(item)
        db.commit()
        db.refresh(item)

        # Index into ChromaDB
        index_single_item(db, item.id)

        created_items.append(item)

    return created_items

# ------------------------
# Get All Items
# ------------------------
@router.get("/", response_model=list[ItemResponse])
def get_items(db: Session = Depends(get_db)):
    return db.query(Item).all()


# ------------------------
# Get Single Item
# ------------------------
@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

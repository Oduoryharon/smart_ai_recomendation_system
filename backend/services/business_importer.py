from typing import List, Dict
from sqlalchemy.orm import Session

from backend.models import Item
from backend.services.ai_recomender import index_single_item

def import_places_to_items(
    db: Session,
    places: List[Dict],
    area_label: str | None = None
) -> list[Item]:
    """
    Convert Geoapify places into Item rows and index them in ChromaDB.
    """
    created: list[Item] = []

    for p in places:
        categories = p.get("categories") or []
        main_category = categories[0] if categories else "place"

        desc_parts = [main_category]
        if area_label:
            desc_parts.append(f"in {area_label}")
        description = " ".join(desc_parts)

        item = Item(
            name=p["name"],
            description=description
        )
        db.add(item)
        db.commit()
        db.refresh(item)

        index_single_item(db, item.id)
        created.append(item)

    return created

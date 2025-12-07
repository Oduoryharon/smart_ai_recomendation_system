from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.services.nlp_parser import parse_query_to_geoapify_category
from backend.services.geoapify_client import fetch_places_nearby
from backend.services.business_importer import import_places_to_items
from backend.services.ai_recomender import recommend_items_by_query

router = APIRouter(prefix="/search", tags=["search"])

@router.get("/nearby-geoapify")
def search_nearby_geoapify(
    query: str,
    lat: float,
    lng: float,
    radius: int = 15000,
    db: Session = Depends(get_db)
):
    """
    User types what they want (e.g. 'kinyozi around me'),
    frontend sends query + GPS, backend does everything else.
    """
    # 1. Understand intent
    category = parse_query_to_geoapify_category(query)

    # 2. Get real nearby places from Geoapify
    places = fetch_places_nearby(
        lat=lat,
        lng=lng,
        radius=radius,
        category=category,
        limit=20
    )

    if not places:
        return {
            "query": query,
            "message": "No nearby places found for this query",
            "results": []
        }

    # 3. Import to DB + index in ChromaDB
    created_items = import_places_to_items(
        db=db,
        places=places,
        area_label=None  # or "Meru County" if you want to tag the region
    )

    # 4. Semantic recommendations using your existing recommender
    recs = recommend_items_by_query(
        query=query,
        top_k=10
    )

    return {
        "query": query,
        "detected_category": category,
        "user_location": {"lat": lat, "lng": lng},
        "imported_count": len(created_items),
        "recommendations": recs
    }

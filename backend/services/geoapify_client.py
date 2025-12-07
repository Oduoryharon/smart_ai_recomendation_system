import requests
from typing import List, Dict
from backend.settings import GEOAPIFY_API_KEY

BASE_URL = "https://api.geoapify.com/v2/places"

def fetch_places_nearby(
    lat: float,
    lng: float,
    radius: int,
    category: str,
    limit: int = 20
) -> List[Dict]:
    """
    Calls Geoapify Places API to get nearby places for a given category.
    Uses a circle filter around the user's GPS.
    """
    params = {
        "categories": category,
        "filter": f"circle:{lng},{lat},{radius}",  # note: lng,lat order
        "limit": limit,
        "apiKey": GEOAPIFY_API_KEY,
    }

    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    features = data.get("features", [])
    results: List[Dict] = []

    for feature in features:
        props = feature.get("properties", {})
        geometry = feature.get("geometry", {})

        name = props.get("name") or "Unnamed place"
        coords = geometry.get("coordinates", [None, None])
        if len(coords) < 2:
            continue

        lng_ = coords[0]
        lat_ = coords[1]

        results.append({
            "name": name,
            "categories": props.get("categories", []),
            "lat": lat_,
            "lng": lng_,
            "raw": props,
        })

    return results

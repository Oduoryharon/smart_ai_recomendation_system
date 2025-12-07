from rapidfuzz import fuzz, process

# Map user language → Geoapify categories
KEYWORD_TO_CATEGORY = {
    "hotel": "accommodation.hotel",
    "lodging": "accommodation.hotel",
    "guesthouse": "accommodation.guest_house",

    "restaurant": "catering.restaurant",
    "resto": "catering.restaurant",
    "eat": "catering",
    "food": "catering",
    "cafe": "catering.cafe",
    "bar": "catering.bar",

    "kinyozi": "service.hairdresser",
    "barber": "service.hairdresser",
    "salon": "service.hairdresser",

    "supermarket": "commercial.supermarket",
    "shop": "commercial",
    "store": "commercial",

    "pharmacy": "healthcare.pharmacy",
    "chemist": "healthcare.pharmacy",

    "hardware": "commercial.hardware",
}

KEYWORDS = list(KEYWORD_TO_CATEGORY.keys())

def parse_query_to_geoapify_category(query: str) -> str:
    """
    Fuzzy match user natural language to a Geoapify category.
    """
    q = query.lower()

    best_match, score, _ = process.extractOne(
        q,
        KEYWORDS,
        scorer=fuzz.partial_ratio
    )

    if score > 60:
        return KEYWORD_TO_CATEGORY[best_match]

    # Fallback: generic commercial category
    return "commercial"

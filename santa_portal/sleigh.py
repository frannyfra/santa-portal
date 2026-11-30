"""The sleigh, and what fits in it."""

from santa_portal.deliveries import load_stops

# The most the sleigh can carry, in kilograms.
MAX_LOAD_KG = 1_000_000


def load_summary() -> dict:
    """How full the sleigh is: total presents, total weight, and percent of capacity."""
    stops = load_stops()
    presents = sum(stop["presents"] for stop in stops)
    kg = sum(stop["kg"] for stop in stops)
    return {
        "presents": presents,
        "kg": kg,
        "max_kg": MAX_LOAD_KG,
        "percent": round(kg / MAX_LOAD_KG * 100),
    }

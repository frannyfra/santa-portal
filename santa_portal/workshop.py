"""The toy workshop: what the elves have made so far."""

import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "workshop.json"


def production() -> list[dict]:
    """Each toy with how many are made, the target, and percent done (capped at 100)."""
    toys = json.loads(DATA.read_text())
    for toy in toys:
        toy["percent"] = min(100, round(toy["made"] / toy["target"] * 100))
    return toys

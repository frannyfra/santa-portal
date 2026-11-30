"""The reindeer team."""

import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "reindeer.json"


def team() -> list[dict]:
    """Every reindeer, with their status: "ready", "resting" or "vet"."""
    return json.loads(DATA.read_text())


def ready_count() -> int:
    return sum(1 for reindeer in team() if reindeer["status"] == "ready")

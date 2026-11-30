"""The mail room: letters to Santa."""

import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "letters.json"


def latest(count: int = 3) -> list[dict]:
    """The newest letters first."""
    letters = json.loads(DATA.read_text())
    return sorted(letters, key=lambda letter: letter["received"], reverse=True)[:count]


def total() -> int:
    return len(json.loads(DATA.read_text()))

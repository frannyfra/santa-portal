"""Everyone Santa keeps a list on."""

import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "children.json"


def load_children() -> list[dict]:
    """Every child, as a dict like {"first": "Ada", "last": "Lovelace", "score": 61}.

    The score is how nice they've been this year, from 0 to 100, or None if the elves
    haven't checked on them yet.
    """
    return json.loads(DATA.read_text())

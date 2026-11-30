"""Weather at the North Pole."""

import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "weather.json"


def north_pole() -> dict:
    return json.loads(DATA.read_text())

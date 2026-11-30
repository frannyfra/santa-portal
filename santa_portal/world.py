"""The dotted world map behind the delivery route.

data/world_dots.json is a grid of the world: "#" is land and "." is sea, one character
every 3 degrees, rows from the far north down to the Southern Ocean.
"""

import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "world_dots.json"


def land_dots() -> list[tuple[int, int]]:
    """(x, y) map positions of every land dot, on the same 360 x 180 map as the stops."""
    world = json.loads(DATA.read_text())
    dots = []
    for row, line in enumerate(world["rows"]):
        lat = world["north"] - row * world["step"]
        for column, square in enumerate(line):
            if square == "#":
                lon = world["west"] + column * world["step"]
                dots.append((lon + 180, 90 - lat))
    return dots

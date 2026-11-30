"""Where the presents are going, and the route between them."""

import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

DATA = Path(__file__).parent / "data" / "deliveries.json"


def load_stops() -> list[dict]:
    """Every delivery stop, in the order Santa visits them (east to west, chasing midnight)."""
    return json.loads(DATA.read_text())


def local_time(stop: dict, now: datetime) -> datetime:
    """What time it is right now at a stop."""
    return now.astimezone(ZoneInfo(stop["timezone"]))


def next_midnight(stops: list[dict], now: datetime) -> dict:
    """The stop where it will be midnight soonest, and how long until it is."""

    def minutes_until_midnight(stop: dict) -> int:
        local = local_time(stop, now)
        return (24 * 60) - (local.hour * 60 + local.minute)

    stop = min(stops, key=minutes_until_midnight)
    minutes = minutes_until_midnight(stop)
    return {"stop": stop, "hours": minutes // 60, "minutes": minutes % 60}


def map_point(stop: dict, width: int = 360, height: int = 180) -> tuple[float, float]:
    """Where a stop sits on a flat world map: longitude across, latitude up and down."""
    x = (stop["lon"] + 180) / 360 * width
    y = (90 - stop["lat"]) / 180 * height
    return round(x, 1), round(y, 1)


def midnight_longitude(now: datetime) -> float:
    """The line of longitude where, by the sun, it's midnight right now."""
    utc = now.astimezone(ZoneInfo("UTC"))
    hours = utc.hour + utc.minute / 60
    longitude = (24 - hours) * 15
    return (longitude + 180) % 360 - 180

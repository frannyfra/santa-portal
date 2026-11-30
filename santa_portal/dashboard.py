"""Everything on the home screen, gathered in one place."""

from datetime import datetime, timezone

from santa_portal import deliveries, letters, reindeer, sleigh, weather, workshop, world
from santa_portal.lists import load_children

# When the sleigh leaves: 6pm on Christmas Eve, North Pole time (UTC).
TAKEOFF = datetime(2026, 12, 24, 18, 0, tzinfo=timezone.utc)

NICE_SCORE = 50


def countdown(now: datetime) -> dict:
    """Days, hours and minutes until takeoff (all zero once it's gone)."""
    seconds = max(0, int((TAKEOFF - now).total_seconds()))
    return {
        "days": seconds // 86400,
        "hours": seconds % 86400 // 3600,
        "minutes": seconds % 3600 // 60,
        "takeoff_iso": TAKEOFF.isoformat(),
    }


def notes(now: datetime) -> list[dict]:
    """Friendly one-line updates from around the North Pole, for the home screen feed.

    Each note has an icon (a Lucide icon name), a tone (red, green, gold or ink) and text.
    """
    found = []

    behind = [toy for toy in workshop.production() if toy["percent"] < 100]
    if behind:
        slowest = min(behind, key=lambda toy: toy["percent"])
        found.append({"icon": "hammer", "tone": "gold", "title": "Workshop",
                      "text": f"{slowest['toy']} are furthest behind, at {slowest['percent']}%."})

    for deer in reindeer.team():
        if deer["status"] == "vet":
            found.append({"icon": "stethoscope", "tone": "red", "title": "Reindeer",
                          "text": f"{deer['name']} is at the vet. Fingers crossed for Christmas Eve."})
        elif deer["status"] == "resting":
            found.append({"icon": "bed", "tone": "ink", "title": "Reindeer",
                          "text": f"{deer['name']} is resting today."})

    newest = letters.latest(1)[0]
    found.append({"icon": "mail", "tone": "green", "title": "Mail room",
                  "text": f"{newest['from']} from {newest['city']} wrote: \u201c{newest['wish']}.\u201d"})

    load = sleigh.load_summary()
    found.append({"icon": "package", "tone": "green", "title": "Sleigh",
                  "text": f"Loaded to {load['percent']}%, with {load['presents']:,} presents aboard."})

    sky = weather.north_pole()
    found.append({"icon": "cloud-snow", "tone": "ink", "title": "Weather",
                  "text": f"{sky['temperature_c']}°C at the North Pole. {sky['summary']}."})
    return found


def build(now: datetime) -> dict:
    stops = deliveries.load_stops()
    children = load_children()
    return {
        "countdown": countdown(now),
        "land": world.land_dots(),
        "stops": [
            {**stop, "point": deliveries.map_point(stop), "local": deliveries.local_time(stop, now)}
            for stop in stops
        ],
        "next_midnight": deliveries.next_midnight(stops, now),
        "midnight_x": deliveries.map_point({"lon": deliveries.midnight_longitude(now), "lat": 0})[0],
        "sleigh": sleigh.load_summary(),
        "workshop": workshop.production(),
        "reindeer": reindeer.team(),
        "reindeer_ready": reindeer.ready_count(),
        "letters": letters.latest(),
        "letters_total": letters.total(),
        "weather": weather.north_pole(),
        "notes": notes(now),
        # Children who haven't been checked yet (score None) aren't counted either way.
        "nice": sum(1 for c in children if c["score"] is not None and c["score"] >= NICE_SCORE),
        "naughty": sum(1 for c in children if c["score"] is not None and c["score"] < NICE_SCORE),
    }

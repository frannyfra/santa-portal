"""Santa's departments. Each one opens when its day's folder arrives."""

from datetime import date, timedelta

from santa_portal.settings import UNLOCK_ALL

FIRST_DAY = date(2026, 12, 1)


# One department per bug day. The portal is Santa's own app, so everything here is written
# from his side: each department's problem, as he'd see it. The developer's view of the same
# problem (what to code, what it teaches, hints) is on twelvebugs.dev.
# - "icon" is a Lucide icon name (lucide.dev/icons).
# - "title" + "em" make the headline, with "em" in italics: "He's making *a list.*"
# - "parts" names the two faults Santa sees (Part 1 and Part 2 of the brief).
DEPARTMENTS = [
    {
        "day": "day_01", "name": "Front desk", "icon": "sun", "about": "Sign in and say hello",
        "title": "The front desk elf left ", "em": "early.",
        "text": "Nobody's signed in, and Santa's greeting crashes before it says a word.",
        "parts": ["Get set up and sign in", "Santa's greeting"],
    },
    {
        "day": "day_02", "name": "Mail room", "icon": "mail", "about": "Letters to Santa",
        "title": "The sorting machine ", "em": "won't start.",
        "text": "The mail room's code won't even load, and once it does, only one wish gets through.",
        "parts": ["The machine won't start", "Only the last letter"],
    },
    {
        "day": "day_03", "name": "Naughty & nice", "icon": "scroll-text", "about": "Who's on the list",
        "title": "He's making ", "em": "a list.",
        "text": "The wrong child is first on the list, the last one can't be found, and the numbering's a mess.",
        "parts": ["First, last and first three", "Numbering the list"],
    },
    {
        "day": "day_04", "name": "Workshop", "icon": "hammer", "about": "Toys made today",
        "title": "Numbers ", "em": "lie.",
        "text": "The workshop can't add up its own tallies, and one elf wrote theirs in words.",
        "parts": ["Adding up the tallies", "The elf who wrote \"twelve\""],
    },
    {
        "day": "day_05", "name": "Wrapping", "icon": "gift", "about": "Paper and ribbon",
        "title": "To ", "em": "None.",
        "text": "Every gift tag says None, and the paper and ribbon come out the wrong way round.",
        "parts": ["Tags that say None", "Paper and ribbon"],
    },
    {
        "day": "day_06", "name": "Sleigh loading", "icon": "package", "about": "Weight and balance",
        "title": "Exactly ", "em": "full.",
        "text": "A sleigh loaded to exactly its limit is refused, a full team is grounded, and the load ring can't tell nearly full from empty.",
        "parts": ["Exactly on the line", "The load ring"],
    },
    {
        "day": "day_07", "name": "Reindeer", "icon": "sparkles", "about": "Tonight's team",
        "title": "Tonight's ", "em": "team.",
        "text": "A tired reindeer keeps sneaking onto the team, and nobody can see how.",
        "parts": ["The tired one", "Picking the team"],
    },
    {
        "day": "day_08", "name": "Weather", "icon": "cloud-snow", "about": "Flying conditions",
        "title": "Will it ", "em": "snow?",
        "text": "The weather feed isn't connected, so nobody knows if Rudolph is needed tonight.",
        "parts": ["Connecting the weather", "Flight conditions"],
    },
    {
        "day": "day_09", "name": "Time zones", "icon": "clock", "about": "Midnight around the world",
        "title": "Chasing ", "em": "midnight.",
        "text": "The next-midnight board keeps picking the wrong city.",
        "parts": ["Local time", "Odd offsets"],
    },
    {
        "day": "day_10", "name": "Route map", "icon": "map", "about": "Distance and speed",
        "title": "It's so ", "em": "slow.",
        "text": "The route page takes twenty seconds to load, and the distances look wildly wrong.",
        "parts": ["Make it fast", "How far, exactly?"],
    },
    {
        "day": "day_11", "name": "Chimneys", "icon": "house", "about": "The delivery manifest",
        "title": "Nobody knows ", "em": "why.",
        "text": "Some houses got nothing last year, and nothing in the logs says why.",
        "parts": ["The missing houses", "Proper records"],
    },
    {
        "day": "day_12", "name": "Takeoff", "icon": "plane-takeoff", "about": "Pre-flight checks",
        "title": "It worked ", "em": "last week.",
        "text": "The pre-flight checks are failing, and they passed last week.",
        "parts": ["Find what changed", "Launch"],
    },
]

# Where each day sits on the winding path across the home screen's hero, in the hero
# picture's own coordinates (1200 wide, 420 tall). Evenly spaced along the path.
PATH_POINTS = [
    (84, 305), (184, 326), (285, 339), (378, 297), (468, 246), (567, 227),
    (664, 262), (753, 313), (851, 340), (946, 303), (1030, 246), (1127, 213),
]


def opens_on(number: int) -> date:
    """Department N opens every other day from 1 December."""
    return FIRST_DAY + timedelta(days=(number - 1) * 2)


def todays_number(today: date) -> int:
    """The department that opened most recently, or 0 before the first one opens."""
    opened = [n for n in range(1, len(DEPARTMENTS) + 1) if opens_on(n) <= today]
    return opened[-1] if opened else 0


def next_to_open(listed: list[dict], today: date) -> dict | None:
    """The next department to open after today, or None once they've all opened."""
    return next((d for d in listed if d["opens_on"] > today), None)


def with_status(
    arrived: list[str], pages: dict[str, str], unlock_all: bool = UNLOCK_ALL
) -> list[dict]:
    """Every department, marked open if its day folder has arrived, with a link if it has a page."""
    return [
        {
            **department,
            "number": number,
            "open": unlock_all or department["day"] in arrived,
            "opens_on": opens_on(number),
            "page": pages.get(department["day"]),
            "point": PATH_POINTS[number - 1],
        }
        for number, department in enumerate(DEPARTMENTS, start=1)
    ]

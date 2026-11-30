"""What time the portal thinks it is: really now, or the time machine's pretend time.

The days' functions never read the clock themselves. They're given the time (`today`, `now`),
which is what lets the tests pretend it's any moment they like. The time machine in the
footer does the same for the whole portal, so you can see a fix working on Christmas Eve
without waiting for it.
"""

from datetime import datetime

from flask import request

COOKIE = "pretend_now"


def pretend() -> datetime | None:
    """The time machine's pretend time, or None when it's off."""
    value = request.cookies.get(COOKIE)
    if not value:
        return None
    try:
        # From the browser's date-time picker, e.g. "2026-12-24T09:30", in your local time.
        return datetime.fromisoformat(value).astimezone()
    except ValueError:
        return None  # A garbled cookie: ignore it.


def now() -> datetime:
    """The pretend time if the time machine is on, otherwise the real time (local, with timezone)."""
    return pretend() or datetime.now().astimezone()

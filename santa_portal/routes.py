from datetime import datetime
from urllib.parse import urlsplit

from flask import Blueprint, current_app, redirect, render_template, request

from santa_portal import checks, clock, dashboard, departments, settings

bp = Blueprint("portal", __name__)

# The hero's sky follows Santa's greeting (day 1), so it only changes once that's fixed.
SKIES = {
    "Good morning": "morning",
    "Good afternoon": "afternoon",
    "Good evening": "evening",
}


def greeting_and_sky(now: datetime) -> tuple[str, str, str]:
    """Santa's greeting (from day 1, once it arrives), the hero's sky to match, and a note if
    the greeting crashed. A crash says so under the hero instead of taking the page down."""
    greet = current_app.config["HOOKS"].get("greeting")
    if not greet:
        return "Hello", "evening", ""
    try:
        greeting = greet(now.hour)
    except Exception as error:  # noqa: BLE001 - any crash in a day's code, shown not hidden
        return "Hello", "evening", f"(Santa's greeting crashed: {type(error).__name__}. Run its tests to see why.)"
    return greeting, SKIES.get(greeting, "evening"), ""


def christmas_eve_line(now: datetime) -> str:
    """Day 1 part 2's extra line under the greeting. If that code crashes, say so here
    instead of taking the whole home page down with it."""
    message = current_app.config["HOOKS"].get("christmas_eve")
    if not message:
        return ""
    try:
        return message(now)
    except Exception as error:  # noqa: BLE001 - any crash in a day's code, shown not hidden
        return f"(The Christmas Eve line crashed: {type(error).__name__}. Run its tests to see why.)"


@bp.app_context_processor
def time_machine_state():
    """Every page shows the time machine, and a banner while it's pretending."""
    return {"pretend": clock.pretend()}


@bp.route("/")
def home():
    # The days' code gets the time machine's time; which days have arrived follows the real date.
    now = clock.now()
    real = datetime.now().astimezone()
    greeting, sky, greeting_note = greeting_and_sky(now)
    count_sleeps = current_app.config["HOOKS"].get("sleeps")
    listed = departments.with_status(current_app.config["DAYS"], current_app.config["PAGES"])
    today = departments.todays_number(real.date())
    # ?day=3 picks a day to show (the page's JavaScript does the same without reloading).
    chosen = request.args.get("day", type=int)
    return render_template(
        "home.html",
        greeting=greeting,
        sky=sky,
        # The sleeps line only appears once a day that counts them has arrived.
        has_sleeps=count_sleeps is not None,
        sleeps=count_sleeps(now.date()) if count_sleeps else None,
        greeting_note=greeting_note,
        christmas_eve=christmas_eve_line(now),
        now=now,
        data=dashboard.build(now),
        departments=listed,
        today=today,
        next_up=departments.next_to_open(listed, real.date()),
        brief_url=settings.BRIEF_URL,
        # Which parts of each arrived day pass their tests, so fixed ones turn gold.
        fixed={day: checks.fixed_parts(day) for day in current_app.config["DAYS"]},
        selected=chosen if chosen in range(1, len(listed) + 1) else today or 1,
    )


@bp.route("/route")
def route():
    """Tonight's journey around the world, and news from around the North Pole."""
    now = clock.now()
    return render_template("route.html", now=now, data=dashboard.build(now))


@bp.post("/time-machine")
def time_machine():
    """Set the pretend time from the footer's date-time picker, or clear it ("Back to now")."""
    # Back to the page you were on (its path only, so it never leaves the portal).
    response = redirect(urlsplit(request.referrer or "").path or "/")
    when = request.form.get("when", "")
    if when:
        response.set_cookie(clock.COOKIE, when, samesite="Lax")
    else:
        response.delete_cookie(clock.COOKIE)
    return response

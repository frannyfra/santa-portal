"""Day 3: Santa's list. Who's first, who's last, and how the list is numbered."""

from flask import Blueprint, render_template

from day_03.santas_list import first_on_the_list, first_three, last_on_the_list, numbered
from santa_portal.lists import load_children

bp = Blueprint("day_03", __name__, template_folder="templates")

# The page the "Naughty & nice" department button opens.
PAGE = "day_03.naughty_list_page"


def names() -> list[str]:
    """Everyone on Santa's list, in the order the elves wrote them down."""
    return [f"{child['first']} {child['last']}" for child in load_children()]


def attempt(work, children):
    """Run one of the list's functions. If it crashes, a line saying so instead of taking the
    whole page down with it."""
    try:
        return work(children), ""
    except Exception as error:  # noqa: BLE001 - any crash in the day's code, shown not hidden
        return None, f"This crashed: {type(error).__name__}. Run today's tests to see why."


@bp.route("/naughty-list")
def naughty_list_page():
    children = names()
    first, first_error = attempt(first_on_the_list, children)
    last, last_error = attempt(last_on_the_list, children)
    three, three_error = attempt(first_three, children)
    lines, lines_error = attempt(numbered, children)
    return render_template(
        "day_03/naughty_list.html",
        count=len(children),
        first=first, first_error=first_error,
        last=last, last_error=last_error,
        three=three, three_error=three_error,
        lines=lines, lines_error=lines_error,
    )

"""Day 2: the mail room. Getting the sorting machine to start, then reading every letter."""

import importlib
import json
from collections import Counter
from pathlib import Path

from flask import Blueprint, render_template

bp = Blueprint("day_02", __name__, template_folder="templates")

# The page the "Mail room" department button opens.
PAGE = "day_02.mail_room_page"

DATA = Path(__file__).parent / "data" / "letters.json"


def load_letters() -> list[dict]:
    """This year's letters: who they're from, where, and what's written on them."""
    return json.loads(DATA.read_text(encoding="utf-8"))


@bp.route("/mail-room")
def mail_room_page():
    letters = load_letters()
    # The mail room's code is loaded here, not at the top, so that while it won't load
    # (part 1) this page can say why instead of the whole portal failing to start.
    try:
        mail_room = importlib.import_module("day_02.mail_room")
    except SyntaxError as error:
        where = f"mail_room.py, line {error.lineno}" if error.lineno else "mail_room.py"
        problem = f"{type(error).__name__}: {error.msg} ({where})"
        return render_template("day_02/mail_room.html", letters=letters, problem=problem, wishes=[], counted=[])
    try:
        wishes = mail_room.wishes([letter["letter"] for letter in letters])
    except Exception as error:  # noqa: BLE001 - any crash in the day's code, shown not hidden
        problem = f"The sorting machine crashed: {type(error).__name__}. Run today's tests to see why."
        return render_template("day_02/mail_room.html", letters=letters, problem=problem, wishes=[], counted=[])
    return render_template(
        "day_02/mail_room.html",
        letters=letters,
        problem="",
        wishes=wishes,
        counted=Counter(wishes).most_common(),
    )

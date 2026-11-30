"""The Santa portal: the app that runs the North Pole."""

import importlib
from pathlib import Path

from flask import Flask

from santa_portal import routes

# The folder that holds santa_portal/ and the day_01/, day_02/... folders.
ROOT = Path(__file__).resolve().parent.parent


def find_days() -> list[str]:
    """Every day folder that has arrived so far, in order: ["day_01", "day_02", ...]."""
    return sorted(path.parent.name for path in ROOT.glob("day_*/__init__.py"))


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(routes.bp)
    # {{ 1234567 | thousands }} shows 1,234,567 in templates.
    app.jinja_env.filters["thousands"] = lambda number: f"{number:,}"

    # Each new day's folder plugs itself in here, so the app never needs editing when a new
    # bug arrives. A day can bring:
    #   bp     - a Flask blueprint with its own pages
    #   PAGE   - the name of its main page, for its department button
    #   HOOKS  - functions the portal calls, like {"greeting": ...}
    days = find_days()
    pages: dict[str, str] = {}
    hooks: dict = {}
    broken: dict[str, str] = {}
    for name in days:
        # A day whose code won't load (a SyntaxError, say) mustn't take the whole
        # portal down: remember the error, and carry on with the other days.
        try:
            day = importlib.import_module(name)
        except Exception as error:  # noqa: BLE001 - any error in a day's code, shown not hidden
            broken[name] = f"{type(error).__name__}: {error}"
            continue
        if hasattr(day, "bp"):
            app.register_blueprint(day.bp)
        if hasattr(day, "PAGE"):
            pages[name] = day.PAGE
        hooks.update(getattr(day, "HOOKS", {}))

    app.config["DAYS"] = days
    app.config["PAGES"] = pages
    app.config["HOOKS"] = hooks
    app.config["BROKEN"] = broken

    @app.context_processor
    def every_page():
        """Things every page's template can use, like the elf name in the top bar."""
        elf_name = hooks.get("elf_name", lambda: "")().strip()
        return {"elf_name": elf_name}

    return app

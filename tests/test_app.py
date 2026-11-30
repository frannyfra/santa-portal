from datetime import date

from santa_portal import create_app, departments, find_days
from santa_portal.lists import load_children


def test_home_page_loads():
    client = create_app().test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Santa" in response.data


def test_every_child_has_a_name_and_a_score_unless_not_checked_yet():
    for child in load_children():
        assert child["first"] and child["last"]
        assert child["score"] is None or 0 <= child["score"] <= 100


def test_days_are_found_in_order():
    days = find_days()
    assert days == sorted(days)
    assert days[0] == "day_01"


def test_the_sky_follows_santas_greeting():
    app = create_app()
    client = app.test_client()
    for greeting, sky in [
        ("Good morning", "sky-morning"),
        ("Good afternoon", "sky-afternoon"),
        ("Good evening", "sky-evening"),
    ]:
        app.config["HOOKS"]["greeting"] = lambda hour, text=greeting: text
        assert sky.encode() in client.get("/").data


def test_an_unfinished_greeting_keeps_the_evening_sky():
    app = create_app()
    app.config["HOOKS"]["greeting"] = lambda hour: "Good {xxx}"
    assert b"sky-evening" in app.test_client().get("/").data


def test_the_portal_reports_bugs_but_never_explains_them():
    page = create_app().test_client().get("/?day=1").data.decode()
    assert "bugs detected" in page
    assert "Broken" in page
    assert "https://twelvebugs.dev/bugs/1" in page
    # The brief itself lives on twelvebugs.dev, not in the portal.
    assert "Task 2" not in page
    assert create_app().test_client().get("/departments/day_01").status_code == 404


def test_the_portal_has_no_docs():
    # The planning notes and briefs live on twelvebugs.dev, never in the portal.
    assert create_app().test_client().get("/docs").status_code == 404


def test_the_home_page_shows_all_twelve_days():
    page = create_app().test_client().get("/").data.decode()
    assert page.count("data-day-card=") == 12
    assert page.count("data-day-detail=") == 12


def test_a_day_can_be_chosen_with_a_link():
    import re

    page = create_app().test_client().get("/?day=7").data.decode()
    selected_cards = re.findall(r'class="day-card is-selected[^"]*"\s+data-day-card="(\d+)"', page)
    assert selected_cards == ["7"]
    visible = re.findall(r'data-day-detail="(\d+)"\s+aria-labelledby', page)
    assert visible == ["7"]


def test_a_made_up_day_falls_back_to_today():
    page = create_app().test_client().get("/?day=99").data.decode()
    assert page.count("hidden aria-labelledby") == 11


def test_the_route_page_loads():
    response = create_app().test_client().get("/route")
    assert response.status_code == 200
    assert b"Tonight" in response.data


def test_next_up_is_the_next_department_to_open():
    listed = departments.with_status([], {})
    assert departments.next_to_open(listed, date(2026, 10, 3))["name"] == "Front desk"
    assert departments.next_to_open(listed, date(2026, 12, 1))["name"] == "Mail room"
    assert departments.next_to_open(listed, date(2026, 12, 2))["name"] == "Mail room"


def test_once_everything_has_opened_the_card_counts_to_takeoff():
    listed = departments.with_status([], {})
    assert departments.next_to_open(listed, date(2026, 12, 23)) is None


def test_every_department_has_a_picture():
    html = create_app().test_client().get("/").get_data(as_text=True)
    for d in departments.DEPARTMENTS:
        assert f'id="art-{d["day"]}"' in html


def test_the_time_machine_pretends_and_comes_back():
    client = create_app().test_client()
    response = client.post("/time-machine", data={"when": "2026-12-24T09:30"}, headers={"Referer": "http://localhost/route"})
    assert response.status_code == 302
    assert response.headers["Location"] == "/route"
    page = client.get("/").data
    assert b"Pretending it's Thursday 24 December 2026, 09:30" in page
    assert b"Thursday 24 December" in page  # the hero's date follows it too

    client.post("/time-machine", data={"when": ""})
    assert b"Pretending it" not in client.get("/").data


def test_a_garbled_pretend_time_is_ignored():
    client = create_app().test_client()
    client.set_cookie("pretend_now", "not-a-date")
    page = client.get("/")
    assert page.status_code == 200
    assert b"Pretending it" not in page.data


def test_the_christmas_eve_line_shows_under_the_greeting():
    app = create_app()
    app.config["HOOKS"]["christmas_eve"] = lambda now: f"Sleigh check at {now:%H:%M}"
    client = app.test_client()
    client.set_cookie("pretend_now", "2026-12-24T09:30")
    assert b"Sleigh check at 09:30" in client.get("/").data


def test_a_crashing_christmas_eve_line_doesnt_take_the_page_down():
    app = create_app()

    def broken(now):
        raise TypeError("can't subtract offset-naive and offset-aware datetimes")

    app.config["HOOKS"]["christmas_eve"] = broken
    page = app.test_client().get("/")
    assert page.status_code == 200
    assert b"The Christmas Eve line crashed: TypeError" in page.data


def test_no_sleeps_line_until_a_day_counts_them():
    app = create_app()
    app.config["HOOKS"].pop("sleeps", None)
    page = app.test_client().get("/").data
    assert b"sleeps" not in page and b"until Christmas Eve" not in page


def test_an_unfinished_sleeps_count_shows_as_xxx():
    app = create_app()
    app.config["HOOKS"]["sleeps"] = lambda today: None
    assert b"{xxx} sleeps" in app.test_client().get("/").data


def test_after_christmas_eve_the_sleeps_line_goes():
    app = create_app()
    app.config["HOOKS"]["sleeps"] = lambda today: -2
    page = app.test_client().get("/").data
    assert b"until Christmas Eve" not in page and b"{xxx} sleeps" not in page


def test_a_crashing_greeting_says_so_instead_of_taking_the_page_down():
    app = create_app()

    def broken(hour):
        raise NameError("name 'evening' is not defined")

    app.config["HOOKS"]["greeting"] = broken
    page = app.test_client().get("/")
    assert page.status_code == 200
    assert b"greeting crashed: NameError" in page.data


def test_a_day_that_wont_load_doesnt_stop_the_portal(tmp_path, monkeypatch):
    import sys

    from santa_portal import ROOT

    (tmp_path / "day_98").mkdir()
    (tmp_path / "day_98" / "__init__.py").write_text("def broken(:\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setattr("santa_portal.find_days", lambda: ["day_01", "day_98"])
    app = create_app()
    assert "day_98" in app.config["BROKEN"] and app.config["BROKEN"]["day_98"].startswith("SyntaxError")
    assert app.test_client().get("/").status_code == 200
    sys.modules.pop("day_98", None)
    assert ROOT.exists()

"""Part 2: numbering the list."""

from day_03.santas_list import numbered
from santa_portal import create_app


def test_the_list_is_numbered_from_1():
    assert numbered(["Ada", "Bo", "Cy"]) == ["1. Ada", "2. Bo", "3. Cy"]


def test_every_child_gets_a_line():
    assert len(numbered(["Ada", "Bo", "Cy", "Dot"])) == 4


def test_the_page_shows_the_whole_list():
    page = create_app().test_client().get("/naughty-list").data.decode()
    assert "1. Ada Lovelace" in page and "14. " in page

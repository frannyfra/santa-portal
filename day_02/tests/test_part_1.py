"""Part 1: the machine won't start."""

from day_02.mail_room import has_wish, tidy
from santa_portal import create_app


def test_tidy_takes_off_spaces_and_capitals():
    assert tidy("  Teddy Bear ") == "teddy bear"


def test_a_letter_with_a_wish_on_it():
    assert has_wish("A kite") is True


def test_a_letter_with_only_spaces_has_no_wish():
    assert has_wish("   ") is False


def test_the_sorting_machine_starts():
    page = create_app().test_client().get("/mail-room").data
    assert b"won't start" not in page

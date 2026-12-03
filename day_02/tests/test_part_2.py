"""Part 2: only the last letter."""

from day_02.mail_room import wishes
from santa_portal import create_app


def test_every_wish_is_kept_not_only_the_last():
    assert wishes(["Teddy bear", "A kite"]) == ["teddy bear", "a kite"]


def test_letters_with_nothing_on_them_are_left_out():
    assert wishes(["Kite ", "   ", "DRUM"]) == ["kite", "drum"]


def test_the_page_counts_every_teddy_bear():
    page = create_app().test_client().get("/mail-room").data.decode()
    assert "17</p><p class=\"muted\">wishes sorted" in page

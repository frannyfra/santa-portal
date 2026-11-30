import pytest

from day_01.greeting import greeting


def test_morning():
    assert greeting(9) == "Good morning"


def test_afternoon():
    assert greeting(14) == "Good afternoon"


def test_evening():
    assert greeting(20) == "Good evening"


def test_late_at_night_is_still_evening():
    assert greeting(2) == "Good evening"


@pytest.mark.parametrize(
    ("hour", "expected"),
    [
        (5, "Good morning"),
        (11, "Good morning"),
        (12, "Good afternoon"),
        (17, "Good afternoon"),
        (18, "Good evening"),
        (23, "Good evening"),
        (0, "Good evening"),
        (4, "Good evening"),
    ],
)
def test_the_edges_of_each_part_of_the_day(hour, expected):
    assert greeting(hour) == expected

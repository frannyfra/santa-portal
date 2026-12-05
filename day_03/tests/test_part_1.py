"""Part 1: first, last and first three."""

from day_03.santas_list import first_on_the_list, first_three, last_on_the_list

CHILDREN = ["Ada", "Bo", "Cy", "Dot", "Eve"]


def test_the_first_child_on_the_list():
    assert first_on_the_list(CHILDREN) == "Ada"


def test_the_last_child_on_the_list():
    assert last_on_the_list(CHILDREN) == "Eve"


def test_a_list_of_one():
    assert first_on_the_list(["Ada"]) == "Ada"
    assert last_on_the_list(["Ada"]) == "Ada"


def test_the_first_three():
    assert first_three(CHILDREN) == ["Ada", "Bo", "Cy"]

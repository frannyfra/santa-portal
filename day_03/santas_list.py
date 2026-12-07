"""Santa's list: who's on it, and how it's numbered."""


def first_on_the_list(children: list[str]) -> str:
    """The first child on Santa's list."""
    return children[0]


def last_on_the_list(children: list[str]) -> str:
    """The last child on Santa's list."""
    return children[len(children) - 1]


def first_three(children: list[str]) -> list[str]:
    """The first three children on the list, for Santa's morning check."""
    return children[0:3]


def numbered(children: list[str]) -> list[str]:
    """Santa's printed list: "1. Ada", "2. Bo", "3. Cy", one line for every child."""
    lines = []
    for number in range(1, len(children) + 1):
        lines.append(str(number) + ". " + children[number - 1])
    return lines

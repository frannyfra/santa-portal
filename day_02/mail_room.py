"""The mail room: every letter's wish, ready for the sorting machine."""


def tidy(wish: str) -> str:
    """A wish with no spaces at either end, in lower case."""
    return wish.strip().lower()


def has_wish(letter: str) -> bool:
    """True if something is written on the letter. Spaces alone don't count."""
    if tidy(letter) == "":
        return False
    return True


def wishes(letters: list[str]) -> list[str]:
    """Every wish, tidied. Letters with nothing written on them are left out."""
    tidied = []
    for letter in letters:
        if has_wish(letter):
           wish = tidy(letter)
           tidied.append(wish)
    return tidied

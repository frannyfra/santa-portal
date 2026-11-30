from day_01.elf import ELF_NAME


def test_you_have_signed_in():
    assert ELF_NAME.strip() != "", "Put your elf name in day_01/elf.py"


def test_your_name_fits_on_the_badge():
    assert len(ELF_NAME) <= 20


def test_your_name_is_letters_spaces_or_hyphens():
    assert all(character.isalpha() or character in " -" for character in ELF_NAME)

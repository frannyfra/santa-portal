"""Day 1: the front desk. Signing in (part 1), and Santa's greeting (part 2)."""

from day_01.elf import ELF_NAME
from day_01.greeting import greeting


def elf_name() -> str:
    return ELF_NAME


# Things the portal asks this department for:
HOOKS = {
    "elf_name": elf_name,  # shown in the top bar
    "greeting": greeting,  # the greeting at the top of the home screen
}

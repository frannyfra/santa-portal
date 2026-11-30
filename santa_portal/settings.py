"""Settings for the portal. UNLOCK_ALL must be False before release."""

# Every department open, so we can see them all (otherwise each opens on its day).
UNLOCK_ALL = False

# Each bug's brief (what to fix, and hints) is on the website, never in the portal.
# {day} is the bug's number, 1 to 12.
BRIEF_URL = "https://twelvebugs.dev/bugs/{day}?from=portal"

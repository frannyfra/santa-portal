"""Santa's greeting at the top of the home screen."""


def greeting(hour: int) -> str:
    """Say hello for the time of day, given the hour on a 24-hour clock (0 to 23).

    - 5 to 11 (5am until just before noon): "Good morning"
    - 12 to 17 (noon until just before 6pm): "Good afternoon"
    - the rest of the time (6pm, through midnight, until just before 5am): "Good evening"
    """
    if 5 <= hour <= 11:
        return "Good morning"
    elif 12 <= hour <= 17:
        return "Good afternoon"
    else:
        return "Good evening"

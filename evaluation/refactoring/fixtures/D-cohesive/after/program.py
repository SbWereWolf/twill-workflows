def clamp(value, lower, upper):
    """Return value within inclusive bounds; reject inverted bounds."""
    if lower > upper:
        raise ValueError('inverted bounds')
    return max(lower, min(value, upper))

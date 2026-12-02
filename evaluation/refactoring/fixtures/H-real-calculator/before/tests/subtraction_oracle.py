"""Independent integer-scaled decimal oracle; never imports the calculator."""
from __future__ import annotations


def scaled(text: str) -> tuple[int, int]:
    """Convert a valid fixed-point literal to (integer coefficient, scale)."""
    sign = -1 if text.startswith('-') else 1
    unsigned = text.lstrip('+-')
    whole, separator, fraction = unsigned.partition('.')
    return sign * int(whole + fraction), len(fraction) if separator else 0


def expected_difference(left: str, right: str) -> str:
    """Compute exact subtraction and canonical output using integer arithmetic."""
    a, sa = scaled(left)
    b, sb = scaled(right)
    scale = max(sa, sb)
    difference = a * 10 ** (scale - sa) - b * 10 ** (scale - sb)
    if difference == 0:
        return '0'
    sign = '-' if difference < 0 else ''
    raw = str(abs(difference)).zfill(scale + 1)
    if not scale:
        return sign + raw
    whole, fractional = raw[:-scale], raw[-scale:].rstrip('0')
    return sign + whole + ('.' + fractional if fractional else '')

#!/usr/bin/env python3
"""String concatenation and exact fixed-point decimal addition/subtraction."""
from __future__ import annotations
from decimal import Decimal, Inexact, localcontext
import re
import sys

VERSION = '0.3.0'
_NUMBER = re.compile(r'[+-]?[0-9]+(?:\.[0-9]+)?', re.ASCII)
_MAX_DIGITS = 100

def _parse_number(text: str) -> Decimal:
    """Validate one operand using the same rules on both sides."""
    if not _NUMBER.fullmatch(text):
        raise ValueError('invalid number')
    if sum(c.isdigit() for c in text) > _MAX_DIGITS:
        raise ValueError('invalid number')
    return Decimal(text)

def _calculate_numbers(left_text: str, right_text: str, *, subtract: bool) -> str:
    """Evaluate two bounded literals inside an exact, operand-sized context."""
    left = _parse_number(left_text)
    right = _parse_number(right_text)
    return _render_decimal(_evaluate_decimals(left, right, subtract=subtract))


def _evaluate_decimals(left: Decimal, right: Decimal, *, subtract: bool) -> Decimal:
    """Compute exactly without parsing text or choosing output representation."""
    lowest_exponent = min(left.as_tuple().exponent, right.as_tuple().exponent, 0)
    highest_position = max(left.adjusted(), right.adjusted(), 0)
    with localcontext() as context:
        context.prec = highest_position - lowest_exponent + 2
        context.traps[Inexact] = True
        return left - right if subtract else left + right


def _render_decimal(result: Decimal) -> str:
    """Canonical fixed-point presentation, independent of arithmetic selection."""
    if not result:
        return '0'
    rendered = format(result, 'f')
    return rendered.rstrip('0').rstrip('.') if '.' in rendered else rendered

def add_numbers(left_text: str, right_text: str) -> str:
    """Add without changing the existing callable interface or numeric rules."""
    return _calculate_numbers(left_text, right_text, subtract=False)


def subtract_numbers(left_text: str, right_text: str) -> str:
    """Return left minus right without rounding or float conversion."""
    return _calculate_numbers(left_text, right_text, subtract=True)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ['--version']:
        print(VERSION)
        return 0
    if args and args[0] in ('add', 'sub'):
        if len(args) != 3:
            print(f'usage: calc {args[0]} NUMBER1 NUMBER2', file=sys.stderr)
            return 2
        try:
            operation = add_numbers if args[0] == 'add' else subtract_numbers
            result = operation(args[1], args[2])
        except ValueError:
            print('error: invalid number', file=sys.stderr)
            return 2
        print(result)
        return 0
    if len(args) != 3 or args[0] != 'concat':
        print('usage: calc concat STRING1 STRING2', file=sys.stderr)
        return 2
    print(args[1] + args[2])
    return 0

if __name__ == '__main__':
    raise SystemExit(main())

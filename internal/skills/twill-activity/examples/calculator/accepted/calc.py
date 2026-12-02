#!/usr/bin/env python3
"""String concatenation and exact fixed-point decimal addition."""
from __future__ import annotations
from decimal import Decimal, Inexact, localcontext
import re
import sys

VERSION = '0.2.0'
_NUMBER = re.compile(r'[+-]?[0-9]+(?:\.[0-9]+)?', re.ASCII)
_MAX_DIGITS = 100

def add_numbers(left_text: str, right_text: str) -> str:
    """Add the two bounded decimal literals without rounding."""
    if not _NUMBER.fullmatch(left_text):
        raise ValueError('invalid number')
    if sum(c.isdigit() for c in left_text) > _MAX_DIGITS:
        raise ValueError('invalid number')
    left = Decimal(left_text)
    if not _NUMBER.fullmatch(right_text):
        raise ValueError('invalid number')
    if sum(c.isdigit() for c in right_text) > _MAX_DIGITS:
        raise ValueError('invalid number')
    right = Decimal(right_text)
    lowest_exponent = min(left.as_tuple().exponent, right.as_tuple().exponent, 0)
    highest_position = max(left.adjusted(), right.adjusted(), 0)
    with localcontext() as context:
        context.prec = highest_position - lowest_exponent + 2
        context.traps[Inexact] = True
        result = left + right
    if not result:
        return '0'
    rendered = format(result, 'f')
    return rendered.rstrip('0').rstrip('.') if '.' in rendered else rendered

def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ['--version']:
        print(VERSION)
        return 0
    if args and args[0] == 'add':
        if len(args) != 3:
            print('usage: calc add NUMBER1 NUMBER2', file=sys.stderr)
            return 2
        try:
            result = add_numbers(args[1], args[2])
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

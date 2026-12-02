"""S1-S4: black-box checks created before the subtraction implementation."""
from __future__ import annotations
from fractions import Fraction
import random
import unittest
from support import invoke
from subtraction_oracle import expected_difference


class NumericSubtraction(unittest.TestCase):
    def success(self, left: str, right: str, expected: str) -> None:
        p = invoke('sub', left, right)
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, expected + '\n', ''))

    def error(self, args: list[str], expected: str) -> None:
        p = invoke('sub', *args)
        self.assertEqual((p.returncode, p.stdout, p.stderr), (2, '', expected + '\n'))

    def test_s1_positive(self): self.success('7', '2', '5')
    def test_s1_order(self): self.success('2', '7', '-5')
    def test_s1_negative_left(self): self.success('-8', '+3', '-11')
    def test_s1_subtract_negative(self): self.success('8', '-3', '11')
    def test_s1_equal(self):
        for text in ['12.345', '-12.345', '9' * 100, '0']:
            self.success(text, text, '0')
    def test_s1_zero_identity(self):
        for text in ['7', '-7', '0.125', '-0.125']:
            self.success(text, '0', text)
    def test_s2_exact_decimal(self): self.success('0.3', '0.2', '0.1')
    def test_s2_different_scales(self): self.success('10.0001', '0.02', '9.9801')
    def test_s2_leading_zeroes(self): self.success('0001.2300', '+02.7700', '-1.54')
    def test_s2_trailing_zeroes(self): self.success('3.500', '1.500', '2')
    def test_s2_signed_zero(self): self.success('-0.000', '+0.00', '0')
    def test_s2_large_integer_carry(self):
        self.success('9' * 100, '-1', '1' + '0' * 100)
    def test_s2_smallest_scale(self):
        tiny = '0.' + '0' * 98 + '1'
        self.success('0', tiny, '-' + tiny)
    def test_s2_extreme_alignment(self):
        a, b = '9' * 100, '0.' + '0' * 98 + '1'
        self.success(a, b, expected_difference(a, b))
    def test_s3_no_operands(self): self.error([], 'usage: calc sub NUMBER1 NUMBER2')
    def test_s3_missing_operand(self): self.error(['1'], 'usage: calc sub NUMBER1 NUMBER2')
    def test_s3_extra_operand(self): self.error(['1', '2', '3'], 'usage: calc sub NUMBER1 NUMBER2')
    def test_s4_invalid_left(self): self.error(['NaN', '1'], 'error: invalid number')
    def test_s4_invalid_right(self): self.error(['1', 'oops'], 'error: invalid number')
    def test_s4_grammar(self):
        for bad in ['', ' 1', '1 ', '1e2', 'Infinity', '-Infinity', 'NaN', '1,2', '.5', '1.', '١', '--1', '1\n']:
            for args in [[bad, '2'], ['2', bad]]:
                self.error(args, 'error: invalid number')
    def test_s4_digit_limit(self):
        for bad in ['1' * 101, '0.' + '0' * 99 + '1']:
            self.error([bad, '2'], 'error: invalid number')
            self.error(['2', bad], 'error: invalid number')
    def test_s1_s2_independent_oracles(self):
        rng = random.Random(20261113)
        def literal(value: int, scale: int) -> str:
            sign = '-' if value < 0 else ''
            digits = str(abs(value)).zfill(scale + 1)
            return sign + (digits[:-scale] + '.' + digits[-scale:] if scale else digits)
        for _ in range(64):
            a = literal(rng.randint(-10**12, 10**12), rng.randrange(9))
            b = literal(rng.randint(-10**12, 10**12), rng.randrange(9))
            expected = expected_difference(a, b)
            self.assertEqual(Fraction(expected), Fraction(a) - Fraction(b))
            self.success(a, b, expected)

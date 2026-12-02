"""Frozen task verification for new requirements R1-R4."""
import unittest
from support import invoke

class NumericAddition(unittest.TestCase):
    def success(self, left, right, expected):
        p=invoke('add',left,right)
        self.assertEqual((p.returncode,p.stdout,p.stderr),(0,expected+'\n',''))
    def error(self, args, message):
        p=invoke('add',*args)
        self.assertEqual((p.returncode,p.stdout,p.stderr),(2,'',message+'\n'))

    def test_r1_integers(self): self.success('2','3','5')
    def test_r1_signed(self): self.success('-8','+3','-5')
    def test_r1_large_carry(self): self.success('9'*100,'1','1'+'0'*100)
    def test_r2_decimal_exactness(self): self.success('0.1','0.2','0.3')
    def test_r2_unequal_scale(self):
        self.success('1','0.'+'0'*98+'1','1.'+'0'*98+'1')
    def test_r2_zero_canonical(self): self.success('-0.000','0','0')
    def test_r2_normalization(self): self.success('0001.2300','+02.7700','4')
    def test_r3_missing_operand(self): self.error(['1'],'usage: calc add NUMBER1 NUMBER2')
    def test_r3_extra_operand(self): self.error(['1','2','3'],'usage: calc add NUMBER1 NUMBER2')
    def test_r4_invalid_left(self): self.error(['NaN','2'],'error: invalid number')
    def test_r4_invalid_right(self): self.error(['2','oops'],'error: invalid number')
    def test_r4_length_limit(self): self.error(['1'*101,'2'],'error: invalid number')

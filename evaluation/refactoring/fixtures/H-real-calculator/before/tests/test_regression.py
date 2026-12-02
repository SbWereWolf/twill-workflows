"""Existing string behavior: compatibility, not new RED requirements."""
import unittest
from support import invoke

class ExistingBehavior(unittest.TestCase):
    def check(self, left, right, expected):
        p = invoke('concat', left, right)
        self.assertEqual((p.returncode,p.stdout,p.stderr),(0,expected+'\n',''))
    def test_text(self): self.check('hello','world','helloworld')
    def test_digits_remain_strings(self): self.check('2','3','23')
    def test_unicode(self): self.check('Привет, ','мир','Привет, мир')
    def test_empty_and_spaces(self):
        self.check('',' ',' ')
        self.check(' a ',' b ',' a  b ')
    def test_concat_wrong_arity(self):
        p=invoke('concat','a')
        self.assertEqual(p.returncode,2)
        self.assertEqual(p.stdout,'')
        self.assertEqual(p.stderr,'usage: calc concat STRING1 STRING2\n')
    def test_unknown_command(self):
        p=invoke('unknown','a','b')
        self.assertEqual((p.returncode,p.stdout,p.stderr),(2,'','usage: calc concat STRING1 STRING2\n'))

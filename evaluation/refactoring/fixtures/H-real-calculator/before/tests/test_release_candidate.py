"""System checks for the complete local candidate, including a separate oracle."""
import json
import os
from fractions import Fraction
from pathlib import Path
import random
import re
import subprocess
import sys
import tempfile
import unittest
from support import invoke

class CandidateChecks(unittest.TestCase):
    def test_fraction_oracle(self):
        rng=random.Random(20261113)
        def literal(value, scale):
            sign='-' if value < 0 else ''
            raw=str(abs(value)).zfill(scale+1)
            return sign + (raw[:-scale]+'.'+raw[-scale:] if scale else raw)
        for _ in range(64):
            a=literal(rng.randint(-10**12,10**12),rng.randrange(7))
            b=literal(rng.randint(-10**12,10**12),rng.randrange(7))
            with self.subTest(a=a,b=b):
                p=invoke('add',a,b)
                self.assertEqual(p.returncode,0,p.stderr)
                self.assertEqual(Fraction(p.stdout.strip()),Fraction(a)+Fraction(b))
                self.assertRegex(p.stdout.strip(),r'^-?[0-9]+(?:\.[0-9]*[1-9])?$')
    def test_input_grammar_both_positions(self):
        for bad in ['', ' 1', '1 ', '1e2', 'Infinity', '-Infinity', 'NaN', '1,2', '.5', '1.', '١']:
            for a,b in [(bad,'2'),('2',bad)]:
                with self.subTest(a=a,b=b):
                    p=invoke('add',a,b)
                    self.assertEqual((p.returncode,p.stdout,p.stderr),(2,'','error: invalid number\n'))
    def test_cancellation(self):
        for a,b in [('123.456','-123.456'),('-0','+0'),('9'*100,'-'+'9'*100)]:
            with self.subTest(a=a,b=b):
                p=invoke('add',a,b)
                self.assertEqual((p.returncode,p.stdout,p.stderr),(0,'0\n',''))
    def test_mixed_extreme_scales(self):
        a='9'*100
        b='0.'+'0'*98+'1'
        p=invoke('add',a,b)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(Fraction(p.stdout.strip()),Fraction(a)+Fraction(b))
    def test_no_application_files_written(self):
        command=json.loads(os.environ.get('CALC_CMD_JSON','null'))
        if command is None:
            command=[sys.executable,str(Path(__file__).resolve().parents[1]/'calc.py')]
        with tempfile.TemporaryDirectory() as temp:
            p=subprocess.run(command+['add','2','3'],cwd=temp,text=True,capture_output=True,timeout=5)
            self.assertEqual((p.returncode,p.stdout),(0,'5\n'))
            self.assertEqual(list(Path(temp).iterdir()),[])
    def test_candidate_version(self):
        p=invoke('--version')
        self.assertEqual((p.returncode,p.stdout,p.stderr),(0,'0.3.0\n',''))

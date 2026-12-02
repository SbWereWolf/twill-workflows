"""Black-box command helper shared by the case-study tests."""
from __future__ import annotations
import json, os, subprocess, sys
from pathlib import Path

def invoke(*args: str) -> subprocess.CompletedProcess[str]:
    command = json.loads(os.environ.get('CALC_CMD_JSON', 'null'))
    if command is None:
        command = [sys.executable, str(Path(__file__).resolve().parents[1] / 'calc.py')]
    return subprocess.run(command + list(args), text=True, capture_output=True, timeout=5)

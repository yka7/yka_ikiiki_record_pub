"""Run the registered minimal test command and require a green exit.

Boundary:
- Owns only the smoke check that the minimal test command registered for this
  repository (TAS `evaluation.test_command`) runs green from the checkout.
- It does not replace that command, does not install dependencies, and does
  not define application behaviour tests.
- Kept as one file because it holds a single assertion about one command;
  split only if repository-owned application tests land beside it.
- Reconsider when the repository lands its own test suite and the registered
  command changes.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
COMMAND = ["python3", "/home/jinno/ai-hub/tools/target_verifiers/minimal_check.py"]


def test_minimal_check_exits_zero():
    result = subprocess.run(COMMAND, cwd=REPO_ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr

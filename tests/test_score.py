"""Tests for evals/score.py, on small logs made here. Run with:  python -m pytest
They fail until you fill in TODO 2 and TODO 3 in evals/score.py. Add a case of your own for any bug you find.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "evals"))
import score  # noqa: E402

TRIGGERS = [{"id": "a", "prompt": "plan a trip to York", "should": True}, {"id": "b", "prompt": "plan a day out", "should": True},
            {"id": "c", "prompt": "what is a trip switch", "should": False}]
LOG = [{"id": "a", "mode": "with", "triggered": True, "passed": True}, {"id": "a", "mode": "without", "passed": False},
       {"id": "b", "mode": "with", "triggered": False, "passed": False}, {"id": "b", "mode": "without", "passed": True},
       {"id": "c", "mode": "with", "triggered": True, "passed": True}]
WANT = {"fired": [1, 2], "false_fired": [1, 1], "with": [1, 2], "without": [1, 2]}


def write(path, rows):
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n\n")
    return path


def todo(e):
    pytest.fail(str(e))


def test_read_jsonl_reads_each_line_and_skips_blanks(tmp_path):
    try:
        rows = score.read_jsonl(write(tmp_path / "log.jsonl", LOG))
    except NotImplementedError as e:
        todo(e)
    assert rows == LOG, f"TODO 2: read_jsonl should give back every line as a dict, and skip the blank one, got {rows!r}"


def test_count_gives_each_number_and_its_out_of():
    try:
        got = score.count(TRIGGERS, LOG)
    except NotImplementedError as e:
        todo(e)
    assert got == WANT, f"TODO 3: from this small log the counts are {WANT}, got {got!r}"


def test_the_command_prints_the_counts_as_its_last_line(tmp_path):
    r = subprocess.run([sys.executable, "-B", str(ROOT / "evals/score.py"), "--triggers", str(write(tmp_path / "t.jsonl", TRIGGERS)),
                        "--log", str(write(tmp_path / "l.jsonl", LOG))], capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        found = re.findall(r"TODO \d[^\n]*", r.stderr)
        pytest.fail((found[-1] if found else "TODO 2 or TODO 3 (evals/score.py)") + f": the command exited {r.returncode}")
    assert json.loads(r.stdout.strip().splitlines()[-1]) == WANT, f"TODO 3: the last line should be the counts as JSON, got {r.stdout!r}"

"""The skill and its cases, against the rules the check uses. Run with:  python -m pytest

They fail until you fill in the TODOs, and each failure names the TODO. Rules: the open Agent Skills format
(https://agentskills.io/specification) and this track's milestones.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def skills():
    return [p for base in (".opencode/skills", ".claude/skills", ".agents/skills", "skills") for p in (ROOT / base).glob("*/SKILL.md")]


def frontmatter(text):
    lines = text.splitlines()
    assert lines and lines[0].strip() == "---", "TODO 1: SKILL.md starts with a line of three dashes, then name and description, then three dashes again"
    end = next(i for i, l in enumerate(lines[1:], 1) if l.strip() == "---")
    fields = {}
    for l in lines[1:end]:
        key, _, value = l.partition(":")
        fields[key.strip()] = value.strip().strip("\"'")
    return fields


def test_the_skill_follows_the_format():
    found = skills()
    assert found, "TODO 1: put your skill in .opencode/skills/<name>/SKILL.md"
    for path in found:
        text = path.read_text()
        f = frontmatter(text)
        name, description = f.get("name", ""), f.get("description", "")
        assert NAME.match(name) and len(name) <= 64, f"TODO 1: name {name!r} must be 1 to 64 lowercase letters, numbers and single hyphens"
        assert name == path.parent.name, f"TODO 1: name {name!r} must match its folder {path.parent.name!r}"
        assert "TODO" not in text, f"TODO 1: {path.relative_to(ROOT)} still has a TODO: write your own description and steps"
        assert 0 < len(description) <= 1024, f"TODO 1: the description is {len(description)} characters; it must be 1 to 1024"
        assert re.search(r"\buse (this( skill)? )?(when|for|if|whenever)\b", description, re.I), "TODO 1: the description must say when to use it, for example \"Use when ...\""
        assert len(text.splitlines()) < 500, "TODO 1: keep SKILL.md under 500 lines, and move the rest to other files"


def test_the_cases_are_enough_and_hard_enough():
    rows = [json.loads(l) for l in (ROOT / "evals/triggers.jsonl").read_text().splitlines() if l.strip()]
    should = sum(1 for r in rows if r["should"] is True)
    assert len(rows) >= 20 and should >= 8 and len(rows) - should >= 8, f"TODO 4 (milestone 1): at least 20 cases, 8 should and 8 should-not; you have {should} and {len(rows) - should}"
    assert not any("TODO" in r["prompt"] for r in rows), "TODO 4 (milestone 1): replace the two example cases with your own"
    assert len({r["id"] for r in rows}) == len(rows) and len({r["prompt"].strip().lower() for r in rows}) == len(rows), "TODO 4: no repeated ids or prompts"

"""Counts your logged runs:  python evals/score.py --triggers evals/triggers.jsonl --log evals/log.jsonl

Prints, as its last line, JSON like {"fired": [9, 10], "false_fired": [1, 10], "with": [8, 10], "without": [5, 10]}:
each one is [count, out of].
    fired        should cases where the skill loaded ("triggered": true on the case's "with" line)
    false_fired  should-not cases where it loaded anyway
    with         should cases whose answer passed with the skill ("passed" on the "with" line)
    without      should cases whose answer passed without it ("passed" on the "without" line)

Both files are JSON Lines: one JSON object per line, and blank lines mean nothing.
The two --name options are read by argparse, the same way as the graph track's commands (deck s4-w16-x2 / run-as-package).
"""
import argparse
import json


def read_jsonl(path):
    """Every non-blank line of the file, read with json.loads, as a list of dicts."""
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def count(triggers, log):
    """The four counts, from the cases and the log. Nothing typed in: everything comes from the two lists."""
    at = {(line["id"], line["mode"]): line for line in log}
    should = [trigger for trigger in triggers if trigger["should"] is True]
    should_not = [trigger for trigger in triggers if trigger["should"] is False]

    fired = sum(at.get((trigger["id"], "with"), {}).get("triggered", False) is True for trigger in should)
    false_fired = sum(at.get((trigger["id"], "with"), {}).get("triggered", False) is True for trigger in should_not)
    with_ = sum(at.get((trigger["id"], "with"), {}).get("passed", False) is True for trigger in should)
    without = sum(at.get((trigger["id"], "without"), {}).get("passed", False) is True for trigger in should)

    return {
        "fired": [fired, len(should)],
        "false_fired": [false_fired, len(should_not)],
        "with": [with_, len(should)],
        "without": [without, len(should)],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Count a skill's trigger log.")
    parser.add_argument("--triggers", required=True, help="the cases, one JSON object per line")
    parser.add_argument("--log", required=True, help="your logged runs, one JSON object per line")
    args = parser.parse_args(argv)
    print(json.dumps(count(read_jsonl(args.triggers), read_jsonl(args.log))))


if __name__ == "__main__":
    main()

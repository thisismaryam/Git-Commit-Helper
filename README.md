# Git Commit Helper

Git Commit Helper is a small Agent Skill that turns a plain-language description of code changes into a concise Conventional Commit message. It provides commit-message suggestions only: it does not inspect a repository, run Git, or create commits.

## What it does

The skill selects an appropriate Conventional Commit type, optionally adds a useful scope, and writes an imperative, lowercase subject without trailing punctuation. If the change description is too vague, it asks for clarification rather than inventing details.

## Who it is for

It is for developers who already know what they changed and want help phrasing a clear, consistent commit message. It is not a replacement for reviewing changes or deciding what belongs in a commit.

## Example

**Input:** “I fixed a crash when the settings page opens without saved preferences.”

**Output:**

```text
fix(settings): handle missing preferences
```

The `fix` type fits because the described change corrects a crash.

## Install in another project

Copy the `git-commit-helper` folder into the target project's `.opencode/skills/` directory, preserving the `SKILL.md` file:

```text
target-project/
└── .opencode/
    └── skills/
        └── git-commit-helper/
            └── SKILL.md
```

Start the Agent Skills-compatible tool from that project. Its skill loader can use the description to decide when to load the skill instructions.

## Run the tests

Install the project's listed dependency and run pytest:

```powershell
python -m pip install -r requirements.txt
python -m pytest
```

## Run the scorer

The trigger cases are in `evals/triggers.jsonl`. After collecting real skill and baseline runs in the expected JSONL format, score that log with:

```powershell
python evals/score.py --triggers evals/triggers.jsonl --log evals/log.jsonl
```

The scorer prints one JSON object with trigger and answer-pass counts. No model runs or evaluation log are included in this starter.

## How it is evaluated

The trigger cases include both requests to generate commit messages from change descriptions and close near-misses such as classifying or rewriting existing messages. A real evaluation records whether each case triggered the skill and whether each answer passed, with and without the skill. `EVALS.md` documents the metrics and leaves result fields blank until real runs are available.

Day 1 verification complete.
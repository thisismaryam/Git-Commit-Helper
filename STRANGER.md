# Stranger feedback template

## Who
A developer who uses an Agent Skills-compatible coding tool and came across the repository while looking for a lightweight way to generate consistent Conventional Commit messages without a heavy CLI setup.

## What they tried
- Read through the README to figure out what the skill actually does and how it fits into a Git workflow.
- Copied the `git-commit-helper` folder (with `SKILL.md` inside) into a test project's `.opencode/skills/` directory and started their coding tool to see if it would pick up the skill.
- Tested it with a couple of prompts—first describing a bug fix in plain English to generate a commit message, and then giving a very vague prompt to see how it handles missing details.
- Installed the dependencies from `requirements.txt` and ran `pytest` to verify the setup, then looked into the `evals/` folder to see how scoring works.

## What worked
- **Clear scope right up front:** The opening section immediately sets expectations—it only drafts commit messages and doesn't inspect repos or run Git commands, so there's no confusion about permissions or side effects.
- **Easy installation:** Dropping a single folder into `.opencode/skills/` is straightforward and takes less than a minute.
- **Helpful behavior on vague inputs:** Instead of hallucinating details when a description is too broad, asking a clarifying question makes the output much safer to trust.
- **Straightforward test runner:** Running `python -m pip install -r requirements.txt` followed by `python -m pytest` worked smoothly out of the box.

## What confused them
- **Tool compatibility beyond `.opencode`:** The install instructions mention `.opencode/skills/` and "the Agent Skills-compatible tool," so someone coming in cold might wonder whether this works with other AI editors/CLIs or if the folder path changes depending on the tool.
- **No sample log for the scorer:** Seeing `evals/score.py` in the README made it look ready to run right away, so it took a second read to realize `evals/log.jsonl` isn't included and has to be generated from real runs first.
- **Handling multi-part changes:** The example shows a single clean bug fix (`fix(settings): handle missing preferences`), leaving it a bit unclear how the skill responds if someone describes two unrelated changes at once—whether it splits them or reminds the user to commit separately.

## Unexpected observations
- Even though the skill itself is basically a single `SKILL.md` instruction file, having dedicated near-miss trigger cases (like rewriting or classifying an already-written commit message) in `evals/triggers.jsonl` shows a lot of thought went into preventing the skill from firing when it shouldn't.
- `EVALS.md` has its result fields intentionally left blank as a starter template rather than showing benchmark numbers from an initial run.

## Date
December 8, 2026
---
name: git-commit-helper
description: Suggests a Conventional Commit message from a description of code changes. Use when someone asks for a commit message based on changes they made.
---

# Git Commit Helper

Turn a user's description of code changes into one concise Conventional Commit message. Work only from the change description supplied in the conversation. Do not inspect or run Git, make commits, or infer unmentioned changes.

## Commit types

- `feat`: adds a user-facing capability.
- `fix`: corrects a bug.
- `docs`: changes documentation.
- `style`: changes formatting without changing behavior.
- `refactor`: restructures code without changing behavior.
- `test`: adds or changes tests.
- `build`: changes build tooling or dependencies.
- `ci`: changes continuous integration configuration.
- `chore`: performs maintenance that does not fit another type.
- `perf`: improves performance.

## Writing the message

- Start with the most accurate type, optionally followed by a useful scope, then a colon and space.
- Use imperative mood for the subject, as a concise instruction describing the change.
- Keep the subject under about 72 characters.
- Use lowercase for the type, scope, and subject.
- Do not end the subject with punctuation.
- Add a scope only when it clarifies which part of the project changed; omit it when it adds no value.
- Never invent files, behavior, motivation, or details not given by the user.
- If the description is too vague to choose a type or accurately describe the change, ask a brief clarifying question instead of guessing.

## Examples

Pair 1 — a described bug fix:

- Good: `fix(auth): reject expired reset links`
- Bad: `Fixed the authentication flow.`
- Why: The good subject uses the type and a useful scope with an imperative verb; the bad one is past tense, vague, and punctuated.

Pair 2 — a described documentation update:

- Good: `docs: explain local setup`
- Bad: `feat: add setup guide`
- Why: The good subject identifies the documented change; the bad one claims a feature was added when the description only says documentation changed.

## Response format

Return the best message in a fenced code block, followed by one line explaining why that type fits. If clarification is needed, ask the question instead of returning a guessed message.

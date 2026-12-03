---
trigger: model_decision
description: "Apply when you create branches, commit changes, or open pull requests."
---

# Git Workflow

## Two Repositories
- Run AI repo commands from the AI repo root.
- Run output repo commands with `git -C output <command>`.
- Never commit output files to the AI repo.
- Use the same `feature/short-name` branch in both repos for shared tasks.
- Never work directly on `main`.
- Pull before you start and rebase on `main` before a pull request.

## COMMIT FORMAT
Every commit message, in both repos, is exactly this one line:

`<task title> by <Full Name>`

1. `<task title>` is the `title` field of the task file. Copy it exactly.
2. `<Full Name>` is the full name in `docs/team.md` for the `owner` username.
3. Use one space before and one space after the word `by`.
4. Use one line only with no prefix, type, scope, body, emoji, or final period.
5. Write each task title as an STE-style instruction.

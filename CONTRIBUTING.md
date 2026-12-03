# Contributing Guide

## Repository Rules
1. Commit `AGENTS.md` and `.agents/` to the AI repo only.
2. Check that personal global rules in `~/.gemini/` do not conflict with project rules.
3. Use a pull request with the label `agent-config` for changes to `AGENTS.md` or `.agents/`.
4. Use one task, one branch name, and one pull request in each repo that a task changes.
5. Pull before you start, and rebase on `main` before you open a pull request.
6. Record each design decision in `docs/decisions/`.
7. Write every commit message in this exact format: `<task title> by <Full Name>`.
8. Run `python scripts/check_output.py` before each pull request on `./output`.

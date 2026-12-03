# Skill Swap Platform Agent Rules

Build a cashless skill exchange web app for learners, teachers, and moderators.

## Two Repositories
- AI repo (`./`): holds docs, tasks, scripts, and agent rules.
- Output repo (`./output`): holds only `.html`, `.css`, `.js`, `.json`, and `assets/` files.
- Never commit output files to the AI repo.

## Hard Constraints
- Never delete files outside the two repos.
- Never push, merge, or change GitHub settings without approval.
- Never write secrets in files or chat.
- Use only sample data and free, licensed assets.

## Knowledge Limit and STE
- Use only features listed in `knowledge.md`.
- Search `knowledge.md` before you use any code feature.
- Write docs and comments in STE-style simple present or imperative sentences.
- Use `must` for requirements and `can` for permission.

## Session Start
1. Run `git pull --ff-only` in both repos.
2. Read `state.md` and open files in `tasks/`.
3. Load matching rule files from the Rule Index below.

## Approval Required
Ask the user before you add a dependency, delete a file, edit over 3 files, change CI or auth, or push.

## Context and Mid-Task Rules
- Search before you read files, and read only needed line ranges.
- For a mid-task request, finish the current step and commit a checkpoint.
- Then create a new task file and ask for priority.

## Commit Format
Every commit in both repos uses one line:
`<task title> by <Full Name>`
Take `<Full Name>` from `docs/team.md`. See `.agents/rules/git-workflow.md`.

## Rule Index
| File | When to Load |
|---|---|
| `.agents/rules/stack.md` | Setup or stack choices |
| `.agents/rules/conventions.md` | Writing or naming code |
| `.agents/rules/git-workflow.md` | Branching or committing |
| `.agents/rules/writing-ste.md` | Writing docs or comments |
| `.agents/rules/knowledge-limit.md` | Before writing or reviewing code |
| `.agents/rules/design.md` | Editing `*.html`, `*.css`, `*.js` |

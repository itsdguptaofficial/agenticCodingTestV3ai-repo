# T-0001: Add agent rules and root config

- **ID:** T-0001
- **Title:** Add agent rules and root config
- **Owner:** itsdguptaofficial
- **Status:** done
- **Branch:** feature/bootstrap-agent-docs
- **Repos Touched:** both
- **Files Touched:**
  - `ai:AGENTS.md`
  - `ai:.agents/rules/*`
  - `ai:.gitignore`
  - `ai:.editorconfig`
  - `ai:.gitattributes`
  - `output:.gitattributes`
- **Blockers:** none
- **Context Files:** `AGENTS.md`, `task-context.md`
- **Interface Boundary:** Defines rule triggers and root git hygiene.

## Acceptance Criteria
- [x] `AGENTS.md` is 60 lines or fewer.
- [x] All `.agents/rules/*.md` files follow the strict frontmatter format.

## Verification Steps
1. Run `python scripts/check_docs.py`.
2. Run `python scripts/check_output.py`.

## Out of Scope
- Application source code in `./output`.

## Handoff Notes
- Bootstrap task completed during Phase 4.

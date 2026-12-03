# T-0003: Add GitHub templates and docs check workflow

- **ID:** T-0003
- **Title:** Add GitHub templates and docs check workflow
- **Owner:** itsdguptaofficial
- **Status:** done
- **Branch:** feature/bootstrap-agent-docs
- **Repos Touched:** ai
- **Files Touched:**
  - `ai:.github/CODEOWNERS`
  - `ai:.github/pull_request_template.md`
  - `ai:.github/ISSUE_TEMPLATE/task.md`
  - `ai:.github/workflows/docs-check.yml`
- **Blockers:** none
- **Context Files:** `AGENTS.md`
- **Interface Boundary:** Runs `scripts/check_docs.py` in GitHub Actions.

## Acceptance Criteria
- [x] PR template, issue template, CODEOWNERS, and `docs-check.yml` exist.

## Verification Steps
1. Inspect `.github/workflows/docs-check.yml`.

## Out of Scope
- Output repo CI workflows.

## Handoff Notes
- Bootstrap task completed during Phase 4.

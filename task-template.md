# Task Template

```markdown
# <T-XXXX>: <STE-style imperative task title>

- **ID:** T-XXXX
- **Title:** <STE-style imperative task title>
- **Owner:** <GitHub username from docs/team.md>
- **Status:** todo | in-progress | done
- **Branch:** feature/<short-name>
- **Repos Touched:** ai | output | both
- **Files Touched:**
  - `ai:<path>`
  - `output:<path>`
- **Blockers:** none | <T-XXXX>
- **Context Files:** `AGENTS.md`, `state.md`, `task-context.md`, `design.md`
- **Interface Boundary:** <Describe data or DOM contract between modules>

## Acceptance Criteria
- [ ] <Observable functional requirement>
- [ ] <Visual acceptance criterion for hierarchy, spacing, states, and responsiveness>

## Verification Steps
1. <Manual browser test step at desktop width>
2. <Manual browser test step at mobile width>
3. Run `python scripts/check_output.py`

## Out of Scope
- <Explicitly excluded work>

## Handoff Notes
- <Notes for the next agent>
```

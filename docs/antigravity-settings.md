# Antigravity Settings

Each member must apply these settings in Antigravity because they are not stored in the repository.

## Model Selection
1. Open the Antigravity model selector.
2. Select `Gemini 4 Hydrogen`.
3. Set the thinking level to `Medium`.

## Workspace Policies
- **Artifact Review Policy:** Require review for plans before implementation.
- **Terminal Execution Policy:** Use the shared command allow-list and never run destructive git commands without approval.
- **Global Rules Check:** Verify `~/.gemini/` contains no personal rules that conflict with `AGENTS.md`.

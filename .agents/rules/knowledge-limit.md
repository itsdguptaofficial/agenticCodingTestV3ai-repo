---
trigger: model_decision
description: "Apply before you write, change, or review any code."
---

# Knowledge Limit

1. Use only languages, syntax, tags, properties, and functions listed in `knowledge.md`.
2. Search `knowledge.md` before you use any feature.
3. If a task needs an unlisted feature, stop and tell the user.
4. Offer an allowed alternative from `knowledge.md` and create a task for the gap.
5. This limit applies to all code in `./output` with no exception.
6. Only `scripts/check_docs.py`, `scripts/check_output.py`, and `.github/workflows/docs-check.yml` are exempt.
7. Never edit `knowledge.md`.

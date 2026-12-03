---
trigger: model_decision
description: "Apply when you choose libraries, install packages, or set up the project structure."
---

# Stack Rules

1. Use only HTML5, CSS3, JavaScript, and JSON.
2. Do not install frameworks, package managers, or external libraries.
3. Store seed data in JSON files and runtime prototype state in browser storage.
4. Use `scripts/check_output.py` as the single source of the output allow-list.
5. Do not copy the allow-list into other files.
6. Run `python scripts/check_output.py` before each pull request.

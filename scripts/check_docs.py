# Tooling. Exempt from knowledge.md.
# Note: Checks 9 to 11 (sentence length, paragraph length, banned modal words) are heuristics.

import os
import re
import sys

VALID_TRIGGERS = {"always_on", "model_decision", "glob", "manual"}
ALLOWED_KEYS = {"trigger", "description", "globs"}
BANNED_MODALS = re.compile(r"\b(should|could|would|may|might)\b", re.IGNORECASE)


def check_frontmatter(path: str, lines: list[str], errors: list[str]) -> None:
    if not lines or lines[0].strip() != "---":
        errors.append(f"{path}: missing opening '---'")
        return
    closing_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            closing_idx = i
            break
    if closing_idx is None:
        errors.append(f"{path}: missing closing '---'")
        return

    meta = {}
    fm_lines = lines[1:closing_idx]
    for idx, raw in enumerate(fm_lines):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("- "):
            errors.append(f"{path}: YAML list item '- ' is not allowed in frontmatter")
            continue
        if ":" not in line:
            errors.append(f"{path}: invalid frontmatter line '{line}'")
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if key not in ALLOWED_KEYS:
            errors.append(f"{path}: unsupported frontmatter key '{key}'")
            continue
        meta[key] = val
        if key in {"description", "globs"}:
            if not (len(val) >= 2 and val.startswith('"') and val.endswith('"')):
                errors.append(f"{path}: '{key}' must be a single-line double-quoted string")
            elif key == "globs" and (val == '""' or val.startswith('"[') or (idx + 1 < len(fm_lines) and fm_lines[idx + 1].strip().startswith("- "))):
                errors.append(f"{path}: invalid 'globs' format")

    trig = meta.get("trigger", "")
    if trig not in VALID_TRIGGERS:
        errors.append(f"{path}: invalid trigger '{trig}'")
    if trig == "glob" and "globs" not in meta:
        errors.append(f"{path}: 'glob' trigger requires 'globs'")
    if trig == "model_decision" and "description" not in meta:
        errors.append(f"{path}: 'model_decision' trigger requires 'description'")


def check_ste_heuristics(path: str, text: str, errors: list[str], warnings: list[str]) -> None:
    # Strip fenced code blocks and frontmatter before checking prose
    cleaned = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.DOTALL)
    cleaned = re.sub(r"```.*?```", "", cleaned, flags=re.DOTALL)
    cleaned_no_code = re.sub(r"`[^`]+`", "", cleaned)

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", cleaned) if p.strip()]
    for p in paragraphs:
        if p.startswith("#") or p.startswith("|") or p.startswith(">") or p.startswith("- ") or re.match(r"^\d+\.", p):
            # Check modal words and sentence length on list items too
            for line in p.splitlines():
                line_no_code = re.sub(r"`[^`]+`", "", line)
                m = BANNED_MODALS.search(line_no_code)
                if m:
                    errors.append(f"{path}: banned modal word '{m.group(1)}' in '{line.strip()[:60]}'")
                words = re.findall(r"\b\w+\b", line)
                if len(words) > 25:
                    errors.append(f"{path}: line exceeds 25 words ({len(words)}): '{line.strip()[:60]}'")
                elif len(words) > 20 and re.match(r"^\s*(\d+\.|- )", line):
                    warnings.append(f"{path}: instruction exceeds 20 words ({len(words)}): '{line.strip()[:60]}'")
            continue

        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", p) if s.strip()]
        if len(sentences) > 6:
            errors.append(f"{path}: paragraph has {len(sentences)} sentences (max 6)")
        for s in sentences:
            s_no_code = re.sub(r"`[^`]+`", "", s)
            m = BANNED_MODALS.search(s_no_code)
            if m:
                errors.append(f"{path}: banned modal word '{m.group(1)}' in '{s[:60]}'")
            words = re.findall(r"\b\w+\b", s)
            if len(words) > 25:
                errors.append(f"{path}: sentence exceeds 25 words ({len(words)}): '{s[:60]}'")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    rules_dir = os.path.join(".agents", "rules")
    if os.path.isdir(rules_dir):
        for entry in sorted(os.listdir(rules_dir)):
            full = os.path.join(rules_dir, entry)
            if os.path.isdir(full):
                errors.append(f"{full}: sub-folders are not allowed in .agents/rules/")
            elif entry.endswith(".md"):
                with open(full, "r", encoding="utf-8") as f:
                    lines = f.read().splitlines()
                check_frontmatter(full, lines, errors)
    else:
        errors.append(".agents/rules/ directory is missing")

    if os.path.isfile("AGENTS.md"):
        with open("AGENTS.md", "r", encoding="utf-8") as f:
            agents_text = f.read()
        agents_lines = agents_text.splitlines()
        if len(agents_lines) > 60:
            errors.append(f"AGENTS.md: {len(agents_lines)} lines (max 60)")
        if "knowledge.md" not in agents_text:
            errors.append("AGENTS.md: must mention knowledge.md")
    else:
        errors.append("AGENTS.md is missing")

    if not os.path.isfile("knowledge.md"):
        errors.append("knowledge.md is missing")

    if os.path.isfile(".gitignore"):
        with open(".gitignore", "r", encoding="utf-8") as f:
            gi = f.read()
        if "output" not in gi:
            errors.append(".gitignore: must ignore output folder")
    else:
        errors.append(".gitignore is missing")

    skip_ste = {"design.md", "knowledge.md", "research.md", "info.md", "DesignSystem.md"}
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in {".git", "output"}]
        for name in sorted(files):
            if not name.endswith(".md") or name in skip_ste:
                continue
            path = os.path.join(root, name)
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
            check_ste_heuristics(path, text, errors, warnings)

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    print(f"Docs check complete: {len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

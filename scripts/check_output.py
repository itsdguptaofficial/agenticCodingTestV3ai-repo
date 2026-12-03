# Tooling. Exempt from knowledge.md.

import os
import sys

CODE_EXTENSIONS = {".html", ".css", ".js", ".json"}
ASSET_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif", ".ico",
    ".woff", ".woff2", ".ttf", ".otf",
    ".mp4", ".webm", ".mp3", ".ogg", ".wav",
}
ASSET_DIR = "assets"
EXACT_FILES = {".gitattributes": "* text=auto eol=lf"}


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "./output"
    if not os.path.isdir(target):
        print(f"ERROR: Output folder does not exist: {target}")
        return 1

    failures: list[tuple[str, str]] = []
    target_abs = os.path.abspath(target)

    for root, dirs, files in os.walk(target_abs, followlinks=False):
        dirs[:] = [d for d in dirs if d != ".git"]
        rel_dir = os.path.relpath(root, target_abs)

        for d in list(dirs):
            d_path = os.path.join(root, d)
            rel_d = os.path.relpath(d_path, target_abs)
            if os.path.islink(d_path):
                failures.append((rel_d, "symbolic link is not allowed"))
            elif d.startswith("."):
                failures.append((rel_d, "hidden folder is not allowed"))

        for name in files:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, target_abs)

            if os.path.islink(full):
                failures.append((rel, "symbolic link is not allowed"))
                continue

            if name in EXACT_FILES:
                if rel_dir != ".":
                    failures.append((rel, f"{name} must be in repo root"))
                else:
                    with open(full, "r", encoding="utf-8") as f:
                        content = f.read().rstrip("\r\n")
                    if content != EXACT_FILES[name]:
                        failures.append((rel, "content does not match approved line"))
                continue

            if name.startswith("."):
                failures.append((rel, "hidden file is not allowed"))
                continue

            _, ext = os.path.splitext(name)
            ext = ext.lower()
            if not ext:
                failures.append((rel, "file with no extension is not allowed"))
                continue

            if ext in ASSET_EXTENSIONS:
                parts = rel.replace("\\", "/").split("/")
                if parts[0] != ASSET_DIR:
                    failures.append((rel, f"asset file must be inside {ASSET_DIR}/"))
            elif ext not in CODE_EXTENSIONS:
                failures.append((rel, f"extension '{ext}' is not in allow-list"))

    for path, reason in failures:
        print(f"FAIL: {path} -> {reason}")
    print(f"Total failures: {len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

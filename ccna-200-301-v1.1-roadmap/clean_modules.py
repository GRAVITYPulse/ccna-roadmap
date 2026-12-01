from __future__ import annotations

import re
from pathlib import Path

ROOT_NAME = "ccna-200-301-v1.1-roadmap"


def clean_module_text(text: str) -> str:
    text = re.sub(
        r"(?ms)^##\s*1\.\s*Control-Plane Logic[^\n]*\n(?:- [^\n]*\n?)*\n*",
        "",
        text,
    )
    text = re.sub(
        r"(?ms)^##\s*3\.\s*Active Recall & Failure Modes[^\n]*\n(?:- [^\n]*\n?)*\n*",
        "",
        text,
    )
    text = re.sub(
        r"(?m)^##\s*2\.\s*(CLI Lab & Verification Commands.*)$",
        r"## 1. \1",
        text,
    )
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def find_roadmap_root() -> Path:
    script_dir = Path(__file__).resolve().parent
    candidates = [
        script_dir if script_dir.name == ROOT_NAME else script_dir / ROOT_NAME,
        Path.cwd() / ROOT_NAME,
        Path.cwd() / "ccna-roadmap" / ROOT_NAME,
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        "Roadmap directory not found. Checked:\n" + "\n".join(f"  - {c}" for c in candidates)
    )


def run_cleanup() -> None:
    root = find_roadmap_root()
    updated = 0
    for md_file in sorted(root.rglob("01-modules/*.md")):
        original = md_file.read_text(encoding="utf-8")
        cleaned = clean_module_text(original)
        if cleaned != original:
            md_file.write_text(cleaned, encoding="utf-8")
            updated += 1
            print(f"[UPDATED] {md_file.relative_to(root)}")

    print(f"Cleanup complete. Updated {updated} module file(s) in {root}.")


if __name__ == "__main__":
    run_cleanup()
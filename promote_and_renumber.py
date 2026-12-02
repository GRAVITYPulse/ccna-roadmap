from __future__ import annotations

import shutil
from pathlib import Path

REPO_ROOT_NAME = "ccna-roadmap"
NESTED_ROADMAP_DIR = "ccna-200-301-v1-1-roadmap"

RENUMBER_MAP = {
    "05-labs": "08-labs",
    "06-configs": "09-configs",
    "07-troubleshooting": "10-troubleshooting",
    "08-cheatsheets": "11-cheatsheets",
    "09-notes": "12-notes",
}

SKIP_NAMES = {".git", "__pycache__", ".venv", "venv", "node_modules", ".vscode"}


def find_repo_root() -> Path:
    script_dir = Path(__file__).resolve().parent
    candidates = [
        script_dir if script_dir.name == REPO_ROOT_NAME else script_dir / REPO_ROOT_NAME,
        Path.cwd() if Path.cwd().name == REPO_ROOT_NAME else Path.cwd() / REPO_ROOT_NAME,
    ]
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    raise FileNotFoundError(
        f"Could not locate '{REPO_ROOT_NAME}'. Checked:\n"
        + "\n".join(f"  - {c}" for c in candidates)
    )


def safe_move(src: Path, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    target = dest
    if target.exists() and target.resolve() != src.resolve():
        counter = 1
        while target.exists():
            if target.is_dir():
                target = dest.parent / f"{dest.name}_{counter}"
            else:
                target = dest.parent / f"{dest.stem}_{counter}{dest.suffix}"
            counter += 1
    if target.resolve() != src.resolve():
        shutil.move(str(src), str(target))
    return target


def print_tree(directory: Path, prefix: str = "") -> None:
    entries = sorted(
        [p for p in directory.iterdir() if p.name not in SKIP_NAMES],
        key=lambda p: (not p.is_dir(), p.name.lower()),
    )
    for index, entry in enumerate(entries):
        is_last = index == len(entries) - 1
        connector = "└── " if is_last else "├── "
        print(f"{prefix}{connector}{entry.name}")
        if entry.is_dir():
            extension = "    " if is_last else "│   "
            print_tree(entry, prefix + extension)


def promote_and_renumber(root: Path, dry_run: bool = False) -> None:
    nested_dir = root / NESTED_ROADMAP_DIR
    archive_dir = root / "99-archive"

    # 1. Renumber existing root folders (05-labs .. 09-notes -> 08-labs .. 12-notes)
    for old_name, new_name in RENUMBER_MAP.items():
        src = root / old_name
        dest = root / new_name
        if src.exists() and src.is_dir():
            print(f"[RENUMBER] {old_name}/ -> {new_name}/")
            if not dry_run:
                safe_move(src, dest)

    # 2. Move contents of ccna-200-301-v1-1-roadmap/ out to root
    if nested_dir.exists() and nested_dir.is_dir():
        for item in sorted(nested_dir.iterdir()):
            if item.name == "README.md" and (root / "README.md").exists():
                dest = archive_dir / "blueprint-README.md"
                print(f"[ARCHIVE README] {NESTED_ROADMAP_DIR}/README.md -> 99-archive/blueprint-README.md")
                if not dry_run:
                    archive_dir.mkdir(parents=True, exist_ok=True)
                    temp_moved = safe_move(item, archive_dir / "README.md")
                    if temp_moved.exists():
                        temp_moved.rename(dest)
                continue

            dest = root / item.name
            print(f"[PROMOTE] {NESTED_ROADMAP_DIR}/{item.name} -> {item.name}")
            if not dry_run:
                safe_move(item, dest)

        if not dry_run and not any(nested_dir.iterdir()):
            nested_dir.rmdir()
            print(f"[REMOVED EMPTY] {NESTED_ROADMAP_DIR}/")


if __name__ == "__main__":
    repo_root = find_repo_root()
    promote_and_renumber(repo_root, dry_run=False)

    print("\n=== NEW FOLDER STRUCTURE ===")
    print(f"{repo_root.name}/")
    print_tree(repo_root)
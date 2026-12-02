from __future__ import annotations

import re
import shutil
from pathlib import Path

REPO_ROOT_NAME = "ccna-roadmap"

NETACAD_FOLDERS = (
    "01-CCNAv7-ITN",
    "02-CCNAv7-SRWE",
    "03-CCNAv7-ENSA",
    "04-CCNAv7-TROUBLESHOOTING",
)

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


def to_consistent_name(name: str, is_dir: bool) -> str:
    """Normalize names to lowercase kebab-case while preserving README.md and file extensions."""
    if name == "README.md":
        return name

    if is_dir:
        cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", name.strip()).strip("-").lower()
        return cleaned

    p = Path(name)
    stem_clean = re.sub(r"[^a-zA-Z0-9]+", "-", p.stem.strip()).strip("-").lower()
    suffix_clean = p.suffix.lower()
    return f"{stem_clean}{suffix_clean}"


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


def archive_netacad_and_normalize(root: Path, dry_run: bool = False) -> None:
    archive_dir = root / "99-archive"
    archive_dir.mkdir(parents=True, exist_ok=True)

    # 1. Archive only the NetAcad CCNAv7 folders (no deletions)
    for folder_name in NETACAD_FOLDERS:
        src = root / folder_name
        if src.exists() and src.is_dir():
            norm_name = to_consistent_name(folder_name, is_dir=True)
            dest = archive_dir / norm_name
            print(f"[ARCHIVE] {src.relative_to(root)}/ -> {dest.relative_to(root)}/")
            if not dry_run:
                safe_move(src, dest)

    # 2. Rename retained files/folders bottom-up for consistent naming
    for current_dir, dirnames, filenames in list(root.walk(top_down=False)):
        if any(part in SKIP_NAMES for part in current_dir.parts):
            continue

        for fname in sorted(filenames):
            if fname in SKIP_NAMES:
                continue
            src_file = current_dir / fname
            norm_fname = to_consistent_name(fname, is_dir=False)
            if norm_fname != fname:
                dest_file = current_dir / norm_fname
                print(f"[RENAME FILE] {src_file.relative_to(root)} -> {dest_file.relative_to(root)}")
                if not dry_run:
                    safe_move(src_file, dest_file)

        for dname in sorted(dirnames):
            if dname in SKIP_NAMES or current_dir == root and dname == "99-archive":
                continue
            src_dir = current_dir / dname
            norm_dname = to_consistent_name(dname, is_dir=True)
            if norm_dname != dname:
                dest_dir = current_dir / norm_dname
                print(f"[RENAME DIR]  {src_dir.relative_to(root)}/ -> {dest_dir.relative_to(root)}/")
                if not dry_run:
                    safe_move(src_dir, dest_dir)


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


if __name__ == "__main__":
    repo_root = find_repo_root()
    archive_netacad_and_normalize(repo_root, dry_run=False)

    print("\n=== UPDATED FOLDER STRUCTURE ===")
    print(f"{repo_root.name}/")
    print_tree(repo_root)
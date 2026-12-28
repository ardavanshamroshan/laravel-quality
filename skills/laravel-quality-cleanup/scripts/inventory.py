"""List source paths and empty directories without reading file contents or following links."""

import argparse
import json
import os
from pathlib import Path
import sys


EXCLUDED = {".git", ".idea", ".vscode", ".cache", "node_modules", "vendor", "storage", "coverage", "__pycache__"}
GENERATED = {"bootstrap/cache", "public/build", "public/hot", "public/storage"}


def excluded(path):
    return path.name in EXCLUDED or path.name.startswith(".env") or path.as_posix() in GENERATED


def scan(path, report):
    try:
        children = sorted(path.iterdir())
    except OSError:
        report["unreadable"].append(str(path))
        return False

    empty = True
    for child in children:
        if excluded(child) or child.is_symlink() or os.path.ismount(child):
            report["skipped"].append(str(child))
        elif child.is_dir():
            if scan(child, report):
                continue
        elif child.is_file():
            report["files"].append(str(child))
        else:
            report["unreadable"].append(str(child))
        empty = False

    if empty:
        report["empty_trees"].append(str(path))
        if not children:
            report["empty_leaves"].append(str(path))
    return empty


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="+", type=Path, help="Disjoint source directories relative to project root")
    roots = parser.parse_args().roots
    checked = set()
    for root in roots:
        if root.is_absolute() or ".." in root.parts or not root.parts:
            parser.error("Use a named project-relative directory")
        current = Path()
        for part in root.parts:
            current /= part
            if excluded(current) or current.is_symlink() or os.path.ismount(current) or not current.is_dir():
                parser.error(f"Missing, excluded or linked directory: {current}")
        if any(root == old or root in old.parents or old in root.parents for old in checked):
            parser.error("Overlapping source directories")
        checked.add(root)

    report = {key: [] for key in ("files", "empty_leaves", "empty_trees", "skipped", "unreadable")}
    for root in sorted(checked):
        scan(root, report)
    print(json.dumps(report, indent=2))
    return 1 if report["unreadable"] else 0


if __name__ == "__main__":
    sys.exit(main())

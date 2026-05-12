#!/usr/bin/env python3
"""List valid project IDs by reading subdirectory names under projects/ and one-time-projects/.

Usage:
    python list_projects.py <project_root>

Output:
    One project ID per line.
"""

import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <project_root>", file=sys.stderr)
        sys.exit(1)

    project_root = Path(sys.argv[1])

    seen = set()
    for base in ("projects", "one-time-projects"):
        d = project_root / base
        if not d.is_dir():
            continue
        for p in sorted(d.iterdir()):
            if p.is_dir() and not p.name.startswith(".") and p.name not in seen:
                seen.add(p.name)
                print(p.name)


if __name__ == "__main__":
    main()

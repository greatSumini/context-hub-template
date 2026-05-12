#!/usr/bin/env python3
"""Filter markdown documents by author_id and created_at date range.

Usage:
    python filter_documents.py <project_root> <author_id> <utc_start> <utc_end>

Arguments:
    project_root: Absolute path to the project root directory
    author_id:    Member ID to filter by
    utc_start:    Start of range in UTC ISO8601 (e.g., "2025-03-24T15:00:00Z")
    utc_end:      End of range in UTC ISO8601 (e.g., "2025-03-25T14:59:59Z")

Output:
    JSON array of matching documents.
"""

import sys
import json
import re
from datetime import datetime
from pathlib import Path


SKIP_FILENAMES = {"AGENTS.md", "CLAUDE.md", "README.md", "MEMORY.md"}


def parse_frontmatter(filepath):
    """Extract frontmatter fields from a markdown file.

    Handles the format:
    ---
    - key: value
    - key: value
    ---
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = []
            for i, line in enumerate(f):
                if i >= 20:
                    break
                lines.append(line)
    except (OSError, UnicodeDecodeError):
        return None

    content = "".join(lines)

    match = re.match(r"^---\s*\n(.*?\n)---", content, re.DOTALL)
    if not match:
        return None

    fm_block = match.group(1)
    fields = {}
    for line in fm_block.strip().splitlines():
        m = re.match(r"^-\s+(\w+):\s*(.+)$", line.strip())
        if m:
            fields[m.group(1)] = m.group(2).strip()

    if "author_id" not in fields or "created_at" not in fields:
        return None

    return fields


def parse_utc_timestamp(ts):
    ts = ts.rstrip("Z") + "+00:00"
    try:
        return datetime.fromisoformat(ts)
    except ValueError:
        return None


def main():
    if len(sys.argv) != 5:
        print(f"Usage: {sys.argv[0]} <project_root> <author_id> <utc_start> <utc_end>", file=sys.stderr)
        sys.exit(1)

    project_root = Path(sys.argv[1])
    author_id = sys.argv[2]
    utc_start = parse_utc_timestamp(sys.argv[3])
    utc_end = parse_utc_timestamp(sys.argv[4])

    if utc_start is None or utc_end is None:
        print("Error: Invalid UTC timestamp format.", file=sys.stderr)
        sys.exit(1)

    results = []

    for md_path in sorted(project_root.rglob("*.md")):
        if md_path.parent == project_root:
            continue
        if md_path.name in SKIP_FILENAMES:
            continue
        rel = md_path.relative_to(project_root)
        if any(part.startswith(".") for part in rel.parts):
            continue

        fm = parse_frontmatter(md_path)
        if fm is None:
            continue

        if fm.get("author_id") != author_id:
            continue

        created = parse_utc_timestamp(fm.get("created_at", ""))
        if created is None:
            continue

        if not (utc_start <= created <= utc_end):
            continue

        results.append({
            "path": str(rel),
            "author_id": fm.get("author_id"),
            "created_at": fm.get("created_at"),
            "status": fm.get("status", "unknown"),
            "project": fm.get("project", "unknown"),
        })

    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
from __future__ import annotations
"""Pre-flight check for new project creation.

Gathers all information needed before the conversation phase:
1. Resolve crew member (DRI) by name or alias
2. Validate project ID availability
3. List available principle files

Usage:
    python preflight.py --project-root <path> --crew-query "홍길동" [--project-id "newsletter-contents"]

Output (JSON):
    {
        "crew": {"found": true, "id": "...", "name": "...", "aliases": [...]} | {"found": false, "candidates": [...]},
        "project_id": {"available": true, "id": "...", "existing": [...]},
        "principles": [{"file": "...", "path": "principles/...", "summary": "..."}]
    }

If --project-id is omitted, the project_id section is null (agent will generate and re-validate).
"""

import argparse
import json
import sys
from pathlib import Path


def resolve_crew(project_root: Path, query: str) -> dict:
    crew_path = project_root / "org-info" / "crew.json"
    if not crew_path.exists():
        return {"error": "org-info/crew.json not found"}

    crew = json.loads(crew_path.read_text(encoding="utf-8"))
    q = query.strip().lower()

    for member in crew:
        names = [member["name"].lower()] + [a.lower() for a in member.get("aliases", [])]
        if q in names or q == member["id"].lower():
            return {
                "found": True,
                "id": member["id"],
                "name": member["name"],
                "aliases": member.get("aliases", []),
            }

    return {
        "found": False,
        "candidates": [
            {"id": m["id"], "name": m["name"], "aliases": m.get("aliases", [])}
            for m in crew
        ],
    }


def validate_project_id(project_root: Path, project_id: str | None, base_dir: str = "projects") -> dict | None:
    if project_id is None:
        return None

    existing = []
    for dir_name in ["projects", "one-time-projects"]:
        d = project_root / dir_name
        if d.is_dir():
            existing.extend(
                p.name for p in d.iterdir()
                if p.is_dir() and not p.name.startswith(".")
            )
    existing = sorted(set(existing))

    return {"available": project_id not in existing, "id": project_id, "existing": existing, "base_dir": base_dir}


def list_principles(project_root: Path) -> list[dict]:
    principles_dir = project_root / "principles"
    if not principles_dir.is_dir():
        return []

    results = []
    for f in sorted(principles_dir.iterdir()):
        if f.is_file() and f.suffix == ".md" and f.name != "README.md":
            summary = ""
            try:
                for line in f.read_text(encoding="utf-8").splitlines():
                    stripped = line.strip()
                    if not stripped or stripped.startswith("---") or stripped.startswith("#"):
                        continue
                    summary = stripped[:120]
                    break
            except Exception:
                pass
            results.append({"file": f.name, "path": f"principles/{f.name}", "summary": summary})

    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--crew-query", required=True, help="DRI name or alias")
    parser.add_argument("--project-id", default=None, help="Proposed project ID (optional)")
    parser.add_argument("--base-dir", default="projects", help="Base directory: 'projects' or 'one-time-projects'")
    args = parser.parse_args()

    root = Path(args.project_root)
    result = {
        "crew": resolve_crew(root, args.crew_query),
        "project_id": validate_project_id(root, args.project_id, args.base_dir),
        "principles": list_principles(root),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
from __future__ import annotations
"""Create a new project: scaffold directory + AGENTS.md + update org-info/crew.json.

Usage:
    python create_project.py \
        --project-root <path> \
        --id "newsletter-contents" \
        --description "뉴스레터에 발행될 컨텐츠들을 관리하는 프로젝트입니다." \
        --dir-type contents \
        --dri-id founder \
        [--frontmatter-fields '{"published_url": "string (optional. 발행 후 URL)"}'] \
        [--principles '["principles/sns-contents.md"]']

--dir-type: "contents" | "sessions" | "logs"
    contents  → contents/{YYMMDD}_{title}/draft.md
    sessions  → sessions/{YYMMDD}_{title}/draft.md
    logs      → logs/{YYMMDD}_{title}.md

Output (JSON):
    {"created": [...], "crew_updated": true}
"""

import argparse
import json
import sys
from pathlib import Path

DIR_STRUCTURES = {
    "contents": {
        "dir": "contents",
        "pattern": "contents/{YYMMDD}_{title}/draft.md",
        "label": "컨텐츠 기획 및 제작 과정 기록",
    },
    "sessions": {
        "dir": "sessions",
        "pattern": "sessions/{YYMMDD}_{title}/draft.md",
        "label": "세션 기록",
    },
    "logs": {
        "dir": "logs",
        "pattern": "logs/{YYMMDD}_{title}.md",
        "label": "회의/인터뷰/브레인스토밍 등의 기록",
    },
}


def build_agents_md(
    description: str,
    dir_type: str,
    frontmatter_fields: dict | None,
    principles: list[str] | None,
) -> str:
    lines = [description, ""]

    if frontmatter_fields:
        lines.append("## Contents Frontmatter")
        lines.append("")
        lines.append("root의 document frontmatter 규칙을 상속하며, 추가로 다음 필드를 포함한다:")
        lines.append("")
        lines.append("```yaml")
        for field, field_desc in frontmatter_fields.items():
            lines.append(f"- {field}: {{ {field_desc} }}")
        lines.append("```")
        lines.append("")

    struct = DIR_STRUCTURES[dir_type]
    lines.append(f"## {struct['dir']} directory structure")
    lines.append("")
    lines.append(f"- {struct['pattern']}: {struct['label']}")
    lines.append("")

    if principles:
        lines.append("## Principles")
        lines.append("")
        lines.append("작업 시 반드시 아래 문서를 숙지하세요.")
        lines.append("")
        for p in principles:
            lines.append(f"- /{p}")
        lines.append("")

    return "\n".join(lines)


def update_crew_dri(project_root: Path, crew_id: str, project_id: str) -> bool:
    crew_path = project_root / "org-info" / "crew.json"
    if not crew_path.exists():
        return False

    crew = json.loads(crew_path.read_text(encoding="utf-8"))

    for member in crew:
        if member["id"] == crew_id:
            dri_projects = member.get("driProjects", [])
            if project_id not in dri_projects:
                dri_projects.append(project_id)
                member["driProjects"] = dri_projects
                crew_path.write_text(
                    json.dumps(crew, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8",
                )
            return True

    return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--id", required=True, help="Project ID (kebab-case)")
    parser.add_argument("--description", required=True, help="One-line description")
    parser.add_argument("--dir-type", required=True, choices=["contents", "sessions", "logs"])
    parser.add_argument("--dri-id", required=True, help="DRI crew member ID")
    parser.add_argument("--base-dir", default="projects", help="Base directory: 'projects' or 'one-time-projects'")
    parser.add_argument("--frontmatter-fields", default=None, help="JSON object of extra frontmatter fields")
    parser.add_argument("--principles", default=None, help="JSON array of principle file paths")
    args = parser.parse_args()

    root = Path(args.project_root)
    project_dir = root / args.base_dir / args.id

    if project_dir.exists():
        print(json.dumps({"error": f"Directory already exists: {args.base_dir}/{args.id}"}))
        sys.exit(1)

    frontmatter = json.loads(args.frontmatter_fields) if args.frontmatter_fields else None
    principles = json.loads(args.principles) if args.principles else None

    project_dir.mkdir(parents=True)
    struct = DIR_STRUCTURES[args.dir_type]
    (project_dir / struct["dir"]).mkdir()

    agents_md = build_agents_md(args.description, args.dir_type, frontmatter, principles)
    (project_dir / "AGENTS.md").write_text(agents_md, encoding="utf-8")

    crew_updated = update_crew_dri(root, args.dri_id, args.id)

    created = [
        f"{args.base_dir}/{args.id}/AGENTS.md",
        f"{args.base_dir}/{args.id}/{struct['dir']}/",
    ]
    print(json.dumps({"created": created, "crew_updated": crew_updated}, ensure_ascii=False))


if __name__ == "__main__":
    main()

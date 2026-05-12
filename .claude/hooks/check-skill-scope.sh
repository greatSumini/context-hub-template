#!/bin/bash
# PreToolUse hook: .claude/skills/ 에 새 SKILL.md를 Write할 때 scope 확인 강제
# 기존 skill 수정(Edit)은 통과, 새 파일 생성(Write)만 차단

INPUT=$(cat)
TOOL_NAME=$(echo "$INPUT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('tool_name',''))" 2>/dev/null)

if [ "$TOOL_NAME" != "Write" ]; then
  exit 0
fi

FILE_PATH=$(echo "$INPUT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('tool_input',{}).get('file_path',''))" 2>/dev/null)

# .claude/skills/ 하위의 SKILL.md 생성인지 확인
if echo "$FILE_PATH" | grep -q '\.claude/skills/[^/]*/SKILL\.md$'; then
  # 이미 존재하는 파일이면 수정이므로 통과
  if [ -f "$FILE_PATH" ]; then
    exit 0
  fi

  # 새 SKILL.md 생성 시 경고
  echo "⚠️ 새 skill을 생성하려면 먼저 사용자에게 scope(개인용/공유용)를 확인하세요."
  echo "  - 개인용: .claude/skills/local-{name}/"
  echo "  - 공유용: .claude/skills/{name}/"
  echo "AGENTS.md의 'Skill 생성 규칙'을 참고하세요."

  # 경고만 출력, 차단하지 않음 (exit 0)
  exit 0
fi

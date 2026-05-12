#!/bin/bash
# AGENTS.md → CLAUDE.md, AGENTS.local.md → CLAUDE.local.md 자동 동기화
# SessionStart hook에서 실행됨
#
# CLAUDE.md / CLAUDE.local.md는 git에서 관리하지 않는다.
# 이 hook이 매 세션마다 AGENTS 파일 기반으로 재생성한다.

PROJECT_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"

# 1. AGENTS.md → CLAUDE.md (항상 덮어쓰기)
find "$PROJECT_ROOT" -name "AGENTS.md" -type f | while read agents_file; do
  dir=$(dirname "$agents_file")
  claude_file="$dir/CLAUDE.md"

  # 루트: AGENTS.md + CLAUDE.local.md 둘 다 참조
  if [ "$dir" = "$PROJECT_ROOT" ]; then
    printf "@AGENTS.md\n@CLAUDE.local.md\n" > "$claude_file"
  else
    echo "@AGENTS.md" > "$claude_file"
  fi
done

# 2. AGENTS.local.md → CLAUDE.local.md (항상 덮어쓰기)
find "$PROJECT_ROOT" -name "AGENTS.local.md" -type f | while read agents_local; do
  dir=$(dirname "$agents_local")
  echo "@AGENTS.local.md" > "$dir/CLAUDE.local.md"
done

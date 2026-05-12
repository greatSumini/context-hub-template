---
name: pr
description: |
  현재 브랜치의 변경사항을 PR로 올리는 skill. 작업 맥락(초기 프롬프트, 핵심 멀티턴, 결과/검증)을
  수집하여 PR body를 구성하고 gh pr create를 실행한다.
  "/pr", "PR 올려줘", "PR 만들어줘", "풀리퀘 올려", "pr create", "PR 생성" 등으로 호출한다.
user-invocable: true
argument-hint: "[--base <브랜치>] [--help]"
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
---

# /pr — PR 생성

현재 브랜치 변경사항 + 사용자 원문 프롬프트를 PR body에 담아 `gh pr create`로 PR을 만든다.

## 상수

BASE_BRANCH = main (--base 인자로 덮어쓰기 가능)

## 플로우

### Step 1 — 브랜치 및 변경 파일 수집

```bash
git branch --show-current
git diff {BASE_BRANCH}...HEAD --name-only
git log {BASE_BRANCH}...HEAD --oneline
```

변경 파일이 없으면 종료.

### Step 2 — HITL: 맥락 수집

git log + 변경 파일에서 후보를 만들어 사용자에게 다음 3개 질문을 보여주고 선택받는다:

```
Q1. 이 작업을 시작할 때 처음 요청한 내용:
Q2. 작업 중 방향을 바꾼 중요한 대화: (없으면 패스)
Q3. 실제로 완성된 것:
```

**원문 그대로 보존한다 — amplify하거나 재작성하지 않는다.**

### Step 3 — PR body 조립

```
## 프롬프트 (원문)
**초기 프롬프트:** {Q1}
**핵심 멀티턴:** {Q2}    # Q2가 없으면 줄 생략
**결과/검증:** {Q3}
```

### Step 4 — HITL: 미리보기 후 동의

전문을 출력하고 `y / 수정` 입력을 받는다.

### Step 5 — `gh pr create` 실행

임시 파일에 PR_BODY를 저장한 뒤 --body-file로 전달:

```bash
TMPFILE=$(mktemp)
cat > "$TMPFILE" << 'PREOF'
{PR_BODY}
PREOF

gh pr create \
  --title "{CURRENT_BRANCH}: {Q3 앞 50자}" \
  --body-file "$TMPFILE" \
  --base {BASE_BRANCH}

rm -f "$TMPFILE"
```

## Invariants

- 사용자의 원문 프롬프트(Q1, Q2, Q3)를 **그대로** 보존한다 — amplify하거나 재작성하지 않는다
- PR body에는 반드시 `## 프롬프트 (원문)` 섹션이 포함되어야 한다
- PR 제목은 `{CURRENT_BRANCH}: {Q3 앞 50자}` 형식이다
- 미리보기에서 사용자 동의를 받은 뒤에만 PR을 생성한다

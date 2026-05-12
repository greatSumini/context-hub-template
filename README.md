# context-hub-template

**한 사람/한 팀의 비즈니스 맥락을 코드처럼 관리하기 위한 Claude Code 스타터 템플릿.**

조직 정보, 운영 로그, 회의록, 프로젝트 진행 내역, 의사결정 원칙을 한 git 저장소에 모아두고
[Claude Code](https://claude.com/product/claude-code) 가 그 위에서 일하도록 설계되어 있습니다.

> 이 템플릿은 실제 운영 중인 비즈니스 hub(`vibemafiaclub-hub`)에서 일반화한 것입니다.
> 그대로 fork해서 자신의 비즈니스 정보로 채워 사용하세요.

---

## 무엇이 들어 있나요

```
context-hub-template/
├── AGENTS.md                # 루트 컨벤션 — 디렉토리 구조, frontmatter 규칙
├── AGENTS.local.md.example  # 현재 사용자 정보 (복사해서 AGENTS.local.md로 사용)
├── README.md                # 이 파일
├── .gitignore
├── .claude/
│   ├── settings.json        # SessionStart, PreToolUse hook 등록
│   ├── hooks/
│   │   ├── sync-agents-md.sh        # AGENTS.md → CLAUDE.md 자동 동기화
│   │   └── check-skill-scope.sh     # 새 skill 생성 시 scope 확인 경고
│   └── skills/              # 핵심 skill 4종
│       ├── commit/          # 프로젝트 컨벤션에 맞춰 한국어 커밋 생성
│       ├── new-project/     # 새 프로젝트 디렉토리 + AGENTS.md + crew DRI 업데이트
│       ├── member-activity/ # frontmatter 기반 멤버별 활동 조회
│       ├── pr/              # 사용자 원문 프롬프트를 보존하는 PR 생성
│       └── discord-api/     # Discord Bot으로 채널 메시지/파일 전송
├── org-info/
│   ├── crew.json            # 팀원 정보 (skill들이 DRI 참조)
│   ├── company.json         # 법인/사업자 정보
│   └── README.md
├── projects/                # 지속 운영 프로젝트
│   └── example-newsletter/  # 예시 — 필요 없으면 삭제
├── one-time-projects/       # 일회성 프로젝트 (단발 이벤트, 외부 강연)
├── meeting-logs/            # 전사적 회의록
├── logs/                    # 운영 로그 (inquiries/briefings/studies)
├── principles/              # 의사결정 기준 문서
├── system/issues/           # context-hub 시스템 자체 이슈 트래커
├── prompts/                 # 재사용 프롬프트 보관
└── scripts/                 # 운영 스크립트
```

---

## 어떻게 동작하나요

### 1. AGENTS.md ↔ CLAUDE.md 자동 동기화

이 템플릿은 **모든 컨벤션을 `AGENTS.md`에 적습니다**.
SessionStart hook(`.claude/hooks/sync-agents-md.sh`)이 세션 시작마다 `AGENTS.md`를 `CLAUDE.md`로 복사 동기화합니다. (개인 정보는 `AGENTS.local.md` ↔ `CLAUDE.local.md`)

`CLAUDE.md` / `CLAUDE.local.md`는 `.gitignore` 처리되어 있습니다.

### 2. 모든 문서는 frontmatter를 갖습니다

```yaml
---
- author_id: choesumin
- created_at: 2026-01-15T03:24:00Z
- status: draft
- project: example-newsletter
- project_docs_id: 001
---
```

이 frontmatter 덕분에 `member-activity` 같은 skill이 "지난주에 누가 무엇을 했는지"를 정확히 답할 수 있습니다.

### 3. DRI 모델

모든 프로젝트는 한 명의 DRI(Directly Responsible Individual)를 가집니다. DRI는 `org-info/crew.json`의 `driProjects` 필드에 기록되며, `/new-project` skill이 자동으로 업데이트합니다.

### 4. Skill = 재사용 가능한 자동화 묶음

자주 반복되는 업무는 `.claude/skills/{name}/SKILL.md` + `scripts/`로 만들어 두면 자연어 호출로 실행할 수 있습니다.

- `/new-project 뉴스레터 컨텐츠 관리, 담당자 홍길동` → 디렉토리 + AGENTS.md + crew.json 업데이트
- `/member-activity 홍길동 이번주` → 이번주에 홍길동이 만든 문서를 프로젝트별로 정리
- `/commit` → 프로젝트 prefix 규칙을 따르는 한국어 커밋

---

## 시작하기

### Prerequisites

- [Claude Code](https://claude.com/product/claude-code) (CLI 또는 IDE)
- Python 3.9+
- `gh` CLI (PR skill을 쓰려면)

### Setup

1. 이 저장소를 fork하거나 템플릿으로 만들어 새 저장소를 만듭니다.

   ```bash
   git clone https://github.com/{your-username}/context-hub.git
   cd context-hub
   ```

2. 자신의 정보를 채웁니다.

   ```bash
   cp AGENTS.local.md.example AGENTS.local.md
   # 현재 사용자 이름·id를 수정
   ```

   `org-info/crew.json`, `org-info/company.json`도 본인 정보로 갱신하세요.
   `projects/example-newsletter/`는 예시이므로 필요 없다면 삭제합니다.

3. Claude Code 세션을 시작하면 SessionStart hook이 `CLAUDE.md`를 자동 생성합니다.

   ```bash
   claude
   ```

4. (선택) Discord 알림이 필요하면 `/discord-api` skill 안내에 따라 Bot Token을 등록합니다.

> 정보 채우는 절차와 첫 사용법은 [QUICK-START.md](./QUICK-START.md)에서 더 자세히 다룹니다.

---

## 기본 사용 패턴

| 하고 싶은 일 | 입력 |
|---|---|
| 새 프로젝트 시작 | `/new-project {설명}, 담당자 {이름}` |
| 누가 무엇을 했는지 확인 | `/member-activity {이름} {기간}` |
| 변경사항 커밋 | `/commit` |
| 변경사항을 PR로 | `/pr` |
| Discord 채널에 메시지 | `/discord-api` |

---

## 확장하기

### 새 원칙 추가

`principles/{domain}.md` 를 만들고, 해당 원칙이 적용되는 프로젝트의 `AGENTS.md`에서 `## Principles` 섹션으로 링크합니다.

### 새 skill 추가

`.claude/skills/{skill-name}/SKILL.md` 생성. frontmatter에 `description`을 잘 적어 두면 자연어 호출로 트리거됩니다. PreToolUse hook이 새 skill 생성 시 scope 확인을 안내합니다:

- **팀 공유용**: `.claude/skills/{name}/`
- **개인용**: `.claude/skills/local-{name}/` — `.gitignore`로 제외됨

### 새 문서 유형 추가

루트 `AGENTS.md`의 `Document Frontmatter` 규칙을 베이스로 두고, 추가 필드는 해당 디렉토리의 `AGENTS.md`에 정의합니다. (예: `system/issues/AGENTS.md`가 이슈 전용 frontmatter를 정의)

---

## 라이선스

MIT. 자유롭게 가져다 자신의 비즈니스 hub로 만드세요.

---

## 영감

- [VIBE MAFIA CLUB](https://vibemafiaclub.com)의 실제 운영 hub에서 추출.
- Claude Code의 `AGENTS.md` / skill / hook 메커니즘에 기반.

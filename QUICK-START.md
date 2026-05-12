# Quick Start

템플릿을 clone 한 뒤, 본인의 context-hub로 만드는 절차입니다.
(저장소 복제는 [README](./README.md#setup) 참고.)

---

## 1. 본인 정보 채우기

### 1-1. 현재 사용자 정보 등록

`AGENTS.local.md.example`을 복사해 `AGENTS.local.md`로 만들고 본인 정보로 수정합니다.

```bash
cp AGENTS.local.md.example AGENTS.local.md
```

`AGENTS.local.md` 내용 예시:

```markdown
현재 사용자는 '최수민'(choesumin)이다.
```

> `AGENTS.local.md`는 `.gitignore`에 포함되어 있어 커밋되지 않습니다. 본인 외에는 공유되지 않습니다.

### 1-2. 팀원 정보 (`org-info/crew.json`)

본인을 포함한 팀원을 등록합니다. `id`는 영문 소문자(kebab-case), `aliases`는 한국어 이름·별칭을 넣습니다.

```json
[
  {
    "id": "choesumin",
    "name": "최수민",
    "aliases": ["맛피아", "바이브맛피아"],
    "email": "you@example.com",
    "github_username": "yourhandle",
    "driProjects": []
  }
]
```

`/new-project`, `/member-activity` 같은 skill이 이 파일을 기준으로 동작합니다.

### 1-3. 법인/사업자 정보 (`org-info/company.json`)

세금계산서·계약서 작업 시 supplier 정보로 재사용됩니다. 개인사업자/법인 정보를 채워두세요.

### 1-4. 예시 프로젝트 정리 (선택)

`projects/example-newsletter/` 는 구조 참고용 예시입니다. 필요 없다면 삭제하세요.

```bash
rm -rf projects/example-newsletter
```

---

## 2. 첫 세션 시작

저장소 루트에서 Claude Code를 실행합니다.

```bash
claude
```

세션이 시작될 때 SessionStart hook이 자동으로 `AGENTS.md` → `CLAUDE.md` 동기화를 수행합니다. 이 두 파일은 항상 같은 내용을 유지합니다.

---

## 3. 핵심 Skill 4가지 써보기

### 새 프로젝트 만들기

```
/new-project 뉴스레터 컨텐츠 관리, 담당자 최수민
```

→ `projects/newsletter-contents/` 디렉토리, `AGENTS.md`, `crew.json`의 DRI 등록까지 자동 처리됩니다.

### 누가 이번주에 뭘 했는지 확인

```
/member-activity 최수민 이번주
```

→ 모든 문서의 frontmatter를 스캔해 본인이 이번주에 만든 문서를 프로젝트별로 정리해 보여줍니다.

### 변경사항을 한국어 컨벤션으로 커밋

```
/commit
```

→ `feat:`, `docs:`, `skills:`, `data:` 등 prefix 규칙을 자동 적용해 한국어 커밋 메시지를 만듭니다.

### Discord 채널에 메시지 보내기

```
/discord-api makers 채널에 "오늘 진행상황" 보내줘
```

→ 최초 1회는 Bot Token 등록 안내가 나옵니다. 이후엔 채널명만으로 동작.

---

## 4. 본인 비즈니스에 맞게 커스터마이즈

### 원칙 문서 추가하기

업무하면서 반복해서 등장하는 의사결정 기준을 `principles/` 디렉토리에 적어둡니다.

예시 파일:

- `principles/business.md` — 비즈니스 운영 원칙
- `principles/sns-contents.md` — SNS 컨텐츠 제작 원칙
- `principles/recruiting.md` — 채용 기준

각 프로젝트의 `AGENTS.md`에서 해당 원칙을 링크하면, 그 프로젝트에서 작업할 때 Claude가 자동으로 참고합니다.

### 문서 frontmatter 채우는 습관 들이기

모든 마크다운 문서 첫머리에 다음 형식을 넣어두면, 나중에 `member-activity` 같은 skill이 정확히 찾아냅니다.

```yaml
---
- author_id: choesumin
- created_at: 2026-05-12T10:00:00+09:00
- status: draft
- project: newsletter-contents
---
```

### 나만의 Skill 만들기

자주 반복되는 작업이 보이면 `.claude/skills/{이름}/SKILL.md`로 만들어 두세요. `description` frontmatter를 잘 적어 두면 자연어 호출로 트리거됩니다.

> **Scope 결정 규칙**
> - 팀 전체에서 쓸 skill → `.claude/skills/{name}/` (커밋됨)
> - 본인만 쓸 skill → `.claude/skills/local-{name}/` (`.gitignore`로 제외됨)

---

## 디렉토리 한눈에 보기

| 디렉토리 | 용도 |
| --- | --- |
| `org-info/` | 팀원·법인 정보. skill들이 참조하는 기준 데이터 |
| `projects/` | 지속 운영되는 프로젝트 |
| `one-time-projects/` | 일회성 프로젝트 (단발 이벤트, 외부 강연) |
| `meeting-logs/` | 전사적 회의록 (프로젝트 회의는 각 프로젝트 폴더 안에) |
| `logs/inquiries/` | 외부 문의 기록. 프로젝트로 발전하면 `projects/{id}/origins/`에 포인터 |
| `principles/` | 의사결정 기준 문서 |
| `system/issues/` | context-hub 자체의 이슈 트래커 |
| `.claude/skills/` | 자동화 skill 모음 |
| `.claude/hooks/` | SessionStart·PreToolUse 시 실행되는 스크립트 |

---

## FAQ

**Notion·Slack 안 쓰고 git에 다 넣나요?**
사람이 보기 좋은 정보(외부 공유, 협업 댓글)는 Notion/Slack에 두고, **"Claude가 즉시 읽고 행동해야 하는 정보"** 만 context-hub에 둡니다. 둘은 보완 관계입니다.

**비공개로 운영하고 싶은데 GitHub Private이 부담돼요.**
GitHub Free 플랜에서도 Private 저장소는 무료 무제한입니다. 비즈니스 정보가 들어가니 무조건 Private 권장.

**`AGENTS.md`랑 `CLAUDE.md` 둘 다 있는데 뭐가 다른가요?**
`AGENTS.md`가 원본입니다. SessionStart hook이 매번 `AGENTS.md` 내용을 `CLAUDE.md`로 복사 동기화합니다. `CLAUDE.md`는 `.gitignore` 처리되어 있으니, 항상 `AGENTS.md`만 수정하면 됩니다.

**Skill 만드는 법이 막연한데, 어디서 배우면 좋나요?**
템플릿 안의 `.claude/skills/commit/SKILL.md`, `new-project/SKILL.md` 등이 그대로 좋은 레퍼런스입니다. 형식은 `---` frontmatter + 본문 마크다운. Claude에게 "이런 작업 자동화하는 skill 만들어줘"라고 요청하면 초안을 잡아줍니다.

---

## 더 깊이 알고 싶다면

- [Claude Code 공식 문서](https://docs.claude.com/claude-code)
- [Claude Code Skills 가이드](https://docs.claude.com/claude-code/skills)

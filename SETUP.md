# Setup

본인 비즈니스용 context-hub를 처음 세팅하는 절차입니다.
**핵심: 직접 파일을 손대지 않고, 아래 프롬프트를 Claude Code에 한 번 붙여넣으면 끝납니다.**

---

## 준비물

- [Claude Code](https://claude.com/product/claude-code) (CLI 또는 IDE 확장)
- [Git](https://git-scm.com/) — 템플릿을 내 컴퓨터로 가져올 때 1회만 필요
- (선택) [`gh` CLI](https://cli.github.com/) — GitHub에 자동 push까지 시킬 거라면 필요

---

## 1. 템플릿을 내 저장소로 가져오기

GitHub 웹에서 [greatSumini/context-hub-template](https://github.com/greatSumini/context-hub-template) 페이지를 엽니다.

1. 우측 상단 **Use this template** → **Create a new repository** 클릭
2. 저장소 이름은 `context-hub` 등 본인이 알아볼 수 있게
3. **Private** 권장 (비즈니스 정보가 들어가므로)
4. 생성된 저장소를 로컬에 clone

```bash
git clone https://github.com/{본인계정}/context-hub.git
cd context-hub
```

---

## 2. Claude Code 실행

```bash
claude
```

세션이 시작되면 SessionStart hook이 자동으로 `AGENTS.md` → `CLAUDE.md` 동기화를 수행합니다.

---

## 3. 아래 프롬프트를 그대로 붙여넣기

직접 `cp`, `vim`, JSON 편집을 할 필요가 없습니다. 아래 한 덩어리를 Claude Code 입력창에 붙여넣으세요.

````
이 프로젝트는 context-hub-template 기반으로 만든 내 비즈니스 hub다.
지금부터 내 정보로 초기화해줘. 아래 순서로 진행해.

1. 나에 대해 한 번에 묻는다 (AskUserQuestion으로 묶어서):
   - 영문 id (kebab-case, 예: choesumin)
   - 한국어 이름
   - 별칭/별명 (콤마 구분, 선택)
   - 이메일
   - GitHub username (선택)

2. AGENTS.local.md.example을 AGENTS.local.md로 복사하고,
   "현재 사용자는 '{이름}'({id})이다." 한 줄로 갱신한다.

3. org-info/crew.json의 기본 항목(founder)을 위 정보로 교체한다.
   driProjects는 [] 유지.

4. 법인/사업자 정보를 한 번에 묻는다 (모르면 비워둬도 됨):
   - 사업체명 (한글/영문)
   - 대표자명
   - 사업자등록번호
   - 설립일 (YYYY-MM-DD)
   - 사업장 주소
   - 업태 / 종목
   - 정산 계좌 (은행 / 계좌번호 / 예금주)
   org-info/company.json을 위 정보로 갱신한다. 비운 값은 빈 문자열로 둔다.

5. 비즈니스명 표기 규칙을 묻고 (예: "VIBE MAFIA CLUB / VMC, 줄임말 금지"),
   루트 AGENTS.md의 "## Naming" 섹션을 그 내용으로 교체한다.

6. projects/example-newsletter/ 예시 프로젝트가 필요한지 묻고,
   필요 없다면 디렉토리 자체를 삭제한다.

7. 변경된 파일을 git status로 보여주고 사용자 확인을 받는다.

8. /commit skill을 사용해 한국어 컨벤션으로 커밋한다.
   원칙: 목적별로 분리. 예시:
   - data: 본인 정보로 crew.json, company.json 갱신
   - docs: AGENTS.md Naming 섹션 갱신
   - chore: example-newsletter 예시 프로젝트 제거 (해당 시)

9. 마지막으로 GitHub에 push할지 묻는다. 한다면 `git push`로 진행.
   gh가 인증되어 있지 않으면 `gh auth login` 안내만 출력하고 중단.

각 단계마다 무엇을 할지 한 줄로 알리고, 필요한 정보만 모아서 한 번씩 물어봐.
이미 채워져 있어 변경할 필요 없는 항목은 건너뛰어도 된다.
````

---

## 4. 첫 Skill 써보기

setup이 끝났으면 핵심 skill을 한 번씩 돌려봅니다.

### 새 프로젝트 만들기

```
/new-project 뉴스레터 컨텐츠 관리, 담당자 {본인 이름}
```

→ `projects/newsletter-contents/` 디렉토리, `AGENTS.md`, `crew.json`의 DRI 등록까지 자동.

### 이번주에 누가 뭘 했는지 확인

```
/member-activity {본인 이름} 이번주
```

→ 모든 문서의 frontmatter를 스캔해 프로젝트별로 정리.

### 변경사항을 한국어 컨벤션으로 커밋

```
/commit
```

→ `feat:`, `docs:`, `skills:`, `data:` 등 prefix 규칙으로 한국어 커밋 생성.

### Discord 채널에 메시지 보내기

```
/discord-api makers 채널에 "오늘 진행상황" 보내줘
```

→ 최초 1회만 Bot Token 등록 안내. 이후엔 채널명만으로 동작.

---

## 5. 비즈니스에 맞게 키우기

### 5-1. 원칙 문서 추가

반복되는 의사결정 기준을 `principles/`에 적어둡니다.

- `principles/business.md` — 비즈니스 운영 원칙
- `principles/sns-contents.md` — SNS 컨텐츠 제작 원칙
- `principles/recruiting.md` — 채용 기준

각 프로젝트 `AGENTS.md`에서 해당 원칙을 링크하면, 그 프로젝트 작업 시 Claude가 자동 참고합니다.

### 5-2. 문서 frontmatter 채우기

모든 마크다운 문서 첫머리에 다음 형식을 넣어두면, `/member-activity` 같은 skill이 정확히 찾아냅니다.

```yaml
---
- author_id: choesumin
- created_at: 2026-05-13T10:00:00+09:00
- status: draft
- project: newsletter-contents
---
```

### 5-3. 나만의 Skill 만들기

자주 반복되는 작업이 보이면 `.claude/skills/{이름}/SKILL.md`로 만들어 둡니다. `description` frontmatter를 잘 적어두면 자연어 호출로 트리거됩니다.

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

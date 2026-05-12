@AGENTS.local.md 파일이 존재한다면 읽고 현재 사용자 정보를 참고하세요.
존재하지 않는다면 작업하기 앞서 현재 사용자가 누구인지 묻고, 응답에 따라 `현재 사용자는 '{이름}'({id})이다.` 형식으로 생성한 뒤 기존 작업을 진행하세요.

이 코드베이스는 **context-hub** — 한 사람/한 팀의 비즈니스 맥락(조직 정보, 운영 로그, 프로젝트 기록, 회의록, 운영 원칙)을 모두 텍스트로 저장하고, Claude Code가 그 위에서 일하도록 설계된 저장소입니다.

## Core Principles

언제나 명심해야 할 핵심 원칙입니다. (자신의 비즈니스에 맞게 자유롭게 교체하세요.)

1. 멋진 사무실, 비싼 음식 같은 허례허식에 지출하지 않는다.
2. 최대한 빠른 검증 루트를 찾고, 바로 실행한다.
3. DRI — 작업 담당자(사람)는 실행부터 결정까지의 온전한 권한을 가진다.

## Principles

작업 유형에 따라 필요한 원칙 문서를 먼저 파악하세요. (예시이며, 필요한 도메인에 맞춰 추가/제거하세요.)

- /principles/business.md: 비즈니스 운영 원칙

## Naming

비즈니스명/제품명은 한 가지 표기로 통일합니다. (예: `VIBE MAFIA CLUB` / `VMC` — 줄임말/변형 금지)
자신의 비즈니스 이름을 여기에 명시하세요.

## Directory Structure

- `org-info/`: 조직 자체의 정보 (멤버, 법인, 공식 SNS 계정 등)
  - `crew.json`: 직원/팀원 정보 (`name`, `aliases`, `email`, `github_username`, `driProjects`)
  - `company.json`: 법인/사업자 정보
- `logs/`: 운영 로그
  - `inquiries/`: 외부 문의 기록
  - `briefings/`: 데일리 브리핑 기록
  - `studies/`: 학습/리서치 기록
- `meeting-logs/`: 프로젝트에 종속되지 않는 전사적 회의 기록
  - `{YYMMDD}_{title}.md` — frontmatter에 `participants` 추가
- `projects/{project_id}/`: 지속 운영 프로젝트
  - 필수: `AGENTS.md`
  - `meeting-logs/`: 프로젝트 관련 회의록 (전사적 회의만 루트 `meeting-logs/`)
  - `origins/`: 프로젝트의 출발점(inquiry 등) symref 포인터
- `one-time-projects/{project_id}/`: 일회성 프로젝트 (단발 이벤트, 외부 강연 등)
- `principles/`: 의사결정 기준 문서. 작업 시 참조
- `system/`: context-hub 자체의 시스템/이슈 기록
- `prompts/`: 재사용 가능한 프롬프트 보관
- `scripts/`: 운영용 스크립트 모음

## 문서 위치 원칙

- **프로젝트 관련 회의록**은 `projects/{project_id}/meeting-logs/`에 저장한다. 전사적 회의만 루트 `meeting-logs/`에 둔다.
- **inquiry → 프로젝트 전환** 시, inquiry 원본은 `logs/inquiries/`에 유지하고, 프로젝트 폴더의 `origins/`에 symref 포인터 파일을 생성한다.

  ```yaml
  # symref 포인터 파일 형식
  ---
  type: symref
  source: /logs/inquiries/{inquiry_dir}
  ---
  ```

## Document Frontmatter

모든 문서는 다음 frontmatter를 포함합니다:

```yaml
- author_id: { string }
- created_at: { iso8601_timestamp }
- status: { 'draft' | 'completed' | 'deprecated' }
- project: { string } (optional)
- project_docs_id: { string } (optional. unique in project)
```

## Skill 사용

`.claude/skills/`에 등록된 skill을 호출해 반복 작업을 자동화합니다. 핵심 skill:

- `/new-project`: 새 프로젝트 디렉토리 + AGENTS.md 생성, crew DRI 업데이트
- `/commit`: 프로젝트 컨벤션을 따르는 한국어 커밋 생성
- `/member-activity`: 특정 멤버의 기간별 활동 조회 (frontmatter 기반)
- `/discord-api`: Discord Bot으로 채널 메시지 전송

## Skill 생성 규칙

새 skill을 만들 때는 scope를 먼저 결정합니다:

- **공유용** (팀 전체에서 쓸 skill): `.claude/skills/{name}/`
- **개인용** (현재 사용자만 쓸 skill): `.claude/skills/local-{name}/` — `.gitignore`로 제외됨

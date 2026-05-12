# projects

지속 운영되는 프로젝트별 디렉토리. 일회성/단발 이벤트는 `one-time-projects/`에 둡니다.

## 새 프로젝트 만들기

`/new-project` skill을 사용하면 디렉토리 + `AGENTS.md` + `crew.json` 업데이트가 한 번에 처리됩니다.

```
새 프로젝트 만들어줘 — 뉴스레터 컨텐츠 관리, 담당자 홍길동
```

수동으로 만든다면 다음 구조를 따릅니다:

```
projects/{project_id}/
├── AGENTS.md             # 필수. 프로젝트 설명 + 디렉토리 컨벤션 + frontmatter 추가 필드
├── meeting-logs/         # (선택) 프로젝트 회의록
├── origins/              # (선택) inquiry 등 출발점 symref 포인터
└── {contents|sessions|logs}/   # 본문 결과물
```

각 프로젝트의 `AGENTS.md`는 다음을 포함해야 합니다:
- 프로젝트 한 줄 설명
- (선택) 추가 frontmatter 필드 정의
- 디렉토리 구조 설명
- 적용되는 `/principles/*.md` 링크

뉴스레터로 발행될 컨텐츠를 관리하는 예시 프로젝트입니다. (이 디렉토리는 템플릿 예시로 포함되어 있습니다 — 필요 없다면 삭제하세요.)

## Contents Frontmatter

root의 document frontmatter 규칙을 상속하며, 추가로 다음 필드를 포함한다:

```yaml
- published_url: { string } (optional. 발행 후 URL)
- published_at: { iso8601_timestamp } (optional. 실제 발행 일시)
- issue_number: { number } (optional. 뉴스레터 호수)
```

## contents directory structure

- contents/{YYMMDD}_{title}/draft.md: 컨텐츠 기획 및 제작 과정 기록

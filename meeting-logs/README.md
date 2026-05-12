# meeting-logs

프로젝트에 종속되지 않는 **전사적** 회의 기록 (예: 분기 리뷰, 조직 운영 회의).
프로젝트 관련 회의는 `projects/{project_id}/meeting-logs/`에 보관하세요.

## 네이밍

`{YYMMDD}_{title}.md`

## Frontmatter

루트 frontmatter 규칙을 상속하며, 다음을 추가합니다:

```yaml
participants: { string[] }   # crew.json의 id 목록
```

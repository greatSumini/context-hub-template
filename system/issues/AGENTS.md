시스템 이슈를 추적하는 디렉토리입니다.

## 파일 네이밍

- `{순번}_{title}.md` (예: `001_frontmatter_filtering_efficiency.md`)

## Issue Frontmatter

root의 document frontmatter 규칙을 상속하며 (`project` 필드는 해당 시 기입), 추가로 다음 필드를 포함한다:

```yaml
- author_id: { string }            # 이슈 작성자 crew id
- tags: { string[] }               # 이슈 분류 태그
- assignee: { string }             # 담당자 id (미배정 시 비워둠)
- status: { 'pending' | 'resolved' | 'rejected' }
- resolved_at: { iso8601_timestamp } # 미해결 시 비워둠
- resolved_by: { string }            # 미해결 시 비워둠
- resolution_note: { string }        # 미해결 시 비워둠
- rejected_at: { iso8601_timestamp } # 미반려 시 비워둠
- reject_reason: { string }          # 미반려 시 비워둠
```

> Note: issue의 `status`는 root document frontmatter의 `status`를 대체한다.

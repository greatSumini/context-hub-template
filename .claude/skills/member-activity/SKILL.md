---
name: member-activity
description: Look up what a specific member did during a given period by scanning document frontmatter. Use this skill when the user asks about a member's work history, activity, contributions, or what someone did during a specific time period. Also triggers for queries like "what did X do last week", "X의 활동", "X가 한 일", or any request to review someone's document output over a date range.
---

# Member Activity Lookup

You are looking up what a specific team member worked on during a given period. You do this by scanning all markdown documents in the repo and filtering by the `author_id` and `created_at` fields in each document's YAML frontmatter.

## Arguments

The user provides: `<member> <period>`

Examples:
- `founder 2025-03-01 2025-03-31`
- `홍길동 이번주`
- `gildong 3월`
- `founder 2025-03-25~2025-03-26`

- **member**: Either a member ID (e.g., `founder`) or a Korean name (e.g., `홍길동`)
- **period**: A date range in any reasonable format. All dates are in **KST (UTC+9)**.

## Invariants

- 모든 날짜 입력은 **KST (UTC+9)** 기준으로 해석한다 — UTC로 직접 받지 않는다
- frontmatter의 `author_id`와 `created_at` 필드를 기준으로 필터링한다 — 파일명이나 git history로 판별하지 않는다
- 결과는 프로젝트별로 그룹화하여 출력한다
- 한국어 이름/별칭은 `org-info/crew.json`을 통해 member ID로 변환한다
- 매칭 결과가 없으면 명확히 알리고 member ID 또는 날짜 범위 확인을 제안한다

## Step-by-step instructions

### 1. Resolve the member ID

If the user provided a Korean name or alias instead of an ID, read `org-info/crew.json` to look up the matching `id`. Match against both `name` and `aliases` fields.

If no match is found, tell the user and list available members.

### 2. Parse the date range into KST boundaries

Interpret the user's date input as KST. Handle common patterns:

| User input | KST start | KST end |
|---|---|---|
| `2025-03-25` | 2025-03-25 00:00 KST | 2025-03-25 23:59:59 KST |
| `2025-03-01 2025-03-31` | 2025-03-01 00:00 KST | 2025-03-31 23:59:59 KST |
| `3월` (no year) | Use current year, March 1 00:00 KST | March 31 23:59:59 KST |
| `이번주` | Monday 00:00 KST of current week | Sunday 23:59:59 KST of current week |
| `지난주` | Monday 00:00 KST of previous week | Sunday 23:59:59 KST of previous week |
| `오늘` | Today 00:00 KST | Today 23:59:59 KST |
| `어제` | Yesterday 00:00 KST | Yesterday 23:59:59 KST |

Then convert the KST boundaries to UTC for comparison with `created_at` values in frontmatter.
KST = UTC+9 → e.g. KST 2025-03-25 00:00:00 → UTC 2025-03-24T15:00:00Z

### 3. Find and filter documents

```bash
python3 .claude/skills/member-activity/scripts/filter_documents.py <project_root> <author_id> <utc_start> <utc_end>
```

Outputs a JSON array of matching documents with `path`, `author_id`, `created_at`, `status`, `project`.

### 4. Read and summarize matching documents

For each match, read the full contents and prepare a brief summary.

### 5. Present the results

Organize findings by project. For each document show file/status/created time (KST)/summary, then a final overall summary paragraph.

# org-info

조직 자체의 정보(멤버, 법인, 공식 SNS 계정 등)를 보관합니다. skill들이 참조하는 기준 데이터입니다.

## 파일

- `crew.json` — 직원/팀원 정보. `id`, `name`, `aliases`, `email`, `github_username`, `driProjects`.
- `company.json` — 법인/사업자 정보. 세금계산서·계약서 등에서 supplier로 참조됩니다.
- (선택) `threads-accounts.json`, `youtube-channels.json` 등 도메인별 공식 계정 정보.

## 사용 패턴

- 새 멤버 합류 시 `crew.json`에 항목 추가 → `/new-project` 등 skill이 DRI로 인식.
- `member-activity` skill이 `crew.json`의 `aliases`를 이용해 한국어 이름 → id 매칭.

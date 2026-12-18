---
name: github-issues
description: "GitHub Issue/PR 자동화 스킬. gh CLI로 이슈 생성/조회/편집/닫기, PR 생성/리뷰/머지, 라벨·마일스톤 관리, 일괄 작업, Close Report 생성을 수행한다. GitHub 이슈나 PR을 만들거나 정리하거나 닫을 때, 라벨/마일스톤을 관리할 때, 이슈 종료 보고서가 필요할 때 사용한다."
---

# GitHub Issues & PR Automation via gh CLI

Automate GitHub issue tracking, pull request workflows, and project management using the `gh` CLI.

## Contents

- Prerequisites — gh CLI 설치와 인증
- Issue Workflows / PR Workflows — 이슈와 PR의 생성·조회·편집·종료·머지 절차
- Close Report Template / Issue Templates — 종료 보고서와 이슈 템플릿
- Commit Convention — 커밋 메시지 규칙
- Batch Operations / Label Management / Milestone Management — 일괄 작업, 라벨, 마일스톤
- PDCA Integration Reference — PDCA 단계와의 연계
- Common Pitfalls / Quick Reference — 흔한 실수와 명령어 요약

## Prerequisites

### Auth Check
```bash
gh auth status
# Expected: Logged in to github.com as <user> (keyring)
# Scopes must include: repo, read:org
```

If not authenticated:
```bash
gh auth login
# Choose: GitHub.com → HTTPS → Login with a web browser
```

### Repo Scope Verification
```bash
# Confirm you're in a repo context
gh repo view --json nameWithOwner -q .nameWithOwner

# Or specify repo explicitly with -R flag
gh issue list -R owner/repo
```

### Required Scopes
| Scope | Required for |
|-------|-------------|
| `repo` | Issues, PRs, private repos |
| `read:org` | Org-level projects |
| `workflow` | GitHub Actions triggers |

---

## Issue Workflows

### 1. Create Issue

**Interactive (opens editor)**:
```bash
gh issue create
```

**Non-interactive (all flags)**:
```bash
gh issue create \
  --title "버그: 로그인 실패 시 에러 메시지 없음" \
  --body "## 재현 단계\n1. 잘못된 비밀번호 입력\n2. Submit 클릭\n\n## 기대 결과\n에러 메시지 표시\n\n## 실제 결과\n아무것도 표시 안 됨" \
  --label "bug,priority:high" \
  --assignee "@me" \
  --milestone "v1.2.0"
```

**From file** (긴 본문 작성 시 권장):
```bash
gh issue create --title "Feature: 다크모드 지원" --body-file issue-body.md
```

**Key flags**:
| Flag | Description |
|------|-------------|
| `--title` | 이슈 제목 |
| `--body` | 이슈 본문 (Markdown) |
| `--body-file` | 파일에서 본문 읽기 |
| `--label` | 쉼표로 구분된 라벨 목록 |
| `--assignee` | 담당자 (`@me` = 본인) |
| `--milestone` | 마일스톤 이름 |
| `--project` | 프로젝트 이름 |
| `--template` | 이슈 템플릿 파일명 |

---

### 2. List Issues

**기본 목록** (open 이슈):
```bash
gh issue list
```

**필터링**:
```bash
# 라벨로 필터
gh issue list --label "bug"
gh issue list --label "bug,priority:high"

# 담당자로 필터
gh issue list --assignee "@me"
gh issue list --assignee "username"

# 상태 필터
gh issue list --state open     # 기본값
gh issue list --state closed
gh issue list --state all

# 마일스톤 필터
gh issue list --milestone "v1.2.0"

# 검색
gh issue list --search "login error"
gh issue list --search "is:open label:bug assignee:@me"
```

**JSON 출력** (스크립팅용):
```bash
gh issue list --json number,title,state,labels,assignees \
  | jq '.[] | {number, title, state}'
```

**특정 개수**:
```bash
gh issue list --limit 50
```

---

### 3. View Issue

```bash
gh issue view 42
gh issue view 42 --web   # 브라우저에서 열기
gh issue view 42 --json number,title,body,comments
```

---

### 4. Edit Issue

```bash
# 제목 변경
gh issue edit 42 --title "새 제목"

# 라벨 추가/제거
gh issue edit 42 --add-label "priority:high"
gh issue edit 42 --remove-label "priority:low"

# 담당자 변경
gh issue edit 42 --add-assignee "username"
gh issue edit 42 --remove-assignee "old-user"

# 마일스톤 설정
gh issue edit 42 --milestone "v1.3.0"

# 본문 수정 (에디터)
gh issue edit 42
```

---

### 5. Close / Reopen Issue

```bash
# 이슈 닫기
gh issue close 42
gh issue close 42 --reason completed   # completed | not_planned
gh issue close 42 --comment "Fixed in PR #55"

# 이슈 다시 열기
gh issue reopen 42
gh issue reopen 42 --comment "Regression found in v1.2.1"
```

---

### 6. Comment on Issue

```bash
# 인라인 댓글
gh issue comment 42 --body "조사 완료. PR #55에서 수정 예정입니다."

# 파일에서 댓글
gh issue comment 42 --body-file comment.md

# 에디터에서 댓글 작성
gh issue comment 42
```

---

### 7. Develop (Branch from Issue)

```bash
# 이슈에서 브랜치 생성
gh issue develop 42
# → feature/42-issue-title 브랜치 생성 및 체크아웃

# 커스텀 브랜치 이름
gh issue develop 42 --name "bugfix/login-error-message"

# 베이스 브랜치 지정
gh issue develop 42 --base develop

# 체크아웃 없이 브랜치만 생성
gh issue develop 42 --checkout=false
```

---

## PR Workflows

### 1. Create PR

**Interactive**:
```bash
gh pr create
```

**Non-interactive**:
```bash
gh pr create \
  --title "Fix: 로그인 에러 메시지 누락 수정" \
  --body "## 변경 사항\n- 에러 핸들러에 사용자 메시지 추가\n\n## 테스트\n- [x] Unit test 추가\n- [x] E2E test 통과\n\nCloses #42" \
  --base main \
  --head feature/login-error-fix \
  --reviewer "team-lead,qa-engineer" \
  --label "bug,ready-for-review" \
  --draft
```

**Draft PR로 시작**:
```bash
gh pr create --draft --title "WIP: 다크모드 구현 중"
```

**Draft → Ready for Review 전환**:
```bash
gh pr ready 55
```

**Key flags**:
| Flag | Description |
|------|-------------|
| `--base` | 머지할 대상 브랜치 (기본: default branch) |
| `--head` | 소스 브랜치 |
| `--draft` | Draft PR로 생성 |
| `--reviewer` | 리뷰어 지정 (쉼표 구분) |
| `--assignee` | 담당자 |
| `--label` | 라벨 |
| `--fill` | 커밋 메시지로 제목/본문 자동 채우기 |
| `--fill-verbose` | 모든 커밋 메시지로 본문 채우기 |

---

### 2. List PRs

```bash
gh pr list
gh pr list --state open
gh pr list --state closed
gh pr list --state merged

# 리뷰 상태 필터
gh pr list --search "review:required"
gh pr list --search "is:open draft:false review:approved"

# 내가 리뷰어인 PR
gh pr list --search "review-requested:@me"

# JSON 출력
gh pr list --json number,title,state,reviewDecision,checks \
  | jq '.[] | select(.reviewDecision != "APPROVED")'
```

---

### 3. View PR

```bash
gh pr view 55
gh pr view 55 --web

# 변경 파일 확인
gh pr diff 55

# 파일 목록만
gh pr diff 55 --name-only
```

---

### 4. Review PR

```bash
# 승인
gh pr review 55 --approve
gh pr review 55 --approve --body "LGTM! 코드 품질 좋습니다."

# 변경 요청
gh pr review 55 --request-changes \
  --body "- L42: null 체크 필요\n- L78: 에러 메시지 i18n 처리 필요"

# 코멘트 (승인 없이)
gh pr review 55 --comment --body "전반적으로 방향성은 좋습니다."
```

---

### 5. Merge PR

```bash
# Merge commit (기본)
gh pr merge 55

# Squash merge (권장: feature PR)
gh pr merge 55 --squash
gh pr merge 55 --squash --delete-branch

# Rebase merge
gh pr merge 55 --rebase

# 자동 머지 설정 (CI 통과 후 자동)
gh pr merge 55 --auto --squash

# 머지 취소
gh pr merge 55 --disable-auto
```

---

### 6. Check CI Status

```bash
# PR의 CI 체크 상태
gh pr checks 55

# 모든 체크 통과 대기
gh pr checks 55 --watch

# JSON으로 상세 정보
gh pr checks 55 --json name,status,conclusion \
  | jq '.[] | select(.conclusion == "failure")'
```

---

## Close Report Template

이슈 종료 시 다음 템플릿으로 댓글을 작성하세요:

```markdown
## ✅ Close Report

**이슈**: #{number} {title}
**종료일**: {YYMMDDHHmm}
**담당자**: @{assignee}

### 해결 방법
{어떻게 해결했는지 간략히 설명}

### 관련 변경사항
- PR: #{pr_number} — {pr_title}
- 커밋: `{commit_sha_short}` — {commit_message}
- 배포: {tag or release 이름, 해당하는 경우}

### 검증
- [x] 로컬 테스트 통과
- [x] CI/CD 통과
- [ ] QA 검증 (해당하는 경우)

### 참고사항
{후속 작업이 있다면 이슈 번호로 링크, 없으면 생략}
```

**CLI로 Close Report 자동 작성**:
```bash
gh issue comment 42 --body-file close-report.md
gh issue close 42 --reason completed
```

---

## Issue Templates

### Bug Report Template

`.github/ISSUE_TEMPLATE/bug_report.md`:
```markdown
---
name: 버그 리포트
about: 버그를 발견하셨나요?
title: '[Bug] '
labels: bug
assignees: ''
---

## 버그 설명
<!-- 무슨 일이 일어났나요? -->

## 재현 단계
1. '...'으로 이동
2. '...' 클릭
3. '...' 스크롤
4. 오류 확인

## 기대 결과
<!-- 어떻게 동작해야 하나요? -->

## 실제 결과
<!-- 실제로는 어떻게 동작했나요? -->

## 스크린샷
<!-- 가능하면 스크린샷을 첨부해주세요 -->

## 환경
- OS: [e.g., macOS 14.0]
- 브라우저: [e.g., Chrome 120]
- 버전: [e.g., v1.2.0]

## 추가 정보
<!-- 기타 관련 정보가 있으면 작성해주세요 -->
```

### Feature Request Template

`.github/ISSUE_TEMPLATE/feature_request.md`:
```markdown
---
name: 기능 요청
about: 새 기능을 제안해주세요
title: '[Feature] '
labels: enhancement
assignees: ''
---

## 기능 요약
<!-- 어떤 기능을 원하시나요? -->

## 동기 / 문제 상황
<!-- 이 기능이 필요한 이유는 무엇인가요? -->

## 제안하는 해결 방법
<!-- 어떻게 구현하면 좋을까요? -->

## 대안
<!-- 고려해본 다른 방법이 있나요? -->

## 추가 정보
<!-- 목업, 참고 링크 등 -->
```

**CLI로 템플릿 사용**:
```bash
gh issue create --template "bug_report.md"
gh issue create --template "feature_request.md"
```

---

## Commit Convention

커밋 메시지에 이슈/PR 번호를 연결하면 GitHub이 자동으로 처리합니다.

### Closing Keywords (이슈 자동 닫기)
머지 시 이슈가 자동으로 `closed` 상태가 됩니다:
```
Fixes #42
Closes #42
Resolves #42
Fix #42, Fix #43   (여러 이슈 동시 종료)
```

### Reference Keywords (연결만, 닫지 않음)
```
Refs #42
See #42
Related to #42
Part of #42
```

### 커밋 메시지 예시
```
fix: 로그인 실패 시 에러 메시지 표시 누락 수정

사용자가 잘못된 자격증명을 입력했을 때 에러 메시지가
화면에 표시되지 않는 버그를 수정합니다.

Fixes #42
Refs #38
```

### PR 제목 컨벤션
```
fix: {변경 요약} (#이슈번호)
feat: {변경 요약} (#이슈번호)
chore: {변경 요약}
docs: {변경 요약}
refactor: {변경 요약} (#이슈번호)
```

---

## Batch Operations

### TODO → Issues 변환

코드베이스의 TODO 주석을 이슈로 일괄 등록:

```bash
# TODO 추출
grep -rn "TODO\|FIXME\|HACK" --include="*.ts" --include="*.py" src/ \
  | grep -v "node_modules" \
  | while IFS=: read file line content; do
      title=$(echo "$content" | sed 's/.*TODO[: ]*//' | cut -c1-80)
      body="**파일**: \`$file\`\n**라인**: $line\n\n\`\`\`\n$content\n\`\`\`"
      gh issue create \
        --title "Tech Debt: $title" \
        --body "$(echo -e "$body")" \
        --label "tech-debt"
      echo "Created issue for: $file:$line"
    done
```

### 이슈 일괄 라벨링

```bash
# 특정 키워드를 포함한 이슈에 라벨 추가
gh issue list --search "login" --json number -q '.[].number' \
  | xargs -I{} gh issue edit {} --add-label "auth"
```

### 마일스톤 일괄 이동

```bash
# 특정 마일스톤의 미완료 이슈를 다음 마일스톤으로 이동
gh issue list --milestone "v1.1.0" --state open \
  --json number -q '.[].number' \
  | xargs -I{} gh issue edit {} --milestone "v1.2.0"
```

### 이슈 Export (CSV)

```bash
gh issue list --state all --limit 200 \
  --json number,title,state,labels,assignees,createdAt,closedAt \
  | jq -r '["#","Title","State","Labels","Assignees","Created","Closed"],
    (.[] | [
      .number,
      .title,
      .state,
      (.labels | map(.name) | join(";")),
      (.assignees | map(.login) | join(";")),
      .createdAt,
      (.closedAt // "")
    ]) | @csv' > issues-export.csv
```

---

## Label Management

### 라벨 생성

```bash
gh label create "priority:high" --color "D93F0B" --description "긴급 처리 필요"
gh label create "priority:medium" --color "FBCA04" --description "일반 우선순위"
gh label create "priority:low" --color "0075CA" --description "여유 있을 때 처리"
gh label create "tech-debt" --color "E4E669" --description "기술 부채"
gh label create "needs-triage" --color "ededed" --description "분류 필요"
```

### 라벨 복사 (다른 레포로)

```bash
# 소스 레포 라벨 목록 추출
gh label list -R source-owner/source-repo --json name,color,description \
  | jq -c '.[]' \
  | while read label; do
      name=$(echo $label | jq -r '.name')
      color=$(echo $label | jq -r '.color')
      desc=$(echo $label | jq -r '.description')
      gh label create "$name" --color "$color" --description "$desc" \
        -R target-owner/target-repo 2>/dev/null || \
      gh label edit "$name" --color "$color" --description "$desc" \
        -R target-owner/target-repo
    done
```

---

## Milestone Management

```bash
# 마일스톤 생성
gh api repos/{owner}/{repo}/milestones \
  --method POST \
  --field title="v1.3.0" \
  --field description="Q1 2026 릴리즈" \
  --field due_on="2026-03-31T00:00:00Z"

# 마일스톤 목록
gh api repos/{owner}/{repo}/milestones --jq '.[] | {number, title, open_issues, closed_issues, due_on}'

# 마일스톤 진행률
gh issue list --milestone "v1.3.0" --state all --json state \
  | jq '(map(select(.state == "CLOSED")) | length) as $closed
    | (length) as $total
    | "\($closed)/\($total) (\(($closed/$total*100)|round)%)"'
```

---

## PDCA Integration Reference

GitHub Issues를 PDCA 워크플로우와 연동하는 패턴입니다.

### Plan Phase → Issue 생성
```bash
# 플래닝 단계에서 작업 이슈 일괄 생성
gh issue create --title "Plan: {feature} 요구사항 분석" --label "plan,enhancement"
gh issue create --title "Design: {feature} 아키텍처 설계" --label "design,enhancement"
gh issue create --title "Do: {feature} 구현" --label "do,enhancement"
gh issue create --title "Check: {feature} 코드 리뷰 및 테스트" --label "check,qa"
```

### Do Phase → Branch + PR 연결
```bash
# 이슈에서 브랜치 생성 (feature/#42-{title} 자동 생성)
gh issue develop 42

# 구현 완료 후 PR 생성 (이슈 자동 종료 포함)
gh pr create \
  --title "feat: {feature} 구현 완료" \
  --body "## 구현 내용\n...\n\nCloses #42\nRefs #43" \
  --label "ready-for-review"
```

### Check Phase → PR Review + Close Report
```bash
# 리뷰 요청
gh pr edit 55 --add-reviewer "@qa-team"

# CI 상태 확인
gh pr checks 55 --watch

# 승인 후 머지
gh pr merge 55 --squash --delete-branch

# Close Report 작성 후 이슈 종료
gh issue comment 42 --body-file close-report.md
gh issue close 42 --reason completed
```

### 진행 상황 대시보드
```bash
# 현재 스프린트/마일스톤 현황
echo "=== Sprint Progress ==="
gh issue list --milestone "v1.3.0" --state all \
  --json number,title,state,assignees,labels \
  | jq -r '.[] | "[\(.state)] #\(.number) \(.title) (@\(.assignees[0].login // "unassigned"))"'

echo ""
echo "=== My Open PRs ==="
gh pr list --assignee "@me" --state open \
  --json number,title,reviewDecision,checks \
  | jq -r '.[] | "#\(.number) \(.title) | Review: \(.reviewDecision // "PENDING")"'
```

---

## Common Pitfalls

- **`--label` 오타**: 존재하지 않는 라벨은 자동 생성되지 않음; `gh label list`로 확인 먼저
- **Closing keyword 위치**: PR 본문에만 작동; 커밋 메시지의 `Fixes #N`은 squash/rebase 머지 시에만 작동
- **`--body` 줄바꿈**: 쉘에서 `\n`은 리터럴로 처리됨; `$'...'` 문법 또는 `--body-file` 사용 권장
- **Rate limiting**: 배치 작업 시 GitHub API 제한(5000 req/hr)에 주의; `sleep 1` 추가
- **Cross-repo 참조**: 다른 레포 이슈 참조 시 `owner/repo#N` 형식 사용
- **Draft PR 머지**: Draft 상태에서는 머지 불가; `gh pr ready 55` 먼저 실행

---

## Quick Reference

| Task | Command |
|------|---------|
| 이슈 생성 | `gh issue create --title "..." --label "..."` |
| 이슈 목록 | `gh issue list --label "bug" --assignee "@me"` |
| 이슈 보기 | `gh issue view 42` |
| 이슈 편집 | `gh issue edit 42 --add-label "..."` |
| 이슈 닫기 | `gh issue close 42 --reason completed --comment "..."` |
| 이슈 댓글 | `gh issue comment 42 --body "..."` |
| 이슈 브랜치 | `gh issue develop 42` |
| PR 생성 | `gh pr create --fill` |
| PR 목록 | `gh pr list --search "review-requested:@me"` |
| PR diff | `gh pr diff 55 --name-only` |
| PR 승인 | `gh pr review 55 --approve` |
| PR 머지 | `gh pr merge 55 --squash --delete-branch` |
| CI 상태 | `gh pr checks 55 --watch` |
| 라벨 목록 | `gh label list` |
| 라벨 생성 | `gh label create "name" --color "RRGGBB"` |

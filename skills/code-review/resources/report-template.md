# Code Review Panel — Report Template

> Based on this template, review results are generated at `docs/reports/review-{date}-{target}.md`.
> `{placeholder}` values are dynamically replaced.

---

# Code Review Report: {target}

**Date:** {date}
**Target:** `{target_path}`
**Mode:** {mode} (Full / Quick / Panel / Diff)
**Reviewer:** Code Review Panel v1.0

---

## 📋 Executive Summary

**Overall Grade: {grade} ({weighted_score} points)**

{verdict_icon} **Verdict: {verdict}**

{summary_paragraph}

---

## 📊 Score Dashboard

| Panel | Score | Weight | Weighted Score | Grade |
|-------|-------|--------|----------------|-------|
| Code Refactor | {refactor_score} | ×1.0 | {refactor_weighted} | {refactor_grade} |
| Bug Hunter | {bug_score} | ×1.3 | {bug_weighted} | {bug_grade} |
| Security Auditor | {security_score} | ×1.5 | {security_weighted} | {security_grade} |
| Performance Analyst | {performance_score} | ×1.0 | {performance_weighted} | {performance_grade} |
| Structure Critic | {structure_score} | ×1.0 | {structure_weighted} | {structure_grade} |
| Architecture Reviewer | {architecture_score} | ×1.2 | {architecture_weighted} | {architecture_grade} |
| **Overall** | | | **{weighted_score}** | **{grade}** |

---

## 🔴 Critical Issues

> CRITICAL severity issues. Immediate fix required.

{critical_issues_section}

<!-- If no issues: "No Critical issues were found." -->

<!-- Issue item format:
### CRIT-{n}: {issue_title}

- **Panel:** {panel_name}
- **Location:** `{file_path}:{line_number}`
- **Description:** {description}
- **Impact:** {impact}
- **Recommended Fix:**

```{language}
// Before
{before_code}

// After
{after_code}
```
-->

---

## 🟡 High Issues

> HIGH severity issues. Fix recommended before merge.

{high_issues_section}

<!-- If no issues: "No High issues were found." -->

<!-- Issue item format:
### HIGH-{n}: {issue_title}

- **Panel:** {panel_name}
- **Location:** `{file_path}:{line_number}`
- **Description:** {description}
- **Recommended Fix:** {fix_suggestion}
-->

---

## 🔵 Medium Issues

> MEDIUM severity issues. Can merge after creating a tracking issue.

{medium_issues_section}

<!-- Issue item format:
### MED-{n}: {issue_title}

- **Panel:** {panel_name}
- **Location:** `{file_path}:{line_number}`
- **Description:** {description}
-->

---

## ⚪ Low Issues

> LOW severity issues. Optional improvement.

{low_issues_section}

<!-- Condensed table format:
| # | Panel | Location | Description |
|---|-------|----------|-------------|
| LOW-1 | {panel} | `{location}` | {description} |
-->

---

## 🔗 Cross-Dimension Insights

> Root cause analysis for issues found across multiple panels

{cross_dimension_section}

<!-- Format:
### Insight {n}: {title}

**Related Panels:** {panel_1}, {panel_2}, ...
**Root Cause:** {root_cause}
**Impact Scope:** {scope}
**Integrated Recommendation:** {recommendation}
-->

---

## 📝 Action Items

| Priority | Item | Related Issue | Estimated Effort | Assignee |
|----------|------|---------------|-----------------|----------|
| 🔴 Immediate | {action_item} | CRIT-{n} | {estimate} | {assignee} |
| 🟡 Before Merge | {action_item} | HIGH-{n} | {estimate} | {assignee} |
| 🔵 Later | {action_item} | MED-{n} | {estimate} | {assignee} |

---

## 🔧 Fix Mode Results (--fix mode only)

> Auto-fix applied results

### Fix Summary

| # | Issue | Fix Tool | Result | Tests |
|---|-------|----------|--------|-------|
| 1 | {issue_ref} | {serena_tool} | ✅ Success / ❌❌ Failure | ✅ Pass / ❌ Fail |

### Before / After Diff

```diff
{diff_content}
```

### Test Results

```
{test_output}
```

---

**Report generation complete:** {timestamp}
**File location:** `docs/reports/review-{date}-{target}.md`

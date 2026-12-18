# Code Review Panel — Scoring Rubric

## 1. Issue Severity Definitions

| Severity | Description | Examples | Action |
|----------|-------------|----------|--------|
| **CRITICAL** | Immediate fix required. Risk of production outage, security vulnerability, or data loss | SQL Injection, hardcoded secrets, infinite loop, authentication bypass | Block merge. Fix immediately and re-review |
| **HIGH** | Must fix before merge. Serious bugs, performance degradation, structural defects | Null dereference, N+1 query, God Class, unhandled errors | Block merge. Fix verification required |
| **MEDIUM** | Fix recommended. Related to maintainability, readability, test coverage | Magic numbers, code duplication 3+ times, naming inconsistency, missing edge case tests | Can merge after creating tracking issue |
| **LOW** | Suggestion. Style, micro-optimization, preference differences | Variable name improvement suggestion, recommended comment addition, import sorting | Optional improvement |

## 2. Per-Panel Scoring Criteria (0–100)

### Panel 1: Code Refactor

| Score Range | Criteria |
|-------------|----------|
| 90–100 | No code smells. Clear naming. DRY compliant. No magic numbers. Functions ≤20 lines |
| 80–89 | Only 1–2 LOW issues (minor naming improvements, etc.) |
| 70–79 | 1–2 MEDIUM issues (magic numbers, minor duplication, etc.) |
| 60–69 | 3+ MEDIUM issues or 1 HIGH issue |
| 40–59 | 2+ HIGH issues (significant duplication, 50+ line functions, etc.) |
| 0–39 | CRITICAL issue present or 4+ HIGH issues |

### Panel 2: Bug Hunter

| Score Range | Criteria |
|-------------|----------|
| 90–100 | No potential bugs. All error paths handled. Boundary values safe |
| 80–89 | Only 1–2 LOW issues (minor defensive coding improvements, etc.) |
| 70–79 | 1–2 MEDIUM issues (missing edge cases, incomplete error handling) |
| 60–69 | 3+ MEDIUM issues or 1 HIGH issue (potential null dereference) |
| 40–59 | 2+ HIGH issues (off-by-one, race conditions, etc.) |
| 0–39 | CRITICAL issue present (data loss, infinite loop, etc.) |

### Panel 3: Security Auditor

| Score Range | Criteria |
|-------------|----------|
| 90–100 | Safe against all OWASP Top 10 items. Input validation complete. No secrets |
| 80–89 | Only 1–2 LOW issues (CSP header hardening recommended, etc.) |
| 70–79 | 1–2 MEDIUM issues (incomplete input validation, sensitive info in logs) |
| 60–69 | 1 HIGH issue (XSS possibility, insufficient authentication checks) |
| 40–59 | 2+ HIGH issues or 1 CRITICAL issue |
| 0–39 | 2+ CRITICAL issues (SQL Injection, hardcoded secrets) |

### Panel 4: Performance Analyst

| Score Range | Criteria |
|-------------|----------|
| 90–100 | No performance issues. Efficient algorithms. Good memory management |
| 80–89 | Only 1–2 LOW issues (minor optimization possible, etc.) |
| 70–79 | 1–2 MEDIUM issues (unnecessary recomputation, unused caching) |
| 60–69 | 3+ MEDIUM issues or 1 HIGH issue (N+1 query) |
| 40–59 | 2+ HIGH issues (O(n²) loops, potential memory leaks) |
| 0–39 | CRITICAL issue present (unbounded memory growth, potential deadlock) |

### Panel 5: Structure Critic

| Score Range | Criteria |
|-------------|----------|
| 90–100 | All SOLID principles met. High cohesion, low coupling. Testable |
| 80–89 | Only 1–2 LOW issues (minor interface segregation improvements, etc.) |
| 70–79 | 1–2 MEDIUM issues (minor SRP violation, slightly high coupling) |
| 60–69 | 3+ MEDIUM issues or 1 HIGH issue (clear SOLID violation) |
| 40–59 | 2+ HIGH issues (God Class, DIP violation, etc.) |
| 0–39 | CRITICAL issue present (untestable structure, circular dependencies) |

### Panel 6: Architecture Reviewer

| Score Range | Criteria |
|-------------|----------|
| 90–100 | Perfect layer separation. No circular dependencies. API contract compliance |
| 80–89 | Only 1–2 LOW issues (insufficient documentation, etc.) |
| 70–79 | 1–2 MEDIUM issues (slightly ambiguous layer boundaries) |
| 60–69 | 3+ MEDIUM issues or 1 HIGH issue (layer boundary violation) |
| 40–59 | 2+ HIGH issues (circular dependencies, domain-infrastructure mixing) |
| 0–39 | CRITICAL issue present (architecture ignored, full redesign needed) |

## 3. Weight Definitions

| Panel | Weight | Rationale |
|-------|--------|-----------|
| Code Refactor | ×1.0 | Baseline code quality |
| Bug Hunter | ×1.3 | Directly impacts production stability |
| Security Auditor | ×1.5 | Security incidents are catastrophic |
| Performance Analyst | ×1.0 | Baseline performance quality |
| Structure Critic | ×1.0 | Long-term maintainability |
| Architecture Reviewer | ×1.2 | System scalability impact |

**Total weight sum:** 1.0 + 1.3 + 1.5 + 1.0 + 1.0 + 1.2 = **7.0**

### Weighted Average Formula

```
weighted_score = (
    refactor_score × 1.0 +
    bug_score × 1.3 +
    security_score × 1.5 +
    performance_score × 1.0 +
    structure_score × 1.0 +
    architecture_score × 1.2
) / 7.0
```

## 4. Grade Thresholds

| Grade | Score Range | Description |
|-------|------------|-------------|
| **A** | 90–100 | Excellent. Production ready. Best practice level |
| **B** | 80–89 | Good. Only minor improvements exist |
| **C** | 70–79 | Average. Improvements needed but functionally working |
| **D** | 60–69 | Below average. Significant improvements needed. Risk of increasing tech debt |
| **F** | 0–59 | Fail. Serious problems exist. Rewrite or major revision needed |

## 5. Verdict Decision Tree

```
START
│
├─ Security CRITICAL issue present?
│   └─ YES → 🔴 BLOCK
│
├─ Overall grade D- or below (score < 65)?
│   └─ YES → 🔴 BLOCK
│
├─ 1+ CRITICAL issue present? (non-security)
│   └─ YES → 🟡 REQUEST CHANGES
│
├─ Overall grade C- or below (score < 75)?
│   └─ YES → 🟡 REQUEST CHANGES
│
├─ 3+ HIGH issues present?
│   └─ YES → 🟡 REQUEST CHANGES
│
├─ 0 CRITICAL issues AND grade B+ or above (score ≥ 85)?
│   └─ YES → 🟢 APPROVE
│
├─ 0 CRITICAL issues AND grade B (score ≥ 80)?
│   └─ YES → 🟢 APPROVE (conditional: MEDIUM issue tracking recommended)
│
└─ Otherwise
    └─ 🟡 REQUEST CHANGES
```

### Verdict Summary

| Verdict | Condition | Icon |
|---------|-----------|------|
| **APPROVE** | 0 CRITICAL issues AND grade B or above (≥80) | 🟢 |
| **REQUEST CHANGES** | 1+ CRITICAL issues (non-security) OR grade C or below (<80) OR 3+ HIGH issues | 🟡 |
| **BLOCK** | Security CRITICAL present OR below grade D (<65) | 🔴 |

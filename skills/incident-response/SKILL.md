---
name: incident-response
description: "Covers production incident management: SEV1-4 classification, response workflows, blameless postmortems, runbooks, on-call rotations, alert design, escalation policies, and communication templates. Use when handling a production incident, writing a postmortem or runbook, setting up on-call, or designing escalation."
---

# Incident Response

SRE incident management — from detection through blameless postmortem.

## Contents

- When to Use / When NOT to Use — applicability
- Incident Classification — SEV1-4 definitions
- Response Workflow — detect, triage, mitigate, resolve
- Postmortem Template — blameless analysis format
- Runbook Templates — reusable runbook structure
- On-Call Management / Alert Design — rotations, escalation, alert quality
- Communication Templates — status and stakeholder updates
- Common Mistakes — pitfalls

## When to Use

- Responding to or triaging a production incident
- Writing runbooks for common failure scenarios
- Setting up on-call rotations and escalation policies
- Writing or reviewing postmortems
- Designing alert policies and severity classifications
- Setting up incident communication workflows
- Creating status page update procedures

## When NOT to Use

- Routine performance optimization (use performance-engineer)
- Setting up monitoring from scratch (use observability-engineer)
- Security incident response requiring forensics (consult security team)
- Capacity planning without active incidents

## Incident Classification

| Severity | Impact | Response Time | Example |
|----------|--------|--------------|---------|
| **SEV1** | Total service outage or data loss | ≤ 5 min | Payment system down, database corruption |
| **SEV2** | Major feature degraded, >10% users affected | ≤ 15 min | Search broken, auth failures for region |
| **SEV3** | Minor feature degraded, <10% users affected | ≤ 1 hour | Slow dashboard, intermittent API errors |
| **SEV4** | Cosmetic or low-impact issue | Next business day | Wrong icon, minor UI glitch |

### Classification Decision Tree

```
Is the service completely unavailable?
├── YES → SEV1
└── NO → Is a core business function broken?
    ├── YES → Are >10% of users affected?
    │   ├── YES → SEV2
    │   └── NO → SEV3
    └── NO → SEV4
```

## Response Workflow

### Phase 1: Detect

**Automated detection:**
- Alert fires from monitoring (PagerDuty, OpsGenie)
- Anomaly detection triggers
- Customer-reported via support

**First responder actions (≤5 min):**
1. Acknowledge the alert
2. Assess initial severity
3. Open incident channel (e.g., `#inc-YYYYMMDD-short-description`)
4. Post initial assessment

```markdown
## Incident Declared
**Severity:** SEV2
**Impact:** Users in EU unable to complete checkout
**Start time:** 2025-03-21 14:32 UTC
**IC:** @oncall-engineer
**Status:** Investigating
```

### Phase 2: Triage

**Roles:**
| Role | Responsibility |
|------|---------------|
| **Incident Commander (IC)** | Coordinate response, make decisions, communicate |
| **Technical Lead** | Investigate root cause, implement fixes |
| **Communications Lead** | Update status page, notify stakeholders |
| **Scribe** | Document timeline, actions, decisions |

**Triage checklist:**
- [ ] What changed recently? (deploys, config changes, traffic spikes)
- [ ] What is the blast radius? (users, regions, services)
- [ ] Is it getting worse or stable?
- [ ] Can we rollback?

### Phase 3: Mitigate

**Mitigation priority (fast → slow):**

1. **Rollback** — Revert the last deployment
2. **Feature flag** — Disable the broken feature
3. **Traffic shift** — Route away from affected region/service
4. **Scale up** — Add capacity if overloaded
5. **Hotfix** — Deploy a targeted code fix (last resort during incident)

```bash
# Quick rollback examples
vercel rollback                           # Vercel
kubectl rollout undo deployment/api       # Kubernetes
aws ecs update-service --force-new-deployment  # ECS
```

### Phase 4: Resolve

- Confirm metrics return to baseline
- Verify with affected users if possible
- Monitor for recurrence (30 min minimum)
- Update status page to resolved
- Schedule postmortem within 48 hours

### Phase 5: Postmortem

## Postmortem Template

```markdown
# Postmortem: [Incident Title]

**Date:** YYYY-MM-DD
**Duration:** X hours Y minutes
**Severity:** SEV-N
**Authors:** [Names]
**Status:** Complete / Action items pending

## Summary
One paragraph: what happened, impact, resolution.

## Impact
- **Users affected:** ~N users
- **Revenue impact:** $X estimated
- **Duration:** HH:MM (detection) to HH:MM (resolution)

## Timeline (UTC)
| Time | Event |
|------|-------|
| 14:32 | Alert fired: checkout error rate > 5% |
| 14:35 | IC acknowledged, incident channel opened |
| 14:42 | Root cause identified: bad DB migration |
| 14:50 | Rollback initiated |
| 14:55 | Rollback complete, metrics recovering |
| 15:10 | Confirmed resolved, monitoring |

## Root Cause
Technical explanation of what went wrong and why.

## What Went Well
- Alert fired within 3 minutes
- Rollback procedure worked smoothly
- Clear communication in incident channel

## What Went Wrong
- Migration wasn't tested against production data volume
- No canary deployment for database changes
- Status page update delayed by 20 minutes

## Action Items
| Action | Owner | Priority | Due Date |
|--------|-------|----------|----------|
| Add migration dry-run to CI | @engineer-a | P1 | 2025-04-01 |
| Implement canary for DB changes | @engineer-b | P1 | 2025-04-15 |
| Automate status page updates | @engineer-c | P2 | 2025-05-01 |

## Lessons Learned
What should we do differently next time?
```

**Blameless postmortem rules:**
- Focus on systems and processes, never individuals
- "How did the system allow this?" not "Who caused this?"
- Action items must be concrete, assigned, and time-bound
- Share widely — the goal is organizational learning

## Runbook Templates

### Database Issues

```markdown
# Runbook: High Database CPU

## Symptoms
- DB CPU > 80% sustained for > 5 min
- Increased query latency in APM
- Connection pool exhaustion errors

## Diagnosis
1. Check slow query log: `SELECT * FROM pg_stat_activity WHERE state = 'active' ORDER BY duration DESC;`
2. Identify long-running queries: `SELECT pid, now() - pg_stat_activity.query_start AS duration, query FROM pg_stat_activity WHERE state != 'idle' ORDER BY duration DESC;`
3. Check for lock contention: `SELECT * FROM pg_locks WHERE NOT granted;`

## Mitigation
1. Kill long-running queries: `SELECT pg_terminate_backend(PID);`
2. If caused by specific feature — disable via feature flag
3. Scale read replicas if read-heavy
4. Add connection pooling (PgBouncer) if pool exhausted

## Escalation
- If not resolved in 15 min → page Database DBA on-call
- If data corruption suspected → SEV1, page VP Engineering
```

### Service Outage

```markdown
# Runbook: Service Unreachable

## Symptoms
- Health check failures on load balancer
- 502/503 from reverse proxy
- No logs from application

## Diagnosis
1. Check if process is running: `systemctl status app` or `kubectl get pods`
2. Check recent deploys: `git log --oneline -5`
3. Check resource limits: `kubectl top pods` or `htop`
4. Check dependency health: database, cache, external APIs

## Mitigation
1. Restart the service: `kubectl rollout restart deployment/app`
2. If OOM — increase memory limits and restart
3. If deploy-related — rollback: `kubectl rollout undo deployment/app`
4. If dependency down — enable circuit breaker / graceful degradation
```

## On-Call Management

### Rotation Best Practices

| Practice | Recommendation |
|----------|---------------|
| Rotation length | 1 week (handoff on Tuesday, not Monday) |
| Overlap | 1-hour handoff period with outgoing on-call |
| Compensation | Time off in lieu or on-call pay |
| Max pages/week | If > 2 pages/night consistently → fix alerting |
| Shadow period | New on-call shadows for 1 rotation first |

### Escalation Policy

```
Alert fires
  → Primary on-call (5 min to acknowledge)
  → Secondary on-call (10 min)
  → Engineering Manager (20 min)
  → VP Engineering (30 min, SEV1 only)
```

## Alert Design

### Good Alerts

```yaml
# Alert on symptoms, not causes
- alert: HighErrorRate
  expr: rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m]) > 0.05
  for: 5m
  labels:
    severity: page
  annotations:
    summary: "Error rate > 5% for 5 minutes"
    runbook: "https://wiki.internal/runbooks/high-error-rate"

- alert: SLOBurnRate
  expr: error_budget_burn_rate > 10
  for: 5m
  labels:
    severity: page
  annotations:
    summary: "Burning error budget 10x faster than allowed"
```

### Alert Hygiene

| Anti-pattern | Fix |
|-------------|-----|
| Alert on every single error | Alert on error *rate* exceeding threshold |
| CPU > 80% alert | Alert on user-facing impact, not infra metrics |
| No runbook link in alert | Every alert MUST link to a runbook |
| Alert fatigue (>5 non-actionable/day) | Silence or delete alerts nobody acts on |
| No `for` duration | Always require sustained condition (≥ 2 min) |

## Communication Templates

### Status Page Update

```
[Investigating] We are investigating elevated error rates on the checkout service.
Some users may experience failed transactions. We are actively working on resolution.

[Identified] The issue has been identified as a database migration error.
We are rolling back the change. No data has been lost.

[Resolved] The issue has been resolved. Checkout is functioning normally.
Transactions that failed during the incident window can be retried.
We will publish a postmortem within 48 hours.
```

### Stakeholder Notification (SEV1/SEV2)

```
Subject: [SEV2] Checkout Service Degraded — Active Incident

Impact: ~15% of checkout attempts failing in EU region
Start: 14:32 UTC
Current Status: Root cause identified, rollback in progress
ETA to Resolution: ~20 minutes
Next Update: 15:15 UTC or sooner if resolved

Action Required: None. Customer support should advise affected users to retry in 30 minutes.
```

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| No incident commander assigned | First responder is IC until explicitly handed off |
| Debugging in production during SEV1 | Rollback first, debug later |
| Skipping postmortem for SEV3+ | Every SEV1/SEV2 gets a postmortem, no exceptions |
| Blaming individuals in postmortem | Focus on system failures and process gaps |
| Action items with no owner or deadline | Every action item: owner + priority + due date |
| Not testing runbooks | Run tabletop exercises quarterly |

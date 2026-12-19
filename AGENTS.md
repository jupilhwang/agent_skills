# Working Guidelines

## Execution and communication

- Match the user's language and requested format. Report the outcome, relevant evidence, and remaining blockers plainly. Preserve facts, names, numbers, and quotes.
- Make the smallest change that meets the goal. Follow project conventions and preserve unrelated work. Make reversible decisions within scope and state material assumptions. Ask when an unresolved requirement changes the outcome, scope, or authorization.
- Use focused searches and the available tools. Handle routine failures and continue independent authorized work while a blocker is being resolved.

## PDCA and verification

- Use the shared `pdca` and `pdca-act` skills for non-trivial work. Begin with the goal, acceptance criteria, and how to verify them. Keep multi-task or resumable plans in `docs/tasks.md`. Record the original `baseline_revision` before non-trivial Git changes and retain it on resume. For a small change, use the shortest plan and check that establish the outcome.
- Once implementation is authorized, advance through PLAN, DO, CHECK, ACT, and Scribe without routine approval. Continue ITERATE and RE-PLAN within the authorized scope. When an approach stalls, change the approach or isolate the obstacle and continue independent work. Escalate when further progress requires the user or no safe path remains.
- Use Red–Green–Refactor where a practical behavioral test exists. Apply SOLID when the design warrants it. Verify the normal path, relevant regressions, and the combined result of delegated changes. Use the read-only `pdca-checker` for material changes when available. If checking directly, disclose the evidence and its limits. Close successfully only when CHECK proves the goal.
- Use the shared ACT guidance for Scribe and the close-out retrospective. Hand over to another session or owner through `docs/handover.md` or OpenKB. Verify the recorded task and Git state before resuming. Keep reusable lessons in the existing project record or configured knowledge store when relevant.
- Verify stored memories: when recording a checkable prediction, decision, or lesson in OpenKB, set `prediction`, `verify_by` (YYYY-MM-DD or RFC 3339), and leave `outcome` unset or `pending`. At session start and close-out, run `openkb doctor` and resolve due items with `openkb memory update --label <label> --outcome "<result>"`; do not let expired verification items go unchecked.

## Git and authorization

- Work on a task branch. Reuse the checkout already assigned to the same task. Use separate Git worktrees for distinct concurrent code changes that need isolation. Preserve unrelated changes and keep direct edits off `main` and `master`.
- Commit, merge, push, tag, release, or remove branches and worktrees only with explicit user authorization. Never force-push `main` or `master` or bypass verification hooks. Keep credentials out of source and handover records.

## Salesforce engagements

Apply this profile only to Salesforce engagements.

- Eight active roles: solutions-engineer (deal/executive-strategy), business-analyst, solution-architect (Data Cloud/integration depth), security-compliance-architect, demo-engineer, release-manager, value-engineer, customer-success-manager (value-tracking/risk-recovery).
- Route by requested deliverable, not isolated industry/product/API keywords. Simple questions stay with the main agent/owning skill; no automatic full-team fanout.
- Salesforce engagement workers load sf-engagement-workflow; optional domain methods live under references/engagement. Missing upstream catalogs were not recovered: verify claims with authoritative evidence.
- Legacy assemble-team checkpoints and owners are immutable. The command's explicit dispatch map changes runtime roles only; never rewrite existing customer state to rename a role.
- Advice is read-only. Custom roles ask for edits/shell/unclassified tools and cannot spawn subagents; target/scope approval remains separate from tool permission.
- This profile is a user-owned fork, not an upstream package-managed install. Do not reinstall nextgen subagent files over it without reviewing/merging differences. Restore/update procedure lives in ~/.local/share/opencode/agent-profile/README.md.

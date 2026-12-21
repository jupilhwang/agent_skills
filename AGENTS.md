# Working Guidelines

## Execution and communication

- Match the user's language and requested format. Report the outcome, relevant evidence, and remaining blockers plainly. Preserve facts, names, numbers, and quotes.
- Make the smallest change that meets the goal. Follow project conventions and preserve unrelated work. Make reversible decisions within scope and state material assumptions. Ask when an unresolved requirement changes the outcome, scope, or authorization.
- Use focused searches and the available tools. Handle routine failures and continue independent authorized work while a blocker is being resolved.

## PDCA and verification

- Use the shared `pdca` and `pdca-act` skills for non-trivial work. Begin with the goal, acceptance criteria, and how to verify them. Keep multi-task or resumable plans in `docs/tasks.md` (in the active project; for global config work, `~/.config/opencode/docs/`). Record the original `baseline_revision` before non-trivial Git changes and retain it on resume. For a small change, use the shortest plan and check that establish the outcome.
- Once implementation is authorized, advance through PLAN, DO, CHECK, ACT, and Scribe without routine approval. Continue ITERATE and RE-PLAN within the authorized scope. When an approach stalls, change the approach or isolate the obstacle and continue independent work. Escalate when further progress requires the user or no safe path remains.
- Use Red–Green–Refactor where a practical behavioral test exists. Apply SOLID when the design warrants it. Verify the normal path, relevant regressions, and the combined result of delegated changes. Run the read-only `pdca-checker` on every material change, passing only the request, PLAN, and baseline, not the builder's narrative. If skipped or unavailable, record why, check directly, and disclose the evidence and its limits. Close successfully only when CHECK proves the goal.
- Use the shared ACT guidance for Scribe and the close-out retrospective. Hand over to another session or owner through `docs/handover.md` or OpenKB. Verify the recorded task and Git state before resuming. Keep reusable lessons in the existing project record or configured knowledge store when relevant.
- Verify stored memories: when recording a checkable prediction, decision, or lesson in OpenKB, set `prediction`, `verify_by` (YYYY-MM-DD or RFC 3339), and leave `outcome` unset or `pending`. At session start and close-out, run `openkb doctor` and resolve due items with `openkb memory update --label <label> --outcome "<result>"`; do not let expired verification items go unchecked.

## Git and authorization

- Work on a task branch. Reuse the checkout already assigned to the same task. Use separate Git worktrees for distinct concurrent code changes that need isolation. Preserve unrelated changes and keep direct edits off `main` and `master`.
- Commit, merge, push, tag, release, or remove branches and worktrees only with explicit user authorization. Never force-push `main` or `master` or bypass verification hooks. Keep credentials out of source and handover records.

## openkb knowledge & memory

Use the `openkb` skill. For docs, past decisions, preferences, or error patterns call `openkb_search` or `openkb_query`, then `openkb_get` before answering and cite sources. At session start run `openkb memory recall` (MCP `openkb_memory` recall); store durable facts with `openkb memory set` / `distill` / `handoff`. Never answer from snippets alone. Recall `before_task` before planning non-trivial work and `on_failure` after a failed check. A write that replies `Merged` created no block under your label, so use the surviving label; resolve `possible duplicate` replies with action=review before close-out; replace a changed decision with action=supersede instead of a contradicting block; record a `reasoning-trace` (success or failure) at the end of non-trivial tasks. Client entry points (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.config/opencode/AGENTS.md`) all reference this file as the shared source of rules.

# Tasks

## Simplify shared agent instructions

Goal: `AGENTS.md` and `~/.claude/CLAUDE.md` apply the same concise rules for autonomous execution, task worktrees, evidence, and user authorization.

Facts: `baseline_revision` is `a69a4bc8e38ef069e1b874d1058f80601e62cb00`. Both instruction files duplicate the PDCA workflow. The Claude file also has installer-managed blocks and browser settings. The shared skills own the phase and handover details.

Design: S — the instruction files state common constraints and the skills own procedure. O — verification scales with risk and scope. L — both clients use the same PDCA decisions. I — ask for decisions that need authority. D — preserve existing project, Git, and tool boundaries.

1. Replace duplicated process and writing rules with a common core. Preserve Claude's managed blocks and browser settings, and retain project-specific profile constraints in project scope.
2. Align the shared PDCA skills on recoverable conflicts, stalled approaches, and independent work.
3. Compare both files and their baselines, verify the managed sections exactly, and check routine continuation, task isolation, evidence, and authorization cases. Repair any conflicting instruction before close-out.

Scribe: Direct CHECK confirmed the two files contain identical shared guidance. Claude's installer-managed and browser sections and the project-specific profile details match their original bytes. The ACT graph parsed, and the diff passed whitespace checks. The independent checker remains unavailable under the sandbox's Anthropic network restriction. ACT decision: STANDARDIZE. Next action: publish the repository changes as authorized. The home-directory Claude file remains local.

Retrospective: The shared procedure now lives in the PDCA skills, so future workflow changes can update one source while keeping both clients' project and tool settings intact.

## Make PDCA autonomous within the authorized scope

Goal: Given an authorized implementation goal, the main session plans, dispatches work, verifies the combined outcome, and loops to completion without routine approval or manual phase handoffs.

Facts: `skills/pdca/SKILL.md` contains the shared workflow. The skill index and the PDCA section of `skills/multi-agent-orchestration/SKILL.md` described human supervision or mandatory gates. The active `AGENTS.md` and `~/.claude/CLAUDE.md` both require automatic ITERATE and RE-PLAN, independent CHECK when available, consultation when the plan conflicts with existing code, tests, or docs, and ESCALATE after the same failure three times. Before copies record the baseline outside Git.

Design: S — the main session owns the cycle and workers own scoped work. O — use available native or already installed agent execution. L — worker results feed the same evidence gate. I — task dispatch needs explicit scope, dependencies, and output. D — the project plan and Git state drive progression and resume.

1. Define automatic phase transitions, task readiness, worker follow-through, and combined verification in the shared PDCA skill.
2. Align the ACT decision guide, skill index, and PDCA-related orchestration examples with the shared flow.
3. Check the baseline diffs and walk through default execution, recoverable failure, unavailable workers, dependency transfer, and genuine blockers. Repair any contradictory gate or false completion and repeat CHECK.

Scribe: Direct CHECK verified both client paths, the removal of conflicting approvals, the automatic transitions, and the existing authorization boundaries. A temporary Git repository verified transfer of a reviewed tracked-file patch and explicitly selected new file without a commit, skipped unrelated files, and rejected repeated application. Live worker dispatch was outside this documentation verification. The independent checker remains unavailable under the sandbox's Anthropic network restriction. ACT decision: STANDARDIZE. Next action: exercise the workflow on an authorized multi-task project.

Retrospective: The old orchestration example imposed approval gates that conflicted with the shared PDCA flow. Routing phase policy to the core PDCA skill keeps examples consistent and leaves only one place to change the default.

## Add ACT handover and close-out retrospective

Goal: Both agent clients can resume a PDCA task from a recorded handover, and ACT records decisions and triggers a retrospective at close-out.

Facts: `skills/pdca/SKILL.md` and `skills/pdca-act/SKILL.md` are shared by both clients. OpenKB exposes `memory handoff`, `memory recall`, and `get`. Before copies record the change baseline outside Git.

Design: S — ACT owns decisions and checkpoints. O — select OpenKB or a project file at handover. L — both handover media carry the same minimum context. I — hand over only the task, evidence, checkout, blockers, and next action. D — verify current state in Git and the project task plan.

1. Write the Scribe, handover, resume, and retrospective rules in `pdca-act`.
2. Route the shared PDCA flow to those rules and retain iteration and cleanup constraints.
3. Check baseline diffs, both clients' skill links, OpenKB CLI help, and continuation, handover, resume, and close-out scenarios. Fix any missing or contradictory transition and repeat CHECK.

Scribe: Direct CHECK verified both shared client paths, the continuation and close-out rules, both handover media, and the installed OpenKB command syntax. The independent checker remained unavailable under the sandbox's Anthropic network restriction. No live handover was written or resumed. No blockers remain for the skill documentation. ACT decision: STANDARDIZE. Next action: use the procedure on the next real session or task handover.

Retrospective: The shared ACT skill now defines the handover record for both clients. An initial wording could have implied two final checkpoints or a retrospective at every pause. The final guidance updates the existing checkpoint at close-out and reserves the retrospective for a closed attempt.

## Integrate task orchestration with PDCA

Goal: Claude Code and Codex can follow the shared PDCA skill to coordinate task-scoped Git worktrees within the active session.

Facts: `skills/pdca/SKILL.md` owns the phase flow and resolves to the same file from both clients. `agents/pdca-checker.md` defines independent CHECK. This configuration directory has no Git baseline, so CHECK uses an unchanged copy of the skill and the recorded absence of this plan file.

Design: S — the main agent owns the PDCA loop and workers own assigned changes. O — use the client's existing dispatch capability and Git. L — native and cross-client workers return comparable evidence. I — give each worker only its task, allowed files, and checks. D — keep task records in the project's existing PDCA plan.

1. Specify task planning, worktree lifecycle, and dependency handling in the shared PDCA skill.
2. Bind worker reports and integrated verification to the existing CHECK and ACT gates.
3. Compare the skill with its baseline, verify both client paths resolve to it, and walk through independent tasks, dependency blocking, and retries.

CHECK: Expect the two client paths to resolve to the edited skill and the baseline diff to contain only the orchestration guidance. Walk through the scenarios with the documented rules. If a scenario permits duplicate worktrees, premature dependent work, or a false CHECK pass, correct the guidance and repeat CHECK.

Result: Both client skill paths resolve to the edited file. A baseline comparison verified that the existing PDCA phase text is identical. An isolated Git fixture verified task worktree isolation and prerequisite revision visibility. The independent checker could not run because the sandbox blocked the Anthropic endpoint. Live agent dispatch was outside this documentation change's verification.

ACT: Standardize the shared instructions based on direct review and the Git fixture.

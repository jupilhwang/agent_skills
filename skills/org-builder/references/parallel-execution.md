# Parallel Execution

Use these lanes after a QLABS plan has been fetched and passed the status gate. The parent org-builder agent remains the orchestrator: it owns user questions, safety gates, durable state, and final plan assembly. Dispatch agents only for independent work and give each agent a precise output contract.

## Direct Plan Continuation Lanes

After reading the nested `plan` object, start these independent lanes together when possible:

| Lane | Work | Output |
| --- | --- | --- |
| Project | Inspect cwd and `PROJECTS/` for matching customer/plan directories, summarize existing files and modification evidence | Candidate project root plus whether the existing-directory gate is required |
| Org access | Run read-only local checks for the plan's `Org_Username__c`: `sf org display` and connected-org resolution | Connected/disconnected status, canonical username, org/user IDs, instance URL |
| Plan mapping | Normalize explicit scalar fields, selected collections, and completed order items; exclude advisory narrative | Completed baseline values for later comparison with an additive request |
| Brix baseline | Compare persisted selected BRIX and completed `qbrixOrderItems`; identify installed and unresolved historical selections | Baseline evidence only; no proposed install or resolve actions |

Synchronize before writes:

1. The Project lane must finish before scaffolding or adopting a directory. If an existing directory matches, the parent shows the mandatory confirmation gate; no agent writes there before approval.
2. The Org access lane must finish before switching target org, setting brix context, serviceability checks, or Detective.
3. Plan mapping and BRIX reconciliation may finish while the parent handles a re-auth or directory prompt.

After the project root exists and org access is verified, dispatch these lanes together:

| Lane | Work | Output |
| --- | --- | --- |
| Context | Switch target org, fetch canonical context fields, then set the brix MCP session context | Verified active context |
| Project baseline | Read project metadata/config and existing plan/state without modifying source | Existing local capabilities and resume status |
| Additive intake | Prepare the single post-connect question asking what, if anything, the SE wants to add or change | One additive-scope question; no standard discovery batch |

Context operations for the same MCP session are sequential within their lane: switch first, then set context. Do not dispatch competing context setters.

Once context and serviceability pass, ask what the SE wants to add or change. Offer QX Detective only when the requested addition needs baseline inspection, and do not start it unless the SE accepts. It may then run in the background while additive-scope clarification and project-state drafting proceed. Start exactly one Detective scan, retain its job ID, and poll it rather than launching duplicates. Plan viewing depends on scan completion; curation depends on viewing; retrieval depends on explicit user approval. Those steps are sequential.

## Never Parallelize

- Two commands that write the same file or directory.
- Project scaffolding before the existing-directory confirmation gate.
- Multiple org connection or target-org switch attempts for the same org.
- Multiple brix context mutations.
- Detective curation before scan completion, or retrieval before approval.
- BRIX orders for names already present as completed QLABS order items.
- Data enrichment or configuration already completed by the QLABS plan unless the SE explicitly requests additional work in that area.
- Concurrent writes to `.solution_context/project-state.md` from more than one agent.

If agent dispatch is unavailable, execute the same lanes sequentially in dependency order. Parallelism is an optimization, not a correctness requirement.

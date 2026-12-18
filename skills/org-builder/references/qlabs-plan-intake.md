# QLABS Org Builder Plan Intake

Use this reference for Step 0d when the SE asks to use a QLABS plan, supplies an `OrgBuilder_Plan__c` ID, or chooses the QLABS-plan orientation option.

## Direct Continuation From A Pasted Plan ID

Treat `/org-builder continue <plan-id> plan` and equivalent natural language as a machine-to-machine handoff from the QLABS Slack/web experience.

1. Before orientation, extract the first standalone token matching a 15- or 18-character alphanumeric Salesforce ID. Do not match prose placeholders such as `org-builder-plan-id-here`.
2. Resolve the owner email without prompting when possible: an `@salesforce.com` address in the invocation, then `git config user.email`, then `gh api user --jq '.email'`. Stop at the first valid corporate address and state which one is being used. Ask only if none is available.
3. Call `mcp__qx-mcp__get_qlabs_orgbuilder_plan(plan_id=<extracted-id>, email=<resolved-email>)` directly. Do not list plans and do not ask the SE to select one.
4. Read the nested `plan` object from the response. Apply the status gate below. Confirm the resolved plan name, customer, and org username in one line; this is a correction opportunity, not another approval gate.
5. Read `parallel-execution.md` and dispatch its independent Project, Org access, Plan mapping, and BRIX reconciliation lanes concurrently when agent dispatch is available.
6. Record only the QLABS plan ID, plan name, and persisted selections in canonical `context.org_builder` as soon as the project root is resolved. Store customer identity under `project.customer`, org identity under `project.org.username` and `project.org.alias`, and the canonical strategy only as `project.org.strategy: qlabs-plan`.
7. Derive the project slug from customer and plan name. Run the existing-directory safety gate when a matching directory already exists; otherwise scaffold the Salesforce solution from the template selected by `resume-flow.md`: use the Education template only when the plan explicitly identifies Education, EDU, Higher Education, K12, or K-12, with xDO fallback; use xDO for every other plan. Never use `sf project generate` for this path. Verify `sfdx-project.json` and `cumulusci.yml` before continuing.
8. Set up local org access using the Step 3 re-auth flow only after Step 7 has confirmed both project files: first verify `Org_Username__c` with `sf org display --target-org <username> --json`. If disconnected, offer Browser login / Attempt reconnection / Provision a new demo org. Behind Attempt reconnection, run plain `qx org connect --org <username>` only inside that confirmed project, silently escalate with `--skeleton_user` if required, start `sf org login web` if both QX attempts fail, then verify again with `sf org display`.
9. Switch the project target org, set the brix MCP context with customer and industry, and run the existing-org serviceability check.
10. After project bootstrap, org connection, context, and serviceability succeed, treat the completed QLABS plan as the baseline build. Ask one question: `The completed QLABS build is connected. What, if anything, do you want to add or change? Reply 'nothing' if you only needed the project bootstrapped and the org connected.`
11. If the SE replies `nothing`, stop successfully after recording the project/org binding. Do not run discovery, `generate_plan`, BRIX selection, branding intake, data enrichment, or `demo-build-planner`.
12. If the SE requests additions, collect only details needed for those additions and create an additive plan containing only the new work and its validation. Do not replay completed QLABS lifecycle stages. In particular, do not run `data-enrichment-customizer` unless the SE explicitly asks for more, refreshed, regenerated, or changed data.

If a directly continued plan has no `Org_Username__c`, explain that its completed org cannot be connected automatically and ask whether the SE wants to bind an existing org or provision a replacement. Treat either choice as explicit additive scope; do not silently enter discovery or `generate_plan`. If the plan is not owned by the resolved email, surface the owner-scoped QX error and ask for the correct corporate email; never bypass the ownership check with a raw QLABS query.

## Retrieve The Plan

1. Obtain the plan owner's `@salesforce.com` email using the same invocation → git config → GitHub discovery order above.
2. If a plan ID was supplied, call `mcp__qx-mcp__get_qlabs_orgbuilder_plan(plan_id=<id>, email=<email>)`.
3. Otherwise call `mcp__qx-mcp__list_qlabs_orgbuilder_plans(email=<email>, include_all_statuses=false)`.
4. Show plan ID, name, status, customer, and industry. Ask the SE to select one, then fetch it with `get_qlabs_orgbuilder_plan`. Skip this list/select path when the invocation already supplied an ID.

## Apply The Status Gate

- Continue when `Status__c` is `Complete`.
- Warn the SE, then continue when it is `Completed With Errors`.
- For any other status, surface the QX message and stop. The plan must be completed in the Org Builder UI.

## Map Authoritative Values

Treat only these explicit fields as authoritative:

- `Id`
- `Name`
- `Status__c`
- `Org_Username__c`
- `Customer_Name__c`
- `Customer_URL__c`
- `Industry__c`

Store the plan ID and name in project state for traceability. Use non-empty customer, URL, and industry values as Step 1 discovery defaults.

The QX `plan show --json` response nests these fields and confirmed selections under `plan`. Preserve these selected collections when present:

- `recommendedOrgs`
- `recommendedProducts`
- `recommendedFeatures`
- `recommendedBrix`
- `recommendedDatasets`
- `recommendedDemoGuides`
- `themeSelections`
- `qbrixOrderItems`

These collections come from the QLABS plan-summary endpoint and represent persisted plan selections or resulting order items. On plan selection without `continue`, use them as defaults, show them to the SE, and let the SE correct or remove them. On direct continuation, treat them as completed baseline evidence and show them only when relevant to an additive request. Treat a `qbrixOrderItems` entry with terminal status `Completed` as already installed; do not plan another order for the same `brixName`.

Ignore `Processed_Notes__c` completely. It records recommendations shown during the Slack or web run, not choices the user definitely selected. Do not parse, summarize, display, or use it to infer customer goals, personas, or build scope. Likewise, do not promote free-text `painPoints`, `proposedSolution`, or `useCase` into confirmed requirements without SE confirmation.

For QLABS plan selection without the `continue` intent, ask the normal Step 1 questions for every other required input. For direct continuation, do not ask the standard discovery batch. Ask only what the SE wants to add or change, then ask the minimum follow-up questions required for that additive scope.

If `Org_Username__c` is present, set `project.org.strategy: qlabs-plan`, skip Step 2 signup, and enter Step 3 with that username as an existing-org candidate. For plan selection without direct `continue`, an empty username enters normal Step 2 org selection. For direct continuation, use the bind-existing-or-provision-replacement choice above without restarting discovery.

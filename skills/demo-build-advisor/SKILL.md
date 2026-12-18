---
name: demo-build-advisor
description: "Use this skill when a Salesforce SE needs advisory guidance for shaping or improving a demo: capture customer requirements, decide what capabilities, configuration, or code to add, choose an org type, plan branding and demo data, create an operator demo guide, or define testing, rehearsal, reset, backup, and champion-enablement deliverables. Do not use to create, provision, or resume an org or run a discovery-to-build engagement (use org-builder; for org acquisition only, use get-demo-org), enrich existing records (use data-enrichment-customizer), generate net-new Salesforce schema or metadata (use metadata-generator), or create the customer-centric story, narrative, or demo script (use demo-story-advisor). For BRIX or package selection use brix-advisor."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and an authenticated target org when acting on a live org. Works in any Agent Skills client.
metadata:
  demo-skills-version: "2.4.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-building"
---

# demo-build-advisor: Demo Building & Extension Recommendations

Use this skill when the user needs **demo building guidance**: recommendations on what to add, extend, or improve in their demo orgs, with focus on technical implementation and best practices.

## Contents

- **When to use this skill** — shaping or improving a Salesforce demo
- **Required Context to Gather First** — customer requirements and constraints to collect
- **Instructions** — advisory procedure for capabilities, org type, branding, and demo data
- **Champion enablement deliverables** — guides and materials for the customer champion
- **Reference Map** — which reference file to read for each topic
- **Concrete Commands** — CLI commands used while advising
- **Workflow-level approval and specialist handoff** — consent gate and routing to other skills
- **Project state tracking** — recording decisions in project state
- **Gotchas / Examples** — known pitfalls and sample requests
- **README.md and references/** — customer discovery, data/testing/reset, demo guide template, and store branding

## When to use this skill

Use `demo-build-advisor` when the work involves:
- Deciding what features/customizations to add to demos
- Enhancing existing demo functionality
- Technical implementation recommendations
- Demo architecture and design decisions
- Choosing between configuration vs. code
- Planning demo data requirements

Delegate elsewhere when the user is:
- Creating demo scripts → [demo-story-advisor](../demo-story-advisor/SKILL.md)
- Analyzing installed packages → [brix-advisor](../brix-advisor/SKILL.md)
- Configuring regional settings → [demo-localisation](../demo-localisation/SKILL.md)
- Getting a new demo org or scratch org → [get-demo-org](../get-demo-org/SKILL.md)
- Selecting tools → [tooling-advisor](../tooling-advisor/SKILL.md)

---

## Required Context to Gather First

Ask for or infer:

- Customer, industry, and region
- Business problem and compelling event
- Products and capabilities that must be shown
- Target personas and success metrics
- Existing org type and alias, if any
- Whether a Slack Canvas or Org62 record already exists
- Whether the user wants guidance only or an executable build plan

## Instructions

Use this sequence for demo build guidance.

1. Document discovery first. Capture customer context in Slack Canvas and Org62 before changing an org.
2. Check Demo Store / BRIX before building custom functionality. Use `brix-advisor` for catalogue search and org-aware install checks.
3. Select the right org type: SDO for standard product demos, IDO for industry-specific demos, CDO or custom org only when required. Use `get-demo-org` to sign up for the org through QX.
4. Apply customer branding before feature build so screenshots, apps, and Experience Cloud surfaces align early.
5. Build only what is not available as BRIX, package, configuration, or existing metadata.
6. Update data after features are built because new fields and relationships may need population.
7. Produce a demo guide with click path, talk track, setup, reset, objection handling, and backup scenarios.
8. Test the full path with the presenting user and reset the org to a known-good state.
9. Produce the champion enablement packet (see "Champion enablement deliverables" below). The demo guide is for the SE; the champion needs different artifacts so they can sell internally without us in the room.

## Champion enablement deliverables

The demo guide is for the SE running the demo. The *champion* — the person who carries our message back into the customer's internal review — needs a separate set of artifacts. Without them, the demo's reach ends with the people who attended. With them, the champion can repeat the story credibly to procurement, security, IT leadership, finance, end-user managers, and the sponsor's peers. Drawn from Garin Hess's *Selling Is Hard. Buying Is Harder.* (2020) and Nate Nasralla's *Selling With* (2023). This packet shares structure with the [`poc-lifecycle`](../poc-lifecycle/SKILL.md) closeout packet — use the same shape so the champion sees one consistent set of leave-behinds across demo, evaluation, and PoC.

Build the packet alongside the demo guide, not after the demo:

- **Leave-behind clip:** a 2–3 minute recorded segment of the moment that mattered, exportable for the champion to share internally. Pick the moment that proved the desired capability on the Situation Slide, not the SE's favourite feature. Long enough to be credible, short enough that an internal stakeholder will actually watch it.
- **Decision worksheet:** a one-page "what we showed, what it solves, recommended next step." Plain language, no feature lists. The champion should be able to forward it without modification.
- **FAQ for predictable internal questions:** the questions the champion will be asked by procurement, security, IT, finance, end users, and sponsor's peers — with answers the champion can adapt without us. Pre-empt the predictable objections.
- **Mutual action plan template:** owner, action, date — written *with* the champion, not for them. Each step includes who owns it on the customer side and what evidence indicates it is done.
- **What the champion says when we leave:** a 30-second internal narrative the champion can repeat verbatim or adapt — three sentences covering the problem, our move, and why it matters now. Practise it once with the champion before they take it to the next stakeholder.

## Reference Map

Load only the detail needed for the user's stage.

| Need | Reference |
| ---- | --------- |
| Discovery and Slack Canvas capture | [`references/customer-discovery.md`](references/customer-discovery.md) |
| Demo Store, BRIX checks, org choice, branding | [`references/demo-store-branding.md`](references/demo-store-branding.md) |
| Feature build, data update, testing, reset | [`references/data-testing-reset.md`](references/data-testing-reset.md) |
| Demo guide and walkthrough template | [`references/demo-guide-template.md`](references/demo-guide-template.md) |

## Concrete Commands

Check the active org before recommending org-specific work:

```bash
sf org display --target-org <alias>
sf org list
```

Inspect installed packages and BRIX metadata:

```bash
sf package installed list --target-org <alias>
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

Inspect available metadata before extending an org:

```bash
sf project retrieve start --target-org <alias> --metadata CustomObject,CustomField,Layout,FlexiPage
sf sobject describe --target-org <alias> --sobject Account
```

Deploy reviewed metadata only after the user confirms scope:

```bash
sf project deploy start --target-org <alias> --source-dir force-app/main/default
```

## Workflow-level approval and specialist handoff

When the SE approves a demo build plan, treat that as approval for the agreed workstreams and checkpoint model, not for every routine file edit. Split approved work across specialists only when ownership is clear: metadata, layouts, list views, data, BRIX, deployment, QA, or content. Re-ask before org mutations, data mutations, deployments, commits, pushes, or scope expansion. Each handoff should include goal, target org/project, workstream scope, dependencies, validation, and review gate.

## Project state tracking

Use `project-state-tracking` for every demo build that creates or changes artifacts. Read or create `<project-root>/.solution_context/project-state.md` through that skill before work starts, and record what was asked for, what was agreed, decisions, workstreams, touched artifacts or org areas, validation, current state, and next actions before handoff.

## Gotchas

- Do not build custom code before checking BRIX. Most demo needs already have a tested package or pattern.
- Do not update demo data before building fields, objects, and relationships that data depends on.
- Use `sf`, not `sfdx`, and always pass `--target-org`.
- Keep customer data anonymised unless there is explicit approval and the approved environment supports it.
- Customer branding can create false confidence if the underlying workflow is not tested; validate the story path after applying theme changes.
- A demo guide is part of the build, not an optional afterthought.
- The demo guide is for the SE. The champion needs different artifacts — leave-behind clip, decision worksheet, FAQ, mutual action plan, "what the champion says when we leave." Without them, the demo's reach is the room. Plan the champion enablement packet alongside the demo guide, not after.
- If the request is primarily story/script, use `demo-story-advisor`; if it is simple org signup, use `get-demo-org`; if it is end-to-end demo planning, use `org-builder`; if it is BRIX lookup, use `brix-advisor`.

## Examples

**User:** "I need to add Slack case swarming to a Service demo."

1. Use `brix-advisor` to search for Slack and Service Cloud BRIX.
2. Check whether the target org already has the package installed.
3. If no BRIX fits, recommend a narrow configuration/build plan and data updates.
4. Add the Slack flow to the demo guide with setup and fallback steps.

**User:** "Make this org look like ACME before tomorrow."

1. Ask for brand assets or approved public brand references.
2. Apply Lightning theme and app naming first; Experience Cloud branding only if the site is in the demo path.
3. Run the click path after branding to catch contrast, logo, and navigation issues.

**User:** "We changed the workflow, now the demo data is wrong."

1. Retrieve or inspect the changed schema.
2. Identify records needed for the happy path and exception path.
3. Update data last, then document reset steps in the demo guide.

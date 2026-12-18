---
name: brix-advisor
description: "Recommends BRIX/QBrix packaged solutions for Salesforce SEs: Demo Store links, installed-Brix checks, upgrade guidance, and whether an existing packaged solution satisfies a demo requirement before building custom code, across Agentforce, MuleSoft, Einstein, Slack, Service, Data Cloud, FINS, HLS, MFG, and RCG. Prefers live brix MCP search, falling back to bundled brix.csv. Do not use when BRIX is out of scope, for plain package commands, or when a specific Salesforce release is named (use release-notes-to-brix)."
license: MIT
compatibility: >
  Prefers the brix MCP server for live catalogue search and falls back to the bundled brix.csv when it is absent. Salesforce CLI v2 (sf) is optional for installed-package checks.
metadata:
  demo-skills-version: "1.4.10"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-building"
---

# brix-advisor: BRIX/QBrix Component Search & Recommendations

Use this skill when the user needs **BRIX recommendations** for demo features. This skill **proactively searches** the live BRIX MCP catalogue first, then uses the bundled snapshot at `references/brix.csv` only when no MCP search tool is present.

## Contents

- When to use this skill — triggering requests
- Tooling Selection — brix MCP search first, CSV fallback
- Required Context to Gather First — questions to settle before recommending
- Interpreting Natural-Language Requests — mapping asks to products, industries, and capabilities
- Instructions — recommendation workflow
- Reference Map — where deeper docs live
- Workflow-level approval and specialist handoff / Project state tracking
- Gotchas / Examples
- Supporting files: `references/` (brix.csv catalogue, commands, examples, workflow), `README.md`

## When to use this skill

Use `brix-advisor` when the user:

- **Asks "how do I..." or "I need to..."** → Search live BRIX MCP tools for matching Brix first!
- **Wants to add a feature** (e.g., "add Slack integration", "set up Einstein AI")
- **Mentions building something** → Check if a Brix already exists
- **Asks what's available** ("What Brix are there for X?")
- **Needs recommendations** for specific products, industries, or use cases
- **Wants to see installed BRIX** via xDO_Base_QBrix_Register\_\_mdt
- **Needs Demo Store links** for deployment

**Key Capability**: Search live BRIX MCP tools first, then fall back to `references/brix.csv` (~250 Brix) only when no live search tool is available. Generate direct Demo Store links for users to view details and deploy.

Delegate elsewhere when the user is:

- Checking standard Salesforce packages → Use `sf package installed list` directly
- Planning demo story/script → [demo-story-advisor](../demo-story-advisor/SKILL.md)
- Configuring regional settings → [demo-localisation](../demo-localisation/SKILL.md)
- Building custom features → [demo-build-advisor](../demo-build-advisor/SKILL.md)
- Getting a new demo org, short-term pool org, or scratch org → [get-demo-org](../get-demo-org/SKILL.md)
- Mentioning a **Salesforce release** (Spring/Summer/Winter + year) alongside a feature → [release-notes-to-brix](../release-notes-to-brix/SKILL.md). A release reference signals the user wants a full implementation package from release notes, not just a catalogue search.

---

## Tooling Selection: MCP Search First, CSV Fallback

This skill has **two execution paths**. Pick the path at the start of every request and stick with it for the duration.

### Path A — a `brix` MCP search tool is connected (PREFERRED)

If `mcp__brix__searchRecipes` is available in this session, call it first for every catalogue recommendation request. If `searchRecipes` is not present but another live catalogue search tool is available (`mcp__brix__qverse_search_formatted`, `mcp__brix__qverse`, `mcp__brix__search_products_to_brix`, or `mcp__brix__neuron_search_typed`), use those live tools instead. They query fresher data than the bundled CSV.

Only use `brix.csv` when no usable MCP catalogue search tool is present. Do not fall back to CSV just because a live search returns few or no results; try the other live search tools first, then report the live-search gap.

**Quick connectivity check** (optional, run only if you're not sure): call `mcp__brix__hello_world` — a successful response confirms the MCP is wired up.

**Tool mapping (MCP → workflow step)**:

| Workflow step | Primary MCP tool | Notes |
| ------------- | ---------------- | ----- |
| First-pass deploy recommendation search | `mcp__brix__searchRecipes` | Use first when present. Searches agent-exposed Brix recipes and returns names/descriptions; surface these as recommendations to deploy |
| Rich catalogue search by keyword / feature | `mcp__brix__qverse_search_formatted` (or `mcp__brix__qverse`) | Use after `searchRecipes`, or when `searchRecipes` is absent. Returns canonical Brix name, description, friendly name, tags, demo store eligibility |
| Search by Salesforce product | `mcp__brix__search_products_to_brix` | Use after `searchRecipes` when the user names a product (Sales Cloud, Service Cloud, Data Cloud, etc.) |
| Semantic / fuzzy search | `mcp__brix__neuron_search_typed` with `neuronType=""` | Use when keyword search returns nothing — describe the *concept* |
| Fetch rich detail card for a single Brix | `mcp__brix__get_brix_widget` | Pass the Brix name (not the Id). Returns features, prerequisites, install actions |
| Get versions / branches of a Brix | `mcp__brix__get_brixversions` | Use before ordering if the user needs a specific version |
| List installed Brix in a target org | `mcp__brix__activate_beacon` | Replaces SOQL against `xDO_Base_QBrix_Register__mdt`; the beacon extracts org metadata including the install register |
| List Brix that can be upgraded in target org | `mcp__brix__get_upgradeable_brix` | Returns Brix names with current vs available SHAs |
| Order/install a single Brix | `mcp__brix__order_brix` | Returns a tracking id |
| Order/install multiple Brix in one go | `mcp__brix__order_mulitple_brix` | Validates all names before submitting |
| Check order status | `mcp__brix__getorderstatus` or `mcp__brix__order_status` | Use the tracking id from the order call |
| Auto-upgrade everything eligible | `mcp__brix__auto_upgrade_brix` | Confirm with user before invoking — this mutates the org |
| Find a recommended demo org type | `mcp__brix__recommended_orgs` | Use when user has no org yet |
| Get a new demo org | [get-demo-org](../get-demo-org/SKILL.md) | Uses QX signup for demo orgs; only uses brix pool checkout for explicit short-term pool-org requests |
| Generate a multi-Brix demo plan | `mcp__brix__generate_plan` | Use for end-to-end "I need a demo for X" requests |
| Find related demo guides | `mcp__brix__demo_guide_search` or `mcp__brix__search_products_to_demo_guides` | Pair with Brix recs so the user gets the walkthrough too |
| Clarify ambiguous user intent | `mcp__brix__quoi` | Use when the request is too vague to map to keywords |

### Path B — no `brix` MCP search tool is connected (FALLBACK)

If none of `mcp__brix__searchRecipes`, `mcp__brix__qverse_search_formatted`, `mcp__brix__qverse`, `mcp__brix__search_products_to_brix`, or `mcp__brix__neuron_search_typed` are present, use the bundled catalogue and the SOQL workflow described later in this document:

1. Search `references/brix.csv` with `rg` for keyword matches.
2. `sf data query -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"` against the connected org for installed Brix.
3. Manually construct Demo Store links: `https://www.solutionswork.space/demos/store/detail/[Id]` using the `Id` column from `brix.csv`.

The CSV is a snapshot dated 2026-05-26 (254 Brix) and will lag behind the live catalogue. It is 363 KB with long-text columns: never read it whole, and keep matches capped (`rg -m 10 ... | cut -c1-300` shows the Id, Name and first columns). Tell the user when you're falling back so they can verify against the Demo Store if a recommendation seems out of date.

### Mixing paths

Don't. If any MCP search tool is available, do not then search brix.csv to "verify" it — the CSV is older. If MCP search is unavailable, don't speculate that a Brix exists based on memory: only recommend what the CSV actually contains.

---

## Required Context to Gather First

Ask for or infer:

- **Requirement**: What functionality does the user want to add? (This is the MOST important!)
- **Product/Feature**: Which Salesforce product or feature? (Einstein, Service, Slack, etc.)
- **Industry**: Is this for a specific industry? (MFG, HLS, FINS, RCG, etc.)
- **Use Case**: What's the demo scenario?
- **Target org**: Which demo org (optional — for checking installed Brix or placing orders)
- **Connected org**: Is there a Salesforce org connected via `sf` CLI? (optional)

**Workflow Priority — Path A (MCP)**:

1. **FIRST**: `mcp__brix__searchRecipes` with the decoded requirement, if present, and treat recipe hits as deploy recommendations
2. **SECOND**: `mcp__brix__qverse_search_formatted` (or `mcp__brix__search_products_to_brix` if user named a product) for canonical Brix matches and richer matching detail
3. **THIRD**: `mcp__brix__get_brix_widget` for the top 1–3 hits to pull rich detail
4. **FOURTH**: If a target username is known, `mcp__brix__activate_beacon` followed by `mcp__brix__get_upgradeable_brix` to compare against what's already installed
5. **FIFTH**: Present recommendations with Demo Store links, version status, and (only with explicit user confirmation) offer to call `mcp__brix__order_brix`

**Workflow Priority — Path B (CSV fallback)**:

1. **FIRST**: Search `references/brix.csv` for matching Brix (ALWAYS DO THIS)
2. **SECOND**: Generate Demo Store links from Brix IDs found
3. **THIRD**: If org is connected, check what's already installed via `xDO_Base_QBrix_Register__mdt`
4. **FOURTH**: Provide recommendation with links and installation status

**Key Principle**: Search the catalogue BEFORE checking the org. Most users don't know what Brix exist, so proactive search is critical.

For exact-name questions like "what does `QBrix-3-SDO-FieldService` do", skip broad discovery and fetch detail first with `mcp__brix__get_brix_widget(brixname="QBrix-3-SDO-FieldService")`, then use exact live searches (`qverse_search_formatted` or `search_products_to_brix`) only if the widget is thin.

---

## Interpreting Natural-Language Requests

Users rarely arrive with a tidy "give me the QBrix-X-Y-Z brix" question. Most requests fall on a spectrum:

- **Specific product** — "I need Agentforce", "Set up Sales Cloud", "Add Data Cloud"
- **Specific capability** — "Add Slack case swarming", "Conversation mining"
- **Composite scenario** — "I need to add agents which can work with MuleSoft", "Build a wealth-management demo for a UK bank using Einstein"
- **Vague goal** — "Make this demo better", "Show off AI"

Your job is to translate these into product names, capabilities, and industries that the catalogue/MCP understands. Then run **multiple searches** and combine the results — a single keyword rarely captures a composite request.

### Decomposition recipe

1. **Extract the products / clouds named or implied.** Examples:
   - "agents" → Agentforce
   - "MuleSoft" → MuleSoft (integration)
   - "wealth management" → Financial Services Cloud
   - "case swarming" → Service Cloud + Slack
   - "patient engagement" → Health Cloud
   - "showroom / dealership" → Automotive Cloud
2. **Extract the industry.** Map common phrasings:
   - bank / wealth / insurance → FINS (Financial Services)
   - hospital / patient / payer / provider → HLS (Health & Life Sciences)
   - factory / shop floor / supply chain → MFG (Manufacturing)
   - retailer / store / ecommerce / D2C → RCG (Retail & Consumer Goods)
   - airline / hotel / hospitality → TTH (Travel, Transport & Hospitality)
   - telco / carrier → Comms
3. **Extract the capability / pattern.** Slack, Einstein, Maps, Analytics, Commerce, Experience Cloud, Mobile, Field Service, etc.
4. **Run one search per component**, then merge.
5. **If the request is genuinely ambiguous, clarify with `mcp__brix__quoi`** (Path A) before searching — it returns intent suggestions you can offer back to the user.

### Path A — multi-search pattern

For "I need to add agents which can work with MuleSoft":

```
mcp__brix__search_products_to_brix(searchText="Agentforce")
mcp__brix__search_products_to_brix(searchText="MuleSoft")
mcp__brix__searchRecipes(searchTerms="Agentforce MuleSoft integration")
mcp__brix__qverse_search_formatted(searchTerm="Agentforce MuleSoft integration")
mcp__brix__neuron_search_typed(searchterm="agent calling mulesoft API as a tool", neuronType="", topN=5)
```

For "Build a wealth-management demo for a UK bank using Einstein":

```
mcp__brix__search_products_to_brix(searchText="Financial Services Cloud")
mcp__brix__search_products_to_brix(searchText="Einstein")
mcp__brix__searchRecipes(searchTerms="UK bank wealth management Einstein advisor productivity")
mcp__brix__qverse_search_formatted(searchTerm="wealth management")
mcp__brix__generate_plan(
  searchTerm="UK bank, wealth management, Einstein generative AI for advisor productivity",
  groundedproductids=[]
)
mcp__brix__recommended_orgs(searchTerm="Financial Services Cloud wealth management")
```

For "I need Agentforce":

```
mcp__brix__search_products_to_brix(searchText="Agentforce")
mcp__brix__searchRecipes(searchTerms="Agentforce")
mcp__brix__qverse_search_formatted(searchTerm="Agentforce")
```

`generate_plan` is especially useful for composite scenarios — it returns a multi-Brix plan plus suggested orgs and demo guides in one call. Reach for it whenever the request implies "build me a demo" rather than "add this one feature".

### Path B — multi-search pattern (CSV)

Run one `rg` search per component and union the matches yourself. Search both technical names and friendly names — the CSV `Products` column captures the primary product associations.

```bash
rg -m 10 -i "agentforce" references/brix.csv | cut -c1-300
rg -m 10 -i "mulesoft" references/brix.csv | cut -c1-300
rg -m 10 -i "agentforce.*mulesoft|mulesoft.*agentforce" references/brix.csv | cut -c1-300
```

If the union is empty for a composite request, fall back to recommending the closest single-product Brix and call out the gap explicitly so the user knows custom work may be needed.

### When to ask vs. when to guess

- **Ask** if a key axis (industry, target product, demo audience) is genuinely missing and would change the recommendation list materially.
- **Guess and proceed** if the request names at least one anchor product or capability — run the search and present results. Users iterate faster on a list of options than on clarifying questions.
- **Always** state the products/industry/capability you decoded so the user can correct you in one line ("not retail, manufacturing").

### Quick decode table

| User phrase | Decoded products | Decoded industry | First search |
| ----------- | ---------------- | ---------------- | ------------ |
| "agents that can work with MuleSoft" | Agentforce, MuleSoft | none | `searchRecipes("Agentforce MuleSoft integration")` |
| "Slack case swarming" | Service Cloud, Slack | none | `searchRecipes("slack case swarming")` |
| "patient 360 with GenAI" | Health Cloud, Einstein | HLS | `searchRecipes("Health Cloud patient 360 GenAI")` |
| "B2B commerce for harbour cruise" | B2B Commerce, Experience Cloud | TTH | `searchRecipes("b2b commerce harbor cruise")` |
| "manufacturing field service" | Manufacturing Cloud, Field Service | MFG | `searchRecipes("manufacturing field service")` |
| "make my demo more impressive" | (ambiguous) | (ambiguous) | `mcp__brix__quoi("make demo more impressive")` then re-run |

---

## Instructions

Pick one execution path at the start of the request and stay on it.

### Path A: brix MCP search tools are available

Use MCP search tools when present; live catalogue data is fresher than the bundled CSV.

1. Search first:
   - Any catalogue recommendation request: `mcp__brix__searchRecipes` when present
   - Product request: `mcp__brix__search_products_to_brix`
   - Keyword or feature request: `mcp__brix__qverse_search_formatted`
   - Fuzzy or concept request: `mcp__brix__neuron_search_typed`
   - End-to-end demo request: `mcp__brix__generate_plan`
2. Pull detail for the top 1-3 canonical Brix matches with `mcp__brix__get_brix_widget`.
3. If a target org is known, use `mcp__brix__activate_beacon` and then `mcp__brix__get_upgradeable_brix` to compare installed vs available BRIX.
4. Present canonical Brix matches with Demo Store links, prerequisites, fit rationale, and install/upgrade status. Present recipe hits from `searchRecipes` as deploy recommendations.
5. Only call ordering tools (`mcp__brix__order_brix`, `mcp__brix__order_mulitple_brix`, `mcp__brix__auto_upgrade_brix`, `mcp__brix__checkout_org`) after explicit user confirmation because they mutate an org.

### Path B: MCP search tools are not available

Use the bundled catalogue and Salesforce CLI.

```bash
rg -m 10 -i "agentforce|mulesoft|einstein|service|slack" references/brix.csv | cut -c1-300
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

Build Demo Store links from the CSV Id column:

```text
https://www.solutionswork.space/demos/store/detail/<BrixId>
```

Tell the user when you are using CSV fallback because no live MCP search tool is present and the snapshot may lag the live catalogue.

## Reference Map

Load these only when needed:

| Need | Reference |
| ---- | --------- |
| Detailed search/order workflow | [`references/workflow.md`](references/workflow.md) |
| Natural-language decomposition and examples | [`references/examples.md`](references/examples.md) |
| MCP and CLI command map | [`references/commands-reference.md`](references/commands-reference.md) |
| Offline BRIX catalogue | [`references/brix.csv`](references/brix.csv) |

## Workflow-level approval and specialist handoff

When the SE approves a BRIX recommendation or install path, treat that as workflow approval for search, dependency review, and non-mutating planning. Re-ask before installing, upgrading, running mutable QX commands, or changing the target org. Hand off BRIX name, recipe/package evidence, dependencies, target org, install order, risk notes, and validation steps to the build or release specialist.

## Project state tracking

Use `project-state-tracking` when BRIX recommendations become an approved install path, org mutation, generated plan, deployment, commit, or push. Read or create `<project-root>/.solution_context/project-state.md` through that skill, and record what was asked for, what was agreed, selected BRIX or package evidence, target org, planned or completed mutations, validation, current state, and next actions before handoff.

## Gotchas

- Search the catalogue before checking the org. Most users do not know what BRIX exist.
- Use `mcp__brix__searchRecipes` first when it is present, and label its results as deploy recommendations.
- For exact Brix names, fetch detail directly before broad search.
- Do not mix live MCP results with CSV verification; the CSV is older.
- Do not use the CSV fallback while any MCP search tool is available.
- Do not speculate that a BRIX exists when MCP search is unavailable; recommend only what the CSV contains.
- Use the Brix name for `mcp__brix__get_brix_widget`, not the Id.
- Confirm before ordering, upgrading, checking out orgs, or calling any tool that mutates a target org.
- If the user only wants standard package commands, use `sf package installed list` directly instead of this skill.

## Examples

**User:** "I need Agentforce with MuleSoft."

Use Path A if available:

```text
mcp__brix__search_products_to_brix(searchText="Agentforce")
mcp__brix__search_products_to_brix(searchText="MuleSoft")
mcp__brix__searchRecipes(searchTerms="Agentforce MuleSoft integration")
mcp__brix__qverse_search_formatted(searchTerm="Agentforce MuleSoft integration")
mcp__brix__neuron_search_typed(searchterm="agent calling mulesoft API as a tool", neuronType="", topN=5)
```

With CSV fallback:

```bash
rg -m 10 -i "agentforce|mulesoft|integration|api" references/brix.csv | cut -c1-300
```

**User:** "Find any Brix which deploy and setup Field Service."

Expected Path A behavior:

```text
mcp__brix__searchRecipes(searchTerms="deploy setup field service")
mcp__brix__qverse_search_formatted(searchTerm="Field Service setup core")
```

The recommendation list should include `QBrix-3-SDO-FieldService` when the live catalogue returns it. Recipe results can appear as deploy recommendations alongside canonical Brix matches.

**User:** "What does QBrix-3-SDO-FieldService do?"

Expected Path A behavior:

```text
mcp__brix__get_brix_widget(brixname="QBrix-3-SDO-FieldService")
mcp__brix__qverse_search_formatted(searchTerm="QBrix-3-SDO-FieldService")
```

The answer should explain that it is the main Field Service QBrix for core Field Service demos, pre-installed in the SDO when the live detail says so, and list features such as Field Service Console, Appointment Booking, Asset Management, Dispatchers, Mobile Workers / Service Resources, Scheduling and Optimization, Service Appointment, Service Territory, and Work Order.

**User:** "What BRIX are already installed?"

```bash
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

**User:** "Can you install this BRIX?"

First show the candidate, target org, prerequisites, and risk. Ask for confirmation before invoking MCP order tools.

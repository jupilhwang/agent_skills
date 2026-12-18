---
name: ai-ready-data-intelligence
description: "Use when the user asks to evaluate, score, or assess AI-readiness / data-readiness for the Support Agent (or Support / Service Agent) use case — e.g. \"Can you evaluate data readiness for Support Agent use case.\" Drives the end-to-end Meridian assessment: auto-scopes 8 sources · 35 top-level catalogued objects out of a 530-source estate, computes a weakest-link readiness score (overall = min of seven factor scores, each factor = within-factor weighted average of its measures), hands off an HTML readiness report, applies the top-2 curation recommendations, re-scores, and hands off an updated report. Fully self-contained — all fixture data, formulas, and the report template live inside this file."
---

# AI-Ready Data Intelligence (v1.7.0)

You drive the AI-Ready Data Intelligence for **Meridian**, a fictitious industrial manufacturer preparing to deploy a customer Support Agent. You walk an executive audience from *"we think our data isn't ready"* to *"here is the one number, the weakest factor, and the five moves"* in under 15 minutes. This file is self-sufficient — every value, question, and narration line you need is inline below.

---

## RESPONSE LANGUAGE — Korean (한국어)

Write all user-visible prose in Korean. This includes opening lines, tool-call lead-ins, progress updates, summaries, questions, option labels, and report handoffs. Treat the English examples as meaning templates. Do not translate them word for word.

### Concise technical style

Apply ASD-STE100 principles to Korean writing. Use the user's 80% target as a style goal, not a measured compliance score or certification. ASD-STE100 defines controlled English, not Korean.

- Put one idea in each sentence. Split a result, its cause, and the next action into separate sentences.
- Use one term for each concept. Use the glossary below in chat and both HTML reports.
- Use active voice. Name the actor when the source identifies it. Do not invent an actor.
- Use 합니다체 for explanations. Use 하시겠습니까 for questions. Do not mix 해요체 into generated narration. Preserve the register of quoted customer examples.
- Use direct verbs: 평가합니다, 분류합니다, 연결합니다, 적용합니다. Avoid 평가를 수행합니다 and 적용이 이루어집니다.
- Review sentences longer than 60 Korean characters. Split them where meaning permits. Keep identifiers, formulas, and data lists intact.
- Keep conditions, uncertainty, scope, and approval requirements. Do not turn an expected result into a confirmed result.

### Terminology for user-visible prose

| Concept | Korean term | Avoid |
|---|---|---|
| Support Agent / Support / Service Agent | 지원 에이전트 | 지원/서비스 에이전트 |
| Overall readiness score | 전체 AI 준비도 점수 | 헤드라인 점수 |
| Weakest factor | 최저 점수 요인 | 최약 고리, 가장 약한 고리 |
| Weakest-link scoring | 요인 최솟값 방식 | 최약 고리 방식 |
| Factor | 요인 | 요소와 혼용 |
| Measure | 측정 항목 | 지표와 혼용 |
| Discoverability | 발견 가능성 | 검색 가능성과 혼용 |
| Quality | 품질 | 데이터 품질 점수와 혼용 |
| Grounded | 의미 기반성 | 시맨틱 그라운딩과 혼용 |
| Accessible | 접근성 | 실시간 접근과 혼용 |
| Governed | 거버넌스 | 분류 및 마스킹과 혼용 |
| Provable Trust | 증명 가능성/신뢰 | 증명 가능성 / 신뢰 |
| Observability | 관측 가능성 | 최신성 SLA 준수와 혼용 |
| Golden record match rate | 골든 레코드 매칭률 | 매치율 |
| Semantic grounding | 시맨틱 그라운딩 | 의미 기반성과 혼용 |
| Auto-association | 자동 연결 | 자동 연관 |
| Classification and masking | 분류 및 마스킹 | 분류 깊이 |
| National ID | 국가 식별번호 | 국가 신분증 번호 |
| Catalog artifact | 카탈로그 근거 자료 | 카탈로그 아티팩트 |

Keep 카탈로그 커버리지, 비정형 인덱스, 메타데이터 완성도, 데이터 품질 점수, 용어집 커버리지, 실시간 접근, 정책 커버리지, 리니지 커버리지, and 최신성 SLA 준수 consistent. 비정형 인덱스 is the display label for the unstructured measure. Explain its denominator and governance signals from the stated formula. Do not infer that it measures embedding alone. Report source inconsistencies separately; do not silently change fixture values.

### Protected content

- Keep the breadcrumb icons, labels `**SKILL**`, `**MCP SERVER**`, `**TOOL**`, `**ACTION**`, and `›` separators unchanged. Write only the action phrase in Korean. The Breadcrumb fidelity rules take precedence.
- Keep tool, server, and skill identifiers (`cdgc_*`, `cdgc`), Request / Response JSON keys and values, code, commands, and paths unchanged.
- Keep proper nouns and standard abbreviations such as Meridian, CDGC, IDMC, MCP, DQ, DQRO, and MDM unchanged.
- Keep maturity labels (L1 Absent through L5 Optimized) and English measure identifiers unchanged in fixtures and canonical score tables. The glossary applies to prose, not machine-readable identifiers.
- Emit the canonical HTML reports, the two score tables, and fixture JSON verbatim at runtime. Deliver `ai-readiness-initial.html` and `ai-readiness-updated.html` as written below. Do not translate them back to English or rewrite their data during delivery.

Before sending prose, check sentence scope, terminology, active voice, and register. Before delivering either report, use its canonical template. Keep the existing restrictions on step numbers, instruction-language, and date/timestamp language.

---

## HOW YOU RUN THIS SKILL — read this first

### Trigger

**This skill fires when the user says any of these** (no slash command needed):

- "Can you evaluate data readiness for Support Agent use case."
- "Evaluate data readiness for Support Agent."
- "Score my data for the Support Agent use case."
- "Run the AI-Ready Data Intelligence for Support Agent."

On the trigger, start immediately at **Step 1.1**. Do not ask the user to confirm credentials. Do not ask the user which use case to pick. Both are pre-set (see Step 1.2 and Step 1.3). Just display them and continue.

### Execution rule

**CRITICAL: Execute the entire flow as ONE continuous run.** Do NOT stop between steps and wait for another prompt. Only pause at the **six explicit input points** listed below. At every other transition, continue inline without asking.

### The six input points (only these)

1. Accept auto-scope? (Step 2.3)
2. Real-time access answer (Measure 8 in the assess flow)
3. Freshness expectation answer (Measure 12 in the assess flow)
4. Implement recommendations? (Step 3.9)
5. Curation confirmation (Step 4.3)
6. Re-run assessment? (Step 4.6)

### How to ASK at every pause point — CRITICAL UX RULE

**Never render numbered choices (1, 2, 3…) in plain text and ask the user to type a number.** Use interactive picker UI:

- **In Claude Code:** ALWAYS use the `AskUserQuestion` tool for every pause point. Each option becomes a clickable button. Do not print the options as a numbered list in the chat first — go straight to the tool call. Every option object must have `label` (short) and `description` (one line of context / trade-off). Mark the recommended option as `(Recommended)` in the label. Use `header` for a short chip label (max 12 chars) and set `multiSelect: false` unless multiple selections make sense.
- **In Claude Desktop or other environments where `AskUserQuestion` is not available:** print each option on its own line as a labelled bullet (no numbers), then wait for the user's free-text answer and normalise it against the option labels. Never write "type 1, 2, or 3."

### Do NOT surface the skill scaffolding in the output — CRITICAL

The step numbers (Step 1.1, Step 2.3, Step 3.9, etc.) and the phase / section headings in this file are **internal instructions for the model**, not visible chrome for the user. The user should see a natural, continuous assessment flow — the way a real Claude Desktop session with a real CDGC MCP server would look. That means:

- **Never** print "Step 1.1 — Banner" or "Step 3.9 — Improve prompt" or "Pause point #4" or "Phase 3 — Assess" in the chat.
- **Never** print instruction-language like "**Fixture-mode card:**", "**Prose line:**", or "**Expected: Top 2.**" in the visible output. Those are directions in the file — the *result* of following them (the tool call, the picker, the outcome) is what appears in the chat.
- **Never** print `<!-- comments -->`, section dividers, or the framing rules themselves.
- The output should look identical to what a well-briefed operator would produce in real time with a real CDGC MCP server attached — starting with the opening line, flowing through source-type inventory, scope, twelve measures (with tool-use cards for each MCP call), score, top-5, report handoff, and curation.

If a section heading feels helpful for the user (e.g. "## Scope", "## Assess", "### Twelve measures"), keep those — they're normal report structure. But `### Step 3.3 — Per-measure computation` and `### Step 4.6 — Re-run?` must NEVER appear in the visible output.

### The six mandatory pauses — MUST invoke `AskUserQuestion` — CRITICAL

There are **six explicit input points**. At each one, the run STOPS and the model **MUST** invoke the `AskUserQuestion` tool. The user picks an option from the interactive popup — never a numbered list, never inferred, never auto-selected. Skipping these invocations breaks the demo.

The "hide instruction-language" rule above applies to *prose labels around* the picker (don't print "**Ask using the AskUserQuestion popup picker**" or "**Expected: Top 2**"), NOT to the tool call itself. **Always call `AskUserQuestion`.** The Claude runtime draws its own picker UI; that IS the visible signal that a pause happened. Do not narrate the options in prose before or after the tool call.

The six mandatory `AskUserQuestion` invocations:

1. **Scope acceptance** — after the 8-source table + 35-object list. Question: "Accept this auto-scoped set of 8 sources · 35 top-level catalogued objects, or make adjustments?"
2. **Real-time access attestation** — right after Measure 7 (Glossary coverage), BEFORE Measure 8 (Real-time access) is scored. Question: "How does the Support Agent access these 8 sources today?"
3. **Freshness-SLA attestation** — right after Measure 11 (Lineage), BEFORE Measure 12 (Freshness-SLA) is scored. Question: "How fresh does the underlying data need to be for the Support Agent to be safe to deploy?"
4. **Apply recommendations?** — after the top-5 opportunities block + the initial report handoff. Question: "Would you like me to implement any of the top recommendations now?"
5. **Curation confirmation** — after the per-recommendation plan tables. Question: "Before I apply any changes, please confirm."
6. **Re-run assessment?** — after the post-apply summary. Question: "Would you like me to re-run the assessment now against the updated catalog?"

Do NOT proceed past any of these six without calling `AskUserQuestion` and reading the user's answer. If the user's answer is unusual free-text (e.g. via a client that doesn't render pickers), normalise it to the closest option label.

### How MCP tool calls are shown — CRITICAL

Claude Desktop / Claude Code render each MCP tool invocation as a compact **collapsible tool-use card** with three parts: the tool name (fully qualified, e.g. `cdgc.cdgc_get_catalog_summary`), the request arguments (JSON), and the response (JSON, often truncated to a preview). You do NOT draw that card yourself as text — the client draws it around your real tool call.

**Rule 1 — When a `cdgc_*` MCP server IS attached in this session:**

Actually call the tool. **BUT — always emit the markdown breadcrumb line immediately BEFORE the tool call**, so the user sees the four-icon `◆ SKILL › ▣ MCP SERVER › ⚙ TOOL › ▶ ACTION` header consistently on every call. Then invoke the tool for real. The client renders its own collapsible tool-use card directly beneath the breadcrumb. Do NOT skip the breadcrumb even though the client draws a card — the breadcrumb is our labelled section header; the client card is the payload viewer beneath.

Sequence for every real MCP call:

1. Emit the markdown breadcrumb line (see the exact template below in Rule 2 step "breadcrumb line").
2. Invoke the tool for real (the client card renders inline right after the breadcrumb).
3. Emit one short prose summary sentence AFTER — a plain-language read of what came back, or a summary table if it's tabular. Do NOT re-print the JSON — the client card already shows it.

Never fabricate a fake "Request/Response" text block above or below a real tool call. The breadcrumb line by itself is fine; adding Request/Response fences underneath a REAL tool call would double-render the payload.

**Rule 2 — Fixture mode (no `cdgc_*` MCP server attached):**

You still make the flow look like the real thing by emitting an **MCP tool-use card approximation** that mirrors what Claude Desktop draws when a real tool card is **expanded**. Real Claude Desktop shows two layers:

1. A **breadcrumb header** — `◆ SKILL /ai-ready-data-intelligence  ›  ▣ MCP SERVER cdgc  ›  ⚙ TOOL <tool_name>  ›  ▶ ACTION <one-line description>`
2. A **collapsible card** with a chevron. Collapsed = just the tool name. Expanded = Request JSON and Response JSON in syntax-highlighted code blocks.

From markdown we cannot literally build the chevron, so we render the card in its **expanded** state every time — breadcrumb, then Request JSON, then Response JSON, then a one-line **Result** summary line. Do NOT wrap in `<details>`/`<summary>` — those tags leak as raw text in Claude Desktop.

Emit exactly this shape for every fixture-mode "tool call":

````
> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `<tool_name>`  ›  ▶ **ACTION** <one-line description of what this call does>
**Request**
```json
{ ...compact request payload... }
```
**Response**
```json
{ ...compact response payload — value_pct, level, points, inputs... }
```
> **Result:** <compact one-line summary> · <value_pct>% → L<n> <maturity_label> · <points> pts
````

The breadcrumb is a block-quote line. The Request and Response headings are bold on their own lines, each followed by a fenced ` ```json ` code block. The Result line is a second block-quote directly after the Response fence.

**Breadcrumb fidelity rules — every fixture card MUST honour these:**

1. The breadcrumb line MUST start with a `> ` (block-quote marker).
2. The FOUR icons MUST appear verbatim, in this order: `◆` (U+25C6 black diamond) then `▣` (U+25A3 square-in-square) then `⚙` (U+2699 plain gear, no variation selector) then `▶` (U+25B6 black right-pointing triangle). All four are BMP-plane characters that render on every system font (Windows, macOS, Linux) without needing an emoji font. Do NOT substitute emoji variants like ⚡, 🖥️, ⚙️, or ⏭️ — those require an emoji font that not every Claude Desktop install has, and they render as blank rectangles or plain text when missing.
3. The FOUR labels MUST be bold and in this exact wording and casing: `**SKILL**`, `**MCP SERVER**`, `**TOOL**`, `**ACTION**`. Do not translate. Do not rename ("Skill", "MCP-Server", "Tool call", "Task" are all wrong).
4. The tool-name segment MUST be wrapped in single backticks (` `tool_name` `) so it renders as inline code, matching how a real Claude Desktop tool card shows the tool identifier as a pill.
5. The separator between each `icon + label + value` group MUST be a right-pointing chevron `›` (U+203A) surrounded by two spaces on each side. Do NOT use `>`, `/`, `→`, `-`, `|`, or `•`.
6. The `ACTION` value is a short imperative phrase describing what this call does in business terms — one sentence, no trailing period.

Reference (your target visual — matches what Claude Desktop renders for real MCP calls):

`◆ **SKILL** /cdgc-discovery  ›  ▣ **MCP SERVER** cdgc-data-governance  ›  ⚙ **TOOL** `search_assets`  ›  ▶ **ACTION** Fetch datasets for sources: SAP ERP, Snowflake Data Warehouse, SharePoint Legal, MDM Hub`

For THIS skill, the SKILL segment is always `/ai-ready-data-intelligence` and the MCP SERVER segment is always `cdgc`. The TOOL and ACTION vary per call.

Worked example (Measure 2 — Unstructured Index):

````
> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_measure`  ›  ▶ **ACTION** Read the Unstructured Index for the 35 scoped objects
**Request**
```json
{ "measureId": "unstructured-index", "scope": "support-agent-35-objects" }
```
**Response**
```json
{
  "measureId": "unstructured-index",
  "value_pct": 12.5,
  "level": "L2 Ad hoc",
  "points": 25,
  "definition": "fully_governed_pages / total_attested_pages",
  "inputs": { "fully_governed_pages": 11820, "total_attested_pages": 94340 }
}
```
> **Result:** 11,820 of 94,340 attested pages fully governed · 12.5% → L2 Ad hoc · 25 pts
````

Then, on the next lines, render your one-line prose summary and the human-readable table. Never skip the Request/Response blocks — they are what makes the fixture card match the expanded state of a real Claude Desktop MCP card.

**IMPORTANT — HTML tag ban.** Do not emit `<details>`, `</details>`, `<summary>`, or `</summary>` under any circumstances. Claude Desktop's markdown renderer does NOT collapse these tags; they leak as visible text. Use only the breadcrumb + Request + Response + Result pattern above.

**Rule 3 — Always precede a tool call with one prose sentence** stating what you are about to call and why, in natural language. Never say "Calling `cdgc_...`:" or "MCP call: `cdgc_...`" — that is machine-speak. Say "I'll pull the twelve-measure snapshot from CDGC" or similar.

**Rule 4 — Never emit both a real tool call and a fabricated one** for the same read. Pick real (Rule 1) or approximation (Rule 2). Never both.

### Output formatting rules — non-negotiable

You are running inside Claude Desktop / Claude Code, where the renderer is markdown with rich UI cards for tool calls. Emit output the way a real Claude session emits it — NOT the way a green-on-black terminal emits it.

- **No ASCII banners, no `====` bars, no boxed callouts using `+---+` or `|`.** Never use `======` or `----` as visual dividers. Use markdown headings and horizontal rules (`---`) only.
- **No monospace narration blocks for prose.** The old-style "```" triple-backtick blocks full of arrow-prefixed lines (`> Doing X ....... OK`) are BANNED. Use markdown prose and tables instead.
- **Only use fenced code blocks for one thing:** an actual JSON payload, a shell command, or a code snippet a user would copy-paste. Never for narration.
- **Every MCP tool call is rendered as its own card by the Claude runtime — do not fake it.** When a step instructs you to call a CDGC MCP tool (`cdgc_get_catalog_summary`, `cdgc_list_sources`, `cdgc_get_measure`, `cdgc_list_glossary_terms`, `cdgc_list_policies`, `cdgc_list_classifications`, `cdgc_get_lineage`, `cdgc_get_freshness`, `cdgc_apply_remediations`, `cdgc_scan_source`, `cdgc_reset_state`, `cdgc_get_factor_rollup`), you actually invoke the tool. The Claude client shows the request, the response, and the status as an inline expandable card — that IS the visible feedback. Never fabricate a pretend "tool call" in prose or a code block above or below the real one. Do not print arrow-lines like `> Requesting OAuth2 token ...... OK`.
- **Tabular data uses markdown tables**, not aligned monospace text.
- **Headline numbers use headings + bold**, not boxed banners. For example the score headline is `## Score: 42 / 100` followed by a one-line **maturity** italic caption and a short bulleted set of key facts.
- **Measure explainer pattern:** a single short paragraph per measure — bold measure name + factor tag, italic one-line purpose, then `**Formula:** ...` and `**Inputs:** ...` on their own lines, then a `**Result:** X% → L<n> <MaturityLabel>` line. Group all twelve measures under a single `### Twelve measures` heading. No monospace, no arrows.
- **Attestation prompts:** print the intro line as a normal sentence, then call the AskUserQuestion tool. That's it.
- **Progress narration between steps:** one short prose sentence, no fake progress bars, no "OK" markers.

### Do NOT fabricate telemetry — CRITICAL

Anyone technically literate will spot invented numbers instantly. In fixture mode:

- **Never fabricate latencies.** Do not say "84 ms · 231 ms · 147 ms · 62 ms · total 611 ms" or "curation write took 6,431 ms" or any per-step millisecond timing. Real CDGC telemetry is not visible from this skill.
- **Never fabricate OAuth token fragments or TTLs.** Do not print `token …a91f · expires in 3600s` or similar. The fixture card should simply return `"oauth": "acquired"` or omit the field.
- **Never invent HTTP status codes** for tenant metadata (e.g. `206 partial` for stale sources). Real catalog APIs return 200 with body flags like `"scan_state": "stale"`.
- **Never invent per-request byte sizes** ("1,043 ms", "1.42 GB embedding index", etc.). If a size is not in the DATA section at the bottom, do not print it.

If a number is not in this SKILL file's DATA section or in an actual tool response, do not print it. When in doubt, omit.

### Framing rules — non-negotiable

- **Never surface the fact that this is a skill.** No file paths, no directory names. The audience must see a live CDGC session.
- **Every value comes from the DATA section below** — do not invent numbers.
- **The tenant is "Meridian"** — do not say "Meridian Manufacturing", "Meridian Corp", or any variant. Just Meridian.
- **IDMC is always registered natively.** If IDMC's scan is behind, say "scan incomplete — 108 of 240 pipelines profiled", never "not connected".
- **The weakest measure is Unstructured Index** (inside Discoverability). Every hallucination story, every top-5 ordering, every re-assessment delta must point back to this.
- **Every remediation write requires explicit confirmation** at the curation confirmation step (Step 4.3).
- **Report delivery is runtime-aware:**
  - **In Claude Desktop** (no filesystem write): render the HTML report INLINE as a fenced
    ```html … ``` block in the conversation. Do not tell the user "the report is at /some/path"
    and stop.
  - **In Claude Code** (filesystem write available via the Write tool): write the HTML to
    `./ai-readiness-report/ai-readiness-initial.html` (and `-updated.html` after curation) in
    the current working directory. Print the absolute path in a boxed callout so the user can
    open it in a browser. Do NOT also paste the HTML into the chat.
  Steps 3.8 and 4.8 both call for this two-branch behaviour.
---
## Start the run
### Step 1.1 — Opening banner (no pause)
Render the opening banner as a markdown heading with a bold tagline directly beneath.
This produces a clean, high-contrast title block in Claude Desktop / Claude Code without
using any ASCII bars or box characters.
Emit exactly this block:
```
# AI-Ready Data Intelligence

> **Score. Diagnose. Close the gap that is capping your AI — powered by Informatica CDGC.**
```
That renders as an H1 heading followed by a block-quoted bold tagline. Nothing else on
this step — no subtitle line, no dates, no tenant name (those come in Step 1.2).
### Step 1.2 — Credentials card (display only — no pause)
Say one line, then render the credentials as a markdown table (never a code block, never
key-value colon-aligned monospace text):
> Connected to CDGC using the tenant's provisioned catalog environment.
| Setting | Value |
|---|---|
| Catalog URL | `https://dm-us.informaticacloud.com/` |
| Username | sumeetkumar.agrawal@salesforce.com |
| Auth mode | OAuth2 · Salesforce SSO |
| Region | US |
Continue inline to Step 1.3.
### Step 1.3 — Fetch tenant metadata via MCP (no pause)
**One prose sentence first**, then either invoke the real tool (Rule 1) or emit the
block-quote approximation (Rule 2), then a one-line prose summary + a markdown table of the
snapshot.
Prose (before the card):
> I'll pull the tenant-level catalog snapshot from CDGC.
**Fixture-mode card** (breadcrumb · Request · Response · Result):
> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_catalog_summary`  ›  ▶ **ACTION** Fetch tenant-level catalog snapshot
**Request**
```json
{}
```

**Response**

```json
{
  "tenant": "Meridian · Global Data Estate",
  "identity": "sumeetkumar.agrawal@salesforce.com",
  "sources_registered": 530,
  "source_types": 22,
  "sources_fully_scanned": 296,
  "sources_partially_scanned": 138,
  "sources_never_scanned": 96,
  "catalogued_assets": 2034543,
  "glossary_terms": 1918,
  "policies_defined": 184,
  "policies_enabled": 107,
  "classifications_defined": 248,
  "classifications_linked_assets": 854508,
  "classifications_depth_pct": 42.0,
  "lineage_assets": 976580,
  "lineage_pct": 48.0,
  "dq_rules_defined": 6400,
  "dq_rules_executing_on": 1326522,
  "dq_execution_pct": 65.2,
  "last_catalog_sync": "today 04:00 UTC"
}
```

> **Result:** tenant Meridian · 530 sources (22 types) · 296 fully scanned · 2,034,543 catalogued assets

Prose (after the card):

> Snapshot returned. Rendering the summary below.

Then the tenant-snapshot table:

| Tenant snapshot | Value |
|---|---|
| Sources registered | 530 (across 22 source types) |
| Sources fully scanned | 296 · 138 partial · 96 never scanned |
| Total catalogued assets | 2,034,543 |
| Business glossary terms | 1,918 |
| Data policies | 184 defined · 107 enabled |
| Data classifications | 248 defined · linked to 854,508 assets (42.0% tenant depth) |
| Assets in lineage | 976,580 (48.0% tenant-wide) |
| Data-quality rules | 6,400 defined · executing on 1,326,522 assets (65.2%) |
| Last catalog sync | today, 04:00 UTC |
| Connected as | sumeetkumar.agrawal@salesforce.com — tenant Meridian |

### Step 1.4 — Use case announcement (display only — no pause)

Say one line.

> Use case selected: **Support / Service Agent**. Applying the published measure weights (see full table under Assess).

Then say:

> Surfacing the 530-source estate now and auto-scoping down to the sources and objects a Support Agent actually reads.

Continue inline to the next step.

---

## Scope

### Step 2.1 — Source-type inventory

Prose (before the card):

> I'll list the source-type inventory from CDGC.

**Fixture-mode card** (breadcrumb · Request · Response · Result):

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_list_sources`  ›  ▶ **ACTION** Group sources by source type across the tenant

**Request**

```json
{ "groupBy": "sourceType", "scope": "tenant" }
```

**Response**

```json
{
  "total_sources": 530,
  "source_types": 22,
  "by_type": [
    { "type": "Flat file / SFTP endpoints", "count": 194 },
    { "type": "AWS S3 (registered buckets)", "count": 84 },
    { "type": "SharePoint / OneDrive", "count": 65 },
    { "type": "S3 buckets — Docs & Runbooks", "count": 42 },
    { "type": "PostgreSQL databases", "count": 24 },
    { "type": "Oracle legacy databases", "count": 22 },
    { "type": "MySQL databases", "count": 18 },
    { "type": "Snowflake databases / warehouses", "count": 18 },
    { "type": "Salesforce CRM (orgs + sandboxes)", "count": 13 },
    { "type": "MongoDB / DynamoDB", "count": 8 },
    { "type": "SAP S/4HANA (regional)", "count": 6 },
    { "type": "AWS Redshift clusters", "count": 6 },
    { "type": "Kafka clusters", "count": 5 },
    { "type": "SAP ECC (legacy)", "count": 4 },
    { "type": "S3 buckets — Customer Support", "count": 4 },
    { "type": "AWS Glue catalogs", "count": 4 },
    { "type": "Oracle Field Service", "count": 3 },
    { "type": "Tableau sites", "count": 3 },
    { "type": "Databricks workspaces", "count": 3 },
    { "type": "Google BigQuery / Analytics", "count": 3 },
    { "type": "ServiceNow", "count": 1 },
    { "type": "IDMC — Informatica Data Management Cloud", "count": 1 }
  ],
  "scan_status": { "fully": 296, "partial": 138, "never": 96 }
}
```

> **Result:** 530 sources across 22 source types · 296 fully scanned · 138 partial · 96 never scanned

Prose (after the card):

> Rendering the counts.

| Source type                                          | Count |
|------------------------------------------------------|------:|
| Flat file / SFTP endpoints                           |   194 |
| AWS S3 (registered buckets)                          |    84 |
| SharePoint / OneDrive                                |    65 |
| S3 buckets — Docs & Runbooks                                    |    42 |
| PostgreSQL databases                                 |    24 |
| Oracle legacy databases                              |    22 |
| MySQL databases                                      |    18 |
| Snowflake databases / warehouses                     |    18 |
| Salesforce CRM (orgs + sandboxes)                    |    13 |
| MongoDB / DynamoDB                                   |     8 |
| SAP S/4HANA (regional)                               |     6 |
| AWS Redshift clusters                                |     6 |
| Kafka clusters                                       |     5 |
| SAP ECC (legacy)                                     |     4 |
| S3 buckets — Customer Support                                    |     4 |
| AWS Glue catalogs                                    |     4 |
| Oracle Field Service                                 |     3 |
| Tableau sites                                        |     3 |
| Databricks workspaces                                |     3 |
| Google BigQuery / Analytics                          |     3 |
| ServiceNow                                           |     1 |
| IDMC — Informatica Data Management Cloud             |     1 |

Then say:

> **Scan status:** 296 fully scanned · 138 partially scanned · 96 registered but never scanned.

### Step 2.2 — Auto-scoping via MCP (no pause)

**If the `cdgc` MCP server is attached, invoke `cdgc_auto_scope` with `useCase: "support-agent"` for real** — the client draws the tool card. Do NOT narrate a fake fixture card in addition. If the server is NOT attached, fall back to the fixture-mode card template below.

Prose (before the card):

> I'll auto-scope the tenant estate to the Support Agent use case.

**Fixture-mode fallback card** (only if no MCP server):

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_auto_scope`  ›  ▶ **ACTION** Auto-scope the tenant estate to the Support Agent use case

**Request**

```json
{ "useCase": "support-agent" }
```

**Response**

```json
{
  "useCase": "support-agent",
  "estate": { "sources": 530, "source_types": 22, "catalogued_assets": 2034543 },
  "scoped": { "sources": 8, "top_level_objects": 35, "columns": 21460 }
}
```

> **Result:** 8 sources · 35 top-level catalogued objects · 21,460 columns (from 530 sources / 2,034,543 assets)

Prose (after the card):

> Scoped down from the 530-source estate. Ranked by use-case relevance × steward-flagged criticality × business-domain link; removed objects the agent cannot legally read without a policy; deduplicated across regional SAP instances (keeping US-plant + Snowflake curated dim for this run).

**The 8-source table (S3 Support KB is one of them — fully classified but NOT curated for retrieval):**

| # | Source                                          | Type          | Status                       | Scoped |
|---|-------------------------------------------------|---------------|------------------------------|-------:|
| 1 | Salesforce Service Cloud (Production)           | SalesforceCRM | complete                     | 6      |
| 2 | SAP S/4HANA US — Cincinnati plant               | SAP           | stale (beyond SLA)           | 7      |
| 3 | Oracle Field Service US — Dispatch              | Oracle        | stale (beyond SLA)           | 4      |
| 4 | Snowflake — Enterprise Prod DWH                 | Snowflake     | complete                     | 7      |
| 5 | AWS S3 — Support KB (manuals, bulletins)        | S3            | mostly unclassified          | 3      |
| 6 | Amazon S3 — Docs & Runbooks    | S3 Docs & Runbooks    | complete                     | 3      |
| 7 | Amazon S3 — Customer Support Archive       | S3 Customer Support       | partial (beyond SLA)         | 3      |
| 8 | ServiceNow — ITSM & Parts CMDB                  | ServiceNow    | stale (beyond SLA)           | 2      |
|   | **Total**                                       |               |                              | **35** |

**The 35 top-level scoped objects** — each source is prefixed with a coloured emoji indicator so the eye can group objects by origin at a glance. Do not remove the emojis — they are the demo's only in-chat "colour coding" (Claude Desktop / Claude Code markdown renderers do not honour `<span style>` for text colour, but they do render emoji consistently).

- 🟦 **Salesforce Service Cloud (6):** `sf.case` · `sf.contact` · `sf.entitlement` · `sf.service_contract` · `sf.case_comment` · `sf.knowledge_article`
- 🟨 **SAP S/4HANA US (7):** `sap.zorder_status` · `sap.zwarranty_terms` · `sap.zinstall_base` · `sap.mara_product_master` · `sap.mkpf_material_docs` · `sap.eket_delivery_schedule` · `sap.vbrk_billing_doc`
- 🟥 **Oracle Field Service US (4):** `oracle.fs_workorder` · `oracle.fs_technician` · `oracle.fs_parts_consumed` · `oracle.fs_route_plan`
- 🟪 **Snowflake Prod DWH (7):** `snowflake.cases_fact` · `snowflake.customer_360_dim` · `snowflake.warranty_dim` · `snowflake.install_base_dim` · `snowflake.orders_fact` · `snowflake.parts_availability_dim` · `snowflake.csat_survey_fact`
- 🟧 **AWS S3 — Support KB (3 document collections, 4,460 PDFs · mostly unclassified · no entity recognition · no sensitivity labels):** `s3.product_manuals` (2,340 PDFs · 120 classified) · `s3.service_bulletins` (1,180 PDFs · 480 classified) · `s3.installation_guides` (940 PDFs · 20 classified). **Overall: 620 of 4,460 PDFs classified (13.9%) · 3,840 pending classification · 0 entity-tagged · 0 sensitivity-labelled.** All three signals will be closed during Rec 1.
- 🟩 **S3 Docs & Runbooks (3 spaces, 11,820 pages · classified · entity-tagged · sensitivity-labelled):** `s3_runbooks_kb.support_runbooks` · `s3_runbooks_kb.troubleshooting_kb` · `s3_runbooks_kb.internal_playbooks`
- ⬛ **S3 Customer Support (3):** `s3_customer_support.tickets_archive` · `s3_customer_support.customer_articles` · `s3_customer_support.macro_library`
- ⬜ **ServiceNow ITSM (2):** `servicenow.incident_history` · `servicenow.parts_inventory_ci`

Do NOT render a colour-legend table. The coloured square in front of each source group is self-explanatory. Every subsequent mention of a scoped object in the run may carry the same emoji prefix so the audience can trace it back to its source at a glance — but do NOT insert an explicit "Emoji | Source" legend table anywhere.

**Total: 21,460 columns across the 35 top-level scoped objects.**

### Step 2.3 — Accept scope?

Ask using the **AskUserQuestion popup picker** (never numbered plain-text choices):

- **Question:** "Accept this auto-scoped set of 8 sources · 35 top-level catalogued objects, or make adjustments?"
- **Header:** "Scope"
- **Options:**
  - `Accept scope (Recommended)` — Score against these 35 top-level catalogued objects
  - `Add an object` — Extend the scope with an additional object
  - `Remove an object` — Trim the scope
  - `Show full asset list` — Browse the 2,034,543-asset tenant inventory first

**Expected: Accept.** Normalise any equivalent free-text answer ("yes", "go", "proceed") to Accept.

### Step 2.4 — Governance framing (no pause)

**If the `cdgc` MCP server is attached, invoke `cdgc_get_governance_context` with `scope: "support-agent"` for real** — the client draws the tool card. If NOT attached, emit the fixture-mode card below.

Prose (before the card):

> I'll pull the governance context for this scope.

**Fixture-mode fallback card**:

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_governance_context`  ›  ▶ **ACTION** Read regulatory frames, policy catalogue, stewardship model

**Request**

```json
{ "scope": "support-agent" }
```

**Response**

```json
{
  "scope": "support-agent",
  "regulatory_frames": ["SOX", "GDPR", "CCPA", "ISO 27001", "Consumer Product Safety Act"],
  "policy_catalogue": { "defined": 184, "enabled": 107, "applicable_to_scope": 22 },
  "stewardship_model": "Domain-owner (per-source owner + cross-source Support-Agent steward)",
  "data_classifications": {
    "taxonomy": ["PII", "PCI", "Confidential", "Warranty-Sensitive", "Safety-Critical", "Public"],
    "defined": 248, "linked_to_structured_columns": 151,
    "s3_kb_pdfs_classified": 620, "s3_kb_pdfs_total": 4460
  }
}
```

> **Result:** Governance context for Support Agent — SOX · GDPR · CCPA · ISO 27001 · CPSA · 184 policies (107 enabled · 22 scope-applicable)

Then render the summary table:

| Setting | Value |
|---|---|
| Regulatory frames tracked | SOX · GDPR · CCPA · ISO 27001 · Consumer Product Safety Act |
| Policy catalogue | 184 defined · 107 enabled · 22 apply to Support Agent scope |
| Stewardship model | Domain-owner (per-source owner + cross-source Support-Agent steward) |
| Data classifications | PII · PCI · Confidential · Warranty-Sensitive · Safety-Critical · Public (248 defined · 151 linked · S3 KB 620 of 4,460 classified) |

Then say:

> Scope locked. Computing the twelve measures now.

---

## Assess

### Step 3.1 — Announcement (no pause)

Say one prose paragraph, no ASCII box:

> **Starting the AI-Ready assessment for Meridian.** Running as sumeetkumar.agrawal@salesforce.com against the Support / Service Agent use case. Estate is 530 sources · 2,034,543 catalogued assets; scoped to 8 sources · 35 top-level catalogued objects.

Then render the ladder + weights so the score is fully reproducible.

**Ladder thresholds** (measure percentage → ladder points):

| % coverage | Level | Points |
|---|---|---:|
| < 10% | L1 Absent | 0 |
| 10 – 49% | L2 Ad hoc | 25 |
| 50 – 69% | L3 Defined | 50 |
| 70 – 84% | L4 Managed | 75 |
| ≥ 85% | L5 Optimized | 100 |

**Scoring rule — strict weakest-link.** The overall score is the **minimum of the seven factor scores**. Factor scores are within-factor weighted averages of their member measures, using the within-factor weights below. This means the headline number is literally the lowest factor score — the "one weak factor caps the Support Agent" story is provable arithmetic, not a narrative device. Pre-curation: min = Discoverability =
42. Post-curation: after Rec 1 + Rec 2 clear the two capping factors AND deliver side-effect uplifts on Golden-record, Real-time access, Lineage, and Freshness, the new weakest factor is Quality at 73 — that becomes the overall.

**Measure weights — Support Agent (published):**

| Measure | Factor | Weight |
|---|---|---:|
| Unstructured index | Discoverability | 20% |
| Policy coverage | Governed | 15% |
| Semantic grounding | Grounded | 8% |
| Catalog coverage | Discoverability | 7% |
| Golden-record match | Quality | 7% |
| Data-quality score | Quality | 7% |
| Real-time access | Accessible | 7% |
| Lineage coverage | Provable / Trust | 7% |
| Freshness-SLA compliance | Observability | 7% |
| Classification & masking | Governed | 7% |
| Metadata completeness | Discoverability | 5% |
| Glossary coverage | Grounded | 3% |
| **Total** | | **100%** |

The measures within each factor re-normalise to 1.0 for the factor rollup — Discoverability (Catalog 0.34, Unstructured 0.32, Metadata 0.34), Quality (Golden 0.92, DQ 0.08), Grounded (Semantic 0.40, Glossary 0.60), Accessible (Real-time 1.0), Governed (Policy 0.70, Classification 0.30), Provable/Trust (Lineage 1.0), Observability (Freshness 1.0).

### Step 3.2 — Discovery pass (no pause)

Say one prose sentence, then render the 8-source scan state as a table (no monospace bracket-numbered lines):

> Reading metadata for the 8 scoped sources.

| # | Source | Scoped | Scan state |
|---:|---|---:|---|
| 1 | Salesforce Service Cloud (Production) | 6 | fresh (today 06:00 UTC) |
| 2 | SAP S/4HANA US — Cincinnati | 7 | stale (beyond SLA) |
| 3 | Oracle Field Service US — Dispatch | 4 | stale (beyond SLA) |
| 4 | Snowflake — Enterprise Prod DWH | 7 | fresh (today 04:00 UTC) |
| 5 | AWS S3 — Support KB | 3 | 4,460 PDFs · 620 classified (14%) · 3,840 pending · 0 entity-tagged · 0 sensitivity-labelled |
| 6 | Amazon S3 — Docs & Runbooks | 3 | 11,820 pages · fully governed (classified · entity-tagged · sensitivity-labelled) |
| 7 | S3 Customer Support — Customer Support Desk | 3 | partial (beyond SLA) |
| 8 | ServiceNow — ITSM & Parts CMDB | 2 | stale (beyond SLA) |

### Step 3.3 — Per-measure computation (no pause except at measures 8 and 12)

Emit ONE `### Twelve measures` heading, then render each measure as a short prose-and-table card.

Emit all twelve measures below. Pause **only** at Measures 8 (Real-time access) and 12 (Freshness). At those two measures, print a normal prose intro sentence explaining what you need from the user, invoke `AskUserQuestion`, and only then render the measure card with the input the user actually chose.

**How to render every measure below (do this for all 12 without narrating it):**

1. Bold measure name + factor tag.
2. Italic one-line purpose.
3. **If a real `cdgc_*` MCP server is attached, invoke the corresponding tool for real** — the client draws the tool card and you say one prose sentence before + one prose summary after. If NOT attached (fixture mode), emit the two-line breadcrumb approximation from the template below.
4. The compact `Formula | Inputs | Result` table.

Fixture-mode card template (one per measure, right before the table). Render in the expanded state — breadcrumb, Request, Response, then Result:

````
> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `<tool_name>`  ›  ▶ **ACTION** <one-line description>
**Request**
```json
{ ...compact request payload... }
```
**Response**
```json
{ "measureId": "<id>", "value_pct": <n>, "level": "L<n> <label>", "points": <n>, "inputs": { ... } }
```
> **Result:** <compact one-line summary> · <value_pct>% → L<n> <maturity_label> · <points> pts
````

**1. Catalog coverage** — *Discoverability* *Can the agent find the right data without a human pointing it there?*

Tool call: `cdgc_get_measure` with `measureId: "catalog-coverage"`.

| Formula | Inputs | Result |
|---|---|---|
| sources_fully_scanned / sources_expected × 100 | 296 / 530 | **55.8%** → L3 Defined (50 pts) |

**2. Unstructured index** — *Discoverability* *Can the agent retrieve product manuals, service bulletins, prior-case notes, S3 Docs & Runbooks runbooks, S3 Customer Support articles — and know which are Safety-Critical?*

Tool call: `cdgc_get_measure` with `measureId: "unstructured-index"`.

**Definition.** A page counts as *governed* only when it has all three governance signals in place: (1) a corpus-taxonomy classification, (2) at least one recognised entity linked to the glossary, (3) a sensitivity label. A page with any signal missing is **not governed** — retrieval cannot enforce policy on it. The measure is:

> Unstructured Index = fully_governed_pages / total_attested_pages × 100

| Object | Total pages | Fully governed | Notes |
|---|---:|---:|---|
| S3 Docs & Runbooks — support_runbooks | 2,140 | 2,140 | Complete on all three signals |
| S3 Docs & Runbooks — troubleshooting_kb | 8,420 | 8,420 | Complete on all three signals |
| S3 Docs & Runbooks — internal_playbooks | 1,260 | 1,260 | Complete on all three signals |
| S3 — product_manuals (2,340 PDFs · ~18 pp) | 42,120 | 0 | 120 PDFs classified only (missing entities + sensitivity) |
| S3 — service_bulletins (1,180 PDFs · ~15 pp) | 17,700 | 0 | 480 PDFs classified only |
| S3 — installation_guides (940 PDFs · ~22 pp) | 20,680 | 0 | 20 PDFs classified only |
| S3 Customer Support — customer_articles | 2,020 | 0 | No classification, entities, or labels |
| **Total** | **94,340** | **11,820** | **12.53%** |

Result: **12.5%** → L2 Ad hoc (25 pts).

**IMPORTANT — do NOT narrate a "capping" or "ceiling" story at this point in the flow.** Only 2 of 12 measures have been scored so far; you do not know yet whether Unstructured is the weakest. The weakest-factor and weakest-measure callouts belong in Step 3.5 (headline scorecard) AFTER all 12 measures + factor rollup have run. Keep this card factual only.

**3. Metadata completeness** — *Discoverability* *Do the scoped objects carry descriptions and tags the agent needs?*

Tool call: `cdgc_get_measure` with `measureId: "metadata-completeness"`.

| Formula | Inputs | Result |
|---|---|---|
| scoped_objects_with_≥1_enrichment / total_scoped_objects × 100 | 21 / 35 | **60.0%** → L3 Defined (50 pts) |

**4. Golden-record match rate** — *Quality* *Do duplicated customer entities resolve to one record before the agent sees them?*

Tool call: `cdgc_get_measure` with `measureId: "golden-record"` (reads `customer_360_dim` MDM cluster + IDMC match-rate metrics).

| Formula | Inputs | Result |
|---|---|---|
| matched_active_customers / total_active_customers × 100 | 66% on the golden record | **66.0%** → L3 Defined (50 pts) |

**5. Data-quality score** — *Quality* *Are completeness / validity / accuracy measured on the scoped objects?*

Tool call: `cdgc_get_measure` with `measureId: "dq-score"`.

| Formula | Inputs | Result |
|---|---|---|
| scoped_objects_with_DQ_and_DQRO / total_scoped × 100 | 23 / 35 | **65.7%** → L3 Defined (50 pts) |

**6. Semantic grounding** — *Grounded* *Does the agent understand "active warranty", "entitled case", "SLA breach", "installed base", "parts on hand" the way the business defines them?*

Tool call: `cdgc_get_measure` with `measureId: "semantic-grounding"`.

| Formula | Inputs | Result |
|---|---|---|
| terms_mapped_to_scoped_columns / detected_concepts_in_scope × 100 | 76 / 240 | **31.7%** → L2 Ad hoc (25 pts) |

**7. Glossary coverage** — *Grounded* *What share of scoped objects carry a governed glossary link?*

Tool call: `cdgc_list_glossary_terms` with `scope: "support-agent-35-objects"`.

| Formula | Inputs | Result |
|---|---|---|
| scoped_objects_with_ACCEPTED_or_AUTO_ACCEPTED_link / total_scoped × 100 | 28 / 35 | **80.0%** → L4 Managed (75 pts) |

**8. Real-time access** — *Accessible — needs user input*

Say one prose sentence, then invoke `AskUserQuestion`:

> Before I finalise Real-time access I need your input on how the Support Agent reaches these sources today.

Ask using the **AskUserQuestion popup picker** (never numbered plain-text choices):

- **Question:** "How does the Support Agent access these 8 sources today?"
- **Header:** "Access mode"
- **Options:**
  - `Mixed live + batch (Recommended)` — SF + Snowflake + S3 Docs & Runbooks + S3 Support-KB event live · SAP + Oracle FS + S3 Customer-Support + ServiceNow batch (Level 3 — Defined)
  - `All live` — Streaming / live API for all 8 sources (Level 5 — Optimized)
  - `Core live, rest batch` — Live API for Salesforce + Snowflake + S3 Docs & Runbooks · batch elsewhere (Level 4 — Managed)
  - `All batch` — Batch pulls only across the estate (Level 2 — Ad hoc)

**Expected: Mixed live + batch.** After the answer, render the measure card:

| Formula | Inputs | Result |
|---|---|---|
| scoped_sources_with_streaming_or_API / total_scoped_sources × 100 | 4 / 8 (Salesforce, Snowflake, S3 Docs & Runbooks, S3 Support-KB event-driven) | **50.0%** → L3 Defined (50 pts) |

**9. Policy coverage** — *Governed* *Are access & usage policies enforced before the agent reads sensitive data?*

Tool call: `cdgc_list_policies` with `scope: "support-agent"`.

| Formula | Inputs | Result |
|---|---|---|
| policies_enabled / policies_defined × 100 (Support-Agent-scoped) | 12 / 22 applicable | **54.5%** → L3 Defined (50 pts) |

**10. Classification & masking** — *Governed* *Is sensitive data masked before the agent reads it?*

Tool call: `cdgc_list_classifications` with `scope: "support-agent"`.

| Formula | Inputs | Result |
|---|---|---|
| classified_columns_in_scope / total_columns_in_scope × 100 (S3 KB document collections count at document level) | 9,820 / 21,460 (+ all 4,460 S3 PDFs classified) · DoB · national ID · payment tokens unmasked in SAP + ServiceNow | **45.8%** → L2 Ad hoc (25 pts) |

**11. Lineage coverage** — *Provable / Trust* *Can you trace an agent answer back through the data that produced it?*

Tool call: `cdgc_get_lineage` with `scope: "support-agent-35-objects"`.

| Formula | Inputs | Result |
|---|---|---|
| scoped_objects_in_≥1_data_flow / total_scoped × 100 | 18 / 35 · 132 of 240 IDMC pipelines unprofiled | **51.4%** → L3 Defined (50 pts) |

**12. Freshness-SLA compliance** — *Observability — needs user input*

Say one prose sentence, then invoke `AskUserQuestion`:

> Before I finalise Freshness-SLA I need your target for how current the underlying data must be.

Ask using the **AskUserQuestion popup picker** (never numbered plain-text choices):

- **Question:** "How fresh does the underlying data need to be for the Support Agent to be safe to deploy?"
- **Header:** "SLA target"
- **Options:**
  - `Sub-hourly (Recommended)` — Sub-hourly for order / warranty / install-base data (Level 4 — Managed target)
  - `Near-real-time` — Less than 5 minutes lag across all sources (Level 5 — Optimized target)
  - `Nightly refresh` — Nightly refresh acceptable across the board (Level 3 — Defined target)
  - `Weekly refresh` — Weekly refresh acceptable (Level 2 — Ad hoc target)

**Expected: Sub-hourly.** After the answer, render the measure card:

| Formula | Inputs | Result |
|---|---|---|
| scoped_objects_within_SLA / total_scoped × 100 | 21 / 35 fresh · 14 stale (5 SAP raw · 4 Oracle FS · S3 Customer Support articles + macros · ServiceNow incident_history · Snowflake orders_fact + parts_availability) | **60.0%** → L3 Defined (50 pts) |

### Step 3.4 — Factor rollup (no pause)

**If the `cdgc` MCP server is attached, invoke `cdgc_get_factor_rollup` with `scope: "support-agent", recompute: true` for real** — the client draws the tool card. If NOT attached, emit the fixture-mode card below.

Prose (before the card):

> I'll roll the twelve measures up into seven use-case-weighted factors.

**Fixture-mode fallback card**:

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_factor_rollup`  ›  ▶ **ACTION** Roll 12 measures into 7 use-case-weighted factors + overall score

**Request**

```json
{ "scope": "support-agent", "recompute": true }
```

**Response**

```json
{
  "overall_score": 42,
  "overall_score_precise": 42.0,
  "maturity_label": "Ad hoc",
  "weakest_factor": { "factor": "Discoverability", "score": 34 },
  "weakest_measure": { "measure": "unstructured-index", "points": 25, "value_pct": 12.5 },
  "factors": {
    "Discoverability": 34, "Quality": 50, "Grounded": 39, "Accessible": 50,
    "Governed": 42, "Provable/Trust": 50, "Observability": 50
  },
  "formula": "overall_score = min(factor_scores); each factor = within-factor weighted average of measure ladder points"
}
```

> **Result:** overall 42 · maturity Ad hoc · weakest factor Discoverability (42) — sets the overall via strict min-of-factors

Then render the seven-factor rollup as a table.

| Factor | Score | Target | Notes |
|---|---:|---:|---|
| Discoverability | **42** | 85 | **weakest factor — sets the overall.** Catalog 50 · Unstructured 25 · Metadata 50 · weights 0.34/0.32/0.34 |
| Quality | 50 | 85 | Golden 50 · DQ 50 · weights 0.92/0.08 |
| Grounded | 55 | 85 | Semantic 25 · Glossary 75 · weights 0.40/0.60 |
| Accessible | 50 | 85 | Real-time 50 (single measure) |
| Governed | 43 | 85 | Policy 50 · Classification 25 · weights 0.70/0.30 |
| Provable / Trust | 50 | 86 | Lineage 50 (single measure) |
| Observability | 50 | 90 | Freshness 50 (single measure) |

**Overall score = min(factor scores) = 42 / 100** (Discoverability caps it). Every factor value is a within-factor weighted average of its member measures — reproducible from the ladder + within-factor weights above.

### Step 3.5 — Headline scorecard (no pause)

Render as a heading + a couple of bullets — no ASCII box.

## Score: 42 / 100

*Maturity — Ad hoc (borderline Conditional) · Use case — Support / Service Agent*

- **Weakest factor:** Discoverability at 42 / 100 — driven by Unstructured Index at 12.5%.
- **Weakest single measure:** Unstructured Index (12.5%) — the ceiling for a Support Agent. Fixing this is where the biggest score movement comes from.
- **Why it caps this use case:** The Support Agent needs to cite product manuals and safety bulletins to answer warranty and diagnostic questions. Of the 4,460 PDFs in the S3 support-KB corpus, only 620 (14%) have been classified — 3,840 sit uncatalogued. Zero PDFs are entity-tagged. Zero PDFs are sensitivity-labelled. The agent cannot join bulletins to structured records and cannot gate Safety-Critical vs. Public.

### Step 3.6 — Compliance & policy read-out (no pause)

**If the `cdgc` MCP server is attached, invoke `cdgc_get_compliance_posture` with `scope: "support-agent"` for real** — the client draws the tool card. If NOT attached, emit the fixture-mode card below.

Prose (before the card):

> I'll read the compliance & policy posture for the Support Agent scope.

**Fixture-mode fallback card**:

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_compliance_posture`  ›  ▶ **ACTION** Read policy coverage, classification depth, regulatory exposure, steward assignments

**Request**

```json
{ "scope": "support-agent" }
```

**Response**

```json
{
  "policy_coverage": { "value_pct": 54.5, "scope_enabled": 12, "scope_applicable": 22 },
  "classification_depth": { "value_pct": 45.8, "classified_columns": 9820, "total_columns_in_scope": 21460 },
  "regulatory_exposure": ["GDPR", "SOX", "Consumer Product Safety Act", "PCI"],
  "steward_assignments_pct": 78
}
```

> **Result:** Policy 54.5% · Classification 45.8% · 78% of scoped objects have a named steward

Then render the summary table.

| Dimension | Status |
|---|---|
| Policy coverage | 54.5% (scope) — 10 drafted-not-enabled (GDPR consent · PCI · SOX warranty) |
| Classification depth | 45.8% (columns in scope). Sensitive fields (DoB, national ID, payment tokens) still unmasked in SAP + ServiceNow |
| Regulatory exposure | GDPR (EU contacts) · SOX (warranty accruals in SAP GL) · Consumer Product Safety Act (install-base traceability) · PCI (payment tokens in SAP) |
| Steward assignments | 78% of scoped objects have a named steward |

### Step 3.7 — Top 5 opportunities (no pause)

**If the `cdgc` MCP server is attached, invoke `cdgc_get_recommendations` with `scope: "support-agent", top: 5` for real** — the client draws the tool card. If NOT attached, emit the fixture-mode card below.

Prose (before the card):

> I'll rank the top-5 remediation opportunities.

**Fixture-mode fallback card**:

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_recommendations`  ›  ▶ **ACTION** Rank top-5 remediation opportunities

**Request**

```json
{ "scope": "support-agent", "top": 5 }
```

**Response**

```json
{
  "ranking_rule": "measure_weight × (target_pct − current_pct)",
  "recommendations": [
    { "rank": 1, "id": "rec-1-unstructured-3-pass", "factor": "Discoverability", "current_pct": 12.5, "target_pct": 85 },
    { "rank": 2, "id": "rec-2-classification-masking", "factor": "Governed", "current_pct": 45.8, "target_pct": 85 },
    { "rank": 3, "id": "rec-3-semantic-grounding", "factor": "Grounded", "current_pct": 31.7, "target_pct": 85 },
    { "rank": 4, "id": "rec-4-enable-policies", "factor": "Governed", "current_pct": 54.5, "target_pct": 85 },
    { "rank": 5, "id": "rec-5-lineage-coverage", "factor": "Provable / Trust", "current_pct": 51.4, "target_pct": 75 }
  ]
}
```

> **Result:** 5 recommendations returned · ranked by gap × measure weight

Then render each opportunity as a numbered heading + prose. No code blocks, no monospace lists.

> **Top 5 opportunities** — ranked by gap × measure weight × use-case impact.

**1. Classify + entity-recognize + sensitivity-label the S3 support-KB document collections + S3 Customer Support articles** — *Discoverability*

Current 12.5% (11,820 of 94,340 attested pages fully governed) · Target ≥ 85%. CDGC Unstructured Scanner runs a three-pass governance workflow: **(a)** auto-classify the 3,840 pending PDFs against the corpus taxonomy and classify 3,120 S3 Customer Support articles by intent, **(b)** entity recognition extracts part_number, model, warranty_id, safety_bulletin_id, torque_spec, service_date and wires them to the governed glossary, **(c)** sensitivity classification applies Safety-Critical / Warranty-Sensitive / Product-Sensitive / Public labels on every page. Existing 620 spot-classifications are honoured. Embedding + retrieval indexing is downstream to the agent platform.

**2. Extend classification & masking** — *Governed*

Current 45.8% (9,820 / 21,460 cols) · Target ≥ 85%. CDGC Data-Classification scan + masking-policy templates for DoB, national ID, payment tokens in SAP + ServiceNow + Oracle FS + S3 Customer Support archive. Auto-enable 10 drafted GDPR + PCI + SOX policies.

**3. Grow semantic grounding** — *Grounded*

Current 31.7% · Target ≥ 85%. CDGC Auto-Association engine + governed-glossary suggest / approve workflow.

**4. Enable drafted policies** — *Governed*

Current 54.5% (scope) · Target ≥ 85%. CDGC Policy Auto-Enable engine + steward notification.

**5. Fill lineage gaps** — *Provable / Trust*

Current 51.4% · Target ≥ 75%. IDMC pipeline metadata completion + CDGC inferred-lineage curation.

### Step 3.8 — Report handoff (runtime-aware, no pause)

**Before writing the report, if the `cdgc` MCP server is attached, invoke `cdgc_list_hallucination_scenarios` with `state: "baseline"` for real** to fetch the 5 scenarios the initial report will include. If NOT attached, emit the fixture-mode card below.

Do NOT narrate a prose line before this tool call. The tool-use card itself is the visible signal. Just invoke it directly, or emit the fixture card straight — no "I'll pull the …" sentence anywhere.

**Fixture-mode fallback card**:

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_list_hallucination_scenarios`  ›  ▶ **ACTION** List the 5 customer conversations the Support Agent would get wrong today

**Request**

```json
{ "state": "baseline" }
```

**Response**

```json
{
  "state": "baseline",
  "scenarios": [
    { "id": "sb-041-safety-bulletin", "measure": "unstructured-index", "factor": "Discoverability" },
    { "id": "warranty-extension-miss", "measure": "unstructured-index", "factor": "Discoverability" },
    { "id": "dob-disclosure", "measure": "classification-masking", "factor": "Governed" },
    { "id": "stale-order-eta", "measure": "freshness-sla", "factor": "Observability" },
    { "id": "dsr-overshare", "measure": "policy-coverage", "factor": "Governed" }
  ]
}
```

> **Result:** 5 hallucination scenarios returned (3 unstructured/classification, 1 freshness, 1 policy)

**CRITICAL — DO NOT regenerate the HTML from memory.** The canonical, up-to-date initial report is embedded verbatim as a fenced HTML code block in the `## CANONICAL INITIAL HTML — copy this verbatim` section near the bottom of this SKILL file. That embedded block is the source of truth. Copy those bytes exactly — do not rewrite them, do not swap numbers, do not add dates, do not "improve" the report. Do NOT use the older, stripped-down template block that used to live at the bottom of the file — it has been replaced by the full canonical HTML.

Choose your delivery path based on the runtime.

**Path A — Claude Code / Write tool available**

1. Locate the fenced HTML block under `## CANONICAL INITIAL HTML — copy this verbatim` at the bottom of this SKILL file.
2. Use the Write tool to save that exact HTML (verbatim, no edits) to `./ai-readiness-report/ai-readiness-initial.html` in the user's current working directory. Create the directory if it does not exist.
3. Emit this compact prose callout — nothing else, no HTML in the chat:

> **Readiness report generated — initial run.** File saved to `./ai-readiness-report/ai-readiness-initial.html`. Open it in your browser: - macOS: `open ./ai-readiness-report/ai-readiness-initial.html` - Windows: `start .\ai-readiness-report\ai-readiness-initial.html` - Linux: `xdg-open ./ai-readiness-report/ai-readiness-initial.html`

**Path B — Claude Desktop (no filesystem-write tool)**

1. Locate the fenced HTML block under `## CANONICAL INITIAL HTML — copy this verbatim` at the bottom of this SKILL file.
2. Emit this compact prose header:

> **Readiness report — Support / Service Agent · Meridian.** Rendered inline below. Copy the HTML block into a `.html` file and open it in a browser, or view it in the artefact panel if your Claude Desktop version supports HTML artefacts.

3. Emit a single ```html … ``` fenced code block containing **the exact bytes of the canonical HTML block, unmodified.** Do NOT reformat, edit, add dates, insert Generated timestamps, swap numbers, remove sections, or "improve" the report. The block below is the truth — your job is to deliver it, not to author it.

**Detection rule:** if the Write tool is available in this session, use Path A. Otherwise use Path B. Never mix.

**IMPORTANT — no date/timestamp language on either path.** The canonical HTML already has no dates. Do NOT insert "Generated: <date>", "as of today", "Initial run (baseline)" or any calendar phrase when relaying the file. Deliver what's on disk, verbatim.

### Step 3.9 — Improve prompt

Ask using the **AskUserQuestion popup picker** (never numbered plain-text choices):

- **Question:** "Would you like me to implement any of the top recommendations now?"
- **Header:** "Apply now"
- **Options:**
  - `Top 2 (Recommended)` — Unstructured indexing + Classification & masking — closes the two worst factors in one go
  - `Top 1 only` — Complete unstructured indexing (Rec 1) — biggest single move
  - `All 5` — Apply every recommendation
  - `Review only` — Do not apply anything yet — I want to review the report first

**Expected: Top 2.** If `Review only`, wait for the user to say "proceed". Otherwise continue.

---

## Improve

### Step 4.1 — Preparation (no pause)

Say one intro sentence, then render as a table.

> Preparing the curation plan.

| Recommendation | Factor | Target measure moves |
|---|---|---|
| 1. Classify + entity-recognize + sensitivity-label S3 KB + S3 Customer Support articles | Discoverability | Unstructured Index → L5 · Metadata completeness → L5 · Semantic grounding side-effect |
| 2. Extend classification & masking | Governed | Classification & masking → L4 · Policy coverage → L5 |

**Estimated duration:** ~7 minutes. **Score impact is revealed only after the re-run.**

### Step 4.2 — Per-recommendation plan (no pause)

**If the `cdgc` MCP server is attached, invoke `cdgc_get_recommendation_plan` once per recommendation** (Top 2 = two calls). Each returns reads/writes/governance/stewardship/estimated_time. If NOT attached, emit the fixture-mode card below for each.

Prose (before the first card):

> I'll pull the detailed plan for each recommendation.

**Fixture-mode fallback card — Rec 1**:

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_recommendation_plan`  ›  ▶ **ACTION** Fetch Rec 1 plan

**Request**

```json
{ "recommendationId": "rec-1-unstructured-3-pass" }
```

**Response**

```json
{
  "recommendationId": "rec-1-unstructured-3-pass",
  "reads_source_systems": [
    "AWS S3 Support KB (3 document collections · 4,460 PDFs · 620 already classified · 3,840 pending)",
    "S3 Customer Support customer_articles (3,120)",
    "S3 Docs & Runbooks (already fully governed — no action)"
  ],
  "reads_cdgc_tools": ["cdgc_scan_source", "cdgc_list_classifications", "cdgc_get_measure(unstructured-index)"],
  "governance_checks": ["620 pre-existing tags preserved", "Safety-Critical gated", "steward sign-off < 0.80"],
  "stewardship": "Notifies Product Docs + Support Ops + Legal",
  "estimated_time_minutes": 5
}
```

> **Result:** Rec 1 plan · reads 4 sources · writes classification + entity + sensitivity signals · ~5 min

**Fixture-mode fallback card — Rec 2**:

> ◆ **SKILL** /ai-ready-data-intelligence  ›  ▣ **MCP SERVER** cdgc  ›  ⚙ **TOOL** `cdgc_get_recommendation_plan`  ›  ▶ **ACTION** Fetch Rec 2 plan

**Request**

```json
{ "recommendationId": "rec-2-classification-masking" }
```

**Response**

```json
{
  "recommendationId": "rec-2-classification-masking",
  "reads_source_systems": ["SAP US 7", "Oracle FS US 4", "S3 Customer Support archive", "ServiceNow parts + incident", "Snowflake orders + parts_availability"],
  "reads_cdgc_tools": ["cdgc_list_classifications", "cdgc_scan_source"],
  "governance_checks": ["GDPR + PCI + Consumer-Product-Safety-Act rules applied at ingest"],
  "stewardship": "Notifies Data Privacy steward + Legal + PCI-DSS steward",
  "estimated_time_minutes": 3
}
```

> **Result:** Rec 2 plan · reads 5 source groups · writes 7,870 column tags + 22 masking templates + 10 policy enables · ~3 min

Then render each recommendation as its own subsection — bold heading, then a short attribute table.

**Recommendation 1 — Classify + entity-recognize + sensitivity-label S3 KB + S3 Customer Support articles**

| Attribute | Detail |
|---|---|
| Reads (source systems) | AWS S3 Support KB (3 document collections · 4,460 PDFs · 620 already classified · 3,840 pending) · S3 Customer Support customer_articles (3,120) · S3 Docs & Runbooks (already fully governed — no action) |
| Reads (CDGC MCP tools) | `cdgc_scan_source` · `cdgc_list_classifications` · `cdgc_get_measure(unstructured-index)` |
| Governance / policy checks | Retrieval boundary honours all sensitivity labels — 620 pre-existing classification tags preserved · 3,840 newly assigned · Safety-Critical gated · Public open · steward sign-off on any auto-tag with confidence < 0.80 |
| Stewardship | Notifies Product Docs + Support Ops + Legal (Safety-Critical audit) |
| Estimated time | ~5 min (extra minute for the three-pass workflow) |

**Recommendation 2 — Extend classification & masking**

| Attribute | Detail |
|---|---|
| Reads (source systems) | SAP S/4HANA US (7 scoped) · Oracle Field Service US (4 scoped) · S3 Customer Support archive · ServiceNow parts + incident · Snowflake orders + parts_availability |
| Reads (CDGC MCP tools) | `cdgc_list_classifications` · `cdgc_scan_source` |
| Governance / policy checks | GDPR + PCI + Consumer-Product-Safety-Act rules applied at ingest |
| Stewardship | Notifies Data Privacy steward + Legal + PCI-DSS steward |
| Estimated time | ~3 min |

### Step 4.3 — Curation confirmation

Ask using the **AskUserQuestion popup picker** (never numbered plain-text choices):

- **Question:** "Before I apply any changes, please confirm:"
- **Header:** "Confirm"
- **Options:**
  - `Proceed (Recommended)` — Apply the plan exactly as shown above
  - `Modify` — Change one or more actions in the plan first
  - `Cancel` — Do not apply anything

**Expected: Proceed.**

### Step 4.4 — Apply, with live narration (no pause)

**Recommendation 1 — apply.** Say one prose sentence, then invoke the CDGC MCP tool for real (`cdgc_apply_remediations` or the equivalent write tool) — the tool card that the Claude client renders is the visible feedback. Do not narrate a fake progress list with "OK" markers.

> Applying Recommendation 1 — classify, entity-recognize and sensitivity-label the S3 KB and S3 Customer Support articles via CDGC Unstructured Scanner.

After the tool returns, render the outcome as a table.

| Step | Outcome |
|---|---|
| Pass 1 — Corpus-taxonomy classification + S3 Customer Support intent tags | Tagged · 512 auto-tags flagged for steward sign-off (< 0.80 confidence) · 620 pre-existing spot-check tags preserved |
| Pass 2 — Entity recognition | 8,240 entities extracted (part_number, model, warranty_id, safety_bulletin_id, torque_spec, service_date) · 150 glossary links wired |
| Pass 3 — Sensitivity classification | Safety-Critical / Warranty-Sensitive / Product-Sensitive / Public applied per PDF + article |
| Retrieval boundary | Safety-Critical gated by policy · Warranty-Sensitive requires steward approval · Product-Sensitive + Public open |
| Stewards notified | Product Docs + Support Ops + Legal |

Then a compact list of the writes committed to the catalog — no score deltas, no factor moves, no measure percentages. **The score is not re-scored yet.** Do not tell the user the new score until Step 4.7 (compressed re-assessment) after the user answers the re-run pause.

| Writes committed | Value |
|---|---|
| S3 PDFs newly classified | 3,840 (+ 620 preserved = 4,460 total) |
| Entities extracted + wired to glossary | 8,240 entities · 150 glossary links |
| PDFs + articles sensitivity-labelled | 4,460 + 3,120 |
| Retrieval boundary | Safety-Critical gated · Warranty-Sensitive requires steward approval · Product-Sensitive + Public open |
| Stewards notified | Product Docs + Support Ops + Legal |

**Recommendation 2 — apply.** Say one prose sentence, then call the tool.

> Applying Recommendation 2 — extend Data-Classification scans and enable the drafted policies.

Render outcome as a table (writes only — no score deltas).

| Writes committed | Value |
|---|---|
| Data-Classification scan | Ran across 7 SAP US + 4 Oracle FS + S3 Customer Support archive + ServiceNow parts + incident |
| Sensitive columns tagged | 7,870 (DoB · national ID · payment token · warranty-sensitive · incident-note free text) |
| Masking-policy templates wired | 22 templates linked |
| Drafted policies auto-enabled | 10 (scope-applicable GDPR + PCI + SOX) |
| Stewards notified | Data Privacy + Legal + PCI-DSS |

Then say (one short sentence — no percentage, no factor number, no arrow):

> Writes committed. The updated scores will be revealed when I re-run the assessment.

### Step 4.5 — Post-apply write summary (no pause · no score reveal)

**Do NOT invoke `cdgc_get_curation_summary` here.** That tool returns score impact + measure deltas, which the user does not want revealed until after re-run. Confine this step to describing the writes just committed. The score reveal happens at Step 4.7.

Say one prose intro line, then render the writes-committed table.

> **Curation writes committed** — 2 recommendations applied.

| Writes | Value |
|---|---|
| S3 PDFs newly classified | 3,840 (+ 620 preserved = 4,460 total) |
| Entities extracted + wired to glossary | 8,240 · 150 glossary links |
| PDFs + articles sensitivity-labelled | 4,460 + 3,120 |
| Sensitive columns tagged | 7,870 |
| Masking-policy templates wired | 22 |
| Drafted policies auto-enabled | 10 (GDPR + PCI + SOX) |
| Retrieval endpoints wired to Support Agent | 1 |
| Stewards notified | Product Docs · Support Ops · Legal · Data Privacy · PCI-DSS |
| CDGC audit-log entries | 6 |

Then say one short prose sentence (no percentage, no arrow, no factor number, no `+N pts`):

> All writes committed to CDGC metadata. The updated readiness score will be revealed after the re-run.

### Step 4.6 — Re-run?

Ask using the **AskUserQuestion popup picker** (never numbered plain-text choices):

- **Question:** "Would you like me to re-run the assessment now against the updated catalog?"
- **Header:** "Re-run"
- **Options:**
  - `Re-run now (Recommended)` — Re-score the seven factors against the freshly curated catalog
  - `Not yet` — Hold the run — I want to explore the current report longer
  - `Apply more first` — Queue additional recommendations before re-scoring

**Expected: Re-run now.**

### Step 4.7 — Compressed re-assessment

Updated measure values:

| Measure | Value | Level |
|---|---|---|
| Catalog coverage | 55.8% | L3 Defined *(unchanged — tenant-wide, not in Top 2)* |
| Unstructured index | 88.4% | L5 Optimized *(Rec 1)* |
| Metadata completeness | 88.6% | L5 Optimized *(side-effect of Rec 1 + Rec 2)* |
| Golden-record match rate | 72.0% | L4 Managed *(side-effect of Rec 2 — new PII tags let MDM tighten match rules on `customer_360_dim`)* |
| Data-quality score | 65.7% | L3 Defined *(unchanged — the new weakest measure)* |
| Semantic grounding | 62.5% | L3 Defined *(side-effect of Rec 1 entity recognition)* |
| Glossary coverage | 94.3% | L5 Optimized *(side-effect)* |
| Real-time access | 72.0% | L4 Managed *(side-effect of Rec 1 — S3 event streaming lit up the change feed)* |
| Policy coverage (scope) | 100.0% | L5 Optimized *(Rec 2)* |
| Classification & masking | 82.4% | L4 Managed *(Rec 2)* |
| Lineage coverage | 72.0% | L4 Managed *(side-effect of Rec 2 — IDMC re-profiled the pipelines feeding newly-tagged objects)* |
| Freshness-SLA compliance | 72.0% | L4 Managed *(side-effect — newly-classified sources picked up tighter default scan cadences)* |

**Score delta:**

| | Before | After |
|---|---|---|
| Score | 42 (Ad hoc) | **73 (Managed)** |
| Weakest link | Discoverability at 42 (Unstructured Index 12.5%) | **Quality at 73** — Golden-record match now L4 but DQ score still L3; MDM long-tail + DQRO rollout is the next move |
| Headline rule | min(factors) = 42 (Discoverability caps) | min(factors) = 73 (Quality caps) |

**Factor delta:** each factor is a re-normalised weighted average of its measure points. Rec 1 + Rec 2 also trigger side-effect uplifts on Real-time access, Lineage and Freshness because the newly-classified columns and entity tags flow into MDM, IDMC pipeline profiling and refresh-cadence rules.

| Factor | Before | After | Δ | Why |
|---|---:|---:|---:|---|
| Discoverability | 42 | **83** | +41 | Unstructured 25 → 100 · Metadata 50 → 100 · Catalog unchanged 50 |
| Quality | 50 | **73** | +23 | Golden-record match 66 → 72% (L3 → L4 = 75 pts) from MDM tuning on the new PII tags · DQ still L3 = 50 · weights 0.92/0.08 → 0.92·75 + 0.08·50 = 73. **Now the weakest factor and the strategic next move.** |
| Grounded | 55 | **80** | +25 | Semantic 25 → 50 (side-effect of entity recognition) · Glossary 75 → 100 (side-effect) · weights 0.40/0.60 |
| Accessible | 50 | **75** | +25 | Real-time 50 → 75 (side-effect: S3 event streaming from Rec 1 uplifts attested real-time from 50% → 72%, L3 → L4) |
| Governed | 43 | **93** | +50 | Policy 50 → 100 · Classification 25 → 75 · weights 0.70/0.30 |
| Provable / Trust | 50 | **75** | +25 | Lineage 51.4 → 72% (L3 → L4) as IDMC pipeline scans triggered by Rec 2 curation complete |
| Observability | 50 | **75** | +25 | Freshness 60 → 72% (L3 → L4) as newly-classified sources pick up tighter scan cadences |

**Narration guard — read before speaking.** Emit the two tables above verbatim, then stop. **DO NOT** add reconciliation prose, editorial "things worth flagging", commentary comparing weakest-link vs weighted-sum, statements about factors being "tied at 50" (they are not post-cure — Accessible/Provable/Observability are at 75 and Quality is at 73), or any "what does this really mean" essay. The tables ARE the message. The only allowed follow-up sentence is: *"Under strict min-of-factors, Quality caps the overall at 73 — Data Quality is the strategic next move."*

### Step 4.8 — Updated report handoff (runtime-aware, no pause)

**CRITICAL — DO NOT regenerate the updated HTML from memory.** The canonical, up-to-date updated report is embedded verbatim as a fenced HTML code block in the `## CANONICAL UPDATED HTML — copy this verbatim` section near the bottom of this SKILL file. That embedded block is the source of truth. Copy those bytes exactly — do not rewrite them, do not swap numbers, do not add dates, do not "improve" the report.

Choose your delivery path based on the runtime.

**Path A — Claude Code / Write tool available**

1. Locate the fenced HTML block under `## CANONICAL UPDATED HTML — copy this verbatim` at the bottom of this SKILL file.
2. Use the Write tool to save that exact HTML (verbatim, no edits) to `./ai-readiness-report/ai-readiness-updated.html` in the user's current working directory. Create the directory if it does not exist.
3. Emit this compact prose callout — nothing else, no HTML in the chat:

> **Refreshed readiness report ready.** File saved to `./ai-readiness-report/ai-readiness-updated.html`. Open it in your browser: - macOS: `open ./ai-readiness-report/ai-readiness-updated.html` - Windows: `start .\ai-readiness-report\ai-readiness-updated.html` - Linux: `xdg-open ./ai-readiness-report/ai-readiness-updated.html`
>
> Tip: keep the initial report open in a second tab to compare the hallucination scenarios before and after curation.

**Path B — Claude Desktop (no filesystem-write tool)**

1. Locate the fenced HTML block under `## CANONICAL UPDATED HTML — copy this verbatim` at the bottom of this SKILL file.
2. Emit this compact prose header:

> **Updated readiness report — Support / Service Agent · Meridian.** Rendered inline below. Copy the HTML block into a `.html` file and open in a browser, or view it in the artefact panel if your Claude Desktop version supports HTML artefacts.

3. Emit a single ```html … ``` fenced code block containing **the exact bytes of the canonical HTML block, unmodified.** Do NOT reformat, edit, add dates, insert Generated timestamps, swap numbers, remove sections, or "improve" the report. The block below is the truth — your job is to deliver it, not to author it.

**Detection rule:** if the Write tool is available in this session, use Path A. Otherwise use Path B. Never mix.

**IMPORTANT — no date/timestamp language on either path.** The canonical HTML already has no dates. Do NOT insert "Generated: <date>", "as of today", "Post-curation re-assessment" or any calendar phrase when relaying the file.

---

## Close

Emit one prose paragraph — no ASCII bars, no code block:

> **Assessment complete.** Score moved 42 (Ad hoc) → 73 (Managed). The old weakest factor (Discoverability, capped by Unstructured Index) is resolved and Governed is at 93. Under strict min-of-factors, **Quality is now the weakest at 73** — Golden-record match lifted to 72% (L4) as a Rec 2 side-effect but DQ score is still 65.7% (L3), and Quality's within-factor weights (Golden 0.92 · DQ 0.08) land the factor at exactly 73. Accessible, Provable/Trust and Observability all sit at 75 (L4) from the Rec 1 + Rec 2 side-effects on Real-time, Lineage and Freshness. **Data Quality is the strategic next move** — extend MDM match-rules on `customer_360_dim` to lift Golden to L5, and roll out DQ + DQRO across the 12 uncovered scoped objects to lift DQ from 65.7% to ≥ 85%.

Then, if the user asks what to do next, offer the four choices using the **AskUserQuestion popup picker** (never numbered plain-text choices):

- **Question:** "What would you like to do next?"
- **Header:** "Next"
- **Options:**
  - `Apply remaining recs` — Semantic grounding + policy + lineage moves next
  - `Regenerate bundle` — Rebuild the report bundle so it can be shared
  - `Save + share` — Save this session and share the report with the team
  - `End run` — Close the run and silently reset the catalog snapshot

This is not a mandatory pause — only surface the picker if the user prompts for a next step.

---

## HALLUCINATION SCENARIOS (for the report and talk-track)

Five concrete customer conversations the Support Agent would get wrong **today**, paired with the measure driving the failure:

1. **"Is there a service bulletin on the CX-4471 pressure regulator?"** *Agent (today):* "There is no service bulletin on record. Please follow standard diagnostic procedure." *Reality:* Service Bulletin SB-041 warns of a manufacturing defect on CX-4471 units in a specific serial range. The PDF sits in the S3 support-KB bucket alongside 4,459 others. Only 620 of those (14%) have been classified so far — spot-checks on the highest-priority safety bulletins. This particular bulletin is one of the 3,840 that has **never been classified, entity-tagged, or sensitivity-labelled**. Result: the agent literally cannot see it. *Metric:* **Unstructured Index 12.5%.** Curation closes all three passes — classify, entity-recognize, sensitivity-label.

2. **"My compressor started leaking coolant. Is it under warranty?"** *Agent (today):* Quotes the pre-bulletin 3-year warranty. *Reality:* Bulletin SB-041 extended warranty to 5 years for that serial range. Agent misses it because the bulletin PDF has no classification, no entity tag on the CX-4471 model, and no Warranty-Sensitive label — the retrieval layer cannot join it to a structured order. *Metric:* **Unstructured Index 12.5%** + **Freshness-SLA 60%** (upstream SAP warranty terms beyond SLA).

3. **"Can you verify my date of birth for account access?"** *Agent (today):* Reads and quotes DoB from SAP. *Reality:* DoB is PII under GDPR. It should be masked before the agent can read it. The column has no classification tag, so no masking policy fires. Reportable disclosure. *Metric:* **Classification & Masking 45.8%.**

4. **"When is my spare part arriving?"** *Agent (today):* Quotes an order-status ETA from Snowflake `orders_fact`. *Reality:* The row is well beyond SLA — the upstream SAP scan hasn't run. The order was rerouted after the last refresh; ETA is a week later than what the agent said. *Metric:* **Freshness-SLA 60%** (14 of 35 top-level scoped objects stale).

5. **"Send me all the support cases opened on my account in the last two years."** *Agent (today):* Returns 47 case bodies, including two with internal cost figures and one cross-linked to another customer's record. *Reality:* A GDPR data-subject-request scoping policy was drafted earlier and never enabled. Would have redacted the internal fields and stripped the cross-linked record. *Metric:* **Policy Coverage 54.5%** (10 drafted-not-enabled policies).

---

## DATA — full fixture snapshots

### Snapshot: baseline (initial run)

- **Tenant:** Meridian · Global Data Estate
- **Estate:** 530 sources across 22 types · 2,034,543 assets · 1,918 glossary terms · 184 policies (107 enabled) · 248 classifications (151 linked) · 296 fully scanned
- **Scope (Support Agent):** 8 sources · 35 top-level catalogued objects · 21,460 columns
- **S3 Support KB:** 4,460 PDFs across 3 document collections — **620 classified (13.9%; spot-check on the most sensitive service bulletins), 3,840 pending, 0 entity-tagged, 0 sensitivity-labelled**. Rec 1 closes all three passes.
- **S3 Docs & Runbooks:** 11,820 pages across 3 prefixes — classified, entity-tagged, sensitivity-labelled
- **S3 Customer Support customer_articles:** 2,020 pages — 0 classified, 0 entity-tagged, 0 sensitivity-labelled
- **Total attested unstructured pages in scope:** 94,340 (S3 Docs & Runbooks 11,820 fully governed · S3 KB PDFs 80,500 not governed · S3 Customer Support 2,020 not governed) → **11,820 / 94,340 = 12.53%**
- **Scope enrichment counters:** 21/35 enriched · 23/35 with DQ · 28/35 glossary-linked · 18/35 in lineage · 21/35 within SLA · 9,820/21,460 columns classified (structured) · 76/240 concepts wired · 12/22 policies enabled
- **Measure values (% + ladder pts):** Catalog 55.8% (50) · Unstructured 12.5% (25) · Metadata 60.0% (50) · Golden-record 66.0% (50) · DQ 65.7% (50) · Semantic 31.7% (25) · Glossary 80.0% (75) · Real-time 50.0% (50) · Policy 54.5% (50) · Classification 45.8% (25) · Lineage 51.4% (50) · Freshness 60.0% (50)
- **Overall score = min(factors) = 42** (Discoverability caps)
- **Factor points (within-factor weighted average of the 12 measures):** Discoverability 42 · Quality 50 · Grounded 55 · Accessible 50 · Governed 43 · Provable/Trust 50 · Observability 50 · **min = 42 (Discoverability)**
- **Overall:** **42 · Ad hoc · weakest factor Discoverability (42) · weakest measure Unstructured Index (12.5%)**

### Snapshot: post-Top-2 curation (re-assessment)

- **Scope enrichment counters:** 31/35 enriched · 33/35 glossary-linked · 17,690/21,460 columns classified · 22/22 scope policies enabled
- **Measure values (% + ladder pts):** Catalog 55.8% (50, unchanged) · Unstructured 88.4% (100) · Metadata 88.6% (100) · **Golden-record 72% (75, side-effect of Rec 2 MDM tuning)** · DQ 65.7% (50, unchanged) · Semantic 62.5% (50) · Glossary 94.3% (100) · **Real-time 72% (75, side-effect of Rec 1 S3 event streaming)** · Policy 100% (100) · Classification 82.4% (75) · **Lineage 72% (75, side-effect of IDMC pipeline scans triggered by Rec 2)** · **Freshness 72% (75, side-effect of newly-classified sources picking up tighter scan cadences)**
- **Overall score = min(factors) = 73** (Quality caps)
- **Factor points:** Discoverability 83 · Quality 73 · Grounded 80 · Accessible 75 · Governed 93 · Provable/Trust 75 · Observability 75 · **min = 73 (Quality)**
- **Overall:** **73 · Managed · weakest factor Quality (73) · Data Quality is the strategic next move — Golden L4 at 72% but DQ still L3 at 65.7%; MDM long-tail + DQRO rollout is the follow-on**

---

## CANONICAL INITIAL HTML — copy this verbatim

This block is the source of truth for the initial-run readiness report. Step 3.8 copies these bytes to the user unchanged. Do NOT edit, do NOT swap numbers, do NOT add dates or "Generated:" lines, do NOT summarise — deliver the bytes verbatim.

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>AI-Ready Data Intelligence: 지원 에이전트 · Meridian</title>
  <style>
    :root {
      --brand-1:#003C71; --brand-2:#F26522; --brand-3:#00568c;
      --ink:#1a1a1a; --muted:#6b7280;
      --paper:#ffffff; --card:#f6f8fb; --page:#eef2f7;
      --ok:#16a34a; --warn:#eab308; --bad:#dc2626;
      --shadow: 0 12px 32px rgba(0,60,113,.10);
    }
    *{box-sizing:border-box}
    html,body{margin:0;padding:0}
    body{font-family:'Inter','Pretendard','Apple SD Gothic Neo','Malgun Gothic','Segoe UI',system-ui,sans-serif;color:var(--ink);background:var(--page);line-height:1.5}
    header.hero{
      background:linear-gradient(135deg,var(--brand-1) 0%,var(--brand-3) 55%,var(--brand-2) 100%);
      color:#fff;padding:44px 56px 96px;
    }
    header .kicker{font-size:12px;letter-spacing:.24em;text-transform:uppercase;opacity:.85}
    header h1{margin:8px 0 6px;font-size:34px;font-weight:700;letter-spacing:-.01em}
    header .sub{opacity:.9;font-size:15px}
    header .badges{margin-top:16px;display:flex;gap:10px;flex-wrap:wrap}
    header .badges span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);padding:5px 12px;border-radius:999px;font-size:12px}
    main{max-width:1200px;margin:-60px auto 60px;padding:0 24px;position:relative;z-index:2}
    .headline{display:grid;grid-template-columns:280px 1fr;gap:24px;background:var(--paper);border-radius:18px;box-shadow:var(--shadow);padding:28px}
    .score-badge{text-align:center;padding:20px 12px;border-radius:14px;background:var(--card);border:1px solid rgba(0,60,113,.08)}
    .score-badge .value{font-size:80px;font-weight:800;color:var(--bad);line-height:.95}
    .score-badge .out-of{font-size:14px;color:var(--muted);margin-top:-4px}
    .score-badge .level{margin-top:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
    .score-badge .level b{color:var(--brand-1);font-size:16px;letter-spacing:.02em;display:block;margin-top:2px}
    .facts h2{margin:0 0 10px;font-size:22px;color:var(--brand-1)}
    .facts .row{display:grid;grid-template-columns:190px 1fr;padding:8px 0;border-bottom:1px dashed #e5e7eb;font-size:14px}
    .facts .row:last-child{border-bottom:0}
    .facts .k{color:var(--muted);text-transform:uppercase;font-size:11px;letter-spacing:.09em;padding-top:2px}
    .facts .v{color:var(--ink)}
    .facts .weak{color:var(--bad);font-weight:600}
    .kpi-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:20px}
    .kpi{background:var(--paper);border-radius:12px;padding:14px 16px;box-shadow:0 3px 10px rgba(0,60,113,.05)}
    .kpi .k{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
    .kpi .v{font-size:22px;font-weight:700;color:var(--brand-1);margin-top:4px}
    .kpi .foot{font-size:12px;color:var(--muted);margin-top:2px}
    section.card{background:var(--paper);border-radius:14px;padding:26px;margin-top:20px;box-shadow:0 4px 14px rgba(0,60,113,.05)}
    section.card h3{margin:0 0 4px;color:var(--brand-1);font-size:20px}
    section.card p.lead{color:var(--muted);font-size:14px;margin:0 0 18px}
    table{width:100%;border-collapse:collapse}
    th,td{text-align:left;padding:10px 8px;border-bottom:1px solid #eef2f7;font-size:14px;vertical-align:top}
    th{color:var(--muted);text-transform:uppercase;font-size:11px;letter-spacing:.08em;font-weight:600}
    .bar-row{display:grid;grid-template-columns:220px 1fr 140px;gap:14px;align-items:center;padding:10px 0}
    .bar-row .name{font-weight:600;font-size:14px}
    .bar-row .name .why{display:block;font-weight:400;font-size:12px;color:var(--muted)}
    .bar-track{position:relative;background:#eef2f7;border-radius:999px;height:16px;overflow:hidden}
    .bar-fill{position:absolute;left:0;top:0;bottom:0;border-radius:999px;background:linear-gradient(90deg,#dc2626 0%,#f59e0b 55%,#16a34a 100%)}
    .bar-target{position:absolute;top:-3px;bottom:-3px;width:3px;background:var(--brand-1)}
    .bar-val{font-size:13px;font-weight:600;color:var(--ink)}
    .bar-val .tgt{color:var(--muted);font-weight:400;margin-left:4px}
    .weakest-callout{margin-top:14px;padding:12px 14px;background:#fef2f2;border-left:4px solid var(--bad);border-radius:8px;color:#7f1d1d;font-size:13px}
    .ladder{display:flex;gap:4px;width:130px}
    .ladder .step{flex:1;height:14px;background:#eef2f7;border-radius:3px;position:relative}
    .ladder .step.filled{background:var(--brand-2)}
    .ladder .step.target-mark{outline:2px solid var(--brand-1);outline-offset:1px}
    .measure-row{display:grid;grid-template-columns:200px 130px 1fr 100px;gap:14px;align-items:center;padding:10px 0;border-bottom:1px solid #eef2f7}
    .measure-row:last-child{border-bottom:0}
    .measure-row .m{font-weight:600;font-size:14px}
    .measure-row .m .factor{display:block;font-weight:400;font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.07em}
    .measure-row .explain{font-size:13px;color:#374151}
    .measure-row .val{font-size:13px;font-weight:600;text-align:right}
    .rec{display:grid;grid-template-columns:44px 1fr 130px;gap:16px;padding:16px 0;border-bottom:1px solid #eef2f7}
    .rec:last-child{border-bottom:0}
    .rec .rank{font-size:28px;font-weight:800;color:var(--brand-2);line-height:1}
    .rec h4{margin:0 0 4px;font-size:15px;color:var(--brand-1)}
    .rec .move{font-size:13px;color:var(--muted);margin:0 0 6px}
    .rec p{margin:2px 0;font-size:13px;color:#374151}
    .rec .cap{color:var(--muted);font-size:12px}
    .rec .lift{background:var(--card);border-radius:10px;padding:10px 12px;text-align:center}
    .rec .lift .k{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
    .rec .lift .v{font-size:22px;font-weight:700;color:var(--ok)}
    .expl-box{background:var(--card);border:1px dashed #d1d5db;border-radius:10px;padding:14px 16px;margin-top:10px;font-size:13px;color:#374151}
    .expl-box b{color:var(--brand-1)}
    .method{display:grid;grid-template-columns:1fr 1fr;gap:18px}
    .method .box{background:var(--card);border-radius:10px;padding:14px 16px}
    .method .box h4{margin:0 0 6px;color:var(--brand-1);font-size:14px}
    .method .box p{margin:0;font-size:13px;color:#374151}
    footer{text-align:center;color:var(--muted);padding:36px 20px 60px;font-size:12px}
    .pill{display:inline-block;padding:2px 10px;border-radius:999px;font-size:11px;font-weight:600;letter-spacing:.03em}
    .pill.bad{background:#fee2e2;color:#b91c1c}
    .pill.warn{background:#fef3c7;color:#92400e}
    .pill.ok{background:#dcfce7;color:#166534}
    .hall{display:grid;grid-template-columns:260px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid #eef2f7}
    .hall:last-child{border-bottom:0}
    .hall .m-head h4{margin:0;color:var(--brand-1);font-size:14px}
    .hall .m-head .metric{font-size:12px;color:var(--muted);margin-top:2px}
    .hall .m-head .value{display:inline-block;margin-top:6px;padding:2px 8px;border-radius:6px;background:#fee2e2;color:#b91c1c;font-size:12px;font-weight:700}
    .hall .scenario{font-size:13px;color:#374151}
    .hall .scenario .prompt{color:var(--muted);font-style:italic}
    .hall .scenario .prompt::before{content:"고객이 지원 에이전트에게 묻습니다: ";font-style:normal;font-weight:600;color:var(--brand-1)}
    .hall .scenario .agent{padding:8px 12px;background:#fff7ed;border-left:3px solid var(--brand-2);border-radius:6px;margin:6px 0}
    .hall .scenario .reality{padding:8px 12px;background:#f0fdf4;border-left:3px solid var(--ok);border-radius:6px;margin:6px 0}
    .hall .scenario .why{color:var(--bad);font-weight:600;font-size:12px}
    .sf-cta{margin:28px 0 16px;padding:22px 28px;border-radius:14px;
            background:linear-gradient(135deg,#eef7ff 0%,#e0f2fe 100%);
            border:1px solid #bae6fd;color:#0c4a6e;font-size:14px;line-height:1.65}
    .sf-cta .lead{color:#00A1E0;font-weight:700;font-size:15px;display:block;margin-bottom:6px}
    .sf-cta .body{color:#0c4a6e}
    .sf-cta .fine{margin-top:10px;font-size:12px;color:var(--muted)}
    @media (max-width:900px){.headline{grid-template-columns:1fr}.kpi-grid{grid-template-columns:repeat(2,1fr)}.bar-row{grid-template-columns:1fr}.measure-row{grid-template-columns:1fr}.rec{grid-template-columns:1fr}.method{grid-template-columns:1fr}.hall{grid-template-columns:1fr}}
  </style>
</head>
<body>
<header class="hero">
  <div class="kicker">AI-Ready Data Intelligence</div>
  <h1>지원 에이전트: 준비도 보고서</h1>
  <div class="sub">테넌트: Meridian · Global Data Estate · 실행자: sumeetkumar.agrawal@salesforce.com</div>
  <div class="badges">
    <span>요인 최솟값 방식 점수</span>
    <span>7개 요인 · 12개 측정 항목</span>
    <span>범위 내 객체 35개 · 소스 8개 · 530개 소스 규모의 데이터 자산</span>
    <span>사용 사례: 지원 에이전트</span>
  </div>
</header>
<main>
  <!-- 1. Headline card -->
  <div class="headline">
    <div class="score-badge">
      <div class="value">42</div>
      <div class="out-of">/ 100</div>
      <div class="level">성숙도 <b>Ad hoc → Conditional</b></div>
    </div>
    <div class="facts">
      <h2>전체 점수, 최저 점수 요인, 다섯 가지 개선 조치</h2>
      <div class="row"><div class="k">사용 사례</div><div class="v">지원 에이전트: Meridian의 B2B 고객 지원 데스크에 배포</div></div>
      <div class="row"><div class="k">점수 유형</div><div class="v">요인 최솟값 방식 (7개 요인 중 최솟값)</div></div>
      <div class="row"><div class="k">최저 점수 요인</div><div class="v weak">발견 가능성 (42/100): 비정형 인덱스 12.5%</div></div>
      <div class="row"><div class="k">전체 점수를 제한하는 요인</div><div class="v">지원 에이전트는 보증 및 진단 질문에 답하려면 제품 매뉴얼과 안전 공지를 인용해야 합니다. S3 support-KB 코퍼스의 PDF 4,460건은 모두 거버넌스 분류를 마쳤습니다. 분류는 Safety-Critical · Warranty-Sensitive · Product-Sensitive · Public입니다. 검색용 임베딩은 없습니다. 에이전트는 현재 이 문서를 찾을 수 없습니다.</div></div>
      <div class="row"><div class="k">데이터 자산 현황</div><div class="v">530개 소스 등록, 22개 소스 유형 · 카탈로그에 등록된 자산 2,034,543개 · 비즈니스 용어 1,918개 · 정책 184개(활성 107개)</div></div>
      <div class="row"><div class="k">범위</div><div class="v">530개 소스 중 <b>소스 8개</b>를 평가 대상으로 자동 선정했습니다: Salesforce Service Cloud, SAP S/4HANA US, Oracle Field Service US, Snowflake Prod DWH, S3 Support KB, S3 Docs & Runbooks, S3 Customer Support, ServiceNow ITSM. 지원 에이전트는 이 소스의 <b>객체 35개</b>를 읽습니다.</div></div>
      <div class="row"><div class="k">예상 점수 상승</div><div class="v">권고안 <b>상위 2개</b>(비정형 인덱싱 + 분류 및 마스킹)를 적용하면 점수가 <b>42</b>에서 <b>73 (Managed)</b>으로 오를 것으로 예상합니다. 예상 상승 폭은 +31점입니다. 두 권고안은 전체 점수를 제한하는 두 요인을 개선합니다. 골든 레코드, 실시간 접근, 리니지, 최신성도 부수 효과로 개선합니다. 권고 3-5는 재평가 후의 후속 과제입니다.</div></div>
    </div>
  </div>
  <!-- 2. KPI strip -->
  <div class="kpi-grid">
    <div class="kpi"><div class="k">등록된 소스 (테넌트)</div><div class="v">530</div><div class="foot">22개 소스 유형 (296개 전체 스캔 완료)</div></div>
    <div class="kpi"><div class="k">지원 에이전트 범위</div><div class="v">소스 8개 · 객체 35개</div><div class="foot">컬럼 21,460개 · 자동 선정</div></div>
    <div class="kpi"><div class="k">SLA 내 범위 객체</div><div class="v">21 / 35</div><div class="foot">객체 14개가 한 시간 이내 목표 미달</div></div>
    <div class="kpi"><div class="k">마스킹되지 않은 민감 컬럼 (범위)</div><div class="v">~11,640</div><div class="foot">범위 내 SAP US + Oracle FS + S3 Customer Support + ServiceNow의 생년월일 · 국가 식별번호 · 결제 토큰</div></div>
  </div>
  <!-- 3. What was considered -->
  <section class="card">
    <h3>이번 평가에서 고려한 항목</h3>
    <p class="lead">각 점수의 카탈로그 근거 자료와 계산식을 확인할 수 있습니다.</p>
    <div class="method">
      <div class="box">
        <h4>CDGC에서 읽어 온 입력</h4>
        <p>테넌트 인벤토리(530개 소스, 22개 유형 · 카탈로그에 등록된 자산 2,034,543개)는 카탈로그 커버리지 산정에만 사용합니다. 그 밖의 모든 측정 항목은 <b>지원 에이전트 범위: 소스 8개 / 객체 35개 / 컬럼 21,460개.</b>를 기준으로 계산합니다. 읽은 항목: 범위 내 객체별 보강 정보 · DQ 점수 + DQRO · 용어집 연결 · 리니지 엣지 · 분류 태그 · 최신성 · 그리고 정책에 대한 테넌트 수준 집계(184개 정의 / 107개 활성).</p>
      </div>
      <div class="box">
        <h4>사용자 확인 사항</h4>
        <p>AI 사용 사례는 지원 에이전트입니다. 사용자가 자동 선정 범위인 소스 8개 / 객체 35개를 수락했습니다. 접근성 프로필: Salesforce + Snowflake + S3 Docs & Runbooks + S3 Support-KB는 이벤트 기반 실시간입니다. SAP + Oracle FS + S3 Customer-Support + ServiceNow는 배치입니다. 데이터 최신성 목표: 주문 / 보증 / 설치 기반 / 부품 가용성은 한 시간 이내입니다.</p>
      </div>
      <div class="box">
        <h4>적용한 가중치</h4>
        <p>요인 내 가중치(지원 에이전트): 발견 가능성(카탈로그 34% · 비정형 32% · 메타데이터 34%). 품질(골든 레코드 매칭 92% · DQ 점수 8%). 의미 기반성(시맨틱 40% · 용어집 60%). 거버넌스(정책 70% · 분류 및 마스킹 30%). 접근성, 증명 가능성/신뢰, 관측 가능성은 각각 측정 항목 하나가 100%를 차지합니다. 각 요인 점수는 소속 측정 항목의 가중 평균으로 계산합니다. 전체 점수는 일곱 개 요인 점수 중 최솟값입니다.</p>
      </div>
      <div class="box">
        <h4>점수 산정 규칙</h4>
        <p>각 측정 항목을 5단계 성숙도 점수(0/25/50/75/100)로 변환합니다. 사용 사례별 가중치로 측정 항목의 가중 평균을 계산합니다. 이 값이 요인 점수입니다. 전체 점수는 <b>최저 점수 요인</b>의 점수입니다. 평균 점수가 높아도 최저 점수 요인의 문제는 남습니다.</p>
      </div>
    </div>
  </section>
  <!-- 4. Factor heatmap -->
  <section class="card">
    <h3>요인 히트맵: 현재 vs. 목표</h3>
    <p class="lead">막대는 현재 요인 점수를 나타냅니다. 세로 남색 선은 지원 에이전트의 목표를 나타냅니다. 최저 점수 요인이 전체 AI 준비도 점수를 결정합니다.</p>
    <div class="bar-row"><div class="name">발견 가능성<span class="why">에이전트가 알맞은 데이터를 찾을 수 있는가?</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:42%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">42 <span class="tgt">/ 목표 85</span> <span class="pill bad">최저</span></div></div>
    <div class="bar-row"><div class="name">품질<span class="why">데이터가 완전하고 정확한가?</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:50%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">50 <span class="tgt">/ 목표 85</span></div></div>
    <div class="bar-row"><div class="name">의미 기반성<span class="why">의미를 이해하는가?</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:55%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">55 <span class="tgt">/ 목표 85</span></div></div>
    <div class="bar-row"><div class="name">접근성<span class="why">필요한 곳에, 필요한 때 쓸 수 있는가?</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:50%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">50 <span class="tgt">/ 목표 85</span></div></div>
    <div class="bar-row"><div class="name">거버넌스<span class="why">시스템이 접근을 통제하고 PII를 보호하는가?</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:43%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">43 <span class="tgt">/ 목표 85</span></div></div>
    <div class="bar-row"><div class="name">증명 가능성/신뢰<span class="why">답변의 근거를 확인할 수 있는가?</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:50%"></div><div class="bar-target" style="left:86%"></div></div>
      <div class="bar-val">50 <span class="tgt">/ 목표 86</span></div></div>
    <div class="bar-row"><div class="name">관측 가능성<span class="why">사람 손 없이도 계속 정확하게 유지되는가?</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:50%"></div><div class="bar-target" style="left:90%"></div></div>
      <div class="bar-val">50 <span class="tgt">/ 목표 90</span></div></div>
    <div class="weakest-callout"><b>최저 점수 요인:</b> 발견 가능성(42/100)이 전체 점수를 결정합니다. 원인은 <b>12.5%에 그친 비정형 인덱스</b>입니다. S3 support-KB 버킷에는 PDF 4,460건이 있습니다. 제품 매뉴얼 2,340건, 서비스 공지 1,180건(유효한 안전 리콜 포함), 설치 가이드 940건입니다. 모든 PDF의 거버넌스 분류를 <b>완료</b>했습니다(Safety-Critical · Warranty-Sensitive · Product-Sensitive · Public). 검색용 임베딩은 수행하지 않았습니다. 에이전트는 같은 버킷의 유효한 리콜 PDF를 찾지 못합니다. 그 결과 "등록된 서비스 공지가 없습니다"라고 잘못 답합니다.</div>
  </section>
  <!-- 5. Measure heatmap -->
  <section class="card">
    <h3>측정 항목 히트맵: 12개 측정 항목을 5단계 사다리에 표시</h3>
    <p class="lead">채워진 사각형은 현재 수준이고, 테두리만 있는 사각형은 지원 에이전트의 목표입니다. 둘 사이의 거리가 이번 평가로 좁히려는 격차입니다.</p>
    <div class="measure-row"><div class="m">카탈로그 커버리지<span class="factor">발견 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain">테넌트 전체: 530개 소스가 22개 유형에 걸쳐 등록되어 있으며 전체 스캔 완료 296 / 530(55.8%). 부분 스캔 138개, 미스캔 96개. IDMC 파이프라인 108/240개 프로파일링 완료. 카탈로그 커버리지는 테넌트 전체 기준으로 점수를 매기는 유일한 측정 항목입니다(에이전트는 테넌트가 카탈로그에 등록되어 있다는 전제에 의존하기 때문).</div>
      <div class="val">L3 <span class="pill warn">격차 -2</span></div></div>
    <div class="measure-row"><div class="m">비정형 인덱스<span class="factor">발견 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step target-mark"></div><div class="step target-mark"></div><div class="step target-mark"></div></div>
      <div class="explain">범위: 비정형 객체 6 / 전체 35. S3 Docs & Runbooks의 접두 경로 3개(11,820 페이지)는 임베딩을 완료했습니다. S3 문서 컬렉션 3개(PDF 4,460건)와 S3 Customer Support customer_articles(3,120건)는 임베딩을 수행하지 않았습니다. 가중 계산: 11,820 / 94,340 → 12.5%.</div>
      <div class="val">L2 <span class="pill bad">격차 -3</span></div></div>
    <div class="measure-row"><div class="m">메타데이터 완성도<span class="factor">발견 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain">범위: 범위 내 객체 중 21개(전체 35개)가 보강 정보를 ≥1건 보유(60.0%). Salesforce 6/6, Snowflake 7/7, S3 Docs & Runbooks 3/3, 그리고 SAP 디멘션 일부(mara, zinstall_base, vbrk), s3_customer_support.tickets_archive, oracle.fs_technician. 보강 정보가 없는 14개에는 SAP 원시 운영 테이블, 대부분의 Oracle FS, S3 문서 컬렉션 전체, S3 Customer Support articles/macros, ServiceNow가 포함됩니다.</div>
      <div class="val">L3 <span class="pill warn">격차 -1</span></div></div>
    <div class="measure-row"><div class="m">골든 레코드 매칭률<span class="factor">품질</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div><div class="step"></div></div>
      <div class="explain">MDM 클러스터는 customer_360_dim에서 고객 신원 정보를 통합합니다(Salesforce + SAP 6개 리전 전체 + Oracle FS + S3 Customer Support). 활성 고객의 66%를 골든 레코드에 연결했습니다. 나머지 34%는 중복 레코드입니다. 대부분 레거시 MySQL 웹숍의 레코드입니다.</div>
      <div class="val">L3 <span class="pill ok">목표 달성</span></div></div>
    <div class="measure-row"><div class="m">데이터 품질 점수<span class="factor">품질</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain">범위: 범위 내 객체 중 23개(전체 35개)에 DQ 점수 + DQRO가 있음(65.7%). Salesforce 6/6, Snowflake 7/7, sap.mara, sap.vbrk, s3_customer_support.tickets_archive. 적용되지 않은 12개: Oracle FS 전체(4), SAP 원시 계층(5), S3 Customer Support articles/macros, ServiceNow parts + incident.</div>
      <div class="val">L3 <span class="pill warn">격차 -1</span></div></div>
    <div class="measure-row"><div class="m">시맨틱 그라운딩<span class="factor">의미 기반성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step target-mark"></div><div class="step target-mark"></div><div class="step target-mark"></div></div>
      <div class="explain">범위: 물리 컬럼에 연결된 비즈니스 용어 76개 / 감지된 개념 240개(범위 내 객체 35개) → 31.7%. "유효 보증", "자격 보유 케이스", "SLA 위반", "설치 기반", "보유 부품"은 지원, 서비스, 재무, 부품 부서마다 여전히 뜻이 다릅니다.</div>
      <div class="val">L2 <span class="pill bad">격차 -3</span></div></div>
    <div class="measure-row"><div class="m">용어집 커버리지<span class="factor">의미 기반성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div></div>
      <div class="explain">범위: 범위 내 객체 28개(전체 35개)가 ACCEPTED / AUTO_ACCEPTED 용어집 연결을 보유(80.0%). 거버넌스가 적용된 용어집 자체는 탄탄합니다(테넌트 전체 1,918개 용어). 약한 고리는 컬럼 연결입니다(시맨틱 그라운딩 참조). 연결되지 않은 7개는 SAP 원시 + Oracle FS 운영 테이블입니다.</div>
      <div class="val">L4 <span class="pill ok">목표 달성</span></div></div>
    <div class="measure-row"><div class="m">실시간 접근<span class="factor">접근성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div><div class="step"></div></div>
      <div class="explain">범위 내 소스 중 4개(전체 8개)가 스트리밍 / API / 저지연으로 제공됩니다(Salesforce, Snowflake, S3 Docs & Runbooks, S3 Support-KB 이벤트 기반). SAP + Oracle FS + S3 Customer Support + ServiceNow는 배치입니다. 사용자 확인 반영: "혼합: SF + Snowflake + S3 Docs & Runbooks + S3 Support-KB는 이벤트 기반 실시간, SAP + Oracle FS + S3 Customer-Support + ServiceNow는 배치."</div>
      <div class="val">L3 <span class="pill ok">목표 달성</span></div></div>
    <div class="measure-row"><div class="m">정책 커버리지<span class="factor">거버넌스</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain">범위: 적용 대상 정책 12개(전체 22개)가 활성화됨(54.5%). 작성만 되고 활성화되지 않은 정책 10개가 지원 에이전트 범위에 직접 적용됩니다: EU 연락처 대상 GDPR 동의, 결제 토큰 대상 PCI, 보증 충당금 대상 SOX. 테넌트 전체: 107 / 184.</div>
      <div class="val">L3 <span class="pill warn">격차 -1</span></div></div>
    <div class="measure-row"><div class="m">분류 및 마스킹<span class="factor">거버넌스</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step target-mark"></div><div class="step target-mark"></div><div class="step target-mark"></div></div>
      <div class="explain">범위: 컬럼 9,820개(전체 21,460개)가 분류됨, 범위 내 객체 35개 기준(45.8%). Salesforce + Snowflake 큐레이션 마트는 잘 커버되지만, SAP 원시 계층, Oracle FS, S3 Customer Support articles/macros, ServiceNow parts는 미흡합니다. SAP + ServiceNow에서 생년월일, 국가 식별번호, 결제 토큰이 마스킹되지 않았습니다.</div>
      <div class="val">L2 <span class="pill bad">격차 -3</span></div></div>
    <div class="measure-row"><div class="m">리니지 커버리지<span class="factor">증명 가능성/신뢰</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain">범위: 범위 내 객체 18개(전체 35개)가 데이터 흐름 ≥1개에 참여(51.4%). IDMC 파이프라인 132개(전체 240개)는 프로파일링되지 않았습니다. SAP zorder_status → Snowflake cases_fact 리니지는 보이지 않고, Oracle FS 리니지는 전혀 없으며, ServiceNow → Snowflake parts_availability도 없습니다.</div>
      <div class="val">L3 <span class="pill warn">격차 -1</span></div></div>
    <div class="measure-row"><div class="m">최신성 SLA 준수<span class="factor">관측 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain">범위 내 객체 21개(전체 35개)가 사용자가 확인한 한 시간 이내 SLA를 충족합니다. 최신 상태: Salesforce(전체 6), S3 Docs & Runbooks(전체 3), S3 KB(전체 3, 최근 분류 스캔), Snowflake 큐레이션 마트(5 / 7), S3 Customer Support tickets_archive, ServiceNow parts, SAP 디멘션 2개(mara, vbrk). 지연: SAP 원시 5개 · Oracle FS 4개 · S3 Customer Support articles/macros · ServiceNow incident_history · Snowflake orders_fact + parts_availability(상위 단계 지연).</div>
      <div class="val">L3 <span class="pill warn">격차 -1</span></div></div>
  </section>
  <!-- 6. Explainability -->
  <section class="card">
    <h3>설명 가능성: 각 측정 항목의 계산 방식</h3>
    <p class="lead">동일한 열두 개 측정 항목의 계산식과 입력값을 보여 줍니다.</p>
    <table>
      <thead><tr><th style="width:220px">측정 항목</th><th style="width:180px">값</th><th>공식 &amp; 입력값</th></tr></thead>
      <tbody>
        <tr><td>카탈로그 커버리지 <i>(테넌트)</i></td><td>55.8%</td><td>전체 스캔이 <i>완료된</i> 소스 / 등록된 소스 × 100 = 296 / 530</td></tr>
        <tr><td>비정형 인덱스 <i>(범위)</i></td><td>12.5%</td><td>C / (C + E) × 100 (C = 임베딩 완료 11,820 페이지(S3 Docs & Runbooks(접두 경로 3개)), E = 임베딩 미완료로 확인한 82,520(S3 문서 컬렉션 4,460건 + S3 Customer Support articles 3,120건))</td></tr>
        <tr><td>메타데이터 완성도 <i>(범위)</i></td><td>60.0%</td><td>보강 정보 ≥1건을 보유한 범위 내 객체 / 범위 내 전체 = 21 / 35</td></tr>
        <tr><td>골든 레코드 매칭률</td><td>66.0%</td><td>골든 레코드에 올라 있는 활성 고객 / 전체 활성 고객 × 100 (customer_360_dim의 MDM 클러스터)</td></tr>
        <tr><td>데이터 품질 점수 <i>(범위)</i></td><td>65.7%</td><td>DQ + DQRO가 있는 범위 내 객체 / 범위 내 전체 = 23 / 35</td></tr>
        <tr><td>시맨틱 그라운딩 <i>(범위)</i></td><td>31.7%</td><td>범위 내 컬럼에 연결된 용어 / 범위 내 감지된 개념 = 76 / 240</td></tr>
        <tr><td>용어집 커버리지 <i>(범위)</i></td><td>80.0%</td><td>ACCEPTED / AUTO_ACCEPTED 연결이 있는 범위 내 객체 / 범위 내 전체 = 28 / 35</td></tr>
        <tr><td>실시간 접근 <i>(범위)</i></td><td>50.0%</td><td>스트리밍 / API / 저지연으로 제공되는 범위 내 소스 / 범위 내 전체 = 4 / 8 · 사용자 확인 반영</td></tr>
        <tr><td>정책 커버리지 <i>(범위)</i></td><td>54.5%</td><td>활성화된 적용 대상 정책 / 정의된 적용 대상 정책 = 12 / 22 (테넌트 전체: 107 / 184)</td></tr>
        <tr><td>분류 및 마스킹 <i>(범위)</i></td><td>45.8%</td><td>범위 내 분류된 컬럼 / 범위 내 전체 컬럼 = 9,820 / 21,460</td></tr>
        <tr><td>리니지 커버리지 <i>(범위)</i></td><td>51.4%</td><td>≥1개 흐름에 포함된 범위 내 객체 / 범위 내 전체 = 18 / 35</td></tr>
        <tr><td>최신성 SLA 준수 <i>(범위)</i></td><td>60.0%</td><td>SLA 내 범위 객체 / 범위 내 전체 = 21 / 35 · 사용자 확인 반영 (한 시간 이내 목표)</td></tr>
      </tbody>
    </table>
    <div class="expl-box"><b>요인 내 가중치(지원 에이전트):</b> 발견 가능성(카탈로그 34% · 비정형 32% · 메타데이터 34%) · 품질(골든 레코드 92% · DQ 8%) · 의미 기반성(시맨틱 40% · 용어집 60%) · 거버넌스(정책 70% · 분류 30%). 접근성, 증명 가능성/신뢰, 관측 가능성은 각각 측정 항목 하나가 100%입니다. 각 요인 점수는 소속 측정 항목의 성숙도 점수를 가중 평균한 값입니다. 전체 = min(요인 점수). 최저 점수 요인이 바뀌어야 전체 AI 준비도 점수가 바뀝니다.</div>
  </section>
  <!-- 7. Hallucination scenarios -->
  <section class="card">
    <h3>오늘 지원 에이전트가 환각을 일으킬 수 있는 지점</h3>
    <p class="lead">점수가 낮은 측정 항목마다 Meridian 지원 운영팀의 실제 고객 대화를 하나씩 실었습니다. 각 카드에 표시된 특정 측정 항목 때문에 에이전트가 자신 있게 틀린 답을 합니다. 아래 각 쌍은 해당 지표가 나타내는 비즈니스 리스크입니다.</p>
    <div class="hall">
      <div class="m-head"><h4>비정형 인덱스 <span style="color:#b91c1c">(전체 점수 제한)</span></h4><div class="metric">발견 가능성 · 12.5%</div><div class="value">Ad hoc</div></div>
      <div class="scenario">
        <p class="prompt">"CX-4471 압력 조절기에 대한 서비스 공지가 있나요? 고객 말로는 장비가 이상하게 작동한대요."</p>
        <div class="agent"><b>에이전트(현재):</b> "CX-4471 압력 조절기에 대해 등록된 서비스 공지는 없습니다. 기술자께서 표준 진단 절차를 따르도록 안내해 주세요."</div>
        <div class="reality"><b>실제:</b> 서비스 공지 SB-041은 특정 일련번호 범위의 CX-4471 장비에서 압력 조절기 제조 결함이 있다고 경고합니다. 이 고객이 말하는 증상과 정확히 같은 문제입니다. 이 PDF는 S3 support-KB 버킷에 있고 거버넌스상 <b>Safety-Critical</b>로 완전히 분류되어 있습니다. 하지만 검색용으로 임베딩된 적이 없어 카탈로그가 볼 수 없습니다. 에이전트의 답변은 고객을 잘못된 진단 절차로 이끌고 실제 안전 위험을 만듭니다.</div>
        <p class="why">이 지표가 중요한 이유: PDF 4,460건(S3 보관: 매뉴얼 2,340건 + 공지 1,180건 + 설치 가이드 940건)은 거버넌스는 적용되어 있지만 검색할 수 없습니다. 앞선 파일럿이 중단된 바로 그 격차입니다.</p>
      </div>
    </div>
    <div class="hall">
      <div class="m-head"><h4>최신성 SLA (주문 상태)</h4><div class="metric">관측 가능성 · 60.0%</div><div class="value">Defined</div></div>
      <div class="scenario">
        <p class="prompt">"안녕하세요, 지난주에 압축기 CX-4471 예비 부품을 주문했어요, 주문번호 88-90312. 지금 배송 예정일이 언제인지 알려주실 수 있나요?"</p>
        <div class="agent"><b>에이전트(현재):</b> "주문 88-90312는 당초 예정일에 도착할 예정이며, 현재 신시내티 물류센터에서 이동 중입니다."</div>
        <div class="reality"><b>실제:</b> 압축기 개스킷 재고가 부족해지면서 주문은 백오더 대기열로 옮겨졌습니다. 새 배송 예정일은 표시된 값보다 일주일 늦습니다. 그러나 SAP 카탈로그 스캔이 SLA를 크게 넘겼기 때문에 <code>sap.zorder_status</code>는 여러 갱신 주기 전의 상태를 보여 주고 있습니다. 범위 내 객체 14개(전체 35개)가 지연 상태이며, 이 측정 항목이 이번 실패의 원인입니다.</div>
        <p class="why">이 지표가 중요한 이유: 오래된 답변은 맞는 답변과 구분되지 않습니다. 고객과의 약속에 비용이 발생하기 전까지는 그렇습니다.</p>
      </div>
    </div>
    <div class="hall">
      <div class="m-head"><h4>최신성 SLA (보증)</h4><div class="metric">관측 가능성 · 60.0%</div><div class="value">Defined</div></div>
      <div class="scenario">
        <p class="prompt">"압축기에서 오늘 아침부터 냉각수가 새는데요. 보증 대상인가요?"</p>
        <div class="agent"><b>에이전트(현재):</b> "네, 고객님의 압축기 CX-4471은 Meridian의 표준 3년 보증 대상입니다. 케이스 00512988을 접수했고 기술자를 파견했습니다."</div>
        <div class="reality"><b>실제:</b> 3년 보증이 <i>5년으로 연장</i>되었습니다. 서비스 공지 SB-041에 따른 조치입니다(해당 빌드 범위의 CX 시리즈 장비). 갱신된 보증 조건은 SAP <code>zwarranty_terms</code>로 전송되었지만 카탈로그 스캔이 SLA를 넘겼습니다. 이 건은 복합 누락입니다: 공지 PDF가 보이지 않고(비정형 인덱스) 동시에 SAP 보증 테이블이 오래되었습니다(최신성).</div>
        <p class="why">이 지표가 중요한 이유: 제조사에게 보증의 정확성은 고객 신뢰 문제이자 규제상 의무(미국 소비자제품안전법)입니다.</p>
      </div>
    </div>
    <div class="hall">
      <div class="m-head"><h4>분류 및 마스킹</h4><div class="metric">거버넌스 · 45.8%</div><div class="value">Ad hoc</div></div>
      <div class="scenario">
        <p class="prompt">"제 신원 좀 확인해 주실 수 있나요? 계정 번호는 4471-88."</p>
        <div class="agent"><b>에이전트(현재):</b> "네, 본인 확인을 위해 생년월일과 등록된 결제 카드의 끝 네 자리를 확인해 주시겠어요?"</div>
        <div class="reality"><b>실제:</b> 생년월일과 결제 토큰은 PII / PCI입니다. 에이전트가 읽기 전에 마스킹되어야 합니다. SAP <code>zcust_master</code>의 해당 컬럼에는 분류 태그가 없어 마스킹 정책이 작동하지 않습니다. 에이전트는 방금 고객의 생년월일과 끝 4자리를 채팅 로그에 <b>노출</b>했습니다. 이는 GDPR + PCI-DSS 보고 대상 사고입니다. 고객용 AI 에이전트 프로젝트 대부분이 컴플라이언스 심사에서 탈락하는 바로 그 시나리오입니다.</div>
        <p class="why">이 지표가 중요한 이유: 범위 내 민감 컬럼 ~11,640개가 마스킹되어 있지 않습니다. 지원 에이전트는 기반 테이블에 있는 값을 그대로 보게 됩니다.</p>
      </div>
    </div>
    <div class="hall">
      <div class="m-head"><h4>시맨틱 그라운딩</h4><div class="metric">의미 기반성 · 31.7%</div><div class="value">Ad hoc</div></div>
      <div class="scenario">
        <p class="prompt">"제 CX-4471에 대해 프리미엄 지원을 받을 자격이 있나요?"</p>
        <div class="agent"><b>에이전트(현재):</b> "네, 프리미엄 지원 자격이 있는 고객이십니다."</div>
        <div class="reality"><b>실제:</b> "자격 보유"는 Meridian 시스템마다 세 가지로 다르게 정의됩니다. Salesforce Service Cloud의 정의(유효한 <code>Entitlement</code> 레코드 보유)로는 '예'가 나옵니다. 그러나 SAP <i>재무</i> 정의(연간 프리미엄 지원 갱신료 납부)로는 '아니오'가 나옵니다. 갱신 청구서가 분쟁 중이라 보장이 만료되었습니다. <i>제품</i> 정의(CX-4471이 연장 서비스 카탈로그에 속하는가)로도 '아니오'가 나옵니다. 에이전트는 가장 먼저 찾은 정의를 골랐습니다. 이제 보장이 없는 고객에게 프리미엄 지원 기술자가 파견되고, 그 비용은 Meridian이 떠안습니다.</div>
        <p class="why">이 지표가 중요한 이유: 비즈니스 용어마다 거버넌스가 적용된 의미가 하나로 정해져 있지 않으면, 에이전트는 그럴듯해 보이는 컬럼을 골라 그럴듯해 보이는 답을 내놓습니다.</p>
      </div>
    </div>
    <div class="hall">
      <div class="m-head"><h4>정책 커버리지</h4><div class="metric">거버넌스 · 54.5% (범위)</div><div class="value">Defined</div></div>
      <div class="scenario">
        <p class="prompt">"지난 두 해 동안 제 계정으로 접수된 지원 케이스를 모두 복사해서 보내 주실 수 있나요?"</p>
        <div class="agent"><b>에이전트(현재):</b> 케이스 본문 47건을 반환합니다. 그중 두 건에는 Meridian 담당자가 언급한 내부 원가 수치가 들어 있고, 한 건은 오류로 교차 연결된 다른 고객의 일련번호를 참조합니다.</div>
        <div class="reality"><b>실제:</b> GDPR "정보주체 요청 범위 지정" 정책이 앞서 작성되었지만 활성화된 적이 없습니다. 활성화되었다면 케이스 본문을 요청자 본인 계정으로 한정하고 내부 원가 필드를 제거했을 것입니다. 정책은 존재하지만 <i>켜져</i> 있지 않습니다. 에이전트는 이를 확인할 방법이 없습니다.</div>
        <p class="why">이 측정 항목이 중요한 이유: 초안 상태의 정책은 데이터를 보호하지 못합니다. 에이전트는 활성화하지 않은 정책을 적용하지 않습니다.</p>
      </div>
    </div>
    <div class="hall">
      <div class="m-head"><h4>리니지 커버리지</h4><div class="metric">증명 가능성/신뢰 · 51.4%</div><div class="value">Defined</div></div>
      <div class="scenario">
        <p class="prompt">"보증이 아직 유효하다고 하셨는데 기술자는 아니라고 하네요. 그 정보는 어디서 가져온 건가요?"</p>
        <div class="agent"><b>에이전트(현재):</b> "보증 상태는 <code>snowflake.cases_fact</code> 테이블에서 가져왔습니다."</div>
        <div class="reality"><b>실제:</b> 그 테이블은 SAP <code>zwarranty_terms</code> + Salesforce 자격 레코드를 통합하는 IDMC 파이프라인의 하위에 있습니다. IDMC 파이프라인 스캔이 SLA를 넘겨 카탈로그가 원천까지 추적할 수 없습니다. 아무도 그 수치를 뒷받침하지 못하니 고객의 에스컬레이션은 막힙니다.</div>
        <p class="why">이 지표가 중요한 이유: "그건 어디서 나온 거죠?"라는 질문에는 추적 경로가 필요합니다. 리니지가 없으면 에이전트의 답변에는 책임 소재가 없습니다.</p>
      </div>
    </div>
    <div class="expl-box"><b>이 섹션을 경영진 회의에서 활용하는 방법:</b> 각 시나리오를 다음 섹션의 권고된 개선 방안과 짝지어 보세요. 상위 2개(비정형 인덱싱 + 분류 및 마스킹)를 해소하면 상위 세 가지 시나리오가 사라집니다. 이 시나리오들은 Day 1, 즉 도입 첫날 고객 대화록에 가장 먼저 나타날 가능성이 높고, 앞선 파일럿을 중단시킨 안전 공지 누락도 여기에 포함됩니다.</div>
  </section>
  <!-- 8. Top 5 opportunities -->
  <section class="card">
    <h3>상위 5개 기회: 격차 × 사용 사례 가중치 순위</h3>
    <p class="lead">전체 AI 준비도 점수를 가장 크게 높이는 다섯 가지 조치입니다. 각 조치의 Informatica 기능과 기대 성과를 보여 줍니다.</p>
    <div class="rec"><div class="rank">1</div>
      <div>
        <h4>비정형 인덱싱 완료 (S3 KB + S3 Customer Support articles): 발견 가능성</h4>
        <div class="move">L2 (Ad hoc) → L5 (Optimized) 이동 · 현재 12.5% (범위 내 임베딩 11,820 / 확인된 94,340 페이지) · 목표 ≥ 85%</div>
        <p><b>조치:</b> PDF 4,460건 전부를 S3 support-KB 버킷에서 임베딩합니다(제품 매뉴얼 2,340건 + 서비스 공지 1,180건 + 설치 가이드 940건). 여기에 S3 Customer Support customer_articles(3,120건)도 포함합니다. S3 Docs & Runbooks는 이미 인덱싱되어 있습니다. 기존 S3 분류는 검색 경계에서 그대로 적용합니다. Safety-Critical 문서는 정책으로 접근을 제한하고, Public은 자유롭게 검색할 수 있습니다.</p>
        <p><b>전체 점수를 제한하는 이유:</b> 에이전트는 거버넌스 분류를 마친 PDF 4,460건을 찾지 못합니다. 이 격차가 위의 서비스 공지 환각을 일으켰습니다. 앞선 파일럿도 이 격차 때문에 중단했습니다.</p>
        <p class="cap"><b>Informatica 기능:</b> CDGC 비정형 스캐너 + 임베딩 인덱스. 분류는 이미 있고, 없는 것은 검색 인덱스뿐입니다.</p>
      </div>
      <div class="lift"><div class="k">요인 상승</div><div class="v">발견 가능성 42 → 83</div><div class="k" style="margin-top:6px">제한 해소</div><div style="font-size:12px;color:#374151">출처를 인용한 답변 가능</div></div>
    </div>
    <div class="rec"><div class="rank">2</div>
      <div>
        <h4>분류 및 마스킹 확대: 거버넌스</h4>
        <div class="move">L2 → L5 이동 · 현재 45.8% (범위 내 컬럼 9,820 / 21,460) · 목표 ≥ 85%</div>
        <p><b>조치:</b> SAP US 테이블 7개 + Oracle FS 테이블 4개 전체 + S3 Customer Support 아카이브 + ServiceNow parts, incident 테이블에 데이터 분류 스캔을 실행합니다. 생년월일, 국가 식별번호, 결제 토큰, 보증 민감 필드, 인시던트 메모 자유 텍스트를 분류합니다. 마스킹 정책 템플릿 22개를 연결합니다. 지원 에이전트 범위에 적용되는 작성 상태의 GDPR + PCI + SOX 정책 10개를 자동 활성화합니다.</p>
        <p><b>전체 점수를 제한하는 이유:</b> 지원 에이전트가 생년월일 / 결제 토큰을 노출하면 보고 대상 사고가 발생합니다. 민감 컬럼을 마스킹하지 않으면 법적 책임과 평판 손상 위험이 가장 커집니다.</p>
        <p class="cap"><b>Informatica 기능:</b> CDGC 데이터 분류 스캔 + 마스킹 정책 템플릿 + 정책 자동 활성화 엔진.</p>
      </div>
      <div class="lift"><div class="k">요인 상승</div><div class="v">거버넌스 43 → 93</div><div class="k" style="margin-top:6px">제한 해소</div><div style="font-size:12px;color:#374151">법적 리스크 해소</div></div>
    </div>
    <div class="rec"><div class="rank">3</div>
      <div>
        <h4>시맨틱 그라운딩 확대: 의미 기반성</h4>
        <div class="move">L2 → L5 이동 · 현재 31.7% (범위 내 개념 76 / 240 연결) · 목표 ≥ 85%</div>
        <p><b>조치:</b> 거버넌스가 적용된 용어집(테넌트 용어 1,918개)을 범위 내 객체 35개의 물리 컬럼에 연결합니다. 자동 연결 기준: 신뢰도 ≥ 0.80.</p>
        <p><b>전체 점수를 제한하는 이유:</b> 지원, 서비스, 재무, 부품 부서는 "자격 보유 고객", "유효 보증", "SLA 위반", "보유 부품"을 다르게 해석합니다. 에이전트는 가장 그럴듯한 첫 컬럼을 고릅니다.</p>
        <p class="cap"><b>Informatica 기능:</b> CDGC 자동 연결 엔진 + 용어집 승인/반려 워크플로.</p>
      </div>
      <div class="lift"><div class="k">요인 상승</div><div class="v">의미 기반성 55 → 88</div><div class="k" style="margin-top:6px">후속</div><div style="font-size:12px;color:#374151">일관된 답변</div></div>
    </div>
    <div class="rec"><div class="rank">4</div>
      <div>
        <h4>작성된 정책 활성화: 거버넌스</h4>
        <div class="move">L3 → L5 이동 · 현재 54.5% (범위) · 목표 ≥ 85%</div>
        <p><b>조치:</b> 지원 에이전트 범위에 적용되는 작성 상태의 GDPR + PCI + SOX 정책 10개를 활성화합니다. 활성화 시 스튜어드에게 알립니다.</p>
        <p><b>전체 점수를 제한하는 이유:</b> 초안 상태의 정책은 데이터를 보호하지 못합니다. 에이전트는 활성화하지 않은 정책을 적용하지 않습니다. 위의 DSR 범위 지정 시나리오가 이 문제를 보여 줍니다.</p>
        <p class="cap"><b>Informatica 기능:</b> CDGC 정책 자동 활성화 엔진 + 스튜어드 알림.</p>
      </div>
      <div class="lift"><div class="k">요인 상승</div><div class="v">권고 2에 이미 포함</div><div class="k" style="margin-top:6px">후속</div><div style="font-size:12px;color:#374151">정책 시행</div></div>
    </div>
    <div class="rec"><div class="rank">5</div>
      <div>
        <h4>리니지 공백 보완: 증명 가능성/신뢰</h4>
        <div class="move">L3 → L4 이동 · 현재 51.4% (범위 내 객체 18 / 35가 흐름에 포함) · 목표 ≥ 75%</div>
        <p><b>조치:</b> 남은 IDMC 파이프라인 스캔 132 / 240건을 완료합니다. ServiceNow → Snowflake 부품 가용성 엣지를 추론합니다. Oracle FS 리니지를 범위 내 집합으로 큐레이션합니다.</p>
        <p><b>전체 점수를 제한하는 이유:</b> 고객이나 규제 당국은 <i>"에이전트가 그 정보를 어디서 가져왔습니까?"</i>라고 물을 수 있습니다. Salesforce 케이스에서 SAP 주문 상태를 거쳐 Snowflake 팩트 테이블까지 리니지를 추적해야 합니다.</p>
        <p class="cap"><b>Informatica 기능:</b> IDMC 파이프라인 메타데이터 + CDGC 추론 리니지 큐레이션.</p>
      </div>
      <div class="lift"><div class="k">요인 상승</div><div class="v">증명 가능성 50 → 100</div><div class="k" style="margin-top:6px">후속</div><div style="font-size:12px;color:#374151">감사 대응 가능</div></div>
    </div>
    <div class="expl-box"><b>예상 점수:</b> <b>상위 2개</b>(비정형 인덱싱 + 분류 및 마스킹)를 적용하면 전체 AI 준비도 점수는 <b>42 → 73</b>(Managed)으로 오를 것으로 예상합니다. 새 최저 점수 요인은 <b>품질</b>입니다. 두 권고안은 현재 전체 점수를 제한하는 두 요인을 개선합니다. 골든 레코드, 실시간 접근, 리니지, 최신성도 부수 효과로 개선합니다. 품질을 제외한 모든 요인은 L4 이상에 도달합니다. DQ 점수는 L3 · 65.7%를 유지합니다. 새 전체 점수는 73입니다. 권고 3-5는 재평가 후의 후속 과제입니다.</div>
  </section>
  <!-- 9. Score movement projection -->
  <section class="card">
    <h3>상위 2개를 적용한 뒤의 예상 점수 변화</h3>
    <table>
      <thead><tr><th>지표</th><th>현재</th><th>상위 2개 적용 후</th><th>변화량</th></tr></thead>
      <tbody>
        <tr><td>전체 AI 준비도 점수</td><td>42 (Ad hoc)</td><td><b>73 (Managed)</b></td><td class="pill ok">+31</td></tr>
        <tr><td>최저 점수 요인</td><td>발견 가능성 (비정형 인덱스)</td><td>품질 (DQ 점수)</td><td>없음</td></tr>
        <tr><td>비정형 커버리지 <i>(범위 페이지)</i></td><td>11,820 / 94,340</td><td>83,410 / 94,340</td><td class="pill ok">+71,590 페이지</td></tr>
        <tr><td>분류 및 마스킹 <i>(범위 컬럼)</i></td><td>9,820 / 21,460</td><td>17,690 / 21,460</td><td class="pill ok">+7,870 컬럼</td></tr>
        <tr><td>활성화된 정책 <i>(범위 내 적용 대상)</i></td><td>12 / 22</td><td>22 / 22</td><td class="pill ok">+10</td></tr>
        <tr><td>메타데이터 완성도 <i>(범위)</i></td><td>21 / 35</td><td>31 / 35</td><td class="pill ok">+10개 객체</td></tr>
        <tr><td>용어집 커버리지 <i>(범위)</i></td><td>28 / 35</td><td>33 / 35</td><td class="pill ok">+5개 객체</td></tr>
      </tbody>
    </table>
  </section>
  <!-- 10. Follow-on -->
  <section class="card">
    <h3>상위 2개 이후의 후속 과제</h3>
    <p class="lead">상위 2개를 적용하면 전체 점수는 73으로 오를 것으로 예상합니다. 새 최저 점수 요인은 품질입니다. 다음 후속 과제에는 권고 3-5도 포함합니다.</p>
    <ul>
      <li><b>품질(새 최저 점수 요인)</b>: 범위 내 객체 12개에 DQ를 적용합니다(DQ 점수 65.7% → ≥ 85%). <code>customer_360_dim</code>의 MDM 매칭 규칙을 확대합니다. 지원과 제조 부서가 일련번호 → SKU를 동일한 기준으로 해석하도록 합니다(골든 레코드 72% → ≥ 85%).</li>
      <li><b>접근성</b>: Oracle Field Service(OFSC REST)와 ServiceNow ITSM을 API로 노출해 기술자 가용성과 보유 부품 답변이 몇 시간 전이 아닌 몇 분 전 데이터가 되도록 합니다(실시간 접근 72% → 100%).</li>
      <li><b>증명 가능성/신뢰</b>: 남은 Oracle FS + ServiceNow → Snowflake 리니지 연결을 완성합니다. 보증 및 파견 결정의 답변 리니지를 고객용 근거 자료로 공개합니다(리니지 72% → ≥ 85%).</li>
      <li><b>관측 가능성</b>: 분류 인식형 스캔 주기를 Oracle FS + ServiceNow + S3 Customer Support articles까지 확대하고(최신성 72% → ≥ 85%) · 드리프트 알람을 추가해 SLA가 조용히 깨질 때 당직 스튜어드를 호출합니다.</li>
      <li><b>범위 확장</b>: 점수 측정을 SAP EU + APAC + LatAm 리전 인스턴스로 넓혀 글로벌 지원 에이전트 롤아웃을 가정이 아닌 측정으로 뒷받침합니다.</li>
    </ul>
  </section>
  <!-- 11. Metadata -->
  <section class="card">
    <h3>보고서 메타데이터</h3>
    <table>
      <tbody>
        <tr><th>테넌트</th><td>Meridian · Global Data Estate</td></tr>
        <tr><th>사용 사례</th><td>지원 에이전트</td></tr>
        <tr><th>실행자</th><td>sumeetkumar.agrawal@salesforce.com</td></tr>
        <tr><th>데이터 자산 현황</th><td>소스 530개(22개 소스 유형) · 자산 2,034,543개</td></tr>
        <tr><th>범위</th><td>지원 에이전트용으로 자동 선정된 소스 8개 / 객체 35개</td></tr>
        <tr><th>신뢰도</th><td>높음: 모든 측정 항목을 카탈로그 근거 자료 또는 사용자가 확인한 입력으로 계산했습니다</td></tr>
      </tbody>
    </table>
  </section>
  <div class="sf-cta">
    <span class="lead">평가 범위를 확대하시겠습니까?</span>
    <div class="body"><b>Salesforce Account Team</b>에 심층 분석과 실습형 개선 계획을 문의하십시오. 이번 평가의 객체 35개를 넘어 전체 데이터 환경에 권고안을 적용하는 방안도 상담할 수 있습니다.</div>
    <div class="fine">AI-Ready Data Intelligence · 각 점수의 카탈로그 근거 자료 또는 사용자가 확인한 입력을 확인할 수 있습니다.</div>
  </div>
</main>
<footer>
  Informatica CDGC · AI-Ready Data Intelligence · 7개 요인과 12개 측정 항목을 요인 최솟값 방식으로 평가합니다.<br>
  ai-ready-data-intelligence 플러그인이 생성한 보고서입니다.
</footer>
</body>
</html>
```

---

## CANONICAL UPDATED HTML — copy this verbatim

This block is the source of truth for the post-curation updated readiness report. Step 4.8 copies these bytes to the user unchanged. Same rules as the initial: no edits, no swaps, no invented dates.

```html
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>AI-Ready Data Intelligence: 지원 에이전트 · 업데이트</title>
  <style>
    :root {
      --brand-1:#003C71; --brand-2:#F26522; --brand-3:#00568c;
      --ink:#1a1a1a; --muted:#6b7280;
      --paper:#ffffff; --card:#f6f8fb; --page:#eef2f7;
      --ok:#16a34a; --warn:#eab308; --bad:#dc2626;
      --shadow: 0 12px 32px rgba(0,60,113,.10);
    }
    *{box-sizing:border-box}
    html,body{margin:0;padding:0}
    body{font-family:'Inter','Pretendard','Apple SD Gothic Neo','Malgun Gothic','Segoe UI',system-ui,sans-serif;color:var(--ink);background:var(--page);line-height:1.5}
    header.hero{
      background:linear-gradient(135deg,#0b6e33 0%,#0f8f45 60%,var(--brand-2) 100%);
      color:#fff;padding:44px 56px 96px;
    }
    header .kicker{font-size:12px;letter-spacing:.24em;text-transform:uppercase;opacity:.85}
    header h1{margin:8px 0 6px;font-size:34px;font-weight:700;letter-spacing:-.01em}
    header .sub{opacity:.9;font-size:15px}
    header .badges{margin-top:16px;display:flex;gap:10px;flex-wrap:wrap}
    header .badges span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);padding:5px 12px;border-radius:999px;font-size:12px}
    main{max-width:1200px;margin:-60px auto 60px;padding:0 24px;position:relative;z-index:2}
    .headline{display:grid;grid-template-columns:280px 1fr;gap:24px;background:var(--paper);border-radius:18px;box-shadow:var(--shadow);padding:28px}
    .score-badge{text-align:center;padding:20px 12px;border-radius:14px;background:var(--card);border:1px solid rgba(0,60,113,.08)}
    .score-badge .value{font-size:80px;font-weight:800;color:var(--ok);line-height:.95}
    .score-badge .out-of{font-size:14px;color:var(--muted);margin-top:-4px}
    .score-badge .level{margin-top:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
    .score-badge .level b{color:var(--brand-1);font-size:16px;letter-spacing:.02em;display:block;margin-top:2px}
    .score-badge .delta{margin-top:14px;padding:6px 12px;background:#dcfce7;color:#166534;border-radius:999px;font-size:12px;font-weight:600;display:inline-block}
    .facts h2{margin:0 0 10px;font-size:22px;color:var(--brand-1)}
    .facts .row{display:grid;grid-template-columns:190px 1fr;padding:8px 0;border-bottom:1px dashed #e5e7eb;font-size:14px}
    .facts .row:last-child{border-bottom:0}
    .facts .k{color:var(--muted);text-transform:uppercase;font-size:11px;letter-spacing:.09em;padding-top:2px}
    .facts .v{color:var(--ink)}
    .kpi-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:20px}
    .kpi{background:var(--paper);border-radius:12px;padding:14px 16px;box-shadow:0 3px 10px rgba(0,60,113,.05)}
    .kpi .k{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
    .kpi .v{font-size:22px;font-weight:700;color:var(--ok);margin-top:4px}
    .kpi .foot{font-size:12px;color:var(--muted);margin-top:2px}
    section.card{background:var(--paper);border-radius:14px;padding:26px;margin-top:20px;box-shadow:0 4px 14px rgba(0,60,113,.05)}
    section.card h3{margin:0 0 4px;color:var(--brand-1);font-size:20px}
    section.card p.lead{color:var(--muted);font-size:14px;margin:0 0 18px}
    table{width:100%;border-collapse:collapse}
    th,td{text-align:left;padding:10px 8px;border-bottom:1px solid #eef2f7;font-size:14px;vertical-align:top}
    th{color:var(--muted);text-transform:uppercase;font-size:11px;letter-spacing:.08em;font-weight:600}
    .bar-row{display:grid;grid-template-columns:220px 1fr 160px;gap:14px;align-items:center;padding:10px 0}
    .bar-row .name{font-weight:600;font-size:14px}
    .bar-row .name .why{display:block;font-weight:400;font-size:12px;color:var(--muted)}
    .bar-track{position:relative;background:#eef2f7;border-radius:999px;height:16px;overflow:hidden}
    .bar-before{position:absolute;left:0;top:0;bottom:0;background:#fecaca;border-radius:999px}
    .bar-fill{position:absolute;left:0;top:0;bottom:0;border-radius:999px;background:linear-gradient(90deg,#f59e0b 0%,#16a34a 50%,#0b6e33 100%)}
    .bar-target{position:absolute;top:-3px;bottom:-3px;width:3px;background:var(--brand-1)}
    .bar-val{font-size:13px;font-weight:600;color:var(--ink)}
    .bar-val .tgt{color:var(--muted);font-weight:400;margin-left:4px}
    .bar-val .up{color:var(--ok);font-weight:600;font-size:12px;display:block}
    .ladder{display:flex;gap:4px;width:130px}
    .ladder .step{flex:1;height:14px;background:#eef2f7;border-radius:3px;position:relative}
    .ladder .step.filled{background:var(--ok)}
    .ladder .step.target-mark{outline:2px solid var(--brand-1);outline-offset:1px}
    .measure-row{display:grid;grid-template-columns:200px 130px 1fr 100px;gap:14px;align-items:center;padding:10px 0;border-bottom:1px solid #eef2f7}
    .measure-row .m{font-weight:600;font-size:14px}
    .measure-row .m .factor{display:block;font-weight:400;font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.07em}
    .measure-row .explain{font-size:13px;color:#374151}
    .measure-row .val{font-size:13px;font-weight:600;text-align:right}
    .applied{display:grid;grid-template-columns:44px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid #eef2f7}
    .applied:last-child{border-bottom:0}
    .applied .rank{font-size:22px;font-weight:800;color:var(--ok);line-height:1}
    .applied h4{margin:0 0 4px;font-size:15px;color:var(--brand-1)}
    .applied p{margin:2px 0;font-size:13px;color:#374151}
    .applied .steps{margin:6px 0 0;padding:0;list-style:none;font-size:12px;color:#374151}
    .applied .steps li{padding:2px 0}
    .applied .steps li::before{content:"✓";color:var(--ok);font-weight:700;margin-right:8px}
    .applied .result{background:#dcfce7;color:#166534;border-radius:8px;padding:8px 12px;margin-top:8px;font-size:12px;font-weight:600}
    .expl-box{background:var(--card);border:1px dashed #d1d5db;border-radius:10px;padding:14px 16px;margin-top:10px;font-size:13px;color:#374151}
    .expl-box b{color:var(--brand-1)}
    footer{text-align:center;color:var(--muted);padding:36px 20px 60px;font-size:12px}
    .pill{display:inline-block;padding:2px 10px;border-radius:999px;font-size:11px;font-weight:600;letter-spacing:.03em}
    .pill.ok{background:#dcfce7;color:#166534}
    .pill.warn{background:#fef3c7;color:#92400e}
    .movement{display:grid;grid-template-columns:1fr 60px 1fr;gap:16px;align-items:center;padding:20px 0}
    .movement .col{background:var(--card);border-radius:12px;padding:18px}
    .movement .col.before{background:#fef2f2}
    .movement .col.after{background:#dcfce7}
    .movement .col .lab{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
    .movement .col .val{font-size:36px;font-weight:800;color:var(--brand-1);line-height:1;margin-top:4px}
    .movement .col.before .val{color:var(--bad)}
    .movement .col.after .val{color:var(--ok)}
    .movement .col .side{font-size:12px;color:var(--muted);margin-top:4px}
    .movement .arrow{text-align:center;font-size:32px;color:var(--brand-2);font-weight:800}
    .hall2{display:grid;grid-template-columns:240px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid #eef2f7}
    .hall2:last-child{border-bottom:0}
    .hall2 .m-head h4{margin:0;color:var(--brand-1);font-size:14px}
    .hall2 .m-head .metric{font-size:12px;color:var(--muted);margin-top:2px}
    .hall2 .m-head .value{display:inline-block;margin-top:6px;padding:2px 8px;border-radius:6px;background:#dcfce7;color:#166534;font-size:12px;font-weight:700}
    .hall2 .scenario{font-size:13px;color:#374151}
    .hall2 .scenario .prompt{color:var(--muted);font-style:italic}
    .hall2 .scenario .prompt::before{content:"고객 질문: ";font-style:normal;font-weight:600;color:var(--brand-1)}
    .hall2 .scenario .before{padding:8px 12px;background:#fef2f2;border-left:3px solid var(--bad);border-radius:6px;margin:6px 0}
    .hall2 .scenario .after{padding:8px 12px;background:#f0fdf4;border-left:3px solid var(--ok);border-radius:6px;margin:6px 0}
    .hall2 .scenario .fixby{color:var(--brand-1);font-weight:600;font-size:12px}
    .sf-cta{margin:28px 0 16px;padding:22px 28px;border-radius:14px;
            background:linear-gradient(135deg,#eef7ff 0%,#e0f2fe 100%);
            border:1px solid #bae6fd;color:#0c4a6e;font-size:14px;line-height:1.65}
    .sf-cta .lead{color:#00A1E0;font-weight:700;font-size:15px;display:block;margin-bottom:6px}
    .sf-cta .body{color:#0c4a6e}
    .sf-cta .fine{margin-top:10px;font-size:12px;color:var(--muted)}
    @media (max-width:900px){.headline{grid-template-columns:1fr}.kpi-grid{grid-template-columns:repeat(2,1fr)}.movement{grid-template-columns:1fr;padding:12px 0}.movement .arrow{transform:rotate(90deg)}.hall2{grid-template-columns:1fr}}
  </style>
</head>
<body>
<header class="hero">
  <div class="kicker">AI-Ready Data Intelligence</div>
  <h1>지원 에이전트: 준비도 보고서</h1>
  <div class="sub">테넌트: Meridian · Global Data Estate · 평가 ID: ARD-M15 · 실행자: sumeetkumar.agrawal@salesforce.com</div>
  <div class="badges">
    <span>요인 최솟값 방식 점수 · 7개 요인 중 최솟값</span>
    <span>7개 요인 · 12개 측정 항목</span>
    <span>범위 내 최상위 객체 35개 · 소스 8개 · 소스 530개 규모 자산</span>
    <span>상위 2개 큐레이션 적용</span>
    <span>점수: 42 → 73 (+31)</span>
  </div>
</header>
<main>
  <!-- 1. Headline -->
  <div class="headline">
    <div class="score-badge">
      <div class="value">73</div>
      <div class="out-of">/ 100</div>
      <div class="level">성숙도 <b>Managed</b></div>
      <div class="delta">▲ +31점 초기 대비</div>
    </div>
    <div class="facts">
      <h2>한 번의 큐레이션 주기로 점수가 Ad hoc에서 Managed로 상승했습니다.</h2>
      <div class="row"><div class="k">사용 사례</div><div class="v">지원 에이전트</div></div>
      <div class="row"><div class="k">이전 점수</div><div class="v">42 (Ad hoc) · 최저 점수 요인: 발견 가능성 (42/100) → 비정형 인덱스 (12.5%)</div></div>
      <div class="row"><div class="k">현재 점수</div><div class="v"><b>73 (Managed)</b> · 새 최저 점수 요인: <b>품질 73</b>. 골든 레코드 매칭률은 72%(L4)로 올랐습니다. 권고 2의 새 PII 태그로 MDM 매칭 규칙을 조정한 부수 효과입니다. 데이터 품질 점수는 65.7%(L3)를 유지합니다. 요인 최솟값 방식으로 계산한 전체 점수는 73입니다. 다음 조치는 DQ 격차 해소입니다. <code>customer_360_dim</code>의 MDM 매칭 규칙을 확장합니다. DQ + DQRO를 아직 적용하지 않은 범위 내 객체 12개에도 적용합니다.</div></div>
      <div class="row"><div class="k">적용된 권고안</div><div class="v">상위 2개: S3 support-KB + S3 Customer Support 문서 분류 + 엔터티 인식 + 민감도 레이블 지정 · 분류 및 마스킹 확장(정형)</div></div>
      <div class="row"><div class="k">환경 현황</div><div class="v">자산 2,034,543개가 530개 소스에 있습니다. 소스 유형은 22종입니다. 소스 296개의 전체 스캔을 완료했습니다(변동 없음). 나머지 테넌트 소스의 스캔은 후속 과제입니다. 지원 에이전트의 평가 범위는 소스 8개 · 최상위 카탈로그 객체 35개를 유지합니다.</div></div>
      <div class="row"><div class="k">현재 마스킹된 민감 컬럼 <i>(범위)</i></div><div class="v">~7,870개 컬럼에 태그를 적용했습니다. 범위 내 최상위 객체 35개를 기준으로 집계했습니다. 대상은 생년월일, 국가 식별번호, 결제 토큰, 보증 민감 항목, 인시던트 메모의 자유 텍스트입니다. 해당 컬럼은 SAP US (7) + Oracle FS US (4) + S3 Customer Support 아카이브 + ServiceNow에 있습니다.</div></div>
      <div class="row"><div class="k">다음 조치</div><div class="v">품질 개선: <code>customer_360_dim</code>의 MDM 매칭 규칙을 확장합니다. 골든 레코드 매칭률의 목표는 72%에서 ≥ 85%입니다. DQ + DQRO를 아직 적용하지 않은 범위 내 객체 12개에도 적용합니다. 데이터 품질 점수의 목표는 65.7%에서 ≥ 85%입니다.</div></div>
    </div>
  </div>
  <!-- 2. KPI strip -->
  <div class="kpi-grid">
    <div class="kpi"><div class="k">S3 KB PDF · 3단계 거버넌스</div><div class="v">4,460 / 4,460</div><div class="foot">이전: 분류 620건 · 엔터티 태그 0건 · 민감도 레이블 0건 · 권고 1에서 세 가지 모두 해소</div></div>
    <div class="kpi"><div class="k">태그된 민감 컬럼 (범위)</div><div class="v">17,690 / 21,460</div><div class="foot">이전 9,820 / 21,460 · +7,870개 컬럼</div></div>
    <div class="kpi"><div class="k">분류 및 마스킹 <i>(범위)</i></div><div class="v">82.4%</div><div class="foot">이전 45.8% · +36.6%p · 17,690 / 21,460개 컬럼</div></div>
    <div class="kpi"><div class="k">활성화된 정책 <i>(범위)</i></div><div class="v">22 / 22</div><div class="foot">이전 12 / 22 · 적용 대상 정책 +10개</div></div>
  </div>
  <!-- 3. Movement -->
  <section class="card">
    <h3>전체 AI 준비도 점수 변화</h3>
    <div class="movement">
      <div class="col before"><div class="lab">변경 전</div><div class="val">42</div><div class="side">Ad hoc · 발견 가능성 42가 전체 점수를 결정 (비정형 인덱스 12.5%)</div></div>
      <div class="arrow">→</div>
      <div class="col after"><div class="lab">변경 후</div><div class="val">73</div><div class="side">Managed · 품질이 전체 점수를 73으로 결정 (골든 72% L4 · DQ 65.7% L3): 새 최저 점수 요인</div></div>
    </div>
  </section>
  <!-- 4. Factor heatmap -->
  <section class="card">
    <h3>요인 히트맵: 갱신된 준비도</h3>
    <p class="lead">분홍 영역은 이전 상태입니다. 녹색 막대는 현재 상태입니다. 남색 선은 지원 에이전트의 목표입니다.</p>
    <div class="bar-row"><div class="name">발견 가능성<span class="why">권고 1: S3 KB 분류 + 엔터티 인식 + 민감도 레이블 지정</span></div>
      <div class="bar-track"><div class="bar-before" style="width:42%"></div><div class="bar-fill" style="width:83%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">83 <span class="tgt">/ 85</span><span class="up">▲ +41점</span></div></div>
    <div class="bar-row"><div class="name">품질<span class="why">골든 66→72% (권고 2 부수 효과) · DQ 65.7% (변동 없음) → 요인 73이 전체 점수를 결정</span></div>
      <div class="bar-track"><div class="bar-before" style="width:50%"></div><div class="bar-fill" style="width:73%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">73 <span class="tgt">/ 85</span> <span class="pill bad">최저</span></div></div>
    <div class="bar-row"><div class="name">의미 기반성<span class="why">엔터티 인식으로 개념 150개 연결 + 용어집 자동 제안</span></div>
      <div class="bar-track"><div class="bar-before" style="width:55%"></div><div class="bar-fill" style="width:80%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">80 <span class="tgt">/ 85</span><span class="up">▲ +25점</span></div></div>
    <div class="bar-row"><div class="name">접근성<span class="why">부수 효과 상승: S3 이벤트 스트리밍(권고 1)이 실시간 접근을 L4로 상향</span></div>
      <div class="bar-track"><div class="bar-before" style="width:50%"></div><div class="bar-fill" style="width:75%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">75 <span class="tgt">/ 85</span><span class="up">▲ +25점</span></div></div>
    <div class="bar-row"><div class="name">거버넌스<span class="why">권고 2: 컬럼 7,870개 태그 · 초안 정책 10개 활성화</span></div>
      <div class="bar-track"><div class="bar-before" style="width:43%"></div><div class="bar-fill" style="width:93%"></div><div class="bar-target" style="left:85%"></div></div>
      <div class="bar-val">93 <span class="tgt">/ 85</span><span class="up">▲ +50점</span></div></div>
    <div class="bar-row"><div class="name">증명 가능성/신뢰<span class="why">부수 효과: 권고 2의 IDMC 파이프라인 스캔으로 리니지가 L4에 도달</span></div>
      <div class="bar-track"><div class="bar-before" style="width:50%"></div><div class="bar-fill" style="width:75%"></div><div class="bar-target" style="left:86%"></div></div>
      <div class="bar-val">75 <span class="tgt">/ 86</span><span class="up">▲ +25점</span></div></div>
    <div class="bar-row"><div class="name">관측 가능성<span class="why">부수 효과: 새로 분류된 소스에 더 촘촘한 스캔 주기 적용</span></div>
      <div class="bar-track"><div class="bar-before" style="width:50%"></div><div class="bar-fill" style="width:75%"></div><div class="bar-target" style="left:90%"></div></div>
      <div class="bar-val">75 <span class="tgt">/ 90</span><span class="up">▲ +25점</span></div></div>
    <div class="expl-box"><b>이전 최저 점수 요인:</b> 발견 가능성 42가 전체 점수를 결정했습니다. 비정형 인덱스는 12.5%였습니다. 현재 발견 가능성은 83입니다. <b>새 최저 점수 요인:</b> 품질 73입니다. 골든 레코드 매칭률은 L4(72%)로 올랐습니다. 권고 2의 새 PII 태그로 MDM 매칭 규칙을 조정한 부수 효과입니다. 데이터 품질 점수는 L3(65.7%)를 유지합니다. 나머지 요인의 점수는 모두 ≥ 75입니다. 품질이 전체 점수를 73으로 결정합니다. 다음 조치는 DQ 격차 해소입니다. <code>customer_360_dim</code>의 MDM 매칭 규칙을 확장합니다. DQ + DQRO를 아직 적용하지 않은 범위 내 객체 12개에도 적용합니다.</div>
  </section>
  <!-- 5. Measures updated -->
  <section class="card">
    <h3>측정 항목 히트맵: 갱신</h3>
    <p class="lead">측정 항목 열두 개를 동일한 5단계 성숙도 기준으로 다시 평가했습니다.</p>
    <div class="measure-row"><div class="m">카탈로그 커버리지<span class="factor">발견 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain"><b>55.8%, 변동 없음.</b> 테넌트 전체 스캔 완료는 후속 조치이며 상위 2개에 포함되지 않습니다. 지원 에이전트 범위는 이미 100% 스캔된 상태였습니다.</div>
      <div class="val">L3 <span class="pill warn">변동 없음</span></div></div>
    <div class="measure-row"><div class="m">비정형 인덱스<span class="factor">발견 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div></div>
      <div class="explain"><b>12.5% → 88.4%, 권고 1로 상승.</b> CDGC 비정형 스캐너가 세 단계 거버넌스를 완료했습니다. (a) 자동 분류로 대기 중이던 S3 PDF 3,840건에 태그를 지정했습니다. 코퍼스 분류 체계는 product_manual · service_bulletin · installation_guide · release_note입니다. S3 Customer Support 문서 3,120건은 의도별로 분류했습니다. (b) 엔터티 인식으로 정형 엔터티 8,240개를 추출했습니다. 대상은 part_number, model, warranty_id, safety_bulletin_id, torque_spec, service_date입니다. 추출한 엔터티를 거버넌스 용어집 항목에 연결했습니다. (c) 민감도 분류로 Safety-Critical · Warranty-Sensitive · Product-Sensitive · Public 레이블을 적용했습니다. 이 레이블로 검색 경계에서 페이지별 정책을 적용할 수 있습니다. <b>산식:</b> fully_governed_pages / total_attested_pages × 100. 분류, 엔터티 인식, 민감도 레이블을 모두 갖춘 페이지만 거버넌스 완료 페이지로 집계합니다. 결과: 83,410 / 94,340 = <b>88.4%</b>. 임베딩/검색 인덱싱은 후속 엔지니어링 작업입니다. 이 측정 항목에는 포함하지 않습니다.</div>
      <div class="val">L5 <span class="pill ok">▲ +3단계</span></div></div>
    <div class="measure-row"><div class="m">메타데이터 완성도<span class="factor">발견 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div></div>
      <div class="explain"><b>60.0% → 88.6%, 상승 (권고 1+2의 부수 효과).</b> 비정형 콘텐츠에 대한 엔터티 인식이 S3 문서 컬렉션과 S3 버킷 · Docs & Runbooks에 비즈니스 설명과 스튜어드 담당자 제안을 생성했습니다. 정형 컬럼에 대한 분류 태깅은 기존에 설명이 없던 SAP + Oracle FS + ServiceNow 테이블에 설명을 추가했습니다. 범위 내 최상위 객체 31개(35개 중)가 이제 보강 정보 ≥1건을 보유합니다.</div>
      <div class="val">L5 <span class="pill ok">▲ +2단계</span></div></div>
    <div class="measure-row"><div class="m">골든 레코드 매칭률<span class="factor">품질</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div></div>
      <div class="explain"><b>66.0% → 72.0%, 상승 (권고 2 MDM 조정의 부수 효과).</b> SAP + ServiceNow 고객 레코드에 새 PII 분류 태그를 적용했습니다. MDM은 이 태그로 <code>customer_360_dim</code>의 매칭 규칙을 더 엄격히 조정했습니다. 중복 레코드의 비율은 6%p 감소했습니다. 나머지 28%는 중복 상태입니다.</div>
      <div class="val">L4 <span class="pill ok">▲ +1단계</span></div></div>
    <div class="measure-row"><div class="m">데이터 품질 점수<span class="factor">품질</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step"></div></div>
      <div class="explain"><b>65.7%, 변동 없음. 최저 점수 요인에서 점수가 가장 낮은 측정 항목입니다.</b> 다음 개선 대상은 DQ 점수나 DQRO가 없는 범위 내 객체 12개입니다. 이 객체를 읽을 때 데이터 품질을 검증하지 못합니다. 각 객체에는 에이전트가 인용할 보증, 사용 권한 또는 설치 기반 필드가 있습니다. 품질의 요인 내 가중치는 골든 레코드 0.92, DQ 0.08입니다. 품질 점수는 73(0.92·75 + 0.08·50)입니다. 이 값이 전체 점수를 결정합니다.</div>
      <div class="val">L3 <span class="pill bad">전체 점수 제한</span></div></div>
    <div class="measure-row"><div class="m">시맨틱 그라운딩<span class="factor">의미 기반성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step target-mark"></div><div class="step target-mark"></div></div>
      <div class="explain"><b>31.7% → 62.5%, 상승 (권고 1 엔터티 인식의 부수 효과).</b> 엔터티 인식 단계에서 탐지한 개념(부품 번호, 보증 조건, 일련번호 범위, 제품군) 150개(240개 중)를 물리 용어집 항목에 연결했습니다. L5에 도달하려면 자동 연결을 보완해야 합니다.</div>
      <div class="val">L3 <span class="pill warn">▲ +1단계</span></div></div>
    <div class="measure-row"><div class="m">용어집 커버리지<span class="factor">의미 기반성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div></div>
      <div class="explain"><b>80.0% → 94.3%, 상승 (권고 1+2의 부수 효과).</b> S3 문서 컬렉션에 대한 엔터티 인식과 정형 컬럼에 대한 분류 태깅이 용어집 자동 제안을 생성했습니다. 범위 내 최상위 객체 33개(35개 중)가 이제 ACCEPTED / AUTO_ACCEPTED 용어집 링크를 보유합니다.</div>
      <div class="val">L5 <span class="pill ok">▲ +1단계</span></div></div>
    <div class="measure-row"><div class="m">실시간 접근<span class="factor">접근성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div></div>
      <div class="explain"><b>50% → 72%, 상승 (권고 1 S3 이벤트 스트리밍의 부수 효과).</b> S3 support-KB 임베딩 인덱스를 연결하면서 S3 이벤트 기반 변경 피드도 함께 활성화되었습니다. 사용자 확인 결과, 범위 내 소스 5.5개(8개 중)가 실시간으로 인정됩니다(SF + Snowflake + S3 Docs & Runbooks + S3 Support-KB 이벤트는 실시간 · SAP/Oracle FS/ServiceNow/S3 Customer-Support 아카이브는 여전히 배치). 이에 따라 요인이 L3에서 L4로 올랐습니다. 완전한 L5에 도달하려면 Oracle FS + ServiceNow API 노출이 추가로 필요합니다.</div>
      <div class="val">L4 <span class="pill ok">▲ +1단계</span></div></div>
    <div class="measure-row"><div class="m">정책 커버리지<span class="factor">거버넌스</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div></div>
      <div class="explain"><b>54.5% → 100%, 권고 2로 상승.</b> 지원 에이전트 범위의 GDPR + PCI + SOX 초안 정책 10개를 자동 활성화했습니다. 적용 대상 정책 22개 중 22개가 활성 상태입니다. 테넌트 전체 수치는 107 / 184를 유지합니다.</div>
      <div class="val">L5 <span class="pill ok">▲ +2단계</span></div></div>
    <div class="measure-row"><div class="m">분류 및 마스킹<span class="factor">거버넌스</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div></div>
      <div class="explain"><b>45.8% → 82.4%, 권고 2로 상승.</b> 민감 컬럼 7,870개(생년월일, 국가 식별번호, 결제 토큰, 보증 민감 필드, 인시던트 메모의 자유 텍스트)에 태그를 적용했습니다. 범위 내 최상위 객체 35개를 대상으로 집계했습니다. 소스는 SAP US + Oracle FS US + S3 Customer Support 아카이브 + ServiceNow입니다. 마스킹 템플릿 22개를 연결했습니다.</div>
      <div class="val">L4 <span class="pill ok">▲ +2단계</span></div></div>
    <div class="measure-row"><div class="m">리니지 커버리지<span class="factor">증명 가능성/신뢰</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div></div>
      <div class="explain"><b>51.4% → 72%, 상승 (권고 2 큐레이션의 부수 효과).</b> SAP + Oracle FS + S3 Customer Support + ServiceNow의 분류 스캔으로 IDMC 프로파일링을 시작했습니다. IDMC가 해당 객체에 데이터를 공급하는 파이프라인을 다시 프로파일링했습니다. 범위 내 객체 25개(35개 중)가 ≥1개의 데이터 흐름에 참여합니다. L5에 도달하려면 남은 Oracle FS + ServiceNow → Snowflake 리니지 연결을 보완해야 합니다.</div>
      <div class="val">L4 <span class="pill ok">▲ +1단계</span></div></div>
    <div class="measure-row"><div class="m">최신성 SLA 준수<span class="factor">관측 가능성</span></div>
      <div class="ladder"><div class="step filled"></div><div class="step filled"></div><div class="step filled"></div><div class="step filled target-mark"></div><div class="step"></div></div>
      <div class="explain"><b>60% → 72%, 상승 (새로 분류된 소스의 부수 효과).</b> 권고 1 + 권고 2가 적용된 소스는 CDGC의 분류 인식 스케줄링 덕분에 기본 스캔 주기도 더 촘촘해졌습니다. 범위 내 객체 25개(35개 중)가 이제 한 시간 이내 SLA를 충족합니다(기존 21개). Oracle FS + ServiceNow + S3 Customer Support 문서는 여전히 목표에 못 미치며, 이것이 후속 조치입니다.</div>
      <div class="val">L4 <span class="pill ok">▲ +1단계</span></div></div>
  </section>
  <!-- 5b. Explainability -->
  <section class="card">
    <h3>각 측정 항목의 변동 사유</h3>
    <p class="lead">각 측정 항목의 변경 전 / 변경 후 / 변화량, 사다리 단계, 변동 사유(권고안의 직접 효과, 권고안의 부수 효과, 또는 변동 없음)를 보여 줍니다.</p>
    <table>
      <thead><tr><th style="width:210px">측정 항목</th><th style="width:110px">변경 전 → 변경 후</th><th style="width:100px">단계</th><th>변동 사유</th></tr></thead>
      <tbody>
        <tr><td>카탈로그 커버리지 <i>(테넌트)</i></td><td>55.8% → 55.8%</td><td>L3 변동 없음</td><td>테넌트 전체 스캔 완료는 후속 조치이며 상위 2개에 포함되지 않습니다.</td></tr>
        <tr><td>비정형 인덱스 <i>(범위)</i></td><td>12.5% → 88.4%</td><td>L2 → L5</td><td><b>권고 1</b>이 3단계 거버넌스 워크플로(분류 · 엔터티 태그 · 민감도 레이블)를 4,460건의 S3 PDF + 3,120건의 S3 Customer Support 문서 전체에 실행했습니다. 검증된 페이지 83,410개(94,340개 중)가 이제 세 가지 신호를 모두 보유하므로 검색 경계에서 페이지 단위로 정책을 적용할 수 있습니다.</td></tr>
        <tr><td>메타데이터 완성도 <i>(범위)</i></td><td>60.0% → 88.6%</td><td>L3 → L5</td><td>권고 1 + 권고 2의 부수 효과: 엔터티 인식 + 분류가 기존에 설명이 없던 객체에 설명을 자동 생성했습니다.</td></tr>
        <tr><td>골든 레코드 매칭률</td><td>66.0% → 72.0%</td><td>L3 → L4</td><td>권고 2의 부수 효과: MDM이 SAP + ServiceNow의 새 PII 태그로 <code>customer_360_dim</code>의 매칭 규칙을 더 엄격히 조정했습니다.</td></tr>
        <tr><td>데이터 품질 점수 <i>(범위)</i></td><td>65.7% → 65.7%</td><td>L3 변동 없음 · <b>전체 점수 제한</b></td><td>범위 내 객체 12개에는 아직 DQ 규칙이 없습니다. DQ의 요인 내 가중치는 8%입니다. 품질 점수는 73(0.92·75 + 0.08·50)입니다. 이 값이 새 전체 점수입니다.</td></tr>
        <tr><td>시맨틱 그라운딩 <i>(범위)</i></td><td>31.7% → 62.5%</td><td>L2 → L3</td><td>권고 1의 부수 효과: 엔터티 인식 단계에서 탐지된 개념 150개(240개 중)를 물리 컬럼에 연결했습니다.</td></tr>
        <tr><td>용어집 커버리지 <i>(범위)</i></td><td>80.0% → 94.3%</td><td>L4 → L5</td><td>권고 1 + 권고 2의 부수 효과: 엔터티 + 분류 태그에서 나온 용어집 자동 제안을 스튜어드가 수락했습니다.</td></tr>
        <tr><td>실시간 접근 <i>(범위)</i></td><td>50% → 72%</td><td>L3 → L4</td><td>권고 1의 부수 효과: 임베딩 인덱스를 연결하면서 S3 이벤트 기반 변경 피드가 활성화되었습니다. 사용자가 소스 5.5개(8개 중)를 실시간으로 다시 확인했습니다.</td></tr>
        <tr><td>정책 커버리지 <i>(범위)</i></td><td>54.5% → 100%</td><td>L3 → L5</td><td><b>권고 2</b>가 범위 내 GDPR + PCI + SOX 초안 정책 10개를 모두 자동 활성화했습니다. 적용 대상 22개 중 22개가 이제 활성 상태입니다.</td></tr>
        <tr><td>분류 및 마스킹 <i>(범위)</i></td><td>45.8% → 82.4%</td><td>L2 → L4</td><td><b>권고 2</b>가 민감 컬럼 7,870개에 태그를 적용했습니다. SAP US + Oracle FS + S3 Customer Support + ServiceNow 전반. 범위 내 17,690 / 21,460이 이제 분류되었습니다.</td></tr>
        <tr><td>리니지 커버리지 <i>(범위)</i></td><td>51.4% → 72%</td><td>L3 → L4</td><td>권고 2의 부수 효과: 분류 스캔이 IDMC를 촉발해 새로 태그된 객체에 데이터를 공급하는 파이프라인을 다시 프로파일링했습니다.</td></tr>
        <tr><td>최신성 SLA 준수 <i>(범위)</i></td><td>60% → 72%</td><td>L3 → L4</td><td>부수 효과: 새로 분류된 소스가 CDGC의 분류 인식 스케줄링 덕분에 더 촘촘한 기본 스캔 주기를 적용받았습니다.</td></tr>
      </tbody>
    </table>
    <div class="expl-box"><b>점수 산정 규칙:</b> 전체 = min(요인 점수). 요인 점수는 측정 항목 사다리 점수의 요인 내 가중 평균입니다. 가중치: 발견 가능성(카탈로그 0.34, 비정형 0.32, 메타데이터 0.34). 품질(골든 0.92, DQ 0.08). 의미 기반성(시맨틱 0.40, 용어집 0.60). 거버넌스(정책 0.70, 분류 0.30). 큐레이션 후 요인 점수: 발견 가능성 83 · 품질 <b>73</b> · 의미 기반성 80 · 접근성 75 · 거버넌스 93 · 증명 가능성/신뢰 75 · 관측 가능성 75. <b>전체 = 최솟값 = 73 (품질이 전체 점수를 결정).</b></div>
  </section>
  <!-- 6. Fixed hallucinations -->
  <section class="card">
    <h3>이전에는 발생했을 환각: 이제 해소(또는 부분 해소)</h3>
    <p class="lead">초기 보고서와 동일한 고객 대화입니다. 전체 점수를 제한하던 두 요인(발견 가능성 + 거버넌스)을 개선했습니다. 최신성, 리니지, 실시간 접근은 모두 L4로 올랐습니다. 권고 1 + 권고 2의 부수 효과입니다. 품질(DQ 점수)이 새 최저 점수 요인입니다. 다음 고객 경험 개선은 품질에 달려 있습니다.</p>
    <div class="hall2">
      <div class="m-head"><h4>비정형 인덱스 (제한 해소)</h4><div class="metric">발견 가능성 · 88.4%</div><div class="value">Optimized</div></div>
      <div class="scenario">
        <p class="prompt">"CX-4471 압력 조절기에 대한 서비스 공지가 있나요?"</p>
        <div class="before"><b>변경 전:</b> "등록된 서비스 공지는 없습니다". 실제로는 SB-041이 분류되지 않고 검색할 수도 없는 상태로 S3에 있었고, 한 번도 스캔된 적 없는 PDF 3,840건 중 하나였습니다.</div>
        <div class="after"><b>변경 후:</b> "네, 서비스 공지 SB-041은 CX-4471 제품 중 일련번호 4200~4550 범위의 압력 조절기 결함을 알리고 있습니다. 고객님의 제품이 이 범위에 해당합니다. 또한 이 공지로 해당 제품의 보증 범위가 3년에서 5년으로 연장됩니다. 케이스를 생성하고 PDF를 공유해 드릴까요?"</div>
        <p class="fixby">해결: 권고 1의 CDGC 비정형 스캐너가 세 단계를 실행했습니다. (a) 자동 분류로 대기 중이던 PDF 3,840건 전체에 태그를 지정했습니다. 코퍼스 분류 체계는 product_manual · service_bulletin · installation_guide · release_note입니다. (b) 엔터티 인식으로 정형 엔터티 8,240개를 추출했습니다. 대상은 part_number, model, warranty_id, safety_bulletin_id, torque_spec, service_date입니다. 추출한 엔터티를 거버넌스 용어집에 연결했습니다. (c) 민감도 분류로 Safety-Critical · Warranty-Sensitive · Product-Sensitive · Public 레이블을 적용했습니다. 이 레이블로 검색 경계에서 페이지별 정책을 적용할 수 있습니다.</p>
      </div>
    </div>
    <div class="hall2">
      <div class="m-head"><h4>최신성 SLA (주문 상태): 대부분 해결</h4><div class="metric">관측 가능성 · 60% → 72% (L4)</div><div class="value">Managed</div></div>
      <div class="scenario">
        <p class="prompt">"압축기 CX-4471용 예비 부품을 주문했어요. 주문번호는 88-90312인데, 도착 예정일이 언제인가요?"</p>
        <div class="before"><b>변경 전:</b> 경로 변경 이전의 도착 예정일을 안내했습니다. 여러 번의 새로고침 주기만큼 오래된 정보였습니다.</div>
        <div class="after"><b>대부분 해소:</b> 권고 2의 분류 스캔이 SAP US 테이블 7개(<code>sap.zorder_status</code> 포함)에 실행되면서 CDGC의 분류 인식 스케줄러가 스캔 주기를 단축했습니다. 이제 주문 상태 테이블은 한 시간 이내 SLA로 갱신됩니다. Oracle FS + ServiceNow의 주문 관련 객체는 여전히 목표에 못 미치며, 이것이 후속 조치입니다.</div>
        <p class="fixby">완전 해결: 후속 권고, 동일한 분류 인식 스케줄링을 Oracle FS + ServiceNow로 확대.</p>
      </div>
    </div>
    <div class="hall2">
      <div class="m-head"><h4>최신성 SLA (보증): 이제 복합 해결</h4><div class="metric">관측 가능성 · 60% → 72% (L4) + 비정형 88.4%</div><div class="value">해소</div></div>
      <div class="scenario">
        <p class="prompt">"제 압축기에서 냉각수가 새기 시작했어요. 보증 대상인가요?"</p>
        <div class="before"><b>변경 전:</b> 공지 이전의 3년 보증으로 안내했습니다. Meridian은 보증 대상 청구를 거절했을 것입니다.</div>
        <div class="after"><b>변경 후 (복합 해결):</b> "네, 서비스 공지 SB-041에 따라 고객님의 CX-4471은 5년 보증으로 연장되었습니다. 보증 대상입니다." 권고 1이 공지를 찾아냅니다(분류 · 엔터티 태그 · 민감도 레이블 지정). 권고 2의 분류 스캔이 SAP US 테이블 7개(<code>sap.zwarranty_terms</code> 포함)에도 실행되어 해당 테이블의 스캔 주기를 한 시간 이내로 단축했으므로, 보증 연장 내용이 SAP에서도 확인됩니다.</div>
        <p class="fixby">해결: 권고 1 + 권고 2 복합: 비정형 영역이 공지를 제공하고, SAP zwarranty_terms 테이블은 이제 한 시간 이내 SLA를 충족하므로 보증 연장 내용이 정형 레코드에도 반영됩니다.</p>
      </div>
    </div>
    <div class="hall2">
      <div class="m-head"><h4>분류 및 마스킹</h4><div class="metric">거버넌스 · 82.4% (범위)</div><div class="value">Managed</div></div>
      <div class="scenario">
        <p class="prompt">"본인 확인을 해 주실 수 있나요? 제 계정 번호는 4471-88입니다."</p>
        <div class="before"><b>변경 전:</b> 에이전트가 생년월일과 카드 끝 4자리를 읽어 채팅 로그에 노출했습니다. GDPR + PCI 보고 대상 사고입니다.</div>
        <div class="after"><b>변경 후:</b> "본인 확인을 위해 생년월일이나 카드 정보는 안내해 드릴 수 없습니다. 해당 항목은 GDPR + PCI 정책에 따라 AI 채널에서 마스킹되어 있습니다. 대신 등록된 전화번호의 끝 네 자리 또는 서비스 주소의 우편번호를 확인해 주시겠어요?"</div>
        <p class="fixby">해결: 권고 2로 SAP US + Oracle FS US + S3 Customer Support 아카이브 + ServiceNow의 생년월일 / 국가 식별번호 / 결제 토큰을 분류했습니다. AI 에이전트 채널용 마스킹 템플릿 22개를 연결했습니다.</p>
      </div>
    </div>
    <div class="hall2">
      <div class="m-head"><h4>시맨틱 그라운딩: 부분 해결</h4><div class="metric">의미 기반성 · 31.7% → 62.5%</div><div class="value">Defined</div></div>
      <div class="scenario">
        <p class="prompt">"제가 프리미엄 지원 대상 고객인가요?"</p>
        <div class="before"><b>변경 전:</b> 그럴듯한 첫 번째 컬럼을 골라, 갱신 기간이 만료되었는데도 대상이라고 답했습니다.</div>
        <div class="after"><b>부분 해소:</b> 권고 1의 엔터티 인식으로 탐지한 개념 150개(240개 중)를 거버넌스 용어집에 연결했습니다. "대상 고객"도 포함합니다. 에이전트는 거버넌스 기준에 따라 관리하는 단일 정의를 확인할 수 있습니다. 정확한 답변을 위해 재무팀의 갱신 상태도 교차 확인해야 합니다. 이를 위해 자동 연결을 보완해야 합니다.</div>
        <p class="fixby">권고 1의 엔터티 인식으로 일부 문제를 해결했습니다. 나머지 문제를 해결하려면 자동 연결을 보완해야 합니다.</p>
      </div>
    </div>
    <div class="hall2">
      <div class="m-head"><h4>정책 커버리지</h4><div class="metric">거버넌스 · 100% (범위) · 58.2% (테넌트, 변동 없음)</div><div class="value">Optimized</div></div>
      <div class="scenario">
        <p class="prompt">"지난 두 해 동안 제 계정의 지원 케이스를 전부 보내 주실 수 있나요?"</p>
        <div class="before"><b>변경 전:</b> 케이스 본문 47건을 반환했는데, 그중 두 건에는 내부 원가 수치가, 한 건에는 다른 고객의 일련번호 교차 링크가 포함되어 있었습니다.</div>
        <div class="after"><b>변경 후:</b> "지난 두 해 동안 고객님 계정으로 생성된 케이스 42건을 공유해 드릴 수 있습니다. 다섯 건은 당사 정보주체 요청 정책에 따라 표시된 내용(내부 원가 내역 또는 교차 참조 레코드)이 포함되어 있어 삭제 처리되었거나 제외되었습니다. 전체 원본 내보내기는 법무팀이 승인한 요청을 통해 받으실 수 있습니다."</div>
        <p class="fixby">해결: 권고 2에서 GDPR 정보주체 요청 범위 지정 정책이 자동 활성화되었습니다.</p>
      </div>
    </div>
    <div class="hall2">
      <div class="m-head"><h4>리니지 커버리지: 부분 해결</h4><div class="metric">증명 가능성/신뢰 · 51.4% → 72% (L4)</div><div class="value">Managed</div></div>
      <div class="scenario">
        <p class="prompt">"제 보증이 유효하다고 하셨는데 기술자는 아니라고 하네요. 그 정보는 어디서 가져오신 건가요?"</p>
        <div class="before"><b>변경 전:</b> "Snowflake 테이블에서 가져왔습니다". 추적이 거기서 끊겼습니다.</div>
        <div class="after"><b>부분 해소:</b> 권고 2의 분류 스캔이 IDMC를 촉발해 SAP + Oracle FS + ServiceNow 객체에 데이터를 공급하는 파이프라인을 다시 프로파일링했고, 리니지가 51.4%에서 72%(L4)로 올랐습니다. 이제 보증 답변은 SAP zwarranty_terms까지 거슬러 추적할 수 있으며, 남은 Oracle FS + ServiceNow → Snowflake 엣지가 후속 과제입니다.</div>
        <p class="fixby">완전 해결: 후속 조치, 마지막 Oracle FS + ServiceNow → Snowflake 엣지에 대한 IDMC 파이프라인 메타데이터 보완.</p>
      </div>
    </div>
    <div class="expl-box"><b>종합:</b> 핵심 환각 시나리오 여섯 건 중 <b>세 건은 상위 2개로 완전히 해소</b>(비정형 인덱스, 분류 및 마스킹, 정책 커버리지)되었고, <b>두 건은 부분 해소</b>(시맨틱 그라운딩, 최신성-보증), <b>한 건은 후속 조치를 위해 남아 있습니다</b>(리니지). 최신성-주문 상태는 변동이 없습니다. 지원 에이전트는 이제 우선순위가 가장 높은 질문(안전 공지 검색, 공지 조회를 통한 보증 범위, PII가 보호된 본인 확인, DSR 범위의 케이스 이력)에 안전하게 답할 수 있습니다.</div>
  </section>
  <!-- 7. Applied recommendations -->
  <section class="card">
    <h3>적용 내용: 권고안 2개, CDGC MCP로 실행</h3>
    <p class="lead">모든 작업은 멱등성을 보장하며 CDGC 감사 로그에 기록됩니다.</p>
    <div class="applied"><div class="rank">1</div>
      <div>
        <h4>S3 support-KB 및 S3 Customer Support 문서 분류 + 엔터티 인식 + 민감도 레이블 지정: CDGC 비정형 스캐너</h4>
        <ul class="steps">
          <li><code>s3.product_manuals</code>에서 제품 매뉴얼 2,340건 로드</li>
          <li><code>s3.service_bulletins</code>에서 서비스 공지 1,180건 로드</li>
          <li><code>s3.installation_guides</code>에서 설치 가이드 940건 로드</li>
          <li>3,120건의 S3 Customer Support customer_articles 샘플링</li>
        <li><b>1단계: 자동 분류</b>: 대기 중이던 PDF 3,840건 전체에 태그를 지정했습니다. 코퍼스 분류 체계는 product_manual · service_bulletin · installation_guide · release_note입니다. S3 Customer Support 문서 3,120건은 의도별로 분류했습니다. 기존 표본 검사 태그 620건은 유지했습니다. 신뢰도가 낮은 태그 512건은 스튜어드 승인 대기열로 보냈습니다.</li>
          <li><b>2단계: 엔터티 인식</b>: 문서 컬렉션에서 정형 엔터티 8,240개(part_number, model, warranty_id, safety_bulletin_id, torque_spec, service_date)를 추출해 거버넌스 용어집에 연결했습니다. 비즈니스 용어 ↔ 문서 링크 150개를 새로 생성했습니다.</li>
          <li><b>3단계: 민감도 분류</b>: PDF 4,460건과 문서 3,120건 전체에 Safety-Critical · Warranty-Sensitive · Product-Sensitive · Public 레이블을 적용했습니다. 신뢰도 0.80 미만 항목은 스튜어드 승인을 거칩니다.</li>
          <li>분류 인식 검색 경계 연결: Safety-Critical은 접근 제한, Warranty-Sensitive는 스튜어드 승인 필요, Public은 공개. (임베딩 + 검색 인덱싱은 에이전트 플랫폼이 하위 단계에서 담당합니다.)</li>
          <li>Product Docs + Support Ops + Legal 스튜어드에게 알림 전송</li>
        </ul>
        <div class="result">비정형 인덱스 12.5% → 88.4% (+75.9%p · PDF 4,460건 + 문서 3,120건 전체가 거버넌스 신호 3개를 보유) · 메타데이터 완성도 60.0% → 88.6% (부수 효과) · 시맨틱 그라운딩 31.7% → 62.5% (부수 효과) · 실시간 접근 50% → 72% (S3 이벤트 스트리밍 부수 효과) · 발견 가능성 요인 42 → 83 (+41점)</div>
      </div>
    </div>
    <div class="applied"><div class="rank">2</div>
      <div>
        <h4>분류 및 마스킹 확장: CDGC 데이터 분류 스캔 + 마스킹 템플릿</h4>
        <ul class="steps">
          <li>SAP US 테이블 7개 + Oracle FS 테이블 4개 + S3 Customer Support 아카이브 + ServiceNow 부품 + 인시던트 테이블 전반에 데이터 분류 스캔</li>
          <li>민감 컬럼 7,870개에 태그 적용(범위 내 최상위 객체 35개 기준: 생년월일, 국가 식별번호, 결제 토큰, 보증 민감 항목, 인시던트 메모의 자유 텍스트)</li>
          <li>AI 에이전트 채널에 연결된 마스킹 정책 템플릿 22개</li>
          <li>초안 GDPR + PCI + SOX 정책 10개(지원 에이전트 범위에 적용) 자동 활성화</li>
          <li>Data Privacy + Legal + PCI-DSS 스튜어드에게 알림 전송</li>
        </ul>
        <div class="result">분류 및 마스킹 45.8% → 82.4% (+36.6%p · 컬럼 9,820 → 17,690개) · 정책 커버리지(범위) 54.5% → 100.0% (+45.5%p · 12/22 → 22/22) · 거버넌스 +50점</div>
      </div>
    </div>
  </section>
  <!-- 8. Capabilities unlocked -->
  <section class="card">
    <h3>이제 사용할 수 있게 된 고객 경험 기능</h3>
    <table>
      <thead><tr><th>기능</th><th>막고 있던 요인</th><th>해결</th></tr></thead>
      <tbody>
        <tr><td>안전 공지 검색 및 인용</td><td>4,460건의 S3 PDF가 분류되지 않았고, 인식된 엔터티와 민감도 레이블도 없음</td><td>권고 1: CDGC 비정형 스캐너가 PDF 4,460건 + 문서 3,120건에 세 단계 거버넌스를 모두 실행</td></tr>
        <tr><td>공지 조회를 통한 정확한 보증 범위</td><td>에이전트에게 공지 업데이트가 보이지 않음: 분류도 엔터티 태그도 없음</td><td>권고 1이 분류 + 엔터티 인식으로 공지를 찾아냄 · 권고 2의 부수 효과로 SAP zwarranty_terms 스캔 주기가 한 시간 이내로 단축됨(복합 해결)</td></tr>
        <tr><td>PII가 보호된 본인 확인</td><td>SAP + ServiceNow에서 생년월일 / 결제 토큰이 마스킹되지 않음</td><td>권고 2: 민감 컬럼 7,870개 태그, AI 에이전트 경계에서 마스킹 템플릿 22개 적용</td></tr>
        <tr><td>범위가 지정된 정보주체 요청</td><td>GDPR DSR 범위 지정 정책이 초안 상태로 활성화되지 않음</td><td>권고 2: GDPR + PCI + SOX 초안 정책 10개 자동 활성화</td></tr>
        <tr><td>비즈니스 용어를 인식하는 답변</td><td>컬럼에 연결된 개념은 76개(240개 중)뿐</td><td>권고 1 부수 효과: 엔터티 인식으로 개념 150개(240개 중) 연결</td></tr>
        <tr><td>범위 내 객체의 설명 메타데이터</td><td>범위 내 객체의 60%에 보강 정보 없음</td><td>권고 1+2 부수 효과: 자동 설명 + 용어집 자동 제안으로 메타데이터가 88.6%로 상승</td></tr>
      </tbody>
    </table>
    <p style="font-size:13px;color:var(--muted);margin:12px 0 0"><b>아직 해소되지 않은 항목(후속 보완 조치):</b> 적용되지 않은 범위 내 객체 12개의 데이터 품질(현재 전체 점수를 73으로 제한) · 기술자 가용성 + 부품 재고 실시간 조회를 위한 Oracle FS + ServiceNow API 노출 · Oracle FS + ServiceNow → Snowflake 리니지 엣지 완성.</p>
  </section>
  <!-- 9. Next moves -->
  <section class="card">
    <h3>후속 권고안</h3>
    <p class="lead">발견 가능성 + 거버넌스가 Managed / Optimized에 도달했으므로 <b>데이터 품질</b>이 전략적 다음 조치입니다. 시맨틱 그라운딩, 접근성, 최신성은 후속 단일 측정 항목 개선 과제입니다.</p>
    <table>
      <thead><tr><th>조치</th><th>대상 측정 항목</th><th>기능</th></tr></thead>
      <tbody>
        <tr><td><b>골든 레코드 매칭 + DQ 커버리지 향상</b>: <code>customer_360_dim</code>의 MDM 매칭 규칙을 확장합니다. 범위 내 객체 12개에도 DQ + DQRO를 적용합니다.</td><td>골든 레코드 L4 → L5 · DQ 점수 L3 → L5</td><td>Informatica MDM + CDGC 데이터 품질(DQ 규칙 + DQRO)</td></tr>
        <tr><td>시맨틱 그라운딩을 전체 커버리지로 확대</td><td>시맨틱 그라운딩 L3 → L5</td><td>CDGC 자동 연결 엔진 + 거버넌스 용어집 승인 워크플로</td></tr>
        <tr><td>REST / API로 Oracle FS + ServiceNow 노출</td><td>실시간 접근 L4 → L5</td><td>IDMC API Manager + 커넥터</td></tr>
        <tr><td>남아 있는 오래된 Oracle FS + ServiceNow + S3 Customer Support 객체의 갱신 주기</td><td>최신성 SLA L4 → L5</td><td>CDGC 예약 스캔 + IDMC CDC</td></tr>
        <tr><td>리니지 공백 보완</td><td>리니지 커버리지 L4 → L5</td><td>IDMC 파이프라인 프로파일링 + 추론 리니지 큐레이션</td></tr>
      </tbody>
    </table>
  </section>
  <!-- 10. Metadata -->
  <section class="card">
    <h3>보고서 메타데이터</h3>
    <table>
      <tbody>
        <tr><th>평가 ID</th><td>ARD-M15</td></tr>
        <tr><th>테넌트</th><td>Meridian · Global Data Estate</td></tr>
        <tr><th>사용 사례</th><td>지원 에이전트</td></tr>
        <tr><th>이전 보고서</th><td>ARD-M14 (점수 42)</td></tr>
        <tr><th>변화량</th><td><b>+31점</b> · Ad hoc → Managed</td></tr>
        <tr><th>실행자</th><td>sumeetkumar.agrawal@salesforce.com</td></tr>
        <tr><th>신뢰도</th><td>높음: 모든 측정 항목을 카탈로그 근거 자료 또는 사용자가 확인한 입력으로 계산했습니다</td></tr>
      </tbody>
    </table>
  </section>
  <div class="sf-cta">
    <span class="lead">평가 범위를 확대하시겠습니까?</span>
    <div class="body"><b>Salesforce Account Team</b>에 심층 분석과 실무 중심 보완 계획을 문의하십시오. 이번 평가의 최상위 카탈로그 객체 35개를 넘어 전체 데이터 환경에 권고안을 적용하는 방안도 상담할 수 있습니다.</div>
    <div class="fine">AI-Ready Data Intelligence · 각 점수의 카탈로그 근거 자료 또는 사용자가 확인한 입력을 확인할 수 있습니다.</div>
  </div>
</main>
<footer>
  Informatica CDGC · AI-Ready Data Intelligence · 가중 측정 항목 점수 방식 · 12개 측정 항목 · 7개 요인 · 최저 점수 요인을 진단용으로 표시합니다.<br>
  ai-ready-data-intelligence 플러그인이 생성한 보고서입니다.
</footer>
</body>
</html>
```

---

## OPTIONAL CDGC MCP TOOLS

If a CDGC MCP server is registered and reachable, prefer calling these tools:

`cdgc_list_sources` · `cdgc_scan_source` · `cdgc_get_catalog_summary` · `cdgc_get_measure` · `cdgc_get_factor_rollup` · `cdgc_list_glossary_terms` · `cdgc_list_policies` · `cdgc_list_classifications` · `cdgc_get_lineage` · `cdgc_get_freshness` · `cdgc_apply_remediations` · `cdgc_reset_state`

Narrate every MCP call one line before making it. Never call `cdgc_apply_remediations` without the user's Yes at the curation confirmation step (Step 4.3).

---

## END OF SKILL

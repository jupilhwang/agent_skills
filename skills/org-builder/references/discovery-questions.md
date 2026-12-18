# Discovery Questions

Step 1 of the org-builder flow. Gather enough context to feed `mcp__brix__generate_plan` a search term that returns useful, well-ranked recommendations.

## Why batch the questions

`generate_plan`'s ranking quality is proportional to the specificity of `searchTerm`. A vague prompt like "build me a demo" returns a kitchen-sink list (EDO at rank 1 with 174 brix). A specific prompt with industry + region + audience + pain points + products returns a tight, ranked list of 3–5 actually-relevant orgs.

So discovery isn't a paperwork step — it's the lever that determines whether the SE gets a useful recommendation or a generic one.

## Question batches

Ask in **three batches**, not one-at-a-time. SEs answer in flow; one-question-per-turn breaks rhythm and feels like a survey.

### Batch 1 — The customer

Ask all three at once:

```text
Tell me about the customer:
  1. Customer name and URL (if you have it)
  2. Industry / sub-vertical (e.g. "Higher Education / UK university",
     "Manufacturing / industrial automation", "Health / NHS Trust")
  3. Region or locale (en-US, en-GB, EMEA, APAC, LATAM, …)
```

If the SE has had a prior advisor session (`/plan-demo`), pre-fill from that conversation context and confirm rather than re-ask.

### Batch 2 — The opportunity

```text
Tell me about the demo:
  4. Audience (C-suite / VP / Director / IC / mixed) and customer size
     (SMB / mid-market / enterprise)
  5. Compelling event or top pain points (free text — what's driving
     this demo?)
  6. Products of interest (optional — leave blank to let me recommend)
```

### Batch 3 — The shape

```text
And finally:
  7. Demo duration (15 / 30 / 60 minutes)
  8. Narrative style (day-in-the-life / before-after / problem-agitate-
     solve / customer-journey / integration-story / open)
```

## SearchTerm composition

Once all answers are collected, compose a single string for `mcp__brix__generate_plan`:

```text
Industry: <industry>. Sub-vertical: <sub-vertical>.
Customer: <name> (<size>, <region>).
Pain points: <free text>.
Products of interest: <comma list or "any">.
Demo duration: <min> minutes.
Audience: <audience>.
Narrative: <narrative_structure>.
```

**Example for the EDU/UK case:**

```text
Industry: Education. Sub-vertical: Higher Education UK university.
Customer: ACME University (SMB, en-GB).
Pain points: student lifecycle visibility, manual student services workflows,
  no unified view of advisor-student interactions.
Products of interest: any.
Demo duration: 30 minutes.
Audience: VPs and directors.
Narrative: day-in-the-life.
```

Pass this exact string as `searchTerm` to:

```text
mcp__brix__generate_plan(searchTerm=<composed>, groundedproductids=[])
```

## Parsing the generate_plan result (large-payload + schema notes)

`generate_plan` returns a **large** payload (often 1–1.5 MB) that the harness persists to a `tool-results/*.json` file rather than inlining. Read that file and parse it; don't try to eyeball the 2 KB preview.

**Result shape.** The file is a list of `{type, text}`; `text` is a JSON-encoded string holding the array of plan entries. Each entry:

```
{
  "recommendedOrg": { "orgName", "description", "qBranch", "rank" },
  "salesforceProducts": [ { "id", "title", "description", ... } ],
  "demoStoreAddOns": [ { "id", "productId", "product", "brix", "productDescription" } ]
}
```

**The add-on schema is `{id, productId, product, brix, productDescription}` — NOT `demoStoreName`/`brixName`.** The human-readable label is the **`brix`** field (e.g. `"Agentforce | Service Agent"`); `product` is the grouping (e.g. `"Agentforce Service"`). Filtering on `demoStoreName`/`brixName` here returns zero hits — those keys belong to `search_products_to_brix`, not `generate_plan`. Group the shortlist by `product`, dedupe on `brix`, and keep `id` for reference.

**`generate_plan` does NOT give you the technical `QBrix-...` name.** Its `demoStoreAddOns[].brix` is only the display label. The literal validated identifier the order tool needs (e.g. `QBrix-3-SDO-AgentforceServiceAgents`) comes from **`search_products_to_brix`**, whose records expose both `demoStoreName` and `brixName`. Resolve the `brixName` for each picked add-on at **Step 5** (right after the SE picks), not later — see SKILL § Step 5 — so the plan carries the validated name and the executor doesn't have to re-resolve it mid-build.

**Python-in-Bash heredoc trap.** When parsing with an inline `python3 - <<'EOF'` heredoc, **do not use `!r`** in an f-string (`f"{x!r}"`) — zsh history expansion mangles the `!` into `\!` and the script dies with `SyntaxError: unexpected character after line continuation character`. Use `repr(x)` or `%r` / `%s` formatting instead. This has bitten two separate runs.

## Top-5 result presentation

`generate_plan` typically returns 20+ ranked orgs. **First discard any whose org/template name contains `GDO`, `EDO`, or `autoNTO` (case-insensitive)** — these are internal/non-SE-facing and must never be shown or offered, including under the "more" branch. Then show the SE the top 5 of what remains:

```text
Based on what you told me, here are the top 5 recommended orgs:

  1. <orgName>          [rank 1, qBranch]
       <brief — count of products + count of brix>
  2. <orgName>          [rank 1]
       <brief>
  3. <orgName>          [rank 2]
       <brief>
  4. <orgName>          [rank 2]
       <brief>
  5. The Simple Demo Org (SDO)   [generic fallback — always included]
       Cross-industry, latest products, broadly adaptable.

Pick one (1–5), bring your own org (paste the username),
or type "more" to see additional candidates.
```

**Always include SDO as option 5** even if it didn't appear in the top 5 of `generate_plan` results. SDO is the universal fallback — SEs need it visible.

**"More" branch**: if the SE asks for more, show ranks 2–4 (next 5 entries) and offer "more" again until they pick. The `GDO`/`EDO`/`autoNTO` exclusion still applies — never reveal them here either.

## What if generate_plan returns thin results

Possible causes:

- searchTerm too vague (re-ask the missed batch)
- `generate_plan` MCP unavailable (fall back to `brix-advisor` for package guidance and keep SDO as the generic org option)
- Industry not represented (offer the SDO as the principled choice)

In all three cases: tell the SE what happened and what you're falling back to, don't silently degrade.

## Skipping discovery

If the SE invokes the skill with a self-contained one-shot scenario:

```text
/org-builder ACME Healthcare, UK NHS Trust, 30min day-in-the-life for
clinical leadership, focus on patient engagement
```

…parse the inputs from the argument, fill in defaults for anything missing (region defaults to en-US if not stated; narrative defaults to day-in-the-life), compose the searchTerm, and skip straight to top-5 presentation. Confirm the parsed inputs in your first response so the SE can correct any mistakes.

## Recording answers in the plan

The discovery answers become the plan frontmatter. The planner skill (`demo-build-planner`) maps them as follows:

| Discovery field | Plan frontmatter field |
| --- | --- |
| Customer name | `customer` |
| Customer URL | `customer_url` |
| Industry | `industry` |
| Sub-vertical | (free text in plan body's `## Discovery` section) |
| Region / locale | `locale` |
| Audience | `audience` |
| Customer size | `company_size` (free-text in plan body if v1 schema) |
| Compelling event | (free text in plan body's `## Discovery`) |
| Products | `products` |
| Duration | `duration_minutes` |
| Narrative | `narrative_structure` |

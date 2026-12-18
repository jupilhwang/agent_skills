# Release Notes to BRIX

Converts Salesforce product release notes into a BRIX-ready implementation package for a specific industry feature. Returns a 10-section Feature Delivery Dossier including generated XML/YAML files and a ready-to-paste PR description.

## When to use

Use when an SE wants to take a specific Salesforce release note feature (Health Cloud, FSC, Manufacturing Cloud, etc.) and produce everything needed for a BRIX PR: setup steps, permissions, licence requirements, permission set XML, `package.xml`, Q Brix config YAML, and roboscript candidates.

## Design notes

- The skill auto-resolves "current release" from a built-in release calendar so the SE doesn't have to look it up.
- Source precedence: user-provided docs → `help.salesforce.com` release notes → QLabs org state check (marks already-provisioned items) → `qbrix_cli` roboscripts.
- Generated files use `[VERIFY: ...]` markers for any component names not confirmed in documentation — never fabricates API names.
- Hands off to `brix-advisor` for catalogue search/install/upgrade execution; this skill only produces the BRIX PR package.
- Hands off to `org-audit` for broad org inventory/readiness checks.

## References

- `references/output-template.md` — canonical 10-section dossier template
- `references/validation-commands.md` — reusable `sf` CLI snippets for permission set and metadata retrieval
- `references/example-health-cloud-home-health-dossier.md` — worked example (Health Cloud → Home Health)

## Version history

| Version | Date       | Highlights |
| ------- | ---------- | ---------- |
| 1.9.3 | 2026-10-15 | Release calendar defers to the official schedule on conflict. |
| 1.9.2 | 2026-10-14 | Clarified that the QLabs MCP org-state check is read-only; listed the Playwright, QLabs and brix MCP servers in compatibility with a paste fallback. |
| 1.9.1   | 2026-09-01 | Added canonical project-state tracking for release, source, catalogue, org-strategy, artifact, validation, blocker, and handoff context. |
| 1.9.0   | 2026-08-25 | Replaced `fetching-salesforce-docs` Python/Playwright script references with direct MCP Playwright tool calls (`mcp__playwright__browser_navigate` → `mcp__playwright__browser_wait_for` → `mcp__playwright__browser_snapshot`) for JS-rendered `help.salesforce.com` extraction; removed broken Python venv dependency; added Gotcha for Health Cloud → Agentforce Health rename in release 262 (`rn_health.htm`) |
| 1.8.0   | 2026-06-29 | Added step 0 BRIX catalogue check — skips the full dossier if the feature already exists as a deployable BRIX; sharpened description to make a release reference (Spring/Summer/Winter + year) the primary trigger signal; updated brix-advisor delegate rule for symmetry |
| 1.7.0   | 2026-06-29 | Renamed from `release-feature-brix-advisor` to `release-notes-to-brix` to clarify this skill operates on Salesforce product release notes, not BRIX release notes; fixed section 8/9 numbering gap in Instructions; updated description to add "Salesforce product" qualifier |
| 1.6.0   | 2026-06-28 | Added step 6 org-strategy decision gate — after gathering release details the skill prompts user to choose Option A (retrieve from connected org), Option B (deploy to new org), or Option C (retrieve + deploy pipeline); updated validation-commands.md with full retrieve/deploy/verify command set for all three options |
| 1.5.0   | 2026-06-28 | Wired in `fetching-salesforce-docs` playbook for browser-rendered extraction of JS-heavy `help.salesforce.com` pages (Path A and A.1); added shell-page rejection gotcha |
| 1.4.0   | 2026-06-28 | Added linked-setup-doc follow-through (Path A.1) so agent fetches full step-by-step articles linked from release note pages; added FSC, Manufacturing, Retail, Public Sector, Energy, Education, Nonprofit, and all other Industries cloud trigger keywords; added FSC example (Example 2) and renumbered multi-feature example to 3 |
| 1.3.0   | 2026-06-28 | Added CumulusCI task-name guidance and xDO_Base_QBrix_Register__mdt duplicate-registration check to step 4 and Gotchas; moved multi-feature batching rule from Examples into Instructions step 1; fixed dead org-intelligence-advisor handoff link to org-audit; added registry entry; moved version history to README |
| 1.2.0   | 2026-05-24 | Added QLabs org state check via Salesforce MCP; marks already-provisioned items to avoid redundant setup steps |
| 1.1.0   | 2026-05-11 | Auto release-date resolution from built-in calendar; actual XML/YAML file generation (permission set, package.xml, custom permissions, Q Brix config YAML); ready-to-paste PR description added as dossier section 8; output template updated to 10 sections |
| 1.0.0   | 2026-05-08 | Initial release-note-to-BRIX workflow with industry/feature intake, source prioritisation, metadata/XML planning, and qbrix_cli roboscript candidate discovery |

Bumps follow semver:

- **Patch (1.0.x)** — wording, doc fixes, references-only edits
- **Minor (1.x.0)** — new capability that doesn't break existing flows
- **Major (x.0.0)** — flow restructure, breaking change, removed capability

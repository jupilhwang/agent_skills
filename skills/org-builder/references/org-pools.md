# Org Signup Coordination

`org-builder` uses `get-demo-org` for org acquisition. Normal demo orgs must be signed up through QX (`qx org signup ...`) via `get-demo-org`; do not use `mcp__brix__checkout_org` for demo org creation.

The brix pool checkout APIs are for explicit short-term development pool orgs with similar templates. If the SE asks for a pool org, delegate that request to `get-demo-org` and have it read `../../get-demo-org/references/development-pool-orgs.md`.

## Step 2 contract

When the SE picks one of the recommended demo orgs:

1. Pass the selected display name to `get-demo-org` as the desired org.
2. Include customer name, customer slug, and email if already known.
3. Tell `get-demo-org` to use demo-org signup mode through QX.
4. Wait for `get-demo-org` to return a username or alias.
5. Continue to Step 3 username validation and project-root resolution.

STORM remains an in-turn fallback inside `get-demo-org` only when QX is missing. `org-builder` should not show STORM as the first option.

## Brix-name compatibility decoder

Brix names typically encode the orgs they target. Use these segments to filter brix recommendations against the SE's chosen org:

| Segment in brix name | Targets |
|---|---|
| `-SDO-` | Simple Demo Org |
| `-CDO-` | Clean Demo Org |
| `-MFG-` | Manufacturing IDO |
| `-FINS-` | Financial Services IDO |
| `-EDU-` | Education IDO |
| `-HLS-` | Health & Life Sciences IDO |
| `-NGO-` | Non-profit IDO |
| `-RCG-` | Retail & Consumer Goods IDO |
| `-Comms-` | Communications IDO |
| `-Energy-` | Energy IDO |
| `-PublicSector-` | Public Sector IDO |
| `-Media-` | Media IDO |
| `-HighTech-` | High Tech IDO |
| `-Staffing-` | Staffing IDO |
| `-LSC-` | Life Sciences |
| **`-xDO-`** | **Org-agnostic — works in any IDO/SDO/CDO** |

These markers are guidance, not hard constraints. Many brix work outside their target org. When in doubt, present the brix to the SE with a "primarily for X org" note.

## Alias safety convention

SF CLI aliases are global and can be overwritten — and the same customer can be signed up multiple times in a calendar month, so aliases must be unique by construction, not just unique-looking. Any alias that `org-builder` creates or recommends should follow:

```text
<kind>_<customer-slug>_<YYYYMM>_<seq>
```

Where:

- `<kind>` is one of: `devorg`, `sdo`, `cdo`, `edu`, `mfg`, `fins`, `hls`, `ngo`, `rcg`, `comms`, `energy`, `publicsector`, `media`, `hightech`, `staffing`, `auto`, `byo`
- `<customer-slug>` is the customer name lowercased, non-alphanumeric stripped, max 16 chars (no hyphens — use underscores between tokens if separation is needed, e.g. `jcb_uk`)
- `<YYYYMM>` is the current year and month in UTC, zero-padded (e.g. `202606`)
- `<seq>` is a one- or two-digit collision-resolution sequence starting at `1`. Bump it only when an existing alias collides; do not pre-pad to `01`

**Use underscores throughout. Do not use hyphens** — `sf` and QX accept either, but the project's tooling and downstream `<safe-folder-name>` derivation assume underscores. If the SE supplies a hyphenated alias (e.g. `jcb-mfg`), transparently rewrite it to `jcb_mfg_<YYYYMM>_<seq>` before running QX commands and tell them you've done so.

### Collision check before signup

Before passing an alias to `get-demo-org` (or to `qx org signup core`), check whether it already exists locally and bump `<seq>` until it doesn't:

```bash
sf alias list --json
```

Read the `result` array (each entry has `alias` and `value` fields). If the proposed alias appears in any entry, increment `<seq>` and retry until you find a free slot. Tell the SE which alias you settled on (e.g. *"Using `mfg_jcb_uk_202606_2` — `mfg_jcb_uk_202606_1` is already registered locally"*).

Do not skip the collision check just because the customer slug looks unique. Two SEs sharing a workstation, a re-run after a failed signup, or two demos for the same customer in the same month all produce real collisions.

Examples:

- `sdo_acmehealth_202606_1`
- `edu_oxfordsmall_202606_1`
- `byo_globalretail_202607_1`
- `mfg_jcb_uk_202606_2` (after `mfg_jcb_uk_202606_1` collided)

## Generic alias warning

When the SE pastes a generic-looking alias (`devorg`, `dev`, `demo`, `test`, `prod`, `org`, `default`), warn:

```text
That alias ("<alias>") is generic and risks being overwritten by other
SF CLI work. Recommended: rename to "<kind>_<customer-slug>_<uuid>"
(e.g. "<suggested>"). Run:

  sf alias set <suggested>=<username>

Use the new alias from now on, or keep the existing one if you accept
the collision risk.
```

The SE can opt out after being warned.

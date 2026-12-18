# Development Pool Org Flow

Use this reference only when the user explicitly asks for a pool org, org pool, checkout org, or short-term development org. Do not use this flow for normal demo org signup; QX signup is the default demo-org path.

## Resolution algorithm

Call the live pool list:

```text
mcp__brix__available_orgpools()
```

Resolve the requested org name against the returned pools. First drop any
internal/non-SE-facing pools — those whose name contains `GDO`, `EDO`, or
`autoNTO` (case-insensitive) must never be checked out or surfaced as candidates:

```text
def is_internal(name):
    n = name.lower()
    return "gdo" in n or "edo" in n or "autonto" in n

def resolve_org_for_checkout(orgName, available_pools):
    """
    Returns one of:
      ("checkout", poolname)        - call mcp__brix__checkout_org(poolname)
      ("storm", orgName)           - direct SE to STORM, wait for username
      ("ambiguous", [poolname, ...]) - surface candidates, ask SE to pick
    """
    available_pools = [p for p in available_pools if not is_internal(p["name"])]

    for p in available_pools:
        if p["name"] == orgName and p["count"] > 0:
            return ("checkout", p["name"])

    tokens = [t for t in orgName.lower().split() if len(t) > 2]
    candidates = [
        p["name"] for p in available_pools
        if p["count"] > 0
        and any(t in p["name"].lower() for t in tokens)
    ]
    if len(candidates) == 1:
        return ("checkout", candidates[0])
    if len(candidates) > 1:
        return ("ambiguous", candidates)

    return ("storm", orgName)
```

Filter rules:

- `count > 0` - pool is hot and can be checked out.
- `count == 0` - pool exists but is dry; ask the SE to retry later or pick another.
- `count == -1` - request-only pool; use STORM and wait for username.
- **name contains `GDO`, `EDO`, or `autoNTO`** - internal/non-SE-facing template; exclude entirely. Never check out or list these, even on an exact name match.

## Checkout branch

For `("checkout", poolname)`, confirm first:

```text
Checkout short-term pool org "<poolname>"?
```

On yes, call:

```text
mcp__brix__checkout_org(poolname=<poolname>)
```

The tool returns an `sf` import command. Run it yourself. If it opens a browser login flow or wraps `sf org login web`, tell the SE what browser interaction to expect, start the command, and wait while they complete only the browser interaction.

After import, validate the username with the validation flow below.

## Username validation on return

When the SE pastes the username or alias:

1. Run `mcp__salesforce-dx__list_all_orgs`.
2. Match by username field. If a row matches, use that username.
3. Match by alias field. If the pasted string matches an alias instead, surface: `"That looks like an alias - the username is <X>, shall I use that?"` and confirm before continuing.
4. If there is no match, tell the SE that a browser window will open, the agent starts `sf org login web -a <alias>`, waits while they complete only the browser interaction, then verifies the alias again.

## STORM fallback

When `resolve_org_for_checkout` returns `("storm", orgName)`, display:

```text
"<orgName>" isn't available from the short-term pool org list right now.
Request it via the STORM Slack app:

  https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z

This typically takes 2-3 minutes. Paste the org username here when STORM
gives it to you and I will continue from this exact point.
```

### STORM is in-turn, not cross-session

The STORM pause keeps the conversation turn open. Do not exit the current skill. The org request context is held in the active conversation and resumed inline once the username arrives.

Cross-session resume is separate and must be handled by the calling skill's project-state or resume workflow.

## Ambiguous resolution branch

When `resolve_org_for_checkout` returns `("ambiguous", [...])`, present the candidates:

```text
"<orgName>" matches multiple pools. Which one would you like?

  1. <candidate-1>     (count=<N>)
  2. <candidate-2>     (count=<N>)
  3. <candidate-3>     (count=<N>)

Or type "storm" to request via STORM instead.
```

Wait for the SE selection, then proceed with `("checkout", chosen_pool)`.

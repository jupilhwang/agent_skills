# BRIX Advisor Workflow

## Path A: MCP First

Use live `brix` MCP search tools whenever they are available. Use the CSV only when no MCP catalogue search tool is present.

1. Search deploy recommendations first with `mcp__brix__searchRecipes` when present.
2. Search canonical Brix matches with `mcp__brix__qverse_search_formatted` or `mcp__brix__search_products_to_brix`.
3. For composite requests, run multiple searches and merge the results by product, industry, and capability.
4. Pull detail for the top canonical Brix candidates with `mcp__brix__get_brix_widget`.
5. For exact-name questions such as "what does `QBrix-3-SDO-FieldService` do", call `mcp__brix__get_brix_widget` before broad search.
6. If an org is known, use `mcp__brix__activate_beacon` to inspect installed BRIX and `mcp__brix__get_upgradeable_brix` for upgrade status.
7. Present recommendations before any install action. Surface recipe hits as deploy recommendations.
8. Confirm with the user before calling ordering, checkout, or auto-upgrade tools.

## Path B: CSV Fallback

Use `references/brix.csv` only when no MCP search tool is connected.

```bash
rg -m 10 -i "<keyword>|<product>|<industry>" references/brix.csv | cut -c1-300
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

Use the CSV Id to build a Demo Store detail link:

```text
https://www.solutionswork.space/demos/store/detail/<BrixId>
```

## Recommendation Format

For each recommended BRIX, provide:

- Name and Demo Store link
- Why it fits the requirement
- Deploy recipe recommendations from `searchRecipes`, if returned
- Key prerequisites or target org assumptions
- Install or upgrade status when known
- Caveats from MCP widget detail or CSV description
- Suggested next action

## Build vs Use BRIX

Recommend BRIX when it covers most of the required demo value, is installable in the target org, and avoids custom build risk. Recommend custom build only when no BRIX fits, the requirement is customer-specific, or the BRIX would add more setup risk than value.

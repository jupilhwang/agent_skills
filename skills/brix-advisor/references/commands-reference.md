# BRIX Commands Reference

## MCP Tools

| Task | Tool |
| --- | --- |
| First-pass deploy recommendation search | `mcp__brix__searchRecipes` |
| Keyword / canonical Brix search | `mcp__brix__qverse_search_formatted` |
| Product to BRIX lookup | `mcp__brix__search_products_to_brix` |
| Semantic search | `mcp__brix__neuron_search_typed` |
| Detail card | `mcp__brix__get_brix_widget` |
| Versions/branches | `mcp__brix__get_brixversions` |
| Installed BRIX via beacon | `mcp__brix__activate_beacon` |
| Upgradeable BRIX | `mcp__brix__get_upgradeable_brix` |
| Single order | `mcp__brix__order_brix` |
| Multi-order | `mcp__brix__order_mulitple_brix` |
| Order status | `mcp__brix__getorderstatus` or `mcp__brix__order_status` |
| Recommended orgs | `mcp__brix__recommended_orgs` |
| Available short-term development pools | `mcp__brix__available_orgpools` |
| Checkout short-term development pool org | `mcp__brix__checkout_org` |
| Demo plan | `mcp__brix__generate_plan` |
| Demo guides | `mcp__brix__demo_guide_search` or `mcp__brix__search_products_to_demo_guides` |

## Salesforce CLI Fallback

```bash
sf org display --target-org <alias>
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
sf package installed list --target-org <alias>
```

## CSV Fallback

```bash
rg -m 10 -i "<search terms>" references/brix.csv | cut -c1-300
```

Use CSV only when no MCP search tool is present. Do not edit `brix.csv` by hand unless refreshing the catalogue snapshot from the approved source.

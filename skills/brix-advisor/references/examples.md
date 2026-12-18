# BRIX Advisor Examples

## Decomposition

Translate natural language into product, industry, and capability searches.

| User language | Search components |
| --- | --- |
| agents | Agentforce |
| case swarming | Service Cloud, Slack |
| wealth management | Financial Services Cloud, banking, advisor productivity |
| connected factory | Manufacturing Cloud, assets, IoT, service |
| ecommerce portal | Commerce Cloud, Experience Cloud |

## Example: Agentforce and MuleSoft

MCP path:

```text
mcp__brix__searchRecipes(searchTerms="Agentforce MuleSoft integration")
mcp__brix__search_products_to_brix(searchText="Agentforce")
mcp__brix__search_products_to_brix(searchText="MuleSoft")
mcp__brix__qverse_search_formatted(searchTerm="Agentforce MuleSoft integration")
mcp__brix__neuron_search_typed(searchterm="agent calling mulesoft API as a tool", neuronType="", topN=5)
```

CSV path:

```bash
rg -m 10 -i "agentforce|mulesoft|integration|api" references/brix.csv | cut -c1-300
```

## Example: UK Wealth Demo with Einstein

Search Financial Services Cloud, wealth management, Einstein, advisor productivity, and UK banking. If MCP is available, `mcp__brix__generate_plan` is useful because the user is asking for a demo plan rather than one feature.

## Example: Slack Service Demo

Search Slack, Service Cloud, case swarming, incident, and collaboration. Check whether the target org already has the BRIX installed before recommending new setup.

## Example: Field Service Setup

User asks: "find any brix which deploy and setup field service"

MCP path:

```text
mcp__brix__searchRecipes(searchTerms="deploy setup field service")
mcp__brix__qverse_search_formatted(searchTerm="Field Service setup core")
mcp__brix__search_products_to_brix(searchText="Field Service")
```

Expected live result: include `QBrix-3-SDO-FieldService` when returned by the MCP catalogue. Recipe hits from `searchRecipes` should be shown as deploy recommendations alongside canonical Brix matches.

## Example: Exact Brix Detail

User asks: "what does QBrix-3-SDO-FieldService do"

MCP path:

```text
mcp__brix__get_brix_widget(brixname="QBrix-3-SDO-FieldService")
mcp__brix__qverse_search_formatted(searchTerm="QBrix-3-SDO-FieldService")
```

Expected answer shape: describe it as the main Field Service QBrix for core Field Service demos, mention SDO pre-installation when the live detail says so, and list core features such as Field Service Console, Appointment Booking, Asset Management, Dispatchers, Mobile Workers / Service Resources, Scheduling and Optimization, Service Appointment, Service Territory, and Work Order.

## Near Misses

Do not use this skill for:

- Standard Salesforce package listing with no BRIX intent
- General feature implementation where the user explicitly says not to use packaged demos
- Production package governance or AppExchange procurement

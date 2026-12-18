# review.md template

Read this file when emitting `./demo-reviews/<slug>/review.md`. Treat the structure below as the canonical layout — fill in the placeholders, omit sections that don't apply, but do not reorder or rename the headings.

```markdown
# Metadata Generation Review — <demo slug>

Generated <date>. Vertical: <banking|…>. Use case: <one-sentence restatement>.
Objects proposed: <N> (<C> new custom, <E> existing reused, <S> standard extended). Fields: <M> new, <R> reused.

## Existing Metadata Inventory

Inventoried from: <live org alias | sfdx folder path | pasted schema summary>.
Custom objects found: <X>. Custom fields found: <Y>.

### Reuse map (brief concept → existing metadata)
| Brief concept | Existing match | Match type | Decision | Notes |
|---|---|---|---|---|
| Households | Family_Group__c (label: "Family Group") | Reuse as-is | Use existing | Same concept — avoid creating Household__c |
| Claim statuses | Claim__c.Status__c (picklist, 3 values) | Reuse and extend values | Add values via picklist-generator | Existing values: New, In Review, Closed |
| Advisor assignment | *(none)* | Net new | Create `Advisor__c` lookup on Account | |
| Risk rating | Account.Risk_Level__c (Text(50)) | ⚠ Reuse with conflict | SE review | Existing is Text but brief implies picklist — do not retype |

### Candidates considered but NOT reused
- `Legacy_Household__c` — appears deprecated (no fields added in >12 months, no usage in layouts). Noted but not touched.

## Demo narrative (how the SE should pitch it)
<2-3 sentences tying the proposed model back to the SE's use case — what story does this schema let them tell?>

## Data model

### <Object_API_Name>__c *(Object Label / Plural Label)*
**Purpose:** <one sentence — what this object represents in the demo>
**Name field:** <Text "<Label> Name" | AutoNumber "PREFIX-{00000}">
**Sharing model:** <ReadWrite | Private | …>
**Key relationships:** <Lookup to Account, Master-Detail to Household__c, …>

| # | API name | Label | Type | Required | Notes |
|---|---|---|---|---|---|
| 1 | Household__c | Household | Master-Detail(Household__c) | ✓ | Parent household; drives rollups |
| 2 | Advisor__c | Advisor | Lookup(User) | — | Assigned advisor |
| 3 | Aum__c | Assets Under Management | Currency(16,2) | — | Rollup candidate |
| 4 | Segment__c | Segment | Picklist | — | Values: Mass Affluent, HNW, UHNW |

### Standard object extensions

#### Account
| API name | Label | Type | Notes |
|---|---|---|---|
| Household__c | Household | Lookup(Household__c) | Anchors the account to a household |

## Relationships

```
Household__c 1─* Account
Account 1─* Contact
Household__c 1─* Financial_Goal__c
```

(Also rendered in `erd.mmd`.)

## Flags / open questions
- ⚠ `Risk_Tolerance__c` picklist values are a first pass — run `picklist-generator` to refine for vertical.
- ⚠ Considered a `Plan__c` object but left it out because the brief did not mention plan-level reporting — add if needed.
- ⚠ Assumes Person Accounts are *not* enabled. If they are, the Contact extension fields belong on Account instead.
```

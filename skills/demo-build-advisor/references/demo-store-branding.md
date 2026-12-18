# Demo Store, Org Choice, and Branding

## Demo Store First

Search Demo Store or use `brix-advisor` before building. Prefer existing BRIX when it satisfies the story, installs cleanly in the target org, and reduces build risk.

Check installed BRIX when an org is connected:

```bash
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

## Org Choice

- SDO: broad standard product demo
- IDO: industry narrative or prebuilt industry data
- CDO/custom: unique customer process or metadata-heavy story
- Fresh org: risky close to demo date unless reset and setup are well understood

## Branding Order

1. Collect approved logo, colors, fonts, and imagery.
2. Apply Lightning theme and app naming.
3. Apply Experience Cloud branding only when that site is in the demo path.
4. Re-run the click path after branding to catch contrast, navigation, and asset issues.

## Branding Gotchas

- Do not use real customer confidential assets without approval.
- Keep readability above exact brand mimicry.
- Branding should support the story, not hide missing workflow readiness.

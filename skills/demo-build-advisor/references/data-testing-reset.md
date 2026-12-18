# Data, Testing, and Reset

## Build Order

1. Confirm existing packages and metadata.
2. Build or configure missing features.
3. Update data after schema and UI changes.
4. Test as the presenting user.
5. Document reset steps.

## Data Principles

- Use realistic but fake data.
- Cover happy path and exception path records.
- Keep record counts high enough for reports and list views but low enough for easy reset.
- Populate new fields after metadata deployment.
- Avoid real PII unless the environment and approval path explicitly allow it.

## Useful Commands

```bash
sf project retrieve start --target-org <alias> --metadata CustomObject,CustomField,Layout,FlexiPage
sf data query --target-org <alias> -q "SELECT Id, Name FROM Account LIMIT 20"
sf project deploy start --target-org <alias> --source-dir force-app/main/default
```

## Testing Checklist

- Login works for presenter and key personas.
- Opening dashboard/list view has useful records.
- Each click path step has expected data.
- Automation runs without validation errors.
- Reports and dashboards refresh.
- Backup path exists if an integration or AI feature fails.

## Reset Checklist

Record what to delete, reload, toggle, or refresh after each rehearsal. Prefer repeatable CLI/data-load steps over manual cleanup when time allows.

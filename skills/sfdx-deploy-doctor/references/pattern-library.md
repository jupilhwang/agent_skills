# SFDX Deploy Doctor Pattern Library

Use this reference after parsing `Component Failures` from `sf project deploy start` or `sf project deploy report`.

## Pattern 1: CSP Trusted Site Unsupported Element

Error signature:

- `Element ... isApplicableToScriptSrc invalid at this location in type CspTrustedSite`

File:

- `force-app/main/default/cspTrustedSites/<Name>.cspTrustedSite-meta.xml`

Fix:

- Delete the unsupported `<isApplicableToScriptSrc>...</isApplicableToScriptSrc>` line or block.

## Pattern 2: ExternalCredential Principals Unsupported

Error signature:

- `Element ... principals invalid at this location in type ExternalCredential`

File:

- `force-app/main/default/externalCredentials/*.externalCredential-meta.xml`

Fix:

- Delete the `<principals>...</principals>` block.
- Note that principals must be configured post-deploy in Setup.

## Pattern 3: NamedCredential ExternalCredential Element Invalid

Error signature:

- `Element ... externalCredential invalid at this location in type NamedCredential`

File:

- `force-app/main/default/namedCredentials/*.namedCredential-meta.xml`

Fix:

- Remove `<externalCredential>...</externalCredential>`.
- Note that the external credential link may need post-deploy Setup configuration.

## Pattern 4: NamedCredential Protocol Required

Error signature:

- `Protocol Required.`

File:

- `force-app/main/default/namedCredentials/*.namedCredential-meta.xml`

Fix:

- Read the file first.
- If `<protocol>` already exists, do not add another one.
- If `<protocol>` is missing, insert `<protocol>NoAuthentication</protocol>` before `</NamedCredential>`.
- Only add `<principalType>NamedUser</principalType>` when the deploy also reports `principalType` missing.

## Pattern 5: FlexiPage Duplicate ComponentInstance

Error signature:

- `Element componentInstance is duplicated at this location in type ItemInstance`

File:

- `force-app/main/default/flexipages/*.flexipage-meta.xml`

Fix:

- Each `<itemInstances>` block can contain exactly one `<componentInstance>`.
- Split sibling `<componentInstance>` blocks into separate `<itemInstances>` blocks inside the same `<flexiPageRegions>` parent.

## Pattern 6: FlexiPage Design-Time Component Not Found

Error signatures:

- `We couldn't retrieve the design time component information for component flexipage:recordDetails`
- Similar errors for `c:record_detail` or `force:recordDetail`

File:

- `force-app/main/default/flexipages/*.flexipage-meta.xml`

Fix:

- Remove the full `<itemInstances>` block that references the missing component.
- Note that the component may need to be added post-deploy in Lightning App Builder.

## Pattern 7: PermissionSet Required Field FLS

Error signature:

- `You cannot deploy to a required field: <Object>.<Field>__c`

File:

- `force-app/main/default/permissionsets/*.permissionset-meta.xml`

Fix:

- Delete the `<fieldPermissions>` block for the reported field.
- Required fields are implicitly readable and writable.

## Pattern 8: PermissionSet Master-Detail Field FLS

Error signature:

- `You cannot deploy to a required field` where the field is a master-detail relationship.

File:

- `force-app/main/default/permissionsets/*.permissionset-meta.xml`

Fix:

- Delete the `<fieldPermissions>` block for the field.
- Master-detail field access is controlled by parent object access.

## Pattern 9: LWC Literal in Template Expression

Error signature:

- `LWC1210: Template expression doesn't allow Literal`
- `current component API version (62) is insufficient and must be increased to at least 66`

Files:

- `force-app/main/default/lwc/<component>/<component>.html`
- `force-app/main/default/lwc/<component>/<component>.js-meta.xml`

Fix options:

- Preferred: remove the literal expression when safe, such as changing `multiple={false}` to omitting `multiple`.
- Alternative: bump `<apiVersion>` in the component `.js-meta.xml` to `66.0`.
- Use the smallest change that preserves behavior.

## Pattern 10: Experience Cloud URL Prefix Contains Hyphen

Error signature:

- `The URL can only contain alphanumeric characters.`

Scope:

- Raised by `sf community create`, not normal metadata deploy.
- The offending value is a CLI argument, not metadata XML.

Search candidates in priority order:

1. `scripts/**/*.sh`
2. `package.json` scripts
3. `Makefile`
4. `.github/workflows/*.yml`
5. `config/project-scratch-def.json`

Fix:

- Replace the non-alphanumeric `--url-path-prefix` value with an alphanumeric-only value, such as `claude-consumption` to `claudeconsumption`.
- Site name and label can keep hyphens; only the URL prefix must be alphanumeric.
- If the command was typed interactively, do not patch files. Surface the suggested replacement and stop.

## BRIX Pre-Pass: QX Utils Doctor

Run this before manual pattern fixes only when both are true:

- The project root contains `cumulusci.yml`.
- `qx` is available on PATH.

Command:

```bash
qx utils doctor
```

Rules:

- Do not run this command in a non-BRIX project.
- Capture `git diff` before and after so changes are attributable.
- Summarize every file changed by qx before retrying deploy.
- Treat qx changes as auto-fixes made during this deploy-doctor run.
- If qx fails, report the failure as non-pattern remediation failure and continue to parse deploy component failures if available.

## QX QLABS Error Support

Run this after parsing component failures when `qx` is available and the installed QX exposes the `qlabs` command. This is advisory and can be used outside BRIX projects:

```bash
qx qlabs error-support --error-message "REQUIRED_FIELD_MISSING:Required fields are missing: [Fieldname__c]:FieldName__c"
```

Rules:

- Use the exact `Problem` text from the deploy failure table when possible.
- Run once per unique normalized problem.
- Redact secrets before sending any error text.
- Use the response to ground likely causes and choose a local pattern; do not patch files outside the allowed scope solely because QX suggested it.
- If QX returns `Error: No such command 'qlabs'`, skip QLabs error support for the rest of the session and continue with the local pattern library. Some QX installs expose `qx utils` but not `qx qlabs`.

# Salesforce Org Audit — {ORG_NAME}

| | |
| --- | --- |
| **Org alias** | {ALIAS} |
| **Audited by** | {USERNAME} |
| **Date generated** | {YYYY-MM-DD} |
| **Org ID** | {ORG_ID} |
| **Instance** | {INSTANCE_NAME} |
| **Edition** | {ORGANIZATION_TYPE} |
| **Instance URL** | {INSTANCE_URL} |
| **API version** | {API_VERSION} |

> Point-in-time, read-only audit. The org alias is local CLI config; the
> username is the stable identifier.

## Instance & company info

| Property | Value |
| --- | --- |
| Org name | {ORG_NAME} |
| Edition / type | {ORGANIZATION_TYPE} |
| Instance | {INSTANCE_NAME} |
| Sandbox | {IS_SANDBOX} |
| Trial expiration date | {TRIAL_EXPIRATION_OR_NA} |
| Org default locale | {DEFAULT_LOCALE} |
| Org default language | {LANGUAGE_LOCALE} |
| Org default currency | {DEFAULT_CURRENCY_OR_SINGLE} |
| Fiscal year start month | {FISCAL_YEAR_START} |

## Connected user locale

The locale of the user who ran this audit. May differ from the org default
above.

| Property | Value |
| --- | --- |
| Username | {USERNAME} |
| Display name | {USER_NAME} |
| Display language | {USER_LANGUAGE} |
| Locale (formatting) | {USER_LOCALE} |
| Time zone | {USER_TIMEZONE} |
| Email encoding | {USER_EMAIL_ENCODING} |
| Profile | {USER_PROFILE} |

## Custom objects

{COUNT} custom objects. Purpose is taken from the object Description where set;
otherwise it is inferred from the object and field names and tagged `(inferred)`.

| Label | API Name | Records | Purpose |
| --- | --- | --- | --- |
| {LABEL} | {API_NAME} | {RECORD_COUNT_OR_NOT_COUNTED} | {PURPOSE} |

## Installed packages

> Lists managed/unmanaged packages visible to the running user. Unmanaged
> customizations and unpackaged metadata are not shown.

| Package | Namespace | Version |
| --- | --- | --- |
| {PACKAGE_NAME} | {NAMESPACE_OR_DASH} | {VERSION} |

## Installed BRIX

{COUNT} QBrix registered in `xDO_Base_QBrix_Register__mdt`. {FRIENDLY_NAME and
DESCRIPTION columns included only when enriched via qx qlabs brix-info.}

| QBrix | Version | Repository |
| --- | --- | --- |
| {MASTER_LABEL} | {XDO_VERSION} | {XDO_REPOSITORY_URL} |

> For BRIX/QBrix recommendations and upgrade analysis, run the `brix-advisor`
> skill against this org. This audit lists installed QBrix and versions but does
> not analyze whether newer versions exist.

## Licenses available

### User licenses

| License | Total | Used | Remaining | Status |
| --- | --- | --- | --- | --- |
| {LICENSE_NAME} | {TOTAL} | {USED} | {REMAINING_OR_UNLIMITED} | {STATUS} |

### Permission set licenses

| License | Total | Used | Remaining | Status |
| --- | --- | --- | --- | --- |
| {PSL_NAME} | {TOTAL} | {USED} | {REMAINING_OR_UNLIMITED} | {STATUS} |

## Audit notes

- {ANY_SKIPPED_SECTIONS_UNCOUNTED_OBJECTS_OR_QUERY_ERRORS}

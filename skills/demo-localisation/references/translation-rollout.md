# Translation Workbench Rollout for Demos

This reference covers Translation Workbench Rollout. The main `SKILL.md` covers Translation Workbench mechanics. This file covers the operational rollout — the parts SEs miss when translating a demo end-to-end.

If you only need to switch UI language for a Fully Supported language and don't have custom objects / fields to translate, you don't need this reference.

---

## What translates how

| Content | Mechanism | Often missed? |
| ------- | --------- | ------------- |
| Standard object UI labels | Language pack (free with Fully Supported language) | No |
| Custom object / field labels | Translation Workbench | No |
| Custom Label values | Translation Workbench | No |
| Picklist value labels | Translation Workbench (label only — API value is global) | **Yes — see below** |
| Validation rule error messages | Translation Workbench | **Yes** |
| Custom Permission Set / Permission Set Group descriptions | Translation Workbench | **Yes** |
| Custom Notification Type names | Translation Workbench | **Yes** |
| Apex error messages (`addError`) | Custom Labels (manual) | **Yes** |
| Lightning App Builder page tab labels | Translation Workbench (Tab translation) | **Yes** |
| Lightning App Builder page Rich Text Block content | Custom Labels in Rich Text — manual replacement | **Yes** |
| Lightning App titles | App-level localisation per app | **Yes** |
| Custom Report Type names | Translation Workbench | Sometimes |
| List View names | **Manual cloning per locale** — not translated | **Yes** |
| Email template subject / body | **Manual duplicate per language** | **Yes** |
| Path step labels | Translation Workbench | Sometimes |
| Knowledge Article translations | Knowledge translation workflow (separate from TW) | Yes |
| Experience Cloud CMS content | Content Variants per locale | **Yes** |
| Experience Cloud LWR site labels | Builder language switcher + Custom Labels | **Yes** |
| Survey questions | Survey translation feature | Yes |
| Flow screen labels | Translation Workbench | Sometimes |

The "Often missed" rows are where rollout-stage demos break — the SE switches the user locale, everything *looks* translated at first glance, then a customer sees an English validation message or a stray English tab title.

---

## Rollout sequence

Do these in order. Skipping the order causes rework.

### Phase 1 — foundation

1. **Decide target languages**. Pick from the Fully Supported list unless the demo specifically needs an End-User or Platform-Only language. Setting up an End-User language for a customer-facing demo guarantees holes (admin pages stay English).
2. **Enable Translation Workbench** if not already enabled (Setup → Translation Workbench → Translation Settings → Enable).
3. **Add languages**. Setup → Translation Workbench → Translation Settings → New → Active = true.
4. **Assign translators** (even if you're the only one — you still need yourself listed as translator for each language).

### Phase 2 — bulk translation (export / translate / import)

This is the fastest path for non-trivial translation:

1. Setup → Translation Workbench → **Export**. Pick *Bilingual* for ongoing edits or *Source* for first-time fill.
2. Choose the target language(s). Receive a `.stf` file (single language) or `.zip` (all languages).
3. Edit the `.stf` file in a text editor or send to a translator. Each line is `MetadataKey<TAB>SourceText<TAB>TranslatedText`.
4. Setup → Translation Workbench → **Import**. Upload the `.stf` / `.zip`. Salesforce reports any keys that didn't match.
5. Verify a sample manually before continuing.

The `.stf` format is also how SEs hand translated work to each other — see *SE-to-SE handoff* below.

### Phase 3 — fill the gaps Translation Workbench doesn't cover

For each item below, do the manual work. Many demos stop at Phase 2 and surface partially-translated.

- **Picklist API values** are global. If `Industry__c` has a picklist value `Manufacturing`, the API value stays `Manufacturing` in every language. Only the *label* is translated (Translation Workbench → *Picklist Value Labels*). This is fine for most demos, but if your demo data references the API value in a formula or display in the wrong layer, it will leak English.
- **Validation rule error messages** — Translation Workbench → *Validation Rule Error Messages*. Easily missed because there's no obvious "translate" button on the rule itself.
- **Apex `addError()` messages** — refactor to read from a Custom Label. Then translate the Custom Label.
- **List Views** — clone per locale, name them with the locale suffix, and grant access only to users of that locale. Or accept English list view names.
- **Email templates** — duplicate per language. Use a naming convention like `Welcome_en_US`, `Welcome_fr_FR`. If the demo features triggered emails, ensure the Flow / Process picks the correct template per recipient locale.
- **Lightning App titles** — per-app localisation in App Builder.
- **Rich Text Block content on Lightning pages** — refactor to a Custom Label and reference via formula, or accept that this content stays English.
- **Custom Notification Type names** — Translation Workbench → *Custom Notification Types*.
- **Path step labels** — Translation Workbench → *Path*.

### Phase 4 — test from the persona's perspective

Set the demo persona user's `LanguageLocaleKey` and `LocaleSidKey`, log in as them (Login Access via permission set, or temporarily reset the password), and walk the demo path looking for English leaks.

Common leak hotspots:

- Validation rule error messages (trigger one on purpose to verify)
- Empty state messages on related lists
- Toast notifications from Flows
- Custom email confirmations
- Knowledge Article links
- Experience Cloud login pages (if applicable)

---

## Picklist API values — special handling

This trips up nearly every multi-language demo.

`Account.Industry` (a stock picklist) has values like `Manufacturing`, `Banking`, `Healthcare`. Translating to French gives you `Industrie manufacturière`, `Banque`, `Santé` **as labels** — but the **API value stays `Manufacturing`** etc.

Implications:

- A list view filter `Industry = "Manufacturing"` works regardless of language
- A formula `IF(Industry = "Manufacturing", ...)` works
- A user typing into a picklist field sees French; a translated demo reads correctly
- BUT: any Custom Label / Rich Text / hardcoded English string elsewhere referencing `"Manufacturing"` will not translate — it's just English text now living in a Lightning page

**Avoid** hardcoding English picklist values in display content. Use the picklist field directly, which Salesforce will render in the user's language.

---

## Experience Cloud / portal demos

If the demo includes a customer or partner portal, Translation Workbench is **not enough**. You also need:

- **CMS Content Variants** — for each piece of CMS content (banners, articles, navigation), create a variant per locale. The CMS automatically serves the right variant based on the visitor's language.
- **Site Builder language switcher** — enable the languages on the site, set a default, and verify the language switcher widget is on the page.
- **Site Custom Labels** — site-specific labels (button text, navigation labels) live as Custom Labels and are translated via Translation Workbench.
- **Login pages** — translate via Experience Cloud Login & Registration page settings, not Translation Workbench.
- **Email templates sent from the portal** (welcome emails, password reset) — duplicate per language, configure under Experience Cloud Administration → Emails.

A "translated" portal demo without all five above will show English at one of the touchpoints, and that touchpoint is usually the login page (worst possible first impression).

---

## SE-to-SE handoff via .stf

The most under-used Translation Workbench feature. If a colleague has already translated a demo into French and you need to extend their org with new fields, or you want to clone their translations into a new demo org:

**Exporting from the source org**:

1. Setup → Translation Workbench → Export
2. Select language(s) — *Bilingual* mode for editing, *Source* for first-time
3. Download the `.stf` (single) or `.zip` (multi-language)

**Importing into the target org**:

1. Confirm the target org has the same custom objects / fields / labels with the same API names. Translation Workbench imports match by API name — if names differ, the lines silently skip
2. Setup → Translation Workbench → Import
3. Upload the `.stf` / `.zip`
4. Read the import report carefully — anything that didn't match needs investigation

**When this saves you hours**: cross-team demo handoff in regulated industries where translation has to be precise. Don't redo the work — get the file from the colleague who already paid for the translation.

---

## What to validate before showing a translated demo

Run this checklist with the persona user logged in:

- [ ] Login screen is translated (default org login page → Setup → My Domain branding)
- [ ] Home page tab label is translated
- [ ] Standard object tab labels are translated
- [ ] Custom object tab labels are translated
- [ ] Field labels on the page layout are translated
- [ ] Picklist values display in target language
- [ ] At least one validation rule's error message is in target language (trigger it intentionally)
- [ ] List view names — accept English or pre-clone per locale
- [ ] Email templates the demo will trigger — duplicates exist in target language
- [ ] Path step labels (if Path is on a demoed object) are translated
- [ ] Custom Notification messages are translated
- [ ] Experience Cloud (if used): portal pages, login, navigation, CMS content all in target language
- [ ] Lightning App title bar shows the translated app name
- [ ] At least one Rich Text Block on a Lightning page is in target language (or accepted as a known English leak)

If any item is "no", note it explicitly so the SE can either fix it or have a story for why it's English when the customer notices.

---

## Languages and demos: pragmatic guidance

- **English (en_US / en_GB / en_AU / en_CA)** — no translation needed; just locale and currency
- **French / German / Spanish / Italian / Japanese / Portuguese (BR) / Chinese (Simplified)** — Fully Supported, full translation is realistic for a demo
- **Korean / Russian / Dutch / Swedish / Danish / Norwegian / Finnish / Thai** — Fully Supported, but watch for some Help / Setup pages that fall back to English
- **Arabic / Hebrew** — End-User language, RTL, additional layout testing required (see RTL section in `SKILL.md`)
- **Anything Platform-Only** — Translation Workbench works for custom content, but Salesforce UI stays in English. This is rarely the right choice for a customer-facing demo.

If the brief asks for a language outside Fully Supported, push back — the demo will visibly fall back to English in places the customer cares about (Setup, Help, Validation messages from standard objects). Better to demo in English and translate the *narrative* than to half-translate the UI.

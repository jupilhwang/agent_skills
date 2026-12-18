# Integration Tooling

Read this when the user asks about MuleSoft, SoapUI, Postman, REST/SOAP testing, OAuth troubleshooting, or building an integration demo.

## MuleSoft Anypoint Studio

**Use when:**

- Building Mule applications and integrations
- API-led connectivity demos (System / Process / Experience layers)
- Data transformations with DataWeave
- Showing customers the canonical Salesforce integration story

**Do not use when:**

- Only managing APIs from the platform UI (use Anypoint Platform web UI directly)
- Simple ETL tasks are sufficient (use Informatica IICS or sf CLI data commands)

**Download**: https://www.mulesoft.com/platform/studio

## SoapUI

**Use when:**

- SOAP service testing (Salesforce SOAP API, Partner API, legacy enterprise endpoints)
- Legacy enterprise integrations
- Complex API regression testing with assertion suites

**Do not use when:**

- REST-only modern API environments — Postman is faster and more familiar
- The customer demo is REST-first

**Download**: https://www.soapui.org

## Postman

**Use when:**

- Testing Salesforce REST/SOAP APIs ad-hoc
- MuleSoft API validation during integration demos
- OAuth troubleshooting (Postman has first-class OAuth 2.0 helpers)
- Integration debugging
- Sharing API call collections across the SE team

**Do not use when:**

- Very simple integrations can be tested directly in Salesforce Inspector Reloaded
- Security policy prohibits cloud-sync of API tokens (Postman syncs collections by default)

**Download**: https://www.postman.com/downloads/

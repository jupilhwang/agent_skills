# Hyperforce Data Residency for Demos

This reference covers Hyperforce Data Residency. Read it when the demo brief mentions data sovereignty, GDPR, Schrems II, regional latency, or a customer in a regulated industry / non-US region.

You are giving demo guidance, not architecture or legal guidance. When the customer asks something you cannot confidently answer, route to a Salesforce architect.

---

## Salesforce infrastructure model — what to say to customers

Salesforce data centre strategy supports the company's commitment to running the most trusted, secure, reliable, and available cloud computing service. To avoid single points of failure, the infrastructure is built to serve each Salesforce instance from **multiple geographically-diverse data centres**, supporting continuous availability.

Any SKU that includes functionality from the services listed in **Salesforce Services SPARC** and **Hyperforce SPARC** relies on a common collection of data and metadata (code and configurations for customizing Salesforce) called your *org* (short for *organization*). Each org belongs to a single *instance*, which is one of the following:

- **First-party infrastructure** — owned and operated by Salesforce
- **Hyperforce infrastructure** — hosted on Salesforce-managed AWS Hyperforce infrastructure

Generally, a customer has one org to support all of the services that rely on that org. This means the org is either on first-party or Hyperforce, but only one of these. The exception: some Salesforce services (e.g. certain Einstein features) may include functionality that works with the org but is hosted on different infrastructure — confirm specifics with an architect.

At any given time, a Salesforce instance is **actively served from one location**, with transactions replicated in near real-time across **two or more availability zones** in completely redundant, separate locations. Salesforce regularly performs **site switches** between an instance's locations for maintenance, compliance, and disaster-recovery purposes. As Salesforce's global infrastructure presence expands, customers are advised to build applications free of specific data centre requirements to support a seamless experience.

This is the talk-track for the data-residency conversation. Customers who hear "actively served from one location, replicated across multiple availability zones, with site switches managed by Salesforce" generally find that more credible than instance-level promises.

---

## First-party Salesforce-managed data centres

These are non-Hyperforce, owned and operated by Salesforce, in:

| Metropolitan area | Country |
| ----------------- | ------- |
| Amsterdam | Netherlands (NL) |
| Stockholm | Sweden (SE) |
| Tokyo | Japan (JPN) |
| Osaka | Japan (JPN) |
| Virginia North | United States (USA) |
| Virginia South | United States (USA) |

If a demo org's `Organization.InstanceName` doesn't match a Hyperforce prefix below, it is most likely first-party.

---

## Hyperforce instances by AWS region

Hyperforce instances are served from AWS Cloud infrastructure across the regions below. Each Hyperforce instance is located in **three separate availability zones** within its country.

**Salesforce Advanced Cross-Region Continuity** is available for instances marked with an asterisk (`*`).

### Asia Pacific

| Instance prefix | Country | AWS region | AWS region name |
| --------------- | ------- | ---------- | --------------- |
| `[AUSx]` | Australia | `ap-southeast-2` | Asia Pacific (Sydney) |
| `[INDx]` | India | `ap-south-1` | Asia Pacific (Mumbai) |
| `[INDx]` | India | `ap-south-2` | Asia Pacific (Hyderabad) |
| `[IDNx]` | Indonesia | `ap-southeast-3` | Asia Pacific (Jakarta) |
| `[JPNx]` | Japan | `ap-northeast-1` | Asia Pacific (Tokyo) |
| `[JPNx]` | Japan | `ap-northeast-3` | Asia Pacific (Osaka) |
| `[SGPx]` | Singapore | `ap-southeast-1` | Asia Pacific (Singapore) |
| `[KORx]` | South Korea | `ap-northeast-2` | Asia Pacific (Seoul) |

### Europe

| Instance prefix | Country | AWS region | AWS region name |
| --------------- | ------- | ---------- | --------------- |
| `[FRAx]` | France | `eu-west-3` | Europe (Paris) |
| `[DEUx]` | Germany | `eu-central-1` | Europe (Frankfurt) |
| `[ITAx]` | Italy | `eu-south-1` | Europe (Milan) |
| `[SWEx]` | Sweden | `eu-north-1` | Europe (Stockholm) |
| `[CHEx]` | Switzerland | `eu-central-2` | Europe (Zurich) |
| `[GBRx]` | United Kingdom | `eu-west-2` | Europe (London) |

### Israel & Middle East

| Instance prefix | Country | AWS region | AWS region name |
| --------------- | ------- | ---------- | --------------- |
| `[ISRx]` | Israel | `il-central-1` | Israel (Tel Aviv) |
| `[AREx]` | United Arab Emirates | `me-central-1` | Middle East (UAE) |

### Americas

| Instance prefix | Country | AWS region | AWS region name |
| --------------- | ------- | ---------- | --------------- |
| `[BRAx]` | Brazil | `sa-east-1` | South America (São Paulo) |
| `[CANx]` | Canada | `ca-central-1` | Canada (Central) |
| `[USAx]` | USA | `us-east-1` | US East (N. Virginia)* |
| `[USAx]` | USA | `us-east-2` | US East (Ohio) |
| `[USAx]` | USA | `us-west-2` | US West (Oregon) |
| `[USAx]` | USA — Government Cloud | `us-gov-west-1` | AWS GovCloud (Oregon) |
| `[USAx]` | USA — Government Cloud | `us-gov-east-1` | AWS GovCloud (Ohio) |

More information on the US Government Cloud regions: <https://help.salesforce.com/s/articleView?id=000396845&type=1>

---

## Regional summary for the questions SEs actually get asked

### LATAM

- **Brazil**: Hyperforce `[BRAx]` in São Paulo (`sa-east-1`). The right answer for LGPD-conscious customers.
- **Mexico, Argentina, Chile, Colombia, etc.**: no in-region Hyperforce as of this writing. Customers in these countries typically run on USA Hyperforce (`[USAx]`) or, less commonly, on first-party Virginia. If the customer cares about residency in their specific country, escalate to an architect — the answer changes as Salesforce expands.

### EMEA

- **France**: `[FRAx]` Paris
- **Germany / DACH**: `[DEUx]` Frankfurt
- **Italy**: `[ITAx]` Milan
- **Sweden / Nordics**: `[SWEx]` Stockholm, plus first-party Stockholm
- **Switzerland**: `[CHEx]` Zurich (FINS / pharma sweet spot)
- **UK (post-Brexit)**: `[GBRx]` London
- **Netherlands**: first-party Amsterdam (no in-country Hyperforce)
- **Israel**: `[ISRx]` Tel Aviv
- **UAE / Middle East**: `[AREx]` UAE
- **Other EMEA (Spain, Belgium, Ireland, Poland, Nordics outside Sweden, etc.)**: typically run on the closest in-region Hyperforce (often Frankfurt or Paris) or first-party Amsterdam. Confirm if the customer asks.

### APAC

- **Australia**: `[AUSx]` Sydney
- **India**: `[INDx]` Mumbai or Hyderabad — DPDP-conscious customers expect this
- **Indonesia**: `[IDNx]` Jakarta
- **Japan**: `[JPNx]` Tokyo or Osaka, plus first-party Tokyo / Osaka
- **Singapore**: `[SGPx]` (regional hub for SE Asia customers without in-country Hyperforce)
- **South Korea**: `[KORx]` Seoul
- **China (mainland)**: **special case — escalate.** Salesforce coverage in mainland China is limited and PIPL handling is evolving. Don't guess.
- **Hong Kong / Taiwan / Vietnam / Thailand / Philippines / Malaysia**: typically Singapore Hyperforce, sometimes Tokyo. Confirm if the customer asks.

### North America

- **USA**: `[USAx]` Virginia (`us-east-1`*, `us-east-2`) or Oregon (`us-west-2`)
- **USA Government Cloud**: `us-gov-west-1` Oregon, `us-gov-east-1` Ohio. Required for FedRAMP-scoped workloads — escalate for any government customer
- **Canada**: `[CANx]` Central (Montreal)

---

## Inspecting your demo org's residency

```bash
# Fast — instance and trial expiration in one go
sf org display --target-org <alias>

# Full org metadata via SOQL
sf data query -q "SELECT InstanceName, OrganizationType, IsSandbox, TrialExpirationDate, FiscalYearStartMonth FROM Organization" --target-org <alias>
```

**Reading the result against the table above**:

- Prefix matches a Hyperforce row → Hyperforce instance, region known, three AZs
- Prefix doesn't match any Hyperforce row → first-party (most likely Amsterdam, Stockholm, Tokyo, Osaka, or Virginia)

For a demo brief that requires a specific region, **check this before adapting the org**, not after. A US-instance org cannot be made to satisfy an EU-residency requirement by changing its locale; you need the right org.

**If the demo org is in the wrong region**: use `get-demo-org` to sign up for a regional demo org through QX. Default demo signup pools are often US, so choose a regional `Org name` from `qx org signup pools list` when available.

---

## What you can show in a demo

- **Trust page evidence** — `https://status.salesforce.com` showing the instance and its region. Live, public, screenshot-friendly.
- **`Organization` object** SOQL results in the demo org showing `InstanceName` and matching it back to the AWS region in this reference.
- **The Salesforce SPARC narrative** above — three availability zones per region, active-replicated, Salesforce-managed site switches.
- **Encryption in transit and at rest** — TLS 1.2+, AES-256 at rest. Mention Shield Platform Encryption for customer-managed keys (CMK / BYOK).
- **Backup posture** — Hyperforce backs up within the same region (a common compliance question).

## What you cannot fake or demo lightly

- **Schrems II SCCs and EU↔US data transfer** — contract and architecture, not demo material. If asked, say so.
- **Customer-managed encryption key rotation** — you can show Shield is *enabled*, but key ceremonies are not demo material.
- **Cross-region replication for DR** — Salesforce-managed, not customer-controlled. Don't promise behaviour you can't substantiate.
- **GDPR Article 28 processor terms** — contract level. Refer the customer to procurement / Salesforce legal contact.
- **Country-specific regulatory certifications (FedRAMP, IRAP, BSI C5, etc.)** — confirm currency and scope before claiming. These change.
- **Mainland China deployment posture** — escalate.

---

## Demo posture by region (compact)

| Region / context | Recommended residency | Avoid in demo data | Mention if asked |
| ---------------- | --------------------- | ------------------ | ---------------- |
| EU / GDPR (general) | EU Hyperforce (`FRAx` / `DEUx` / `SWEx` / `CHEx` / `ITAx`) | Real PII, real emails, real phone numbers | Article 28 processor terms, Schrems II SCCs, three-AZ Hyperforce, Shield CMK |
| UK / UK GDPR | `GBRx` London preferred; EU acceptable for many | Real PII | UK-resident Hyperforce, Shield CMK |
| Switzerland (FINS / pharma) | `CHEx` Zurich | Real PII | FINMA awareness, EU-adjacent residency, Shield |
| Brazil / LGPD | `BRAx` São Paulo | Real CPF / CNPJ | LGPD lawful bases, ANPD reporting, Brazil-resident |
| Japan / APPI | `JPNx` Tokyo or Osaka | Real My Number IDs | APPI 2022 amendments, Japan-resident |
| India / DPDP | `INDx` Mumbai or Hyderabad | Real Aadhaar, real PAN | DPDP consent, data principal rights, India-resident |
| UAE / PDPL | `AREx` UAE | Real PII | UAE-resident, regional sub-processor list |
| Israel | `ISRx` Tel Aviv | Real PII | Israel-resident |
| China (mainland) / PIPL | **Escalate** | Any real PRC-resident PII | Confirm with architect before claiming anything |
| Australia / Privacy Act 1988 | `AUSx` Sydney | Real PII | Australia-resident, three-AZ |
| Singapore / PDPA | `SGPx` Singapore | Real PII | Singapore-resident |
| Korea / PIPA | `KORx` Seoul | Real PII | Korea-resident |
| Indonesia / PDP Law | `IDNx` Jakarta | Real PII | Indonesia-resident |
| US (CCPA / CPA / VCDPA / etc.) | `USAx` (East or West) | Real consumer data | State opt-out rights, CCPA-style toggles |
| US Government / FedRAMP | `USAx` GovCloud | Anything outside scope | **Escalate** — FedRAMP scope is contractual |
| Canada / PIPEDA | `CANx` Central | Real PII | Canada-resident, PIPEDA-aligned tooling |
| Healthcare (any region) | Regional Hyperforce per regulator | **Any PHI** | Shield, Field Audit Trail, BAA scope |
| Financial Services (any region) | Regional Hyperforce | Real account numbers, SSN/NI | Audit trail, Shield, sub-processor list, DORA awareness for EU |

---

## Common demo failures

- Showing a US-instance demo org to an EU customer who specifically asked about EU residency, then realising mid-demo when the URL hits `na97.lightning.force.com`. Avoid by checking `Organization.InstanceName` before the meeting.
- Claiming Schrems II compliance off the cuff. Don't.
- Saying "we're in Hyperforce" without specifying the region. The customer will hear "US"; assume the worst case if you don't say.
- Quoting "data centre in your country" when you meant "AWS region in your country". The talk-track distinction matters: Salesforce-managed AWS Hyperforce is the right framing — three AZs in-country, active-replicated, Salesforce-managed.
- Demo-org selection: if you need a specific region, use `get-demo-org` and pick a regional `Org name` from `qx org signup pools list` when available. The default demo org is often US.

---

## Quick-reference SOQL

```sql
-- Org instance and trial state (run before any compliance-sensitive demo)
SELECT InstanceName, OrganizationType, IsSandbox, TrialExpirationDate
FROM Organization

-- Confirm Shield is enabled (encryption-at-rest CMK story)
SELECT Id, DeveloperName FROM SetupAuditTrail
WHERE Section = 'Platform Encryption' LIMIT 5

-- Confirm IP restrictions (relevant for residency-adjacent conversations)
SELECT Id, IpRangeName, StartAddress, EndAddress FROM NetworkAccess
```

These are all read-only and demo-safe.

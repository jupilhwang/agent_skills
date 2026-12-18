# demo-build-advisor

Complete demo build workflow for Sales Engineers: selecting demo orgs, applying customer branding, building features, and preparing for demonstrations.

## Quick Start

```
/demo-build-advisor
```

Then ask questions like:
- "Which demo org should I use for a manufacturing customer?"
- "How do I apply customer branding to my demo?"
- "What data should I update for a UK-based customer?"
- "How do I prepare for my demo presentation?"
- "What are the steps to build a new demo?"

## What This Skill Does

1. **Demo Build Workflow** - Step-by-step process (Industry → Org → Branding → Build → Data)
2. **Org Selection** - Choose the right base org (SDO/IDO/CDO)
3. **Branding Guidance** - Lightning Theme + Experience Cloud branding
4. **Feature Building** - What to build and how to build it
5. **BRIX Technology** - Package reusable solutions for multi-org deployment
6. **Data Updates** - Customer-relevant, region-specific data
7. **Testing & Preparation** - Pre-demo checklists and backup plans

## Demo Build Workflow

Follow this sequence:

1. **Understand Customer Need & Industry** → Gather requirements
2. **Select Right Demo Org** → Choose SDO/IDO/CDO via `get-demo-org` using QX signup
3. **Apply Branding** → Lightning Theme + Experience Cloud
4. **Build/Extend Features** → Customizations and functionality
5. **Update Data** → Customer-relevant data (AFTER building)

## Pre-Built Demo Orgs

| Org Type | Industry | Use When |
|----------|----------|----------|
| **MFG IDO** | Manufacturing | Manufacturing operations |
| **HLS IDO** | Health & Life Sciences | Healthcare, pharma |
| **FINS IDO** | Financial Services | Banks, insurance |
| **HighTech IDO** | Technology | SaaS, tech companies |
| **PublicSector-IDO** | Government | Public sector |
| **NGO-IDO** | Non-Profit | Charities, NGOs |
| **EDU-IDO** | Education | Educational institutions |
| **SDO** | Generic | Cross-industry, adaptable |
| **CDO** | Any | Blank slate with all licenses |

**Access via**: `get-demo-org` (`qx org signup ...` first, STORM only when QX is not installed)

## Branding Essentials

### Lightning Theme Setup
1. Setup → Themes and Branding → New Theme
2. Add customer colors (hex codes from brand guidelines)
3. Upload logo (PNG, 200x55 px)
4. Save & Activate

### Experience Cloud Branding
1. Experience Builder → Theme Panel
2. Manage Branding Sets → New Branding Set
3. Customize colors, images, fonts, spacing
4. Publish changes

### Key Considerations
- Use customer's **current** logo (PNG format)
- Match colors from brand guidelines
- Align profile images across slides and org
- Use [Persona Library](https://www.solutionswork.space/content/topic/kA0Ka000001ZCBoKAO/persona-library?section=official) for consistency
- Create custom Lightning app scoped to demo

## Data Updates

**Use Demo Wizard Data Editor** for bulk updates

### Update for Customer
- Company names → Customer's industry
- Products → Customer's actual products
- Amounts → Realistic for customer's market
- Dates → Current timeframes

### Update for Region
- **UK**: NI numbers, UK postcodes, GBP
- **Germany**: Steuernummer, EUR
- **Australia**: ABN/ACN, AUD
- **APAC**: Region-appropriate names

## Testing & Preparation

### Before Demo Day
- [ ] Test full flow 3-5 times
- [ ] Create backup plans (Plan B)
- [ ] Practice with colleagues
- [ ] Verify timing fits allocated time

### 15 Minutes Before Demo
- [ ] Log in and verify access
- [ ] Check data is correct state
- [ ] Open all needed tabs/apps
- [ ] Disable notifications
- [ ] Have reset scripts ready

## BRIX Technology

**Need to store and redeploy your demo solution?**

Use BRIX technology from the NextGen team to:
- Package demo components for reuse
- Deploy to multiple orgs quickly
- Share solutions with other SEs
- Version and update demo packages

**Get Started**:
- [NextGen Demos Home](https://confluence.internal.salesforce.com/spaces/QNEXTGENDEMOS/pages/487362018/%F0%9F%9A%80+NextGen+Demos+Home)
- [BRIX Builder Certification](https://qlabs.my.trailhead.com/content/developers/trails/brix-builder-certification) on QLABS myTrailhead

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 2.4.3 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Added a brix-advisor redirect to the description. |
| 2.4.2   | 2026-09-09 | Tightened activation boundaries so advisory demo planning no longer competes with org lifecycle, record enrichment, metadata generation, or demo-story skills. |
| 2.4.1   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 2.4.0   | 2026-05-28 | Added **Champion enablement deliverables** alongside the demo guide: leave-behind clip, decision worksheet, FAQ for predictable internal questions, mutual action plan, and a 30-second "what the champion says when we leave" narrative. Aligned packet structure with `poc-lifecycle` closeout so demo, evaluation, and PoC handoffs share one shape. New step 9 in the build workflow and a new Gotcha. Drawn from Garin Hess's *Selling Is Hard. Buying Is Harder.* (2020) and Nate Nasralla's *Selling With* (2023). |
| 2.3.4   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for build workstreams and handoff. |
| 2.3.3   | 2026-05-20 | Added workflow-level approval and specialist-agent split guidance for demo build planning, implementation, and review. |
| 2.3.2   | 2026-05-18 | Routed new demo org acquisition guidance to `get-demo-org` and QX signup instead of STORM-first instructions. |
| 2.3.1   | 2026-05-14 | Namespaced metadata keys, resynchronised registry version with SKILL.md, and compacted SKILL.md under 500 lines with discovery/build/testing templates moved to references/. |
| 2.3.0   | 2026-04-09 | Added org-connection awareness for BRIX verification. Added "Connected org" to context gathering requirements. Enhanced BRIX verification workflow to check org connection first. Added `--target-org` flag to verification commands. Provided fallback to Demo Store UI when no org connected. Cross-reference to `/brix-advisor` skill for org-aware BRIX analysis. |
| 2.2.0   | 2026-03-30 | Added Demo Guide & Walkthrough Slack Canvas template. Comprehensive demo guide template with Quick Links, Demo Summary, Personas, Resources/Setup, Recording, Click Path & Talk Track, Support, Additional Resources. Detailed vignette structure with click path, talk track, and feature highlighting. Setup checklist with time estimates. Objection handling and FAQ sections. Backup scenarios documentation. Customer discovery integration (references compelling event, success metrics, challenges from discovery Slack Canvas). Demo wrap-up with value summary tied back to discovery. Reusability and team knowledge sharing emphasis. |
| 2.1.0   | 2026-03-30 | Added Slack Canvas template for customer discovery documentation. Comprehensive customer information capture template (Organisation, People, Vision, Mission, Strategy, Impact, Scale, Services, Funding, IT/Digital, Opportunity, Discovery Questions, Technology & Data, Customer References, Process/Timelines). Reminder to update Org62 with key information. Enhanced best practices to emphasise documentation first (Slack Canvas + Org62 as FIRST STEP). |
| 2.0.0   | 2026-03-30 | Major update with demo build workflow (Industry → Org → Branding → Build → Data), comprehensive branding guidance (Lightning + Experience Cloud), demo org selection matrix, regional data considerations, testing & preparation checklist. |
| 1.0.0   | 2026-03-30 | Initial release with building recommendations and patterns. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.

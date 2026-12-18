# demo-story-advisor

Guidance for building effective demo stories, scripts, and narrative structures.

## Quick Start

```
/demo-story-advisor
```

Then ask questions like:
- "Help me create a demo script for sales executives"
- "What's a good customer story for Service Cloud?"
- "How do I structure a persona journey?"
- "Give me talking points for financial services"

## What This Skill Does

1. **Story Structure** - Framework for compelling demo narratives
2. **Script Templates** - Customer-centric demo script formats
3. **Flow Patterns** - Proven demo sequence patterns
4. **Talking Points** - Key messages by audience type
5. **Best Practices** - Do's and don'ts for effective demos

For pitch, deck, presentation, keynote, Demo2Win, Tell-Show-Tell, limbic opening, value pyramid, or slide review requests, use [`pitch-advisor`](../pitch-advisor/).

## Demo Story Framework

1. **The Hook** (30 sec) - Grab attention with a relatable pain point
2. **The Setup** (1-2 min) - Establish scenario and persona
3. **The Journey** (60-80%) - Walk through the solution
4. **The Payoff** (2-3 min) - Show transformation and value

## Common Patterns

- **Day in the Life** - Follow a user through their workday
- **Problem → Solution → Outcome** - Classic transformation story
- **Before & After** - Show old way vs. new way
- **Hero's Journey** - Take audience on an adventure

## Example Use Cases

### "I need a script for C-level executives"
Get a concise, ROI-focused script with strategic talking points.

### "How do I demo Service Cloud to users?"
Receive a day-in-the-life flow focused on agent efficiency.

### "Structure a 5-minute lightning demo"
Get a tight script hitting the top 3 value points.

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.6.2 | 2026-10-14 | Removed two stub reference files that only pointed at pitch-advisor. |
| 1.6.1   | 2026-05-28 | Sharpened `references/story-structure.md` with an explicit "what is / what could be" contrast principle and documentary-arc framing — demo moments should land because of the gap between today and tomorrow, not just because the future screen looks good. Drawn from Nancy Duarte's *Resonate* (2010). |
| 1.6.0   | 2026-05-28 | Added `references/great-demo-method.md` covering Cohan's Situation Slide / Crucial Illustration / Do-It-Again pattern for single-product technical demos with a short slot. Added two routing rules and a reference catalogue entry pointing to it; extended the compatibility line. Drawn from Peter Cohan's *Great Demo!* (2023). |
| 1.5.3   | 2026-05-20 | Added regional culture and international-context story guidance covering tone, proof style, hierarchy, decision path, local operating realities, and geopolitical sensitivity via `demo-localisation` handoff. |
| 1.5.2   | 2026-05-20 | Added workflow-level approval and handoff guidance for downstream pitch, build, data, and specialist-agent workflows. |
| 1.5.1   | 2026-05-18 | Routed simple demo org acquisition references to `get-demo-org` while keeping `org-builder` for end-to-end planning. |
| 1.5.0   | 2026-05-15 | Refocused skill on customer-centric demo story construction. Extracted Demo2Win and presentation framework ownership to `pitch-advisor`, added explicit handoff rules for pitch, deck, executive briefing, keynote, slide review, Tell-Show-Tell, limbic opening, and value pyramid requests. |
| 1.4.1   | 2026-05-14 | Shortened install-facing description to meet the Agent Skills 1024-character limit while preserving Winston and Demo2Win trigger coverage; aligned headings with CLAUDE.md skill structure. |
| 1.4.0   | 2026-05-12 | Structural refactor for token-budget — SKILL.md cut from ~6,800 words to ~1,565 words (well below the 5K-token soft ceiling). Body is now a compact index with the Mandatory Frameworks section inline (high-priority), a reference catalogue table, and a routing table mapping user intents to specific reference files. Created 7 new reference files (`required-context-and-discovery.md`, `story-structure.md`, `design-considerations.md`, `flow-patterns.md`, `audience-and-delivery.md`, `discovery-questions.md`, `industry-and-scenarios.md`) on top of the 2 framework references already shipped in 1.3.0. Total 9 reference files; agent loads only what matches the user's question. No content removed — every section from 1.3.0 still exists in references/. Resources block updated with progressive-disclosure pointers. |
| 1.3.0   | 2026-05-12 | Added two mandatory frameworks every Salesforce SE should use for demo structure and storytelling: **Patrick Winston Storytelling Framework** (MIT *How to Speak* — Empowerment Promise, 10-point Slide Crime Audit, Winston Star, Persuasion Structure, Props) and **Demo2Win / 2Win! Global** (Robert Riefstahl — 2Win Structure, Tell-Show-Tell, Value Pyramid, 5 Limbic Opening types, 6 Demo Crimes). Both delivered as dedicated reference files (`winston-storytelling-framework.md`, `demo2win-framework.md`). New "Mandatory Frameworks" section added near the top of SKILL.md with framework-stage mapping (Winston for executive briefings/keynotes; Demo2Win for live software demos). Existing storytelling sections (A-E story structure, 6 patterns, "End with Measurable Value", "Avoid Feature Dumping") cross-referenced to the relevant framework constructs (Limbic Opening, Tell-Show-Tell Show, Value Close, Harbor Tour crime, etc.). Updated frontmatter to spec-compliant style with namespaced metadata keys and a compatibility block. Trigger keywords expanded with framework terms (winston, winston star, empowerment promise, slide crime, demo2win, tell-show-tell, value pyramid, limbic opening, demo crimes, harbor tour, statement of intent, value close, executive briefing, keynote, etc.). |
| 1.2.1   | 2026-03-30 | Added Industries & Sub-Industries with Pre-Built Assets — 15 major verticals and 50+ sub-industries (Agriculture & Mining, Communications & Media, Education, Energy & Utilities, Engineering/Construction/Real Estate, Financial Services, Healthcare & Life Sciences, High Tech, Manufacturing & Automotive, Nonprofit, Professional Services, Public Sector, Retail & Consumer Goods, Travel/Transportation/Hospitality). Best practices for industry-specific assets in demo stories. Industry terminology examples (policies, claims, constituents). Cross-reference to BRIX for industry-specific packages. |
| 1.2.0   | 2026-03-30 | Integrated Slack Canvas customer discovery documentation. Restructured "Required Context to Gather First" to map directly to Slack Canvas sections. Added compelling event and success metrics as standalone sections. Created comprehensive Discovery → Story Mapping Table. Added Quick Story Builder with 6-step formula. Included detailed Non-Profit Donor Management example. 15 new validation points tied to discovery; 45 structured discovery questions. Added non-profit specific discovery questions (Funding model, Impact metrics, Theory of Change). Cross-referenced demo-build-advisor for the full Slack Canvas template. |
| 1.1.0   | 2026-03-30 | Major update with comprehensive demo narrative guidance. Added business context layers (business → process → user → technology), expanded "Reframing: As-Is to To-Be" mindset, A-E framework for high-impact demo stories, 9 key design considerations, expanded storytelling patterns ("Moment of Value", "Exception Handling"), comprehensive pre-demo validation checklist, discovery questions, "what differentiates great demos" guidance, persona-driven journey emphasis, regulatory/cultural/localisation considerations. |
| 1.0.0   | 2026-03-30 | Initial release with demo story framework and templates. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.

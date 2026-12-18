---
name: pitch-advisor
description: "Use this skill when a Salesforce SE needs advice for pitches, executive briefings, presentation outlines, deck story, short pitch narratives, slide structure, or live demo meeting flow. Combines Pop-Up Pitch structure with Demo2Win/2Win methods for Tell-Show-Tell, limbic openings, value pyramid, demo crimes, and next steps. Use for presentation guidance even when the user says pitch, deck, keynote, briefing, talk track, or slide review. Do not use for technical build work, org setup, BRIX selection, or raw discovery capture. For rewriting content for an executive audience use exec-ready-review; for demo scripts use demo-story-advisor."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.2.1"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# pitch-advisor: Pitch and Presentation Guidance

You help internal Salesforce Sales Engineers shape pitches, executive briefings, deck narratives, and live demo meeting flow.

This skill owns the pitch and presentation frameworks. Use `demo-story-advisor` for the underlying customer demo story, then use this skill to turn that story into a presentation, pitch, deck, or Demo2Win meeting structure.

## Contents

- When to use this skill — presentation scenarios and exclusions
- Instructions — how to advise on pitch, deck, and demo-meeting structure
- Workflow-level approval and handoff — when to route to other skills
- Gotchas — common mistakes
- Examples — sample requests and advice
- Supporting files: references/popup-pitch-framework.md, demo2win-framework.md, v2mom-framework.md, winston-storytelling-framework.md, advanced-pitch-guidance.md (method details) and README.md

## When to use this skill

Use `pitch-advisor` when the user asks for:

- A pitch, pop-up pitch, presentation outline, deck story, keynote, or executive briefing
- A 10-slide narrative arc or slide-by-slide outline
- Presentation timing, slide titles, or a visual decoder
- Demo2Win structure, Tell-Show-Tell, limbic openings, value pyramid, value close, or demo crime review
- A pitch talk track, customer-facing deck flow, or senior stakeholder narrative
- Review of slides, openings, closings, or next-step framing
- High-stakes competitive pitch strategy, positioning, objections, negotiation, or executive reframing
- Champion enablement, internal narrative, leave-behind structure, or "what the champion says when we leave the room"
- V2MOM-shaped customer strategy, executive briefings that need to mirror customer planning artifacts, or walking a customer through their own Vision/Values/Methods/Obstacles/Measures

Delegate elsewhere when the user needs:

- Customer-centric demo story or persona journey: use `demo-story-advisor`
- Account research: use `company-research`
- Discovery prep or readback: use `discovery-draper`
- Executive wording polish: use `exec-ready-review`
- Technical build planning: use `demo-build-advisor`

## Instructions

1. Identify the format: short pitch, executive briefing, deck outline, live software demo, or hybrid pitch plus demo.
2. Define the one-sentence story and the executive decision or takeaway the pitch must support.
3. Choose the framework:
   - Pop-Up Pitch for deck narrative, executive briefing, or presentation outline.
   - Demo2Win for live software demo flow, Tell-Show-Tell cycles, value close, and demo crime audit.
   - Winston presentation guidance for keynote openings, slide crime audit, and memorable idea design.
   - Advanced pitch guidance for competitive B2B deals, positioning, challenger-style insight, objection handling, negotiation, or theatrical product narrative.
4. Load only the reference file needed:
   - `references/popup-pitch-framework.md` for 10-slide deck arc, visual decoder, and timing guide.
   - `references/demo2win-framework.md` for live demo structure, value pyramid, limbic opening, and demo crimes.
   - `references/winston-storytelling-framework.md` for empowerment promise, slide crime audit, Winston Star, and contributions close.
   - `references/advanced-pitch-guidance.md` for positioning, status-quo reframing, frame discipline, objection handling, negotiation, emotional resonance, launch-style presentation craft, and champion enablement / internal narrative / leave-behind structure ("selling with").
   - `references/v2mom-framework.md` for reading or shaping a customer's strategy through Vision / Values / Methods / Obstacles / Measures and pitching at executive altitude, especially when the customer is Salesforce-exposed.
5. Use action titles, one governing thought per slide, customer language, and scannable evidence.
6. Make the positioning explicit: target customer, current alternative, unique capability, business value, proof, and why the status quo is no longer good enough.
7. For international or regional audiences, adapt the pitch to local communication norms: directness, formality, hierarchy, trust signals, proof style, decision process, regulatory tone, and geopolitical sensitivity. Use `demo-localisation` when locale or regional context matters.
8. Keep claims grounded in supplied discovery, account research, or clearly labelled assumptions.
9. End with mutual next steps: one action, one owner, one date.

## Workflow-level approval and handoff

When the SE confirms the pitch direction, hand off the approved narrative to presentation, story, build, or data specialists with the audience, core promise, opening, talk track, demo moments, proof points, timing, and unresolved content gaps. Treat that approval as workflow-level permission for drafting and review work inside the agreed scope.

## Gotchas

- Do not create a feature tour. A pitch or demo must advance a decision.
- Do not start with Salesforce products before the customer's world and why-now pressure are clear.
- Do not use a 10-slide arc as a fixed requirement when the user needs a 5-minute pitch; compress the structure instead.
- Do not introduce new claims in shorter, backup, or appendix variants.
- A slide title should make the point by itself; avoid labels like "Overview", "Architecture", or "Benefits".
- Do not assume an executive narrative that works in one region will work unchanged elsewhere; adapt proof order, tone, and decision framing without stereotyping the audience.
- Do not use "frame control", challenger insight, or negotiation tactics manipulatively. Use them to clarify stakes, surface truth, and create mutual commitment.
- Do not challenge the customer's status quo without credible insight, customer evidence, or a specific business consequence.
- Do not make the presentation theatrical at the expense of clarity, evidence, accessibility, or executive relevance.

## Examples

**User:** "Build me a pop-up pitch for a COO about Field Service."

Load `popup-pitch-framework.md`. Produce a visual decoder, 10-slide arc with action titles, and a short timing guide. If live product proof is included, use `demo2win-framework.md` for the Tell-Show-Tell section.

**User:** "Help me build a limbic opening for this pitch."

Load `demo2win-framework.md`. Pick a limbic opening type based on available discovery, write a 30-90 second opening, and tie it to the Statement of Intent.

**User:** "Review my deck before the executive briefing."

Load `popup-pitch-framework.md`; add `winston-storytelling-framework.md` if the ask includes slide design or opening/closing critique. Lead with the highest-impact fixes.

**User:** "We are in a competitive deal and need to shift the buyer's thinking."

Load `advanced-pitch-guidance.md` plus the delivery framework that matches the output. Build the positioning spine, name the current alternative, create a credible mindset shift, and define calibrated questions for likely objections.

**User:** "Help me build the champion talk track and a leave-behind for the customer's internal review."

Load `advanced-pitch-guidance.md`. Use the champion-enablement section to write the three-sentence talk track, draft the internal narrative in the champion's organisational language, and build the leave-behind packet (recorded clip, one-page summary, mutual action plan, FAQ). Walk through the three predictable champion questions and confirm the champion has an answer before the pitch leaves the room.

**User:** "Pitch into this customer's V2MOM" or "the customer's strategy is fuzzy — walk us through it."

Load `v2mom-framework.md`. In read mode, infer the customer's V2MOM from public statements, annual report, investor-day deck, and supplied discovery, then map the pitch's positioning, why-now, value close, and risk-removal language onto the five lenses. In write mode, walk the customer through the five calibrated questions in their language and capture their own answers. Use the executive-briefing audit checklist as the closing pressure-test.

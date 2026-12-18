# pitch-advisor

Pitch and presentation guidance for Salesforce SEs using Pop-Up Pitch, Demo2Win, and related presentation review patterns.

## Quick Start

```
/pitch-advisor
```

Ask questions like:

- "Build me a pop-up pitch for this account."
- "Create a 10-slide executive briefing."
- "Help me build a limbic opening for this pitch."
- "Review my deck for demo crimes."
- "Turn this demo story into a presentation outline."

## What This Skill Does

1. Builds short pitches, executive briefings, and deck narratives.
2. Applies Pop-Up Pitch for slide structure and 10-slide arcs.
3. Applies Demo2Win for live software demo flow, Tell-Show-Tell, value pyramid, and demo crime review.
4. Uses Winston presentation guidance for openings, slide design critique, and memorable idea design when needed.
5. Adapts regional executive narratives for tone, hierarchy, trust signals, proof style, and local risk context.
6. Adds advanced pitch guidance for positioning, status-quo reframing, challenger insight, objections, negotiation, and launch-style presentation craft.
7. Produces visual decoders, slide-by-slide outlines, timing guides, talk tracks, and next-step framing.

## Relationship to demo-story-advisor

Use `demo-story-advisor` to define the customer-centric story, persona journey, and demo scenario.

Use `pitch-advisor` to package that story into a pitch, presentation, deck, executive briefing, or Demo2Win meeting structure.

## Sources

Pop-Up Pitch structure, 2Win! Global and Robert Riefstahl's "Demonstrating to Win!" (2011), and Patrick Winston's MIT "How to Speak" guidance, plus advanced pitch, positioning, challenger, negotiation and launch-story patterns. Per-framework credits are in `references/`.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 1.2.1 | 2026-10-14 | Added exec-ready-review and demo-story-advisor redirects; replaced the attribution text in `compatibility` with a guidance-only statement and moved the credits to this README. |
| 1.2.0   | 2026-05-28 | Added `references/v2mom-framework.md` (read-mode, write-mode, executive-briefing audit checklist, routing notes for V2MOM), plus a new trigger, example prompt, and step-4 routing entry. Drawn from Benioff & Adler's *Behind the Cloud* (2009), reinforced in *Trailblazer* (2019). |
| 1.1.1   | 2026-05-28 | Appended a **Talk Like TED — 9 elements checklist** to `references/winston-storytelling-framework.md` as a closing delivery/resonance audit. Drawn from Gallo's *Talk Like TED* (2014). |
| 1.1.0   | 2026-05-28 | Extended `references/advanced-pitch-guidance.md` with a **champion enablement / "selling with"** section (three-sentence talk track, internal narrative template, leave-behind structure, question prep) and two pressure-test items. Drawn from Nasralla's *Selling With* (2023) and Hess's *Selling Is Hard. Buying Is Harder.* (2020). |
| 1.0.3   | 2026-05-20 | Added advanced pitch guidance (positioning, status-quo reframing, challenger insight, high-stakes discipline, tactical empathy for objections, launch-style craft, pressure-test checks). |
| 1.0.2   | 2026-05-20 | Added regional culture guidance for international pitches (proof order, formality, hierarchy, trust signals, decision framing, geopolitical sensitivity). |
| 1.0.1   | 2026-05-20 | Added pitch handoff guidance for presentation, demo-story, and specialist build workflows after the SE confirms the narrative direction. |
| 1.0.0   | 2026-05-15 | Initial release combining Soma's `popup-pitch` guidance with the extracted Demo2Win and presentation framework resources from `demo-story-advisor`. |

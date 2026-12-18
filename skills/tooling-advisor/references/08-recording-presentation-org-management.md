# Recording, Presentation, and Org Management

Read this when the user asks about screen recording, slides/presentation tools, whiteboarding, or which Salesforce org type to use for a demo.

These are auxiliary tools — most SEs already have a preferred pick in each category. Same `Use when / Do not use when` framework as the rest of the catalogue.

## Demo Recording

### Loom

**Use when:**

- Quick async demo recordings to share with a customer or internal team
- Need a shareable URL with viewer analytics
- Recording short narrated walkthroughs without editing

**Do not use when:**

- Demo content is sensitive and can't sit on a third-party SaaS
- Need precise editing or local file delivery (use OBS Studio or SnagIt)

**URL**: https://www.loom.com

### Zoom

**Use when:**

- Live presentations with the customer
- Need a recording of a live demo with chat and Q&A captured
- Already standardised on Zoom internally

**Do not use when:**

- Async-only delivery (Loom is faster to produce)

### OBS Studio

**Use when:**

- Professional recording quality with multi-source compositing (camera + screen + overlays)
- Need local recording with no upload dependency
- Recording demo content for SE training videos or BRIX showcases

**Do not use when:**

- One-off async demo (Loom is 10× faster)
- You don't want to learn OBS scenes/sources

**URL**: https://obsproject.com

### QuickTime Player

**Use when:**

- Simple screen recording on macOS with no setup
- Quick capture of an isolated UI flow for a Slack message

**Do not use when:**

- Need editing, annotation, or webcam overlay (use Loom or OBS)
- Not on macOS

### SnagIt

**Use when:**

- Need both screenshots and short videos in one paid tool
- Annotated screenshots for demo guides and click-paths
- Editing recordings with simple trim/cut/callouts

**Do not use when:**

- Free alternatives (QuickTime, Loom) cover the use case
- Org doesn't license SnagIt

**URL**: https://www.techsmith.com/snagit

## Presentation Tools

### Google Slides (default) / Keynote on macOS

**Use when:**

- Slides for context-setting before the live demo — **Google Slides is the default** for SE-built decks (collaborative, web-based, no install, easy share-link delivery)
- Working solo on macOS and prefer native polish — **Keynote** is the macOS-native alternative
- Embedding a take-home architecture diagram or executive summary alongside the demo

**Do not use when:**

- The "story" is better told inside the org itself — don't over-rely on slides during the demo
- The customer's standards require a specific format (export to PDF before sending; don't reach for PowerPoint as your default)

**Note**: PowerPoint is not the SE default. Build in Google Slides (or Keynote on macOS); export to PowerPoint format only when a customer specifically requires it.

### Miro / Mural

**Use when:**

- Collaborative whiteboarding during discovery sessions
- Customer journey mapping with the customer in the room
- Async brainstorming with a distributed SE team

**Do not use when:**

- A static architecture diagram is enough (use Lucidchart)
- Bandwidth is unreliable

### Lucidchart

**Use when:**

- Producing reference architecture diagrams for the demo deck
- AWS/Salesforce/MuleSoft topology diagrams
- Diagrams that need to be exported and embedded across decks

**Do not use when:**

- Mermaid (in Markdown) suffices and you want diagrams next to docs in Git

### Figma

**Use when:**

- UI mockups for prospective LWC custom components
- Designing a custom Lightning page layout before building it
- Pixel-precise customer-branding mockups before applying in the org

**Do not use when:**

- The component already exists in SLDS/Lightning Base Components — build directly, don't mock

## Org Management

### Scratch Orgs

**Use when:**

- Short-lived demo prep against a clean baseline
- Development against a Dev Hub
- CI/CD pipelines that spin up fresh orgs per build
- Iterating on metadata you'll eventually package or BRIX

**Do not use when:**

- You need the demo org to persist beyond 30 days
- Demo data setup takes longer than the org's lifespan

### Sandboxes

**Use when:**

- Persistent demo orgs tied to a customer engagement
- Multi-week demo prep with stakeholder reviews
- Org-shape mirrors a real customer production org

**Do not use when:**

- Throwaway scenarios (use scratch orgs)
- You need a clean baseline (sandboxes carry refresh history)

### Trailhead Playgrounds

**Use when:**

- Learning and quick tests outside customer demos
- Trying out a new Salesforce feature without burning a scratch slot
- Onboarding new SEs to platform mechanics

**Do not use when:**

- Customer-facing demo (Trailhead branding leaks in)
- Need integrations, custom domains, or long-lived state

### Developer Edition

**Use when:**

- Persistent free org for personal experimentation
- Demo content that needs to live beyond a scratch org's 30 days but doesn't justify a sandbox
- Internal SE training environments

**Do not use when:**

- Need scratch-org developer edition templating (use a real Dev Hub + scratch org)
- Customer demo (DE org limits surface during the demo)

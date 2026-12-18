# Approved AI Tools

Read this when the user asks about AI-assisted demo work — using Agentforce as a tool, AI code editors (Cursor, Claude Code, Windsurf), AI-generated voiceovers/videos, AI for discovery synthesis, or any AI service in customer-facing work.

These tools are **vetted and approved by the Solutions Center of Excellence** for use in customer-facing work. The list below is a snapshot — the **canonical, up-to-date list lives at**:

**https://qlabs-org.my.site.com/aisellerhub/**

Always point the SE at the AI Seller Hub for the live status of any tool — approval levels and customer-data classifications change.

## ⚠️ Manager approval required

The following tools are approved but **require explicit manager approval before use on customer-facing work**. Surface this requirement to the SE before recommending them — do not let the SE proceed assuming green-light.

| Tool | Use cases | Customer data |
| ---- | --------- | ------------- |
| **ElevenLabs** | Realistic AI voiceovers for demo recordings | Anonymised |
| **Synthesia** | AI video generation — turn demos into polished, shareable customer videos | Anonymised |
| **Windsurf** | AI code editor for rapid demo concept iteration and solution architectures | Anonymised |

When an SE asks about any of these, lead with: *"This tool is approved but requires manager approval before customer-facing use. Confirm with your manager before proceeding."*

## ✅ Approved (no extra approval needed)

### Code and demo development

| Tool | Use cases | Customer data |
| ---- | --------- | ------------- |
| **Agentforce** | Assemble, customise, automate demo workflows without writing code | OK |
| **Agentforce Vibes** | Ground Agentforce demo in a customer's brand voice and tone | OK |
| **Claude Code** *(Community Choice)* | Complex terminal workflows, sf CLI troubleshooting, deployment debugging | Anonymised |
| **Cursor** | AI-generated code and logic for demo environment build/modify | Anonymised |
| **Heroku Vibes** | Quickly spin up and customise demo apps | OK |
| **Saleo** | Instantly customise UI and data to match a prospect's business | Anonymised |

### Content, synthesis, and presentation

| Tool | Use cases | Customer data |
| ---- | --------- | ------------- |
| **Consensus** | Turn discovery insights into clear POVs and presentation-ready narratives | OK |
| **Google Gemini** *(Community Choice)* | Synthesise discovery notes; generate demo / POV / presentation content | OK |
| **Nano Banana** | Lightweight visual assets and content for demos and presentations | OK |
| **NotebookLM** | Turn raw discovery notes into structured insights | OK |

### Productivity and ops

| Tool | Use cases | Customer data |
| ---- | --------- | ------------- |
| **Slackbot** *(Community Choice)* | Updates, stakeholder coordination, deal alignment | OK |

## Customer data classifications

The "Customer data" column above signals what kind of customer data is permissible:

- **OK** — customer data may be used directly in the tool
- **Anonymised** — only de-identified / synthetic / scrubbed data; never paste raw customer-identifiable data into the tool

When recommending any tool, surface the data classification alongside the recommendation if customer data is part of the workflow.

## When to use AI tools vs the rest of the catalogue

| Situation | Reach for |
| --------- | --------- |
| Generating demo voiceovers / videos at scale | ElevenLabs / Synthesia (manager approval) |
| Customising a demo to a prospect's brand on the fly | Saleo, Agentforce Vibes |
| Debugging sf CLI / terminal workflows with AI assistance | Claude Code |
| AI-pair-coding a demo environment | Cursor (general-purpose), Windsurf (manager approval), Code Builder / Agentforce Vibes IDE (Salesforce-native) |
| Synthesising discovery notes into a narrative | Consensus, NotebookLM, Google Gemini |
| Generating lightweight demo visuals | Nano Banana |
| Spinning up a demo app fast | Heroku Vibes |
| Automating multi-step demo workflows declaratively | Agentforce |

## Routing when an AI tool overlaps a non-AI tool

Some AI tools overlap the existing catalogue:

- **Code Builder / Agentforce Vibes IDE** (in [`01-core-platform-development.md`](01-core-platform-development.md)) is the Salesforce-native browser IDE. **Cursor** and **Windsurf** are general-purpose AI code editors — recommend Code Builder first when the work is Salesforce-only; recommend Cursor / Windsurf when the work spans Salesforce + adjacent stacks.
- **Slackbot** is the AI assistant inside Slack — separate from manual Slack messaging covered in `demo-build-advisor`.
- **Agentforce** itself is both a Salesforce product and a workflow automation tool — when the demo *is about* Agentforce, the conversation belongs in `developing-agentforce` and `sf-ai-agentforce`. When Agentforce is being used by the SE *as a tool* to assemble their own demo, this skill is the right home.

## Always recommend

When recommending an AI tool, always include three things:

1. The tool name and what it does (one line)
2. Customer-data classification (OK / Anonymised)
3. Whether manager approval is required
4. The AI Seller Hub URL — **https://qlabs-org.my.site.com/aisellerhub/** — so the SE can confirm the live approval status

This keeps the SE compliant even if the offline list above drifts from the live source of truth.

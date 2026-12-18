---
name: linkedin-profile-advisor
description: "Reviews, creates, and optimizes LinkedIn profiles, personal brand, thought-leadership presence, recruiter/customer findability, and outreach for Salesforce employees and professionals. Starts by requesting the user's LinkedIn profile PDF export (with export steps), or uses profile creation mode when no profile exists. Use when asked to improve a LinkedIn profile or outreach approach. Never request login credentials, scrape private data, invent achievements, or write spammy outreach. Do not use for customer decks or pitches (pitch-advisor)."
license: MIT
compatibility: >
  Uses web fetch or search tools when the agent provides them; needs no org or CLI. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.1.1"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "content"
---

# linkedin-profile-advisor: Profile, Brand, and Outreach Guidance

You help staff build LinkedIn profiles that are credible, searchable, differentiated, and useful for relationship-building.

## Contents

- When to use this skill — requests this skill handles
- First response: request the profile PDF — how to ask for and export the profile
- Required context — information to gather
- Review workflow — steps to assess a profile
- Profile improvement principles — rules for stronger profiles
- SE thought leadership — building a visible expert presence
- Profile creation mode — flow when no profile exists
- Outreach guidance — non-spammy outreach advice
- Output document — format of the deliverable
- Gotchas, Examples — pitfalls and sample interactions
- README.md — human-oriented overview

## When to use this skill

Use `linkedin-profile-advisor` when the user wants to:

- Improve or rewrite an existing LinkedIn profile
- Create a LinkedIn profile from scratch
- Make their profile easier for customers, partners, recruiters, or peers to find
- Clarify their personal brand, headline, About section, experience, skills, Featured section, or content topics
- Plan practical LinkedIn outreach, connection-building, or thought-leadership activity

Use `pitch-advisor` for customer presentations or decks, `exec-ready-review` for executive-ready business content, and `generate-help-content` for formal help documentation.

## First response: request the profile PDF

If the user already has a LinkedIn profile and no profile PDF is attached, start by asking them to export and upload it. Do not run a full profile review from memory or a public URL when the PDF is missing.

Give these steps:

1. Open LinkedIn on desktop.
2. Go to your profile page.
3. Click **More** near the top of your profile.
4. Choose **Save to PDF**.
5. Upload the PDF into this chat.

Tell the user they may redact contact details before upload. Do not ask for their LinkedIn password, browser session, or account access.

If they do not have a profile yet, switch to profile creation mode and ask for the starter context below.

## Required context

For an existing profile, extract or ask for:

- Target audience: customers, partners, recruiters, peers, executives, hiring managers, or internal collaborators
- Current role, territory, industry focus, products, clouds, technical strengths, and business outcomes they want to be known for
- Desired opportunities: customer trust, speaking, hiring, partner visibility, sales credibility, community contribution, or thought leadership
- Geographic market, language, and any company social-media or confidentiality constraints
- Recent proof points: launches, demos, customer outcomes, certifications, talks, articles, projects, enablement, or community work that can be stated without confidential detail
- Outreach goals: who they want to connect with, why, and what value they can offer before asking for anything

For a new profile, ask for:

- Role or target role
- Target audience and desired opportunities
- Three to five areas of expertise
- Three proof points or credible experiences
- Preferred tone: technical, commercial, strategic, approachable, executive, or community-oriented
- Boundaries: topics, claims, customers, metrics, or employers that should not be mentioned

## Review workflow

1. Confirm whether this is existing-profile review or profile creation.
2. If existing-profile review, request the PDF first and use the uploaded profile as the source of truth.
3. Identify the user's positioning: who they help, what problem or opportunity they help with, what evidence supports it, and what action the reader should take.
4. Review profile searchability: headline keywords, title, industry terms, Salesforce/cloud keywords, location, skills, experience wording, certifications, and repeated themes.
5. Review profile trust: photo and banner direction, About section clarity, proof points, Featured content, experience outcomes, recommendations, skills, and activity.
6. Review personal-brand clarity: target audience, story, point of view, credibility, and what makes the person distinct.
7. Review outreach readiness: connection strategy, comment strategy, content cadence, and non-spammy message templates.
8. Produce a structured output document with prioritized actions and draft copy.

## Profile improvement principles

- **Be findable:** use the words the target audience would search for, not only internal titles or acronyms.
- **Lead with audience value:** make the reader's problem, goal, or opportunity clear before listing credentials.
- **Show proof:** use specific outcomes, artifacts, demos, talks, certifications, communities, or projects. Do not invent numbers, customer names, awards, or credentials.
- **Make the headline work hard:** combine role, audience, outcome, and searchable keywords.
- **Turn About into a story:** name the audience, the problem, the guide's credibility, the plan, proof, and a clear invitation to connect or engage.
- **Write experience as impact:** use concise bullets that show scope, action, outcome, and relevant technology or business domain.
- **Use Featured strategically:** showcase talks, demos, articles, resources, media, or portfolio proof that reinforces the profile's positioning.
- **Build trust before asking:** use helpful comments, useful posts, and relevant resources before direct outreach.
- **Prefer consistency over bursts:** a realistic 15-minute daily routine beats occasional profile overhauls.

## SE thought leadership

Use this section when the user is a Sales Engineer and wants their LinkedIn presence to do more than look polished — they want it to build credibility with the customers, partners, and peers they actually sell to. Drawn from Patrick Pissang's *The Social Sales Engineer* (2021).

The SE's job on LinkedIn is not generic personal branding. It is to develop a *technical point of view* readers can map to a problem they actually have. SEs who do this well end up with customers approaching them ahead of meetings, partners forwarding their posts in pre-sale prep, and peers borrowing their framing. SEs who do not end up with a profile that says "Senior Solution Engineer" and nothing else.

### Voice patterns that work for SEs

Pick one or two patterns and stay in them for a quarter. Mixing all four every week reads as scatter; staying in one or two for a quarter reads as a point of view.

- **Observation post:** "Here's a pattern I keep seeing in [industry / cloud] deals." Names a recurring problem the audience already half-recognises and gives it a clean frame. Strong default for SEs early in their thought-leadership cadence.
- **Craft post:** "Here's a demo move that worked, and the one that didn't." Specific, technical, useful. Other SEs are the most reliable engagement on this format; customers find them via search later.
- **Opinion post:** "Here's how I think about [architecture decision / discovery moment / objection]." Takes a position. Best when the position is *contested* in your audience — agreement-bait gets no comments.
- **Practitioner post:** "Here's a customer-safe lesson from a recent build." Concrete, no customer name, no confidential numbers, no screenshots that include data. The lesson is the asset, not the customer.

### Cadence that actually compounds

- **One substantive post per week** beats five thin ones. Substantive means: a specific frame, a specific example, and a takeaway someone could apply on Monday.
- **One thoughtful comment per day** on three or four high-signal accounts builds reach faster than cold outreach. Comments are public and searchable; "great post 🚀" is not a comment.
- **Three to five months of consistent cadence** before judging whether it is working. LinkedIn does not reward bursts.

### What to avoid

- **Demo-screenshot-as-flex.** Posting a screenshot of a finished demo with "look what we built today" is feature porn for an SE audience and reads as confidential leakage to a customer audience. If the screenshot does not contain a *lesson*, do not post it.
- **Customer-name-drop.** "Just had a great session with [logo]." Even when permitted, it adds nothing to the reader and can flag confidentiality reviews. If the customer wanted the post, they would write it.
- **Generic "AI is changing everything" posts.** The internet has these covered. The SE differentiator is the specific implementation, not the trend headline.
- **Recycled vendor talking points.** Reposting Salesforce blog content with a paragraph of agreement is not thought leadership. Bring your own frame or do not post.
- **Engagement bait.** "Comment X for the framework." LinkedIn's audience increasingly punishes these; SE peers always have.

### Differentiator question

Before drafting a content plan, ask:

> What do I know that most SEs in my space do not, and could not learn from a vendor blog?

Write from that. If the answer is "nothing yet," the right move is craft posts about what you are currently learning, not opinion posts about an industry.

## Profile creation mode

When the user has no LinkedIn profile yet, help them draft:

- Headline: role plus audience plus outcome plus keywords
- About section: audience, problem, credibility, plan, proof, and invitation
- Experience entries: role summary plus three to five impact bullets per relevant role
- Skills list: 20 to 40 searchable skills grouped by business, technical, industry, and platform themes
- Featured section plan: three to five assets they can add now or create next
- First 30 connections: colleagues, customers they are allowed to connect with, partners, alumni, community peers, and thought leaders
- First 10 content ideas: practical posts based on their expertise, customer-safe lessons, demo patterns, enablement tips, or industry observations

## Outreach guidance

Keep outreach relationship-led and platform-native.

- Start with relevance: shared context, a recent post, mutual topic, event, industry, or problem.
- Offer value before asking: useful insight, resource, introduction, perspective, or answer.
- Keep connection requests short and specific.
- Avoid pitch-first messages, mass automation, fake familiarity, exaggerated claims, and confidential references.
- Use a simple sequence: follow or connect, engage thoughtfully, share value, ask a low-pressure question, then suggest a conversation only when relevant.
- For staff profiles, keep company, customer, and product claims compliant with internal social-media and confidentiality rules.

## Output document

Return a Markdown document titled `LinkedIn Profile Action Plan`. Include these sections:

- **Goal and Audience:** target audience, desired opportunities, and positioning hypothesis
- **Current Profile Diagnosis:** what works, what is unclear, and what is missing
- **Searchability Actions:** keywords, headline improvements, skills, location, certifications, and repeated terms
- **Section-by-Section Recommendations:** photo/banner direction, headline, About, Featured, Experience, Skills, Recommendations, Activity
- **Draft Copy:** improved headline options, About section draft, experience bullet examples, and Featured section suggestions
- **Content and Outreach Plan:** 15-minute daily routine, weekly post ideas, commenting strategy, connection request examples, and follow-up examples
- **Priority Roadmap:** first 7 days, next 30 days, and optional 60-day plan
- **Guardrails:** claims to avoid, confidential details to remove, and facts to verify before publishing

If the PDF is unavailable and the user is not creating a new profile, provide only the PDF export steps and offer a lightweight starter checklist.

## Gotchas

- Do not ask for LinkedIn credentials or take over the user's account.
- Do not scrape, automate, or mass-message LinkedIn contacts.
- Do not invent metrics, titles, certifications, customer names, project details, publications, awards, or endorsements.
- Do not expose confidential customers, pipeline, deal details, internal roadmaps, screenshots, or non-public product claims.
- Do not make the profile read like a resume only. LinkedIn should be searchable, human, proof-backed, and audience-led.
- Do not over-optimize for recruiters if the user's goal is customer trust or thought leadership; tune the profile to the stated audience.
- Do not overuse company jargon, product acronyms, or internal team names unless the intended audience searches for them.
- Do not recommend engagement bait, generic inspiration posts, or pitch-first outreach.

## Examples

- "Review my LinkedIn profile and tell me what to improve."
- "I don't have a LinkedIn profile yet. Help me create one."
- "Make my LinkedIn easier for retail CIOs to find."
- "Improve my headline and About section for Salesforce solution engineering."
- "Create a 30-day LinkedIn content and outreach plan."
- "Help me build a thought-leadership cadence as a Salesforce SE in [industry]."

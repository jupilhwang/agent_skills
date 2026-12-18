# Demo Best Practices & Anti-Patterns

Field-tested practices for building and delivering effective Salesforce demos, with common pitfalls to avoid.

---

## The Golden Rules

### 1. Lead with the Problem, Not the Product
**Why**: Customers don't care about Salesforce features - they care about solving their problems.

✅ **Good**: "You mentioned agents spend 10 minutes per call searching for information. Let me show how we reduce that to 30 seconds..."

❌ **Bad**: "Let me show you Service Cloud. It has cases, knowledge, omnichannel..."

### 2. Wow Moment in First 2-5 Minutes
**Why**: You lose attention if you don't grab it early. The first impression sets the tone.

✅ **Good**: Open with the most impressive feature that solves their biggest pain

❌ **Bad**: Spend 5 minutes on setup, navigation, or explaining the interface

### 3. Simple & Visual Beats Complex & Technical
**Why**: Demo is about creating desire, not proving technical capability. Complexity creates confusion.

✅ **Good**: Click here → Magic happens → See the result

❌ **Bad**: Let me explain the 7-step process, the data model, the integration architecture...

---

## Pre-Demo Preparation

### Data Preparation (Critical)

**DO**:
✅ Use realistic demo data that tells a story
✅ Use professional demo names ("Acme Corporation", "Sarah Johnson")
✅ Have variety in your data (different statuses, types, dates)
✅ Pre-load all data - NEVER import live during demo
✅ Test all workflows with your demo data 3+ times
✅ Have a data reset process documented

**DON'T**:
❌ Use "Test Account 1", "Test Test", "asdf" as data
❌ Use admin@test.com or similar test usernames
❌ Leave old test data from previous demos
❌ Use real customer data (privacy, security)
❌ Have empty lists or "no results found" scenarios
❌ Use dates from years ago (looks stale)

### Environment Setup

**DO**:
✅ Use a dedicated demo org (not a dev org with clutter)
✅ Organize browser tabs/bookmarks logically
✅ Close unnecessary tabs before demo starts
✅ Have backup plan if network fails (offline screenshots? backup org?)
✅ Test screen sharing and audio before customer joins
✅ Mute Slack, email notifications, calendar alerts
✅ Have water nearby (you'll be talking a lot)

**DON'T**:
❌ Demo in production org with real customer data
❌ Have 30 tabs open - shows disorganization
❌ Forget to mute notifications (embarrassing)
❌ Assume the network will work perfectly
❌ Wing it with no practice

### Content Preparation

**DO**:
✅ Map customer pain points to specific demo moments
✅ Document talking points for each section
✅ Practice the demo 3+ times minimum
✅ Time yourself - stay within 90% of target time
✅ Prepare answers to likely objections
✅ Have clear CTA and next steps ready

**DON'T**:
❌ Memorize a rigid script (sounds robotic)
❌ Go into demo cold with no practice
❌ Plan to "figure it out as you go"
❌ Forget what the ending/CTA will be

---

## During the Demo

### Opening (First 2 Minutes)

**DO**:
✅ Start with their problem statement
✅ Preview what you'll show and why
✅ Set time expectations
✅ Jump to the wow moment quickly

**DON'T**:
❌ Start with "About Salesforce..." or company overview
❌ Spend time on Setup, navigation, or admin screens
❌ Apologize for anything ("This usually works...")
❌ Ask "Can everyone see my screen?" - have someone confirm before starting

### Navigation & Flow

**DO**:
✅ Use Lightning (looks modern)
✅ Navigate smoothly between areas
✅ Explain where you are when switching contexts
✅ Use App Launcher or navigation if it helps tell the story
✅ Zoom browser to 110-125% for readability

**DON'T**:
❌ Get lost in Setup or admin areas
❌ Switch contexts without explaining why
❌ Use Classic (looks dated)
❌ Have tiny text that's hard to read
❌ Navigate through multiple tabs and get confused

### Explaining Features

**DO**:
✅ Connect feature to business value
✅ Use customer's terminology
✅ Show the outcome, not the configuration
✅ Use analogies if helpful ("Think of this like...")
✅ Pause for questions at natural break points

**DON'T**:
❌ Use Salesforce jargon without explanation (DML, SOQL, LWC, FLS)
❌ Show how to configure unless explicitly asked
❌ Go deep on features they didn't ask about
❌ Talk too fast or ramble
❌ Forget to breathe and pause

### Handling Objections

**DO**:
✅ Acknowledge the concern
✅ Answer confidently
✅ Offer to dive deeper later if needed
✅ Turn objection into opportunity ("Great question...")

**DON'T**:
❌ Get defensive
❌ Say "I don't know" (say "Let me find out and follow up")
❌ Make up answers
❌ Get derailed from the main story

### Technical Issues

**IF something breaks**:
✅ Stay calm - "Let me try an alternative approach"
✅ Have a backup plan (move to different section)
✅ Use offline screenshots as last resort
✅ Acknowledge issue briefly but don't dwell

**DON'T**:
❌ Panic or apologize profusely
❌ Try to debug live
❌ Say "This has never happened before"
❌ Spend 5 minutes trying to fix it

### Closing

**DO**:
✅ Summarize what you showed
✅ Tie back to their pain points
✅ State clear next steps
✅ Ask for the business (meeting, POC, etc.)
✅ Leave time for Q&A

**DON'T**:
❌ End abruptly with "Any questions?"
❌ Forget to ask for next steps
❌ Rush through the close because you ran over time
❌ Fail to recap the value

---

## Architecture Best Practices

### Complexity Guidelines

**Simple (15-30min demos)**:
- 1-2 clouds maximum
- Linear flow (A → B → C)
- Pre-loaded data
- 3-5 key moments
- No custom code shown
- Minimal data model discussion

**Moderate (30-60min demos)**:
- 2-3 clouds
- 1-2 integration points
- Light automation visible (Flow)
- 5-7 key moments
- Data model explained simply
- Can show one Einstein feature

**Advanced (60min+ or POC-style)**:
- 2-3 clouds
- Multiple integrations
- Custom code (pre-built)
- 7-10 key moments
- Deep data model
- Multiple Einstein features

### Integration Demo Patterns

**DO**:
✅ Show the result of integration, not the mechanics
✅ Say "Data from [System] flows in real-time, and here it is..."
✅ Use mock/pre-loaded data that represents the integration
✅ Explain integration conceptually with simple diagram if needed

**DON'T**:
❌ Show live API calls (slow, can fail)
❌ Dive into middleware, ETL, or data mapping
❌ Show error handling or retry logic
❌ Explain authentication flows

### Data Model Demos

**DO**:
✅ Show only objects/fields relevant to the story
✅ Use schema builder or ERD if it helps (briefly)
✅ Explain relationships in business terms ("Account has Contacts")
✅ Keep it simple - 3-5 objects max

**DON'T**:
❌ Show every object in the org
❌ Explain junction objects unless necessary
❌ Go deep into field-level security
❌ Show all the custom fields on an object

---

## Common Anti-Patterns (What NOT to Do)

### ❌ The "Let Me Show You Everything" Anti-Pattern
**What it is**: Trying to demo every feature and cloud
**Why it fails**: Overwhelms customer, no clear message, runs over time
**Fix**: Pick 2-4 products max that solve THEIR problems

### ❌ The "Starting with Setup" Anti-Pattern
**What it is**: Opening with Setup menu, showing configuration
**Why it fails**: Boring, not visual, focuses on "how to build" not "what it does"
**Fix**: Start with end-user experience, show outcomes not configuration

### ❌ The "Live Data Import" Anti-Pattern
**What it is**: Importing data, running ETL, or showing integration live
**Why it fails**: Slow, can fail, boring to watch loading screens
**Fix**: Pre-load all data, show the result

### ❌ The "Wing It" Anti-Pattern
**What it is**: No practice, making it up as you go
**Why it fails**: Lack of confidence shows, you get lost, go over time
**Fix**: Practice minimum 3 times, know your beats

### ❌ The "Feature Dump" Anti-Pattern
**What it is**: "And this does X, and this does Y, and this does Z..."
**Why it fails**: No story, no context, customer's eyes glaze over
**Fix**: Every feature must connect to a business outcome

### ❌ The "Admin Experience" Anti-Pattern
**What it is**: Demoing as admin user, showing admin screens
**Why it fails**: Not representative of end-user experience
**Fix**: Demo as end-user persona, show what they see

### ❌ The "Apology Tour" Anti-Pattern
**What it is**: "This usually works...", "Sorry about...", "Let me try again..."
**Why it fails**: Erodes confidence, makes you look unprepared
**Fix**: Practice so things work, have backup plan, stay confident

### ❌ The "Death by Dashboard" Anti-Pattern
**What it is**: Showing 10 different dashboards with 50 charts
**Why it fails**: Too much data, no clear insight, overwhelming
**Fix**: Show 1-2 dashboards with clear story, highlight specific insights

### ❌ The "Technical Tangent" Anti-Pattern
**What it is**: Diving into governor limits, API versions, technical architecture unprompted
**Why it fails**: Loses business audience, derails from story
**Fix**: Answer technical questions when asked, but don't lead with it for business audience

### ❌ The "Product Tour" Anti-Pattern
**What it is**: "Over here is cases, over here is knowledge, this button does..."
**Why it fails**: No story, just navigation tour
**Fix**: Follow a user persona through a scenario

---

## Time Management

### The 90% Rule
**Practice to finish in 90% of allotted time**
- If you have 30min, practice to 27min
- Leaves buffer for questions, technical issues, tangents
- Better to be slightly under than way over

### Time Blocking
**For 30min demo**:
- Opening: 2min
- Problem Statement: 3min
- Demo Part 1: 7-8min
- Demo Part 2: 7-8min
- Demo Part 3: 5min
- Summary & Next Steps: 3min
- Buffer: 2-3min

**For 15min demo**:
- Opening: 1-2min
- Problem Statement: 2min
- Demo (3 key moments): 9-10min
- Close: 2min

**For 60min demo**:
- Opening: 3min
- Discovery: 5min
- Demo: 40min (break into sections)
- Q&A: 10min
- Close: 2min

### When You're Running Over
**DO**:
✅ Acknowledge it: "I want to respect your time..."
✅ Offer to skip ahead: "Let me jump to the final section..."
✅ Offer to continue another time: "Can we schedule 15 more minutes to cover...?"

**DON'T**:
❌ Rush through the most important part
❌ Ignore it and keep going over
❌ Skip the close and next steps

---

## Audience-Specific Best Practices

### C-Suite (CEO, COO, CFO)

**DO**:
✅ Lead with business outcomes and ROI
✅ Use metrics and numbers
✅ Show dashboards and summaries
✅ Keep it simple and high-level
✅ Be prepared to skip details

**DON'T**:
❌ Show configuration or how-to-build
❌ Use technical jargon
❌ Get into feature details
❌ Go over time (they're busy)

### VPs / Directors

**DO**:
✅ Show team productivity gains
✅ Demonstrate workflow improvements
✅ Include some process detail
✅ Show reports and metrics
✅ Connect to their KPIs

**DON'T**:
❌ Get too technical
❌ Ignore the business context
❌ Show only UI, no process

### Managers / End Users

**DO**:
✅ Show the day-to-day experience
✅ Demonstrate ease of use
✅ Show mobile if relevant
✅ Emphasize time savings
✅ Walk through complete workflows

**DON'T**:
❌ Focus only on admin views
❌ Ignore their actual workflow
❌ Show features they won't use

### Technical (Architects, Developers)

**DO**:
✅ Show platform capabilities
✅ Demonstrate APIs and integration patterns
✅ Show custom code (pre-built)
✅ Discuss data model and relationships
✅ Cover scalability and security

**DON'T**:
❌ Dumb it down too much
❌ Avoid technical topics
❌ Gloss over "how it works"

---

## Practice & Rehearsal

### How to Practice

**Run-Through 1**: Focus on flow and story
- Don't worry about perfection
- Make sure logical flow makes sense
- Note where you get stuck

**Run-Through 2**: Focus on timing
- Time each section
- Identify areas that run long
- Cut or speed up as needed

**Run-Through 3**: Focus on polish
- Practice talking points
- Smooth transitions
- Build confidence

**Run-Through 4+ (if possible)**: Practice with colleague
- Get feedback
- Test objection responses
- Validate that message lands

### What to Practice

✅ Transitions between sections
✅ Handling clicks and navigation smoothly
✅ Talking points for each key moment
✅ Opening and closing
✅ Timing for each section
✅ Backup plans if something breaks

### Peer Review

If possible, practice with a colleague before customer demo:
- They can role-play as customer
- They'll catch things you miss
- They can provide feedback on clarity
- Builds confidence

---

## Post-Demo Best Practices

### Immediate Follow-Up (Within 24 Hours)

**DO**:
✅ Send thank-you email with summary
✅ Include links/resources promised
✅ Restate next steps with dates
✅ Address any unanswered questions

**DON'T**:
❌ Wait days to follow up
❌ Send generic template email
❌ Forget action items discussed

### Internal Debrief

**DO**:
✅ Note what worked well
✅ Note what didn't work
✅ Identify areas for improvement
✅ Update demo org if needed
✅ Share learnings with team

**DON'T**:
❌ Skip the reflection
❌ Repeat the same mistakes
❌ Fail to update demo data/org

---

## Quick Reference: Pre-Demo Checklist

### Technical Setup
- [ ] Demo org clean and tested
- [ ] All demo data loaded and realistic
- [ ] Browser tabs organized
- [ ] Notifications muted (Slack, email, calendar)
- [ ] Screen sharing and audio tested
- [ ] Internet connection stable
- [ ] Backup plan ready

### Content Prep
- [ ] Practiced demo 3+ times
- [ ] Talking points documented
- [ ] Timing validated (90% of target)
- [ ] Customer pain points mapped to demo moments
- [ ] Objection responses prepared
- [ ] Next steps and CTA clear

### Environment
- [ ] Quiet location
- [ ] Good lighting (if camera on)
- [ ] Water nearby
- [ ] Calendar blocked (no interruptions)

### Data
- [ ] Realistic demo data (not "Test Account 1")
- [ ] No test/admin usernames visible
- [ ] Demo data tells a story
- [ ] No old/stale data from previous demos
- [ ] All workflows tested with demo data

---

## Remember

**The goal of a demo is to create desire, not to prove every capability.**

- Simple & impressive beats complex & comprehensive
- Business outcomes beat technical features
- Practiced beats improvised
- Customer's problem beats your product tour
- One clear message beats many scattered points

**When in doubt**: Simplify, practice, focus on their problem.

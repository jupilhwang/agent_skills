# SE Leadership Frameworks

Supporting frameworks for SE leadership coaching. Each section has its own diagnostic questions and anti-patterns.

## Contents

- [Values-first leadership](#values-first-leadership)
- [Missionaries, not mercenaries](#missionaries-not-mercenaries)
- [Intent-based leadership](#intent-based-leadership)
- [Principles-based management](#principles-based-management)
- [Radical Candor in coaching](#radical-candor-in-coaching)
- [Strategy kernel for SE teams](#strategy-kernel-for-se-teams)
- [Defining the problem before solving it](#defining-the-problem-before-solving-it)
- [Working Backwards from the customer outcome](#working-backwards-from-the-customer-outcome)

## Values-first leadership

Drawn from Marc Benioff and Monica Langley's *Trailblazer* (2019). Use this section when the leadership question is *what kind of leader the user is becoming*, not just what tactics to apply. The Trusted Advisor section above tells you how to behave under pressure with a customer; this section tells you how to operate when the right call and the convenient call diverge inside your own org.

The point is not motivational language. It is three concrete moves a values-first SE leader makes that other leaders skip.

### Lead with trust as a committed behaviour, not a slogan

Trust is the easiest word to put on a slide and the hardest to behave by. Values-first leadership treats trust as a sequence of commitments that occasionally cost something:

- Tell the harder truth first. When a deal is going to slip, an SE is going to leave, a hire was wrong, or a previous decision was a mistake — name it before someone else does. Leaders who are trusted by their teams say bad news upstream early; leaders who are not, do not.
- Defend the absent. When an SE who is not in the room is being criticised, raise the steel-manned version of their case before agreeing or disagreeing. Teams notice both directions.
- Keep the meeting commitments small enough to actually keep. A leader who reliably delivers on twelve small commitments builds more trust than one who promises three big ones and lands two.

### Beginner's mind

The fastest-eroding skill in SE leadership is judgment, and judgment depends on continuous input. The leader who stops learning starts coaching from memory — and memory ages out faster than the customer environment does.

- Spend at least one block of time per quarter on something you are visibly bad at. New industry, new product, a customer environment you do not know, a domain you have always punted to a specialist.
- Run at least one customer call per quarter where you are not the senior voice. Watch a stronger SE work the room. Take notes. Debrief together afterwards.
- When you find yourself confidently explaining how the job *was* in your previous role or company, treat that as a warning sign — the team is hearing it as how the job *is*, and they will diverge from reality on your authority.

### Values-first decision under conflict

The test of a values-first leader is the meeting where the right call and the expedient call diverge. Most leaders in those meetings either stay silent and tell themselves they will fix it later (they will not), or speak up but in language designed to be deniable (the team notices).

- Name the divergence out loud. "The expedient move is X. The move that fits what we said we believe is Y. I think we should do Y, and here is the cost." This is the move every team remembers their leader for.
- If you cannot do Y for resourcing or commercial reasons, say so explicitly: "We cannot afford Y this quarter. We will do X. Here is when we revisit." That is honest. Pretending Y did not exist is not.
- Distinguish *values* from *preferences*. Values are commitments that cost you something. Preferences are options you would have chosen anyway. Calling a preference a value cheapens both.

### Anti-patterns

- **Values theatre.** Slogans on Slack, posters in the office, no behavioural commitments behind them. Teams read this faster than leaders think.
- **Selective principle.** Invoking values when they are convenient and quietly setting them aside when they are not. Erodes trust faster than openly choosing the expedient call would.
- **Punishing the messenger.** A leader who says they want truth-telling and then visibly costs the truth-teller something has trained the team out of telling the truth.
- **Confusing tone for substance.** Speaking gently while making the wrong call is not values-first leadership. It is a polite version of the same call.

This section is the foundation under the Six Habits below — habits land differently when the leader has demonstrated the values that make them coachable.

## Missionaries, not mercenaries

Drawn from Marty Cagan's *Inspired* (2017) and *Empowered* (2020). Use this section when diagnosing why an SE team executes well on tickets but does not own outcomes — the team is being managed as a feature factory, not as a product team.

The distinction is concrete:

- **Mercenary SEs** are told what to demo, build the asset, hand it back, and wait for the next ask. Quality is measured by hours and completeness. The team is a service desk for the AE.
- **Missionary SEs** are given the customer problem and the success criteria, then own the *how*. They argue with the AE about scope when the scope is wrong. They walk away from a demo when discovery has not happened. Quality is measured by outcome.

You cannot have missionary SEs while running the team like a feature factory. The two patterns exclude each other.

### Diagnostic questions

- When an SE pushes back on an AE's demo brief, do I back the SE or the AE by default?
- Do my SEs know the customer's business outcome, or only the asset list?
- When a deal is lost, can the SE name what they would change in their own approach? Or do they describe the loss as something the AE or the customer did?
- Have I named the *problem* the team is solving this quarter, or just the *deals* they are working?

### What to give the team

- The customer-owned problem statement and the named success criteria.
- The constraints that are real (timeline, ICP, technical reality) and the constraints that are negotiable.
- Permission to walk away from work that does not fit the success criteria — and visible cover when they do.

### What to stop giving the team

- Demo briefs that read as feature lists with no outcome attached.
- Deadlines without the *why* behind them.
- Coverage decisions made in the leader's head and announced as fait accompli.

### Anti-patterns

- **Heroic mercenary.** A senior SE who keeps the team afloat by absorbing every hard deal. Looks like talent; functions like a single point of failure. Promote them or coach them out of it; do not preserve the dependency.
- **Activity theatre.** "We did 47 demos this quarter" is a mercenary metric. The missionary version is "we changed three of these 47 outcomes." If the team cannot tell that second story, they are not a product team yet.
- **Borrowed conviction.** SEs quote the leader's view of the customer instead of forming their own. Read this as an early warning that the team is operating on instructions, not on judgment.

## Intent-based leadership

Drawn from L. David Marquet's *Turn the Ship Around!* (2013). Use this section when the leader is the bottleneck — every decision routes through them, the team waits, deals slow down, and the leader feels productive but exhausted. The fix is to push authority *to* the information, not pull information *to* the authority.

### The "I intend to" pattern

Replace the asks-permission default ("can I take this deal?", "should I do X?") with an intent statement: *"I intend to take the deal, here is the proof, the risks, and what I need from you."*

The leader's job becomes:

- Refuse intent statements that are missing reasoning, evidence, or risk awareness — but coach them up, not shut them down.
- Approve intent statements that are sound, even when the leader would have made a slightly different call. Different calls are how the team learns judgment.
- Reserve override for the small number of decisions where the cost of being wrong is genuinely irreversible.

### Diagnostic questions

- How many decisions this week needed me, and how many of those would have been fine without me?
- Do my SEs frame asks as "what should I do?" or as "I intend to do X"? If only the former, they have not been given authority — they have been given dependency.
- Have I named which decisions are *mine*, which are *the SE's*, and which are *ours together*? Or do they all default to mine?

### Anti-patterns

- **Empowerment theatre.** Saying "you decide" but punishing decisions that diverge from the leader's preference. Trains the team to ask in advance until the leader stops complaining about being a bottleneck.
- **Authority without competence.** Pushing decision rights down before SEs have the technical and customer knowledge to use them well. The fix is competence-building (Beginner's mind, see *Values-first leadership* above), not pulling authority back.
- **Authority without clarity.** Giving the team latitude with no shared sense of what success looks like. They make confident, divergent calls and then blame each other when outcomes vary.

## Principles-based management

Drawn from Ray Dalio's *Principles* (2017). Use this section when an SE leader is managing senior, opinionated, and technically deep individuals — the kind who can out-explain the leader on most product questions. Telling them precisely what to do is the least effective option. Leading them through stated principles is the most.

### Why principles work for SE teams

A principle is a high-level rule that lets a smart person make a decision the leader would have made — *and explain it back to the leader in their own words*. Principles trade short-term optimisation (the leader's call would have been slightly better today) for long-term compounding (the team makes ten of those calls without the leader, and learns from them).

Principles for SE teams tend to be small in number, durable, and load-bearing. Examples that have travelled:

- *We earn the next step at every customer interaction.* Operationalises Habit 5; rejects the demo that ends in a polite vacuum.
- *No demo without a confirmed buyer-owned problem statement.* Operationalises Habit 1; gives the SE a principled basis to push back on an AE who wants to skip discovery.
- *Bad news goes upstream first.* Operationalises Trusted Advisor; rejects the deal review where the leader hears bad news from a peer instead of from the team.
- *Diversity of approach is a coverage asset.* Rejects clone hiring and clone coaching.

### Diagnostic questions

- What are the three to five principles my team operates by? Could each SE recite them in their own words?
- When a principle and a deal collide, who wins? If the deal always wins, the principles are not yet load-bearing.
- Is there a principle the team uses well that I have never written down? Write it down — that is how it survives the next hire.

### Anti-patterns

- **Principle inflation.** Twenty principles is no principles. Rule of thumb: if you cannot remember them all on a coffee walk, the team certainly cannot.
- **Principles as wallpaper.** Stated, never applied. Worse than no principles, because the team learns the leader does not mean what is written.
- **Borrowed principles.** Lifting a principle wholesale from a book or another company without converting it to the team's own work. It does not stick because nobody fought for it.

## Radical Candor in coaching

Drawn from Kim Scott's *Radical Candor* (2017). Use this section to upgrade coaching feedback that is technically correct but emotionally inert (or worse, technically inert and emotionally hot). Pair with the Six Habits below — Six Habits names the *what*, Radical Candor calibrates the *how*.

The two axes are *care personally* and *challenge directly*. Most underperforming SE coaching falls into one of three failure quadrants:

- **Ruinous empathy** — care, no challenge. The SE leaves the one-on-one feeling supported and learning nothing. Builds short-term morale, kills long-term performance.
- **Obnoxious aggression** — challenge, no care. The SE leaves the one-on-one defensive and learning nothing. Common in leaders who have reframed their own bluntness as "high standards."
- **Manipulative insincerity** — neither care nor challenge. Vague nodding, soft language, no real signal. Often defaults to written feedback or HR-mediated channels because the live conversation is too uncomfortable.

The fourth quadrant — *radical candor* — is challenge plus care, delivered in real time and in person where possible.

### Operating moves

- Solicit candour before giving it. Ask "what is the most useful thing I am not yet saying?" before delivering your own message. The team's willingness to hear is downstream of your willingness to listen.
- Praise specifically, in public; criticise specifically, in private. Generic praise ("great job!") is read as either ruinous empathy or insincerity.
- Name the impact, not the personality trait. "Habit 3 slipped — when the customer interrupted, you let the demo direction shift" is coachable. "You are too passive" is character assassination.
- Make criticism cheap to receive. Frame it as data the SE can do something with, not a verdict on who they are.

### Anti-patterns

- **Care personally, said only on slack.** Real care is visible in the live moment, not in retroactive reassurance after a hard conversation. The SE remembers the live moment.
- **Challenge directly, only when stressed.** Coaching that only happens when the leader is tired or angry teaches the team that direct feedback is a punishment, not a tool.
- **Borrowed Radical Candor.** Citing the framework instead of practising it. The SE notices.

## Strategy kernel for SE teams

Drawn from Richard Rumelt's *Good Strategy / Bad Strategy* (2011). Use this section when an SE leader is asked to write or defend a strategy — for the team, the territory, or the year — and what comes back reads as "do more of the same, harder." That is not strategy; that is fluff dressed as commitment.

A strategy has three parts (Rumelt calls this the *kernel*):

1. **Diagnosis.** What is actually going on? Name the situation in a way that is sharp enough to be wrong. "Our SEs are stretched" is not a diagnosis; "three SEs are absorbing 70% of strategic deals because of historical AE relationships, leaving five SEs underused on lower-value coverage" is.
2. **Guiding policy.** The chosen approach to the diagnosis. Not a list of values; a chosen *direction*, with the alternatives explicitly excluded. "We will rebalance coverage by deal complexity, not by AE preference" is a guiding policy. "We will deliver world-class customer outcomes" is not.
3. **Coherent actions.** A small set of moves that mutually reinforce — and that visibly contradict the previous status quo. If the actions could have been written without the diagnosis, the strategy is decorative.

### Bad-strategy tells

Rumelt names four. They appear constantly in SE-team strategy documents:

- **Fluff.** Abstract nouns stacked end to end ("excellence-driven, customer-centric, scalable"). Translate it into a sentence a six-year-old could understand. If you cannot, it is fluff.
- **Failure to face the challenge.** No diagnosis at all. The document jumps straight to vision and goals, leaving the reader unsure what problem is being solved.
- **Mistaking goals for strategy.** "Hit 110% of plan" is a goal. *How* you will do it differently from last year is the strategy.
- **Bad strategic objectives.** Objectives that do not flow from the diagnosis. Often look like a wish-list dressed as priorities.

### Diagnostic questions

- Could I write our strategy on one page, with the diagnosis, the guiding policy, and three to five coherent actions, and have the team disagree with parts of it? If they cannot disagree, it is not specific enough to be a strategy.
- What are we *not* going to do this year, on purpose, because the strategy excludes it? If the answer is "everything is a priority", we have no strategy.
- What is the chain of advantage we are compounding — the move that, once it works, makes the next move easier? Strategy without compounding is just a to-do list.

### Anti-patterns

- **Strategy theatre.** A long deck full of numbers and graphs, no diagnosis, no guiding policy. Looks like work; produces nothing.
- **Vision-as-strategy.** Inspirational statements ("we will be the most trusted partner") substituted for a chosen direction. Treats aspiration as if it were a plan.
- **Activity-as-strategy.** A list of initiatives with no shared logic. Each item may be defensible; together they do not compound.

## Defining the problem before solving it

Drawn from Don Gause and Gerald Weinberg's *Are Your Lights On?* (1990). Use this micro-section when an SE leader (or an SE) is being pulled into building before the problem is named — a frequent failure mode in PoCs, demo refactors, and customer escalations.

Three checks before any "let's just build it" instinct:

- **Whose problem is it really?** The person asking is often not the person feeling the pain. Trace the pain to the actual sufferer; build for them.
- **What would happen if we did nothing?** If the answer is "nothing," there is no problem yet. If the answer is "the buyer goes to procurement on Friday," the problem is now and the constraints just got smaller.
- **What problem are we trading this one for?** Every solution creates the next problem. If the leader cannot name the next problem, the analysis is incomplete.

For deeper discovery work, hand off to [`discovery-draper`](../../discovery-draper/SKILL.md). For an adversarial pressure check on a forming plan, hand off to [`red-team-review`](../../red-team-review/SKILL.md).

## Working Backwards from the customer outcome

Drawn from Bill Carr and Colin Bryar's *Working Backwards* (2021). Use this section when an SE leader is shaping a multi-quarter team initiative — territory rebuild, vertical bet, capability investment — and wants the work to compound rather than dissipate.

### The PR/FAQ discipline, scaled to SE teams

A one-page PR/FAQ written *before* the work starts forces the leader to commit, on paper, to:

- The customer outcome that will exist when the work is done — written as if the work has already shipped.
- The two or three named risks that would make the work fail.
- The five hardest questions a sceptical exec would ask, with honest answers.

If the PR/FAQ cannot be written, the work is not shaped enough to start. For the deeper PR/FAQ pattern as a customer-facing artefact, see [`pitch-advisor`](../../pitch-advisor/SKILL.md).

### Two-Pizza Teams and single-threaded leadership

The Amazon move that travels best to SE teams: every important customer outcome has a *single named owner*, with a small team scoped to that outcome. Diffusion of ownership is the default failure mode in matrixed SE orgs — ten people are loosely responsible, no one is accountable, and the work creeps for quarters.

Apply it concretely:

- For each strategic deal cluster (top 5–10 of the quarter), name a single SE owner, even if multiple SEs are working it. The owner runs the cadence, owns the readback, and gets the credit or the lesson.
- For each capability investment (e.g. a new vertical demo, a new integration scenario), name a single owner. Ownership-by-committee is what the rest of the team will quietly file the request to.

### Bar Raiser, ported

Amazon's hiring move: every loop has one interviewer who is *not* on the hiring team and whose only job is to hold the bar. Translated to SE hiring: the hardest interviewer in the loop is not the hiring manager; it is a peer who has no incentive to fill the seat.

This is the most direct fix for clone hiring (see *Rule 1 — Talent* above). The hiring manager is biased toward speed; the bar raiser is biased toward standard.

### Anti-patterns

- **PR/FAQ as a deck.** If the PR/FAQ is treated as a slide-deck input rather than a written artefact people read silently, the discipline is lost.
- **Single-threaded ownership without authority.** Naming an owner without giving them the cadence, the budget, and the right to say no creates a scapegoat, not an owner.
- **Bar raiser as veto theatre.** A bar raiser who never says no is decorative. A bar raiser who says no without a written rationale is unmanageable. Both fail the same way — the bar drifts.

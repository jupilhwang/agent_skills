---
name: self-improving-agent
description: "Guides building agents that learn from mistakes: error pattern detection and classification, short- and long-term memory systems, behavior adaptation from corrections and preferences, quality metrics, explicit and implicit feedback loops, hallucination and confidence checks, reflexion, and auto-consolidation. Use when designing persistent learning, memory blocks, or feedback loops and quality metrics for AI agents."
---

# Self-Improving Agent

Patterns for building AI agents that learn from corrections, track error patterns, and improve over time.

## Contents

- When to Use / When NOT to Use — scope
- Core Architecture — overall learning-loop design
- Error Pattern Detection — classification schema, categories, pattern storage
- Memory Systems — session memory, long-term memory, retrieval strategy
- Behavior Adaptation — learning from corrections, preference extraction
- Quality Metrics — task success tracking, improvement signals
- Feedback Loops — explicit and implicit feedback
- Anti-Patterns — hallucination detection, confidence calibration
- Implementation: Memory Block Schemas — error-patterns and user-preferences blocks
- Session Start Checklist (One-Call Recall) and Common Mistakes — startup routine and pitfalls
- Compound Learning Flywheel, Reflexion Self-Critique, Auto-Consolidation — advanced loops

## When to Use

- Building an agent that should learn from its mistakes
- Designing memory systems for persistent agent learning
- Implementing error pattern detection and classification
- Setting up feedback loops (explicit and implicit)
- Tracking agent quality metrics and success rates
- Extracting user preferences from corrections
- Building knowledge management for agent capabilities

## When NOT to Use

- Model fine-tuning or RLHF (use ML engineering practices)
- One-shot LLM calls with no session continuity
- Traditional software debugging (use systematic-debugging)
- Prompt optimization without agent memory (use prompt-engineering)

## Core Architecture

```
[Agent Action] → [Outcome] → [Feedback Signal]
       ↓                            ↓
  [Memory Store] ←── [Pattern Classifier]
       ↓
  [Retrieval] → [Context Augmentation] → [Next Action]
```

The self-improvement loop:
1. Agent performs a task
2. Outcome is observed (success, failure, correction)
3. Feedback is classified and stored as a pattern
4. Before next action, relevant patterns are retrieved
5. Retrieved patterns augment the agent's context

## Error Pattern Detection

### Classification Schema

```json
{
  "name": "ErrorPattern_250321_1430_wrong-file-path",
  "entityType": "ErrorPattern",
  "observations": [
    "Trigger: When constructing file paths for nested modules",
    "Mistake: Used forward slash separator on Windows, breaking path resolution",
    "RootCause: Assumed Unix-style paths without checking os.sep",
    "Frequency: 3 occurrences in last 5 sessions",
    "Rule: Always use path.join() or pathlib.Path, never string concatenation for paths",
    "Project: file-processor"
  ]
}
```

### Error Categories

| Category | Description | Example |
|----------|-------------|---------|
| **Assumption** | Incorrect assumption about system/data | Assumed API returns array, got object |
| **Convention** | Violated project coding convention | Used camelCase in snake_case project |
| **Logic** | Incorrect reasoning or algorithm | Off-by-one error in pagination |
| **Context** | Missed relevant context or history | Reimplemented existing utility function |
| **Overcomplexity** | Overengineered simple requirement | Built abstract factory for single use case |
| **Regression** | Reintroduced a previously fixed issue | Same null check mistake after correction |

### Pattern Storage

```python
class ErrorPattern:
    name: str              # Unique ID: ErrorPattern_YYMMDD_HHmm_description
    trigger: str           # When does this mistake occur?
    mistake: str           # What went wrong?
    root_cause: str        # Why did it go wrong?
    rule: str              # Concrete prevention rule
    frequency: int         # How many times has this occurred?
    last_seen: datetime    # Most recent occurrence
    project: str           # Project scope or "global"
    severity: str          # critical, high, medium, low
    importance: float      # 0.0-1.0, affects retention priority (default 0.5)
    decay_score: float     # Computed: importance × recency × frequency — determines archive threshold
    tags: list[str]        # Categorization tags: ["error-pattern", "convention", etc.]

    def to_retrieval_context(self) -> str:
        return f"⚠️ KNOWN PATTERN: When {self.trigger}, do NOT {self.mistake}. Instead: {self.rule}"
```

**Storing with the `remem` CLI:**
```bash
remem memory set --label "ErrorPattern_YYMMDDHHmm_<description>" \
  --content "Trigger: <when>\nMistake: <what>\nRule: <prevention>" \
  --importance 0.7 --tags '["error-pattern"]'
```

## Memory Systems

### Session Memory (Short-Term)

Active within a single conversation:

```python
class SessionMemory:
    decisions: list[str]       # Decisions made and rationale
    corrections: list[dict]    # User corrections this session
    file_context: dict         # Files read/modified
    assumptions: list[str]     # Stated assumptions

    def get_relevant_context(self, task: str) -> str:
        """Retrieve session context relevant to current task."""
        relevant = []
        for correction in self.corrections:
            if is_relevant(correction, task):
                relevant.append(f"Earlier correction: {correction['rule']}")
        return "\n".join(relevant)
```

### Long-Term Memory (Persistent)

Survives across sessions using memory blocks or knowledge graphs:

```python
# Memory block schema
MEMORY_BLOCKS = {
    "error-patterns": {
        "description": "Known error patterns and prevention rules",
        "format": "YAML list of ErrorPattern objects",
        "retrieval": "Search by trigger keywords before each task",
    },
    "user-preferences": {
        "description": "Extracted preferences from corrections",
        "format": "Key-value pairs: preference → value",
        "retrieval": "Load at session start",
    },
    "project-conventions": {
        "description": "Project-specific coding patterns",
        "format": "Categorized rules with examples",
        "retrieval": "Load when working on matching project",
    },
}
```

### Memory Retrieval Strategy

```
Session Start (one-call recall):
  remem memory recall --trigger session_start --project "<auto>"
  → Returns a structured pack: snapshots, error patterns, preferences, reflexions, PDCA state.
  → Use targeted remem search / remem memory search only when debugging or the recall pack is insufficient.

Before Each Task:
  - remem memory search --query "<task keywords>" --tags '["error-pattern"]' --decay-aware
  - Check session corrections for related patterns

After Each Correction:
  - Immediately: remem memory set --label "ErrorPattern_..." --content "..." --importance 0.7 --tags '["error-pattern"]'
  - Update frequency if pattern already exists
```

## Behavior Adaptation

### Learning from Corrections

When a user corrects the agent:

```python
def process_correction(original_action: str, correction: str, context: dict):
    # 1. Classify the error
    category = classify_error(original_action, correction)

    # 2. Extract the rule
    rule = extract_rule(original_action, correction)

    # 3. Check if pattern exists
    existing = search_patterns(trigger=context['task_type'])

    if existing and similar(existing.mistake, original_action):
        # Increment frequency — this is a recurring issue
        existing.frequency += 1
        existing.last_seen = now()
        if existing.frequency >= 3:
            existing.severity = "high"  # Escalate recurring patterns
    else:
        # Create new pattern
        store_pattern(ErrorPattern(
            name=f"ErrorPattern_{timestamp()}_{slugify(rule)}",
            trigger=context['task_type'],
            mistake=original_action,
            root_cause=category,
            rule=rule,
            frequency=1,
            project=context['project'],
        ))

    # 4. Update lessons.md
    append_to_lessons(category, rule, original_action)
```

### Preference Extraction

```python
PREFERENCE_SIGNALS = {
    "style": [
        "Use X instead of Y",
        "I prefer X",
        "Always use X format",
    ],
    "process": [
        "Don't do X before Y",
        "Always check X first",
        "Skip X step",
    ],
    "quality": [
        "Too verbose/brief",
        "More/less detail",
        "Add/remove comments",
    ],
}

def extract_preference(correction: str) -> dict | None:
    for category, patterns in PREFERENCE_SIGNALS.items():
        for pattern in patterns:
            if matches(correction, pattern):
                return {
                    "category": category,
                    "preference": extract_key_value(correction),
                    "confidence": 0.7,  # Increase on repeated signals
                }
    return None
```

## Quality Metrics

### Task Success Tracking

```python
class AgentMetrics:
    tasks_attempted: int = 0
    tasks_completed: int = 0
    corrections_received: int = 0
    patterns_detected: int = 0

    @property
    def success_rate(self) -> float:
        if self.tasks_attempted == 0:
            return 0.0
        return self.tasks_completed / self.tasks_attempted

    @property
    def correction_rate(self) -> float:
        if self.tasks_attempted == 0:
            return 0.0
        return self.corrections_received / self.tasks_attempted

    def health_check(self) -> dict:
        return {
            "success_rate": self.success_rate,
            "correction_rate": self.correction_rate,
            "recurring_patterns": self.count_high_frequency_patterns(),
            "status": "healthy" if self.success_rate > 0.8 else "needs_attention",
        }
```

### Improvement Signals

| Signal | Type | What It Means |
|--------|------|---------------|
| Correction rate decreasing | Positive | Agent learning from mistakes |
| Same pattern recurring | Negative | Rule not being applied |
| New error categories emerging | Neutral | Expanding into new task types |
| User explicitly praises | Positive | Approach matches expectations |
| User reverts agent's work | Strong negative | Fundamental misunderstanding |

## Feedback Loops

### Explicit Feedback

Direct user corrections, approvals, or rejections:

```python
def handle_explicit_feedback(feedback_type: str, details: str):
    if feedback_type == "correction":
        process_correction(last_action, details, context)
    elif feedback_type == "approval":
        reinforce_pattern(last_action, context)
    elif feedback_type == "rejection":
        create_anti_pattern(last_action, details, context)
```

### Implicit Feedback

Signals inferred from user behavior:

| Signal | Interpretation | Action |
|--------|---------------|--------|
| User accepts without changes | Likely correct | Reinforce approach (low confidence) |
| User modifies part of output | Partial correctness | Extract preference from diff |
| User asks to redo entirely | Likely wrong | Create error pattern |
| User stops responding | Ambiguous | No action |
| User references past success | Strong positive | Reinforce that pattern |

## Anti-Patterns

### Hallucination Detection

```python
def check_for_hallucination(response: str, context: dict) -> list[str]:
    warnings = []

    # Confidence calibration: flag uncertain claims
    uncertain_phrases = ["I believe", "probably", "might be", "I think"]
    for phrase in uncertain_phrases:
        if phrase.lower() in response.lower():
            warnings.append(f"Low confidence detected: '{phrase}' — verify claim")

    # Fabricated references
    if contains_citations(response):
        for citation in extract_citations(response):
            if not verify_source_exists(citation, context.get('sources', [])):
                warnings.append(f"Unverifiable citation: {citation}")

    # Contradicts known context
    for fact in context.get('established_facts', []):
        if contradicts(response, fact):
            warnings.append(f"Contradicts known fact: {fact}")

    return warnings
```

### Confidence Calibration

```python
CONFIDENCE_LEVELS = {
    "high": "Pattern seen 5+ times, verified by user, matches project conventions",
    "medium": "Pattern seen 2-4 times, or inferred from similar contexts",
    "low": "First occurrence, or inferred from general knowledge",
}

def calibrate_confidence(action: str, context: dict) -> str:
    matching_patterns = search_patterns(trigger=action)

    if any(p.frequency >= 5 and p.severity != "high" for p in matching_patterns):
        return "high"
    elif any(p.frequency >= 2 for p in matching_patterns):
        return "medium"
    return "low"
```

## Implementation: Memory Block Schemas

### error-patterns block

```yaml
# Memory block: error-patterns
- name: ErrorPattern_250315_missing_null_check
  trigger: "Accessing nested object properties from API response"
  mistake: "Directly accessed response.data.user.name without null checks"
  rule: "Always use optional chaining (?.) for API response properties"
  frequency: 4
  severity: high
  importance: 0.7
  decay_score: 0.82
  tags: ["error-pattern", "assumption"]
  project: dashboard-app

- name: ErrorPattern_250318_wrong_test_assertion
  trigger: "Writing assertions for async operations"
  mistake: "Used toBe() instead of resolves.toBe() for promise assertions"
  rule: "Use expect(promise).resolves.toBe() or await the promise first"
  frequency: 2
  severity: medium
  importance: 0.5
  decay_score: 0.45
  tags: ["error-pattern", "convention"]
  project: global
```

### user-preferences block

```yaml
# Memory block: user-preferences
code_style:
  comments: "Only explain WHY, never WHAT"
  naming: "Descriptive names, no abbreviations except well-known (URL, ID)"
  error_handling: "Prefer explicit error returns over try-catch"

process:
  commits: "Conventional commits, reference issue number"
  testing: "Always write test first (TDD)"
  documentation: "Update docs before marking task complete"

communication:
  verbosity: "Concise, skip obvious explanations"
  language: "Technical, assume senior developer audience"
  format: "Use tables for comparisons, bullet lists for steps"
```

## Session Start Checklist (One-Call Recall)

Before any implementation work, load context with a single call:

```bash
remem memory recall --trigger session_start --project "<auto>"
```

This returns a structured pack containing: project context, error patterns, user preferences, reflexions, coding principles, PDCA state, and session snapshot.

Use targeted `remem search` / `remem memory search` calls only when debugging or when the recall pack is insufficient for a specific lookup.

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Storing every interaction as a pattern | Only store corrections and verified patterns |
| No frequency tracking | Increment on recurrence — high-frequency = systemic issue |
| Patterns too vague to act on | Rule must be concrete: "Do X instead of Y when Z" |
| Never pruning old patterns | Archive patterns not seen in 30+ days |
| Storing patterns but never retrieving | Search patterns BEFORE every task, not just at session start |
| Over-fitting to one correction | Wait for 2+ occurrences before escalating to "high" severity |

## Compound Learning Flywheel

The self-improving memory system creates a virtuous cycle where each mistake strengthens future prevention:

```
Mistake → ErrorPattern(imp=0.7) → Reflexion(imp=0.8) → Session Init → Prevention
  ↑ Recurrence → frequency++ → importance↑ → longer retention ↑
```

**How it works:**

1. **Capture**: On correction, store an ErrorPattern with `importance: 0.7`
2. **Reinforce**: On recurrence, increment `frequency` — high-frequency patterns get escalated severity
3. **Reflect**: On CHECK failure or session end, generate a Reflexion (`importance: 0.8`) that synthesizes what went wrong
4. **Retrieve**: At session start, decay-aware search surfaces high-importance, recent, frequently-accessed patterns first
5. **Decay**: Patterns not accessed or recurring naturally decay — `consolidate` archives low-decay patterns
6. **Prevent**: Retrieved patterns augment the agent's context, preventing repetition

**Decay formula:**
```
decay_score = importance × recency_factor × log(frequency + 1)
```
Where `recency_factor` decreases as time since `last_seen` increases.

## Reflexion Self-Critique

After CHECK failure or at session end, agents generate structured self-critique:

```bash
remem memory set --label "Reflexion_YYMMDDHHmm" \
  --content "What went well: ...\nWhat went wrong: ...\nRule: When [trigger], do [correct] instead of [mistake]" \
  --importance 0.8 --tags '["reflexion", "self-critique"]'
```

**When to generate:**
- After a CHECK phase failure (before ACT decides next path)
- After receiving a user correction
- At session end (summarize session learnings)

**Reflexion template:**
```
What went well: [Specific practices that worked]
What went wrong: [Specific mistakes or friction points]
Root cause: [Why the mistake happened — assumption, missing context, etc.]
Rule: When [trigger situation], do [correct action] instead of [mistake action]
Confidence: [high/medium/low based on recurrence count]
```

Reflexions are retrieved at session start via `recall(session_start)` and serve as higher-level synthesis of multiple error patterns.

## Auto-Consolidation

Memory grows over time. Consolidation keeps it healthy by archiving stale patterns and merging duplicates.

**Run consolidation:**
```bash
remem memory consolidate
```

**What consolidation does:**
1. **Archive stale patterns**: Patterns with low `decay_score` (not accessed recently, low frequency) are moved to archived state
2. **Merge similar patterns**: Patterns with overlapping triggers and rules are merged, combining their frequency counts
3. **Recalculate decay scores**: All active patterns get updated decay scores based on current time

**When to consolidate:**
- After every PDCA SCRIBE phase (automatic)
- Weekly maintenance (via `/consolidate` command)
- When `remem memory stats` shows high pattern count or low average decay

**Health check:**
```bash
remem memory stats
```

Returns:
- Total active memory blocks
- Total archived blocks
- Average importance and decay scores
- Top patterns by frequency
- Patterns approaching archive threshold

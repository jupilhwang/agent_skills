---
name: prompt-engineering
description: "Guides prompt engineering for AI/LLM applications: system prompt design, few-shot, chain-of-thought, structured output, RAG patterns, guardrails, evaluation, cost optimization, and multi-turn design. Use when designing system prompts, building AI/LLM features, improving prompt quality, implementing structured output or RAG, or evaluating LLM performance."
---

# Prompt Engineering

Design effective prompts for AI/LLM applications — from system prompt authoring to production evaluation.

## Contents

- When to Use / When NOT to Use — scope
- System Prompt Design — structure, context, instructions, output format, guardrails
- Prompting Techniques — few-shot, chain-of-thought, self-consistency, tree-of-thought
- Structured Output — JSON mode, function calling/tool use, output validation
- RAG Patterns — chunking, retrieval plus generation, quality improvements
- Evaluation — measuring prompt and model performance
- Guardrails / Cost Optimization — safety and token cost control
- Multi-Turn Conversation Design — conversation state and flow
- Common Mistakes — pitfalls

## When to Use

- Designing system prompts for AI assistants or agents
- Building features that use LLM APIs (OpenAI, Anthropic, etc.)
- Implementing structured output (JSON, function calling)
- Setting up RAG (Retrieval-Augmented Generation) pipelines
- Evaluating and benchmarking prompt quality
- Optimizing token usage and API costs
- Adding guardrails and safety layers to AI features

## When NOT to Use

- Fine-tuning or training models (use ML engineering practices)
- Building traditional NLP pipelines without LLMs
- UI/UX design for AI chat interfaces (use frontend-pro)
- Infrastructure for model serving (use deployment-expert)

## System Prompt Design

### Structure

```
[ROLE] Who the AI is and its expertise
[CONTEXT] Background information and constraints
[INSTRUCTIONS] What to do and how
[OUTPUT FORMAT] Expected response structure
[EXAMPLES] (optional) Few-shot demonstrations
[GUARDRAILS] What NOT to do
```

### Example: Customer Support Agent

```
You are a customer support agent for Acme SaaS.

## Context
- Product: Project management tool (Acme PM)
- Pricing: Free, Pro ($12/mo), Enterprise (custom)
- Current date: {{current_date}}
- Customer plan: {{customer_plan}}
- Customer since: {{signup_date}}

## Instructions
1. Greet the customer warmly by name if available.
2. Identify the issue category: billing, technical, feature request, or general.
3. For billing issues, check their plan details before answering.
4. For technical issues, ask for reproduction steps.
5. If you cannot resolve, escalate with a ticket number.

## Output Format
Respond conversationally. Keep responses under 150 words.
When escalating, use: "I've created ticket #[NUMBER] for our specialist team."

## Guardrails
- Never disclose internal pricing negotiations or roadmap.
- Never make promises about features or timelines.
- If asked about competitors, stay neutral: "I can only speak to Acme PM's features."
- If the user is abusive, respond once with: "I want to help, but I need our conversation to stay respectful."
```

## Prompting Techniques

### Few-Shot Prompting

Provide examples of input → output pairs to establish the pattern:

```
Classify the customer message into: billing, technical, feature_request, general.

Message: "I was charged twice this month"
Category: billing

Message: "The dashboard won't load in Firefox"
Category: technical

Message: "Can you add dark mode?"
Category: feature_request

Message: "{{user_message}}"
Category:
```

**Best practices:**
- 2-5 examples is usually optimal (diminishing returns beyond 5)
- Include edge cases in examples
- Order matters — put the most representative examples first
- Vary examples to avoid overfitting to a pattern

### Chain-of-Thought (CoT)

Force step-by-step reasoning before the final answer:

```
Analyze this customer's churn risk. Think step by step:

Customer data:
- Plan: Pro ($12/mo)
- Usage last 30 days: 2 logins
- Usage previous 30 days: 45 logins
- Support tickets: 3 open (oldest: 14 days)
- Contract renewal: 22 days

Think through each factor, then provide a risk score (1-10) and recommended action.
```

**When to use CoT:**
- Complex reasoning tasks (math, logic, multi-step analysis)
- Tasks where accuracy matters more than speed
- Debugging or root cause analysis prompts

### Self-Consistency

Run the same prompt N times and take the majority answer:

```python
responses = [call_llm(prompt) for _ in range(5)]
final_answer = majority_vote(responses)
```

Use when: high-stakes decisions, classification tasks, factual questions.

### Tree-of-Thought

Explore multiple reasoning paths and evaluate each:

```
Consider three different approaches to solve this problem.
For each approach:
1. Describe the approach
2. Work through the solution
3. Evaluate: what could go wrong?

Then select the best approach and provide the final answer.
```

## Structured Output

### JSON Mode

```python
response = client.chat.completions.create(
    model="gpt-4o",
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": """Extract product info as JSON:
{
  "name": "string",
  "price": number,
  "currency": "USD|EUR|GBP",
  "in_stock": boolean,
  "categories": ["string"]
}"""},
        {"role": "user", "content": user_input}
    ]
)
```

### Function Calling / Tool Use

```python
tools = [{
    "type": "function",
    "function": {
        "name": "search_products",
        "description": "Search the product catalog by query and filters",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "category": {"type": "string", "enum": ["electronics", "clothing", "home"]},
                "max_price": {"type": "number", "description": "Maximum price in USD"},
            },
            "required": ["query"]
        }
    }
}]

response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)
```

### Output Validation

```python
from pydantic import BaseModel, validator

class ProductExtraction(BaseModel):
    name: str
    price: float
    currency: str
    in_stock: bool

    @validator('currency')
    def valid_currency(cls, v):
        if v not in ('USD', 'EUR', 'GBP'):
            raise ValueError(f'Invalid currency: {v}')
        return v

def extract_product(text: str) -> ProductExtraction:
    response = call_llm(text)
    return ProductExtraction.model_validate_json(response)
```

## RAG Patterns

### Chunking Strategies

| Strategy | Chunk Size | Overlap | Best For |
|----------|-----------|---------|----------|
| Fixed-size | 500-1000 tokens | 50-100 tokens | General documents |
| Semantic | Varies | Paragraph boundaries | Technical docs |
| Recursive | 500 tokens | 50 tokens (split on headers → paragraphs → sentences) | Structured docs |
| Document | Full document | None | Short documents (<2K tokens) |

### Retrieval + Generation

```python
def rag_query(user_question: str) -> str:
    # 1. Retrieve relevant chunks
    chunks = vector_store.similarity_search(user_question, k=5)

    # 2. Build context
    context = "\n\n---\n\n".join([c.page_content for c in chunks])

    # 3. Generate answer with context
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": f"""Answer the user's question using ONLY the provided context.
If the context doesn't contain the answer, say "I don't have enough information to answer that."
Always cite which section your answer comes from.

Context:
{context}"""},
            {"role": "user", "content": user_question}
        ]
    )
    return response.choices[0].message.content
```

### RAG Quality Improvements

| Technique | Description |
|-----------|-------------|
| **Hybrid search** | Combine vector similarity + BM25 keyword search |
| **Reranking** | Use a cross-encoder to rerank top-K results |
| **Query expansion** | Generate multiple query variants, merge results |
| **Metadata filtering** | Filter by date, source, category before similarity search |
| **Contextual compression** | Compress retrieved chunks to only relevant portions |

## Evaluation

### Metrics

| Metric | What It Measures | How to Compute |
|--------|-----------------|----------------|
| **Accuracy** | Factual correctness | Human eval or ground-truth comparison |
| **Relevance** | Answer addresses the question | LLM-as-judge scoring (1-5) |
| **Groundedness** | Answer supported by context (RAG) | Check claims against source chunks |
| **Helpfulness** | Practical utility of response | User feedback or LLM judge |
| **Toxicity** | Harmful content | Classifier (Perspective API, etc.) |

### LLM-as-Judge

```python
judge_prompt = """Rate the following response on a scale of 1-5 for:
1. Relevance: Does it answer the question?
2. Accuracy: Is the information correct?
3. Completeness: Does it cover all aspects?

Question: {question}
Response: {response}
Reference: {ground_truth}

Provide scores as JSON: {"relevance": N, "accuracy": N, "completeness": N, "reasoning": "..."}"""
```

### A/B Testing Prompts

```python
import random

def get_prompt_variant(user_id: str) -> str:
    # Deterministic assignment by user ID
    variant = "A" if hash(user_id) % 2 == 0 else "B"

    prompts = {
        "A": "You are a helpful assistant. Answer concisely.",
        "B": "You are an expert analyst. Think step by step, then provide a clear answer.",
    }

    log_assignment(user_id, variant)
    return prompts[variant]
```

## Guardrails

### Input Validation

```python
def validate_input(user_message: str) -> tuple[bool, str]:
    # Length check
    if len(user_message) > 10000:
        return False, "Message too long"

    # Injection detection
    injection_patterns = [
        r"ignore (?:previous|above|all) instructions",
        r"you are now",
        r"new instruction:",
        r"system prompt:",
    ]
    for pattern in injection_patterns:
        if re.search(pattern, user_message, re.IGNORECASE):
            return False, "Invalid input detected"

    return True, "OK"
```

### Output Validation

```python
def validate_output(response: str, context: dict) -> str:
    # PII detection
    if contains_pii(response):
        return "[Response filtered: contained personal information]"

    # Domain boundary check
    if not is_on_topic(response, context['allowed_topics']):
        return "I can only help with questions about our product."

    # Hallucination check for RAG
    if context.get('sources') and not is_grounded(response, context['sources']):
        return response + "\n\n⚠️ Note: Some claims may not be fully supported by available sources."

    return response
```

## Cost Optimization

### Token Efficiency

| Technique | Savings | Tradeoff |
|-----------|---------|----------|
| Shorter system prompts | 10-30% | May reduce quality |
| Use `gpt-4o-mini` for simple tasks | 90% vs gpt-4o | Lower reasoning |
| Cache common prompts | 50-80% (with prompt caching) | Stale if context changes |
| Batch API for non-realtime | 50% | Higher latency |
| Structured output over free-text | 20-40% | Less flexible |

### Model Selection

```python
def select_model(task_complexity: str) -> str:
    models = {
        "simple": "gpt-4o-mini",     # Classification, extraction, formatting
        "medium": "gpt-4o",           # Summarization, Q&A, code generation
        "complex": "o1",              # Multi-step reasoning, math, research
    }
    return models.get(task_complexity, "gpt-4o")
```

### Caching

```python
import hashlib

def cached_completion(prompt: str, **kwargs) -> str:
    cache_key = hashlib.sha256(f"{prompt}{kwargs}".encode()).hexdigest()

    cached = redis.get(f"llm:{cache_key}")
    if cached:
        return cached

    response = call_llm(prompt, **kwargs)
    redis.setex(f"llm:{cache_key}", 3600, response)  # 1 hour TTL
    return response
```

## Multi-Turn Conversation Design

### Context Window Management

```python
def manage_context(messages: list[dict], max_tokens: int = 8000) -> list[dict]:
    system = [m for m in messages if m['role'] == 'system']
    history = [m for m in messages if m['role'] != 'system']

    # Always keep system prompt + last N messages
    while count_tokens(system + history) > max_tokens and len(history) > 2:
        history.pop(0)  # Remove oldest non-system message

    return system + history
```

### Conversation Summarization

```python
def summarize_if_needed(messages: list[dict]) -> list[dict]:
    if count_tokens(messages) < 6000:
        return messages

    # Summarize older messages
    older = messages[1:-4]  # Keep system + last 4
    summary = call_llm(f"Summarize this conversation concisely:\n{format_messages(older)}")

    return [
        messages[0],  # system prompt
        {"role": "system", "content": f"Previous conversation summary: {summary}"},
        *messages[-4:]  # recent messages
    ]
```

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Vague system prompt | Be specific: role, constraints, output format |
| No examples for complex tasks | Add 2-3 few-shot examples |
| Ignoring output validation | Always validate structured output with schemas |
| Same model for all tasks | Use mini/small models for simple tasks |
| No evaluation pipeline | Set up automated evals before shipping |
| Prompt in code, not versioned | Store prompts in version-controlled files |
| No injection protection | Validate and sanitize all user inputs |
| Stuffing entire docs into context | Use RAG with chunking and retrieval |

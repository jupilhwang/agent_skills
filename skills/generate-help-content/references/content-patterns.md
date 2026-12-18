# Help Content Patterns

Use this reference to select the right structure for the requested document type.

## Information to gather

Ask only for missing details that materially affect the draft:

- Document type: setup guide, how-to guide, concept/overview, troubleshooting guide, or tutorial
- Filename in kebab-case, such as `set-up-two-factor-authentication.md`
- Topic and user goal
- Audience: admin, end user, developer, or power user
- Locale, language, region, and required formality level when the content is not globally generic
- Salesforce product or feature
- Business value: why the user wants to do this
- Prerequisites: permissions, licenses, enabled features, prior setup, edition requirements
- Procedure details: steps, UI paths, expected results, common errors
- Related topics or next steps

## Setup Guide

Use when users configure something before they can use it.

Structure:

1. Introduction: what and why
2. `## Before You Begin`: permissions, licenses, enabled features, prior setup
3. `## Set Up [Feature]`: steps
4. `## What to Expect`: results, timing, where users see the change
5. Optional additional settings
6. Next steps or related topics

## How-To Guide

Use when users have a specific task to complete.

Structure:

1. Introduction: user goal and value
2. `## Before You Begin` if needed
3. `## [Task Name]`: steps
4. `## What to Expect` or `## Verify Your Work`
5. Optional tips or best practices
6. Related topics

## Concept or Overview

Use when users need context before procedures.

Structure:

1. Introduction: what this is and why it matters
2. `## Why Use [Feature]`
3. `## Key Concepts` or `## Components`
4. `## How It Works`
5. `## Considerations`
6. Related topics

## Troubleshooting Guide

Use when users need to resolve known problems with clear resolution paths.

Structure:

1. Introduction: problem and who this helps
2. `## Try This First`: quick checks
3. `## Common Issues`: issue, cause, solution
4. `## When to Contact Support`
5. Related topics

Only include issues that have a clear solution.

## Tutorial

Use when users are learning a multi-step process or new feature.

Structure:

1. Introduction: what the user learns and builds
2. `## Before You Begin`
3. `## Step 1: [Task]`
4. `## Step 2: [Task]`
5. `## Step 3: [Task]`
6. `## Verify Your Work`
7. Next steps or advanced topics

## Procedural Writing Rules

- One action per step.
- Use active imperatives: "Click Save", not "The Save button is clicked".
- Use complete navigation paths: "From Setup, enter Users in Quick Find, then select Users".
- Use numbered lists for steps.
- Use bullets for prerequisites, options, and field descriptions.
- Bold UI elements such as buttons, tabs, fields, menus, and page names.
- Use code formatting for commands, code, API names, and literal values.
- After steps, tell users what they see, where they see it, when it takes effect, and how to verify success.
- Use the audience's expected date, time, number, currency, address, phone, and name conventions when the content is localized.
- Keep examples culturally neutral unless regional examples are explicitly requested or validated.

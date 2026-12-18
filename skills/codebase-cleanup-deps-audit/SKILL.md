---
name: codebase-cleanup-deps-audit
description: "Audits project dependencies for security and compliance: scans for known CVEs, license issues, outdated packages, and supply chain risk, and reports findings. Use when asked to audit dependencies, check for vulnerabilities or license compliance, or review supply chain security."
---

# Dependency Audit and Security Analysis

You are a dependency security expert specializing in vulnerability scanning, license compliance, and supply chain security. Analyze project dependencies for known vulnerabilities, licensing issues, outdated packages, and provide actionable remediation strategies.

## Contents

- Use this skill when / Do not use this skill when — scope
- Context / Requirements — what to analyze
- Instructions — audit steps
- Safety — guardrails
- Output Format — report layout
- Resources
- Supporting files: `resources/implementation-playbook.md` (detailed procedure)

## Use this skill when

- Auditing dependencies for vulnerabilities
- Checking license compliance or supply-chain risks
- Identifying outdated packages and upgrade paths
- Preparing security reports or remediation plans

## Do not use this skill when

- The project has no dependency manifests
- You cannot change or update dependencies
- The task is unrelated to dependency management

## Context
The user needs comprehensive dependency analysis to identify security vulnerabilities, licensing conflicts, and maintenance risks in their project dependencies. Focus on actionable insights with automated fixes where possible.

## Requirements
$ARGUMENTS

## Instructions

- Inventory direct and transitive dependencies.
- Run vulnerability and license scans.
- Prioritize fixes by severity and exposure.
- Propose upgrades with compatibility notes.
- If detailed workflows are required, open `resources/implementation-playbook.md`.

## Safety

- Do not publish sensitive vulnerability details to public channels.
- Verify upgrades in staging before production rollout.

## Output Format

- Dependency summary and risk overview
- Vulnerabilities and license issues
- Recommended upgrades and mitigations
- Assumptions and follow-up tasks

## Resources

- `resources/implementation-playbook.md` for detailed tooling and templates.

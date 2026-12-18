# Example: EDU/UK happy path

A full worked org-builder run. Read it when an SE asks for an example, or when you need to see the expected shape of the summary and handoff.

```text
SE: org builder for ACME University, Higher Ed UK, 30min day-in-life
    for VP-level audience, focus on student lifecycle and Agentforce

Skill: [parses scenario, fills gaps with defaults, composes searchTerm]
       [calls mcp__brix__generate_plan]
       [renders top-5 with EDU IDO Hybrid 2025 ranked first, SDO at 5]

SE: 1

Skill: [invokes get-demo-org with desired org "EDU IDO Hybrid 2025",
        customer slug "acmeuniversity", and mode "demo org signup via QX"]
       [get-demo-org runs qx org signup pools list]
       [get-demo-org derives alias edu_acmeuniversity_202606_1, runs
        sf alias list --json, confirms no collision]
       [get-demo-org matches the live Org name column and collects email/name]

SE: yes

Skill: [get-demo-org auto-runs qx org signup core --alias edu_acmeuniversity_202606_1]
       [reports username/alias/expiry, then guides:
        "Open Gmail, click the email-change verification link, reply 'done'."]

SE: done

Skill: [get-demo-org auto-runs qx org password-reset --alias edu_acmeuniversity_202606_1]
       [guides: "Open the password-reset email, click the link, set a
        password, reply 'done'."]

SE: done

Skill: [get-demo-org auto-runs qx org connect --org edu_acmeuniversity_202606_1
        (qx installed), then sf org display --target-org edu_acmeuniversity_202606_1
        --json to verify]
       [returns authenticated username/alias to org-builder]
       [validates, sets brix context — skips serviceability_check because
        the org came from QX signup, not BYO]
       [resolves project root: PROJECTS/<project>/ under the current workspace]
       [no canonical plan, proceeds to Step 5]
       [presents brix recommendations from generate_plan]

SE: 1, 3, 5

Skill: [Step 6 — asks for customer URL]

SE: https://acme.edu

Skill: [records URL for theme_generator step in plan]
       [Step 7 — composes late data-enrichment packet via demo-localisation
        and data-enrichment-customizer for en-GB]
       [Step 8 — invokes demo-build-planner with handoff bundle]
       [planner writes .solution_context/project-state.md plan namespace]
       [Step 9 — renders §4 summary]
       Proceed to build? [yes/no]

SE: yes

Skill: → demo-build-executor .solution_context/project-state.md plan.fingerprint
```

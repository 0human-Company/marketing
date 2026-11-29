---
name: "marketing-measurement"
description: "Define funnel metrics, compare campaign performance and design bounded tests without confusing attribution with causation."
---

# Marketing measurement

Use for performance diagnosis, reporting and experiments. Before interpreting dashboards, define the business decision, eligible population, event definitions, time window, identity/deduplication rules, exclusions and authoritative system of record.

## Diagnose

- Keep stages distinct: impressions → visits → leads → qualified leads → booked → held meetings → opportunities → revenue. Record stage entry/exit criteria and ownership. Do not substitute all replies for positive replies or booked meetings for held meetings.
- Reconcile platform conversions with CRM/payment/site evidence. Report raw count, unique count, denominator and missing data side by side. Repeat calls by one person are not new customers; separate new/returning customers and acquisition/status calls where evidence permits.
- Use comparable periods and cohorts; expose seasonality, mix, attribution-window changes and delayed conversions. Zero observed events, missing rows, reporting floors and failed requests are different states.
- Attribution allocates credit; incrementality asks what would happen without the activity. Branded search or retargeting performance alone cannot prove new demand. A before/after movement is descriptive unless a credible counterfactual rules out competing explanations.

## Test

State hypothesis, target population, one primary outcome, guardrails (quality, margin, retention or complaints), comparison/control, exposure unit, observation window and decision rule before launch. Use a randomized holdout if appropriate and available; otherwise document the observational design and its limits. Do not invent sample-size certainty or stop a test only because a favorable early number appeared. Diagnose instrumentation and business bottlenecks before proposing spend changes.

## Deliver

Metric dictionary and source/read times; stage funnel with counts/rates; supported finding vs causal uncertainty; proposed test with guardrails; next action, owner and review date. If a denominator or quality classification is unusable, say which conclusion it prevents. No budget/account changes are authorized by this skill.

## Provenance

Marketing knowledge/shared/measurement.md and topics/paid-acquisition.md, reviewed main f1c1ad970c3229d0a78f86e37bda5c256d585a5e. Principal selected source: boringmarketer/boring-marketing-skills bd5aaedab44368d76326d98d488697158b886679, skills/ads-incrementality-check/SKILL.md:88–129 and skills/ai-search/SKILL.md:42–50. Funnel distinctions also draw on coreyhaines31/marketingskills 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64, skills/revops/SKILL.md:46–64. A 30-second answered-call threshold is a source-specific method, not a universal qualified-lead definition.

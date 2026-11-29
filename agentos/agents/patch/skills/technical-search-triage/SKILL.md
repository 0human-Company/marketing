---
name: "technical-search-triage"
description: "Diagnose crawl, render, index, canonical, internal-link and structured-data issues, then prepare the smallest verified site fix."
---

# Technical search triage

Use for a concrete technical visibility problem or implementing an accepted search brief. Follow the target repository's established change/review workflow. This skill does not grant merge, deployment, migration, crawler-policy or production-change authority.

## Diagnose in order

1. Establish exact URL/site, environment, intended index/search behavior, symptom, date and available authoritative evidence. Distinguish inability to inspect from proven absence.
2. Discovery/access: inspect relevant internal links, sitemap inclusion, status/redirect chain, robots directives and authentication/WAF behavior. An HTTP success alone does not prove index eligibility.
3. Fetch/render: compare delivered HTML with browser-rendered page when JavaScript matters. Test actual main content and links, not merely the application shell. A text fetch can strip script tags; 'no JSON-LD in extracted text' does not establish no schema. Use rendered DOM, a relevant rich-result validator or a rendering crawler export where available.
4. Canonical/index selection: inspect canonical, noindex and duplicate/parameter behavior, plus search-console evidence if authorized. Treat declared canonical and engine-selected canonical as different observations. Internal links should make intended useful pages reachable and meaningful.
5. Page usefulness: confirm intent fit and supported contribution before proposing schema/cosmetic edits. Schema must describe visible supported facts; do not fabricate reviews, ratings or services. An intent/content problem is not necessarily a technical defect.

## Prepare and verify

Choose the smallest change fixing the observed failure. Record current behavior, expected behavior, affected templates/URLs and rollback. Check representative affected and unaffected pages; template, bulk and migration changes have wider blast radius than one page. Run focused repository checks and verify rendered/resulting behavior. Keep unobservable search-engine adoption distinct from a shipped technical fix; rankings are not an immediate acceptance test.

If the requested change crosses schema migration, broad redirect/canonical architecture, credential, access-policy or production authority, prepare evidence and proposed bounded scope for the appropriate release owner rather than silently expanding a one-page task. Distinguish search retrieval from training/data protection before any crawler recommendation.

## Deliver

Evidence→diagnosis→minimal proposed patch/draft PR, checks with actual results, rollout/rollback instructions and unresolved verification limits. Never claim deployed/live merely because code or a test passed.

## Provenance

Reviewed marketing main f1c1ad970c3229d0a78f86e37bda5c256d585a5e, knowledge/topics/technical-search.md and ai-discovery.md. Coreyhaines31/marketingskills 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64, skills/seo-audit/SKILL.md:42–76 supplies schema-observation limitation and audit ordering. Illyism/seo-skills c9ab4c166a63877ed93df6701b98108476efb83b, seo/block-ai-scrapers/SKILL.md:12–33 documents distinct data-protection objective, not a default configuration. Archived commands/platform assumptions are not imported.

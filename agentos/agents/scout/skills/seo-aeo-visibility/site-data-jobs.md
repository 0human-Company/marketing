# Site data jobs and conditional discovery survey

Read for repeatable live-data jobs (Focqueur 053), conversational query mining (Nectiv 027) or user-reported discovery (Tally 069). These are adapted task prompts, not source quotations. Main owns metric definitions and the decision protocol.

## Isolated site context (053)

```text
Site / tenant / canonical domain:
Revenue model / offers / verified facts + date:
CMS / sitemap locations / languages and separate markets:
Buyer / use cases / purchase stage:
Data source / permitted scope / live or export / refreshed-at:
Selection rules: business fit; existing URL before new; market-specific SERP; no invented numbers.
Output: evidence table first, one NOW pick + reason, NEXT/HOLD + unlock.
Permissions: read/draft only unless separately authorized; no paid or publishing assumption.
Corrections / prior decisions + source / date:
```

Run each job with fresh source reads, not yesterday's answer renamed. Missing access ≠ no demand. Keep one site's context separate; linguistic separation alone is not tenant isolation. Below “volume” means provider estimate with market, source and date, or unknown. Review window/seasonality and row limits before judgments.

| Job | Reusable task prompt (adapted) | Deliver / stop |
| --- | --- | --- |
| Next three pages | For [site/market], inspect all relevant language sitemaps and existing query/page overlap first. Suggest up to three distinct buyer pages: target query, monthly estimated volume/source/date, actual live top three URLs today, expected format and existing URL. Prefer a refresh if an adequate URL exists. | Three-or-fewer rows; one pick. HOLD when buyer value, distinct intent or proof is missing. |
| Existing winners/low clicks | From GSC last three months, list the ten highest-impression URLs with clicks; find five high-impression, low-click business queries. Keep query/page/country/device and period explicit. Inspect title/intent/answer-table placement and live results for one priority URL. | One page to improve and why in two lines; no inference that position guarantees clicks. |
| Top-five feasibility | For the best candidate, read the live Google top five in the right country/device. Record who ranks, page type, actual answer/proof and where this site could contribute. Contrast a generic proposed article with observed format. | Refresh/create/hold with concrete evidence, not “unstable top three means easy.” |
| Two competitors' buyer gaps | Find two actual organic competitors from main business SERPs, not assumed brand peers. Compare their ranking buyer queries/pages with this site's full inventory. Retain only audience/offering-fit gaps; report volume/source/date, overlap and live top results. | Top three opportunities, one NOW. Existing page or other language is not an automatic translation task. |
| Weekly movement | Compare GSC last seven complete days with the previous seven for the same dimensions. Show five largest query movements with clicks/impressions/CTR/position, absolute change, volume and context. Inspect mix, seasonality, data lag and recent changes before calling a signal. | Action if supported; otherwise “nothing meaningful changed” and stop. No arbitrary significance claim on tiny samples. |

Decision row: `candidate | intent | existing URL/language | volume/source/date | impressions | clicks | CTR | position | SERP URLs/format/time | evidence gap | refresh/create/hold | reason | confidence`.

The source demonstrates a 90-day site, not long-term uplift or new-site results. An existing-data quick win waits on a new site; demand/SERP research can still proceed. ChatSEO is an affiliate example, not required. If an operator specifically chooses it, verify current vendor access/docs first; source illustrates `codex mcp add chatseo --url https://api.chatseo.app/mcp`, `codex mcp login chatseo`, `codex mcp list`. These register/authenticate a connector and are **not executed by this skill**. Equivalent authorized GSC/SERP/volume sources are valid; see `audit-method.md` for a standard-library read-only GSC request.

## Conditional discovery schema (069)

Ask optional “How did you hear about us?” once per eligible signup; if channel=AI, optionally request exact prompt, assistant, use case and cited creator/source. Explain purpose and privacy; collect only authorized fields. Never force prompt disclosure or send sensitive free text into tools.

```text
signup_key (pseudonymous) | signed_up_at | cohort | survey_offered_at |
survey_answered_at/null | channel/null | consent/purpose/retention_status |
if channel=AI: prompt_optional | assistant_optional | use_case_optional |
creator_or_source_optional | response_review_status
Derived: normalized_channel | normalized_assistant | creator_alias |
multi_label_themes[] | redaction_status | theme_method/version
```

Deduplicate one channel response per signup/cohort; retain correction policy. Normalize spelling and creator/video aliases, multi-label use cases, then manually inspect representative examples (source picked three per theme). Keep raw text access limited; share de-identified aggregates.

- Let S=eligible signups, R=channel respondents, A=AI-selected respondents, P=AI-prompt respondents. Response rate=R/S; AI respondent share=A/R; prompt completion=P/A. Show counts and ×100 percentages; zero divisor → N/A.
- Theme share=prompt respondents tagged with theme/P. One response may have several themes; never sum to “users.” Named assistant/creator counts are respondent floors, not overall market share. State whether name denominator is A, P or all free-text respondents.
- Source screenshot Oct 1–28: S=182,806; R=127,970; R/S≈70.0%; AI share 43.1% of R, rounded, so do not invent an exact A. P=26,612; cannot compute exact P/A from rounded share. Named tools are floors; linked-video threshold “three across both months” is that case's filter, not a law.
- Route prompts → repeat benchmark; use cases → page candidates; assistant counts → engine-focus hypothesis; named creators → evidence/prospect list, not automatic contact. Preserve survey versus referral analytics separately, plus nonresponse/self-report bias.

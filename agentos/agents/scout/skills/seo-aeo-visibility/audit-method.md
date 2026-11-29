# Audit and measurement playbook

Read for a detailed visibility baseline or repeat. Core definitions and authorization limits are in `SKILL.md`.

## Set up a buyer-question ledger

Use columns: ID, buyer stage, topic/decision, exact prompt, origin, category/brand/competitor, country/language, inclusion rationale, priority, version. Sources: customer questions with appropriate consent, sales/support aggregate themes, live query data and manual judgment. Include how-to, use case, best, price/limits, brand vs competitor and alternatives as applicable. Keep real survey prompts separate from synthetic probes. Collapse near-duplicates only when they test the same decision; keep representative wording and retain excluded variants in the ledger. 30–50 is Mehrab 105's full-agency starting sample, not a statistical guarantee; a 5–10 prompt pilot may be useful if resources are limited and must be labeled a pilot.

Select surfaces and replicate count before running. A run is one prompt × one surface × one repeat × one time. Record tool/model as displayed; controls (search on/off, session, signed-in status, locale, date) affect comparability. Do not guess country from IP or make a new account to bypass limits. Retain an answer, timestamp and cited URLs with any necessary private information redacted. When tools cannot capture a source or an engine fails, preserve the failure and skip conclusions about that answer.

## Coding sheet and math

| ID/run | Status | Brand cited | Brand mentioned | Brand recommended | Accuracy | Named alternative | Actual sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P1/1 | observed | Y | N | N | no claim | Alpha | brand.example/pricing, review.example/list |
| P1/2 | observed | N | Y | Y | correct as checked | Alpha | review.example/list |
| P2/1 | failed | unknown | unknown | unknown | unknown | unknown | none captured |

For this synthetic example: attempted = 3, observed = 2, failed = 1; cited = 1/2 = 50%, mentioned = 1/2 = 50%, recommended = 1/2 = 50%. `P1` has both a citation and a recommendation across its two runs, but never describe them as co-occurring in one run. P2 is not absent; there is no observed answer. For all-observed prompt-level `any repeat` coverage, state the rule, denominator and exclusions explicitly: P1 1/1, P2 excluded because no run was observed. Rates describe this frozen sample, not an engine's global probability. Do not multiply or add the three rates. Never compare runs when search access, prompt mix or locale changed without stratifying.

To classify accuracy, verify every material feature, price and limit against dated official product evidence; mark unsupported claims UNVERIFIED. Wrong and missing are different. For each cited source record URL, owner/independent status, page type, claim, time checked, freshness, whether reachable, and potential corrective route. Search result or screenshot of a citation is not an endorsement or proof of retrieval mechanics.

## Turn a gap into an action

| Observation | Check next | Candidate action | Verification |
| --- | --- | --- | --- |
| Observed absent; a competitor appears repeatedly | Question intent, cited sources and current page coverage | Refresh matching page or develop a distinct page | Repeat frozen question set; retain original capture |
| Own site cited, competitor recommended | Whether own source helps comparison but omits own fit/limitations | Add truthful comparison/use case to existing decision page | Citation and recommendation separately after release |
| Brand named with wrong price | Actual current price, citation and date | Correct owned source; prepare factual third-party correction for approval | Re-capture, verify answer against current price |
| Page missing from sitemap or robots appears restrictive | Exact policy, page, rendered state and GSC inspection | Give Patch a minimal evidence-backed investigation | Re-fetch/inspect after authorized change |
| Repeated third-party roundup cited, company absent | Source relevance and eligibility; whether it has independently tested the product | Prepare evidence and a specific update request, without sending | Record placement only when verified live |

Treat competing explanations as hypotheses; no access logs cannot disprove retrieval. 105's suggested `search_model_queries` network inspection is undocumented and may not be available; do not depend on it. If an authorized UI itself shows queries, record those as additional observations. Nectiv's 027 collection links a proposed 160-character snippet limit and a 92% no-click estimate; these are dated study claims, not global constraints or a forecast. Google says core Search practices apply, no special AI markup is required, and AI-feature traffic is included in the Search Console Web search type: https://developers.google.com/search/docs/appearance/ai-features . Recheck current docs before platform-specific reporting.

## Search Console: exact optional read-only request

Only if already authorized, an access token is supplied securely by the existing tool, and the property belongs to this task. No installed package is needed. This is Google Search Analytics API, not an assumed connector; date inputs are inclusive Pacific Time. Set `GSC_PROPERTY` to the exact verified URL-prefix property (including trailing slash) or `sc-domain:example.com`; `GSC_TOKEN` to an existing OAuth token with `https://www.googleapis.com/auth/webmasters.readonly`; `GSC_START` and `GSC_END` to dates. Do not print the token, put it in files, logs, chat or shell history. The snippet sends one authorized query and prints the response to the current private terminal; handle customer data accordingly.

```sh
python3 - <<'PY'
import json, os, urllib.parse, urllib.request
prop = urllib.parse.quote(os.environ['GSC_PROPERTY'], safe='')
endpoint = 'https://www.googleapis.com/webmasters/v3/sites/' + prop + '/searchAnalytics/query'
body = {'startDate': os.environ['GSC_START'], 'endDate': os.environ['GSC_END'],
        'type': 'web', 'dimensions': ['query', 'page', 'country', 'device'],
        'rowLimit': 1000, 'startRow': 0}
request = urllib.request.Request(endpoint, data=json.dumps(body).encode(), method='POST',
    headers={'Authorization': 'Bearer ' + os.environ['GSC_TOKEN'], 'Content-Type': 'application/json'})
with urllib.request.urlopen(request, timeout=30) as response:
    print(response.read().decode())
PY
```

Official method and limitations: https://developers.google.com/webmaster-tools/v1/searchanalytics/query . Output `ctr` is a fraction (0.05 = 5%); row keys follow the requested dimension order. API results may omit anonymized or lower-ranked rows and return top rows rather than an exhaustive dataset; a missing query does not prove zero searches. For a fuller extraction, page using `startRow`, respect quotas and note the API's 50k/day/search-type limit; pagination does not defeat internal truncation. Check date coverage first by requesting only `date`; compare identical dimensions and aggregation, do not sum page and property totals indiscriminately.

## Reporting social search separately (112)

Google's Search Console Insights documentation lists social channel search insights, subject to property eligibility, supported channels and rollout: https://support.google.com/webmasters/answer/16308503 . Inspect the actual property UI and cite the documentation/version; the 112 post mentions Instagram, TikTok, X and YouTube, but don't assume every channel, Discover, News, granular metric or API export is available. Log channel, content URL, period, impressions/clicks if displayed and UI restrictions. Search visibility of a social post is not its native engagement, visits to the site, an AI citation, or evidence the brand owns the platform.

## Monitoring without false gains

Compare the identical prompt × engine × locale × settings × repeat unit and preserve both answer records. Classify GAINED or LOST only when both captures were observed; NOT OBSERVED → observed is NEWLY OBSERVED, and observed → failed is INDETERMINATE, not lost. A successful recheck with no meaningful movement can end with “no change requiring action”; a failed check cannot. Record the changed prompt set as a new baseline, not a trend against the old portfolio. If version, evidence, seasonality, content release or search access changed, record and stratify. These comparisons adapt the `ai-search` MONITOR procedure; they are descriptive, not controlled causal evidence.


### Eligibility-first discovery comparison and one test (112)

This is a pinned-source synthesis, not a current official-feature check. The existing documentation link is a reference to verify, not fresh proof. **Current official availability, property eligibility, supported channels/surfaces, granularity and exports are UNKNOWN until checked in the authorized property/profile and current official documentation.** Do not infer that every social account is accessible from website ownership. Record authorization, UI/report name, access date, documentation version/date and visible restrictions first. If inaccessible, return UNAVAILABLE with the owner/access/report/date-window collection plan; do not fabricate social impressions, zeroes or a connector.

Build a side-by-side worksheet, one observed URL/topic/format segment per row:

| Authorized discovery segment | Google-side observation, only if actually supported | Separate native observation | Comparison/decision |
| --- | --- | --- | --- |
| Platform; profile; post/content URL; topic; format; country; exact date window; Google surface (Search/Discover/News only if displayed) | Observed impressions, clicks, CTR and average position where exposed; actual dimensions/filters and export/UI evidence; mark every unavailable field NOT AVAILABLE, never infer it from the source image | Same post and compatible window; actual platform-native views/reach, likes, comments, saves or other supported engagement; source/time and denominator definitions | Compare topics/formats within comparable country/window/surface cohorts; record discovery vs engagement pattern, sample limits and one candidate change |

Use explicit UNKNOWN for a missing observation and NOT AVAILABLE for an unsupported field. If country, post-level metrics, CTR, position or a surface is not exposed, retain that restriction and compare only at the supported granularity; do not split an aggregate into invented post/country results. Google search impressions/clicks are not native reach/engagement or owned-site visits, so place measures side by side without adding them or comparing unlike denominators. CTR can be calculated only from matching observed clicks/impressions; native engagement rates keep their own stated denominators. Align windows and note reporting lag, small samples and format/topic confounding; no causal lift claim.

Select **one topic/format discovery test** from the supported comparison: state the observed gap, audience task, proposed single change, baseline segment/window and owner. Before any separately authorized publication choose success criteria (for example more observed qualified discovery clicks in a comparable window, without degrading a separately defined native-quality signal), an effort cap and a fixed recheck date/window. At recheck report supported metric changes and native engagement separately, then KEEP / STOP / INCONCLUSIVE with attribution limits. If metrics or authorization are unavailable, deliver the unsent test brief plus collection plan instead of an observed result. No new integration, external send, publication or schedule is granted.

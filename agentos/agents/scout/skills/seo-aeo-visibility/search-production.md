# Search production: detailed routes

## Comparison, third-party and local routes

**Comparison (007, 024):** decide whether the buyer compares a named alternative or a whole category. Verify live demand and intent separately; map category search → comparison → matching next step, preserving message and measurement. Compare the same decision criteria for real examples: capability, limitations, total/recurring price with checked dates, privacy, workflow and who should choose the other option. Add attributable first-hand tests and genuine proof; never invent competitor defects. For a health band vs watches, show tracked signals, up-front/subscription cost, daily use and where watches win. This is an illustration, not a product claim. Test the route against the existing destination only with the same offer and a defined conversion cohort.

**Earned discovery (024, 105):** rank cited/organic publishers by buyer relevance, existing source and the specific information missing. Inspect the actual linked sentence and page date. Prepare one factual update or original data/method, a broken-link replacement only when genuinely equivalent, or a useful firsthand answer in an appropriate community. Recovery of an existing mention or link may be easier than a new placement. Log contact/source/status and ask before any external communication. A self-published Whitewind link (012) is one candidate distribution surface, not verified DR55, unlimited ranking power, dofollow value, earned editorial authority or a reason to post in bulk. Check platform rules and whether the page/link is indexed/relevant; no automated syndication or paid tool assumption.

**Local:** first verify each service is actually offered/appropriately licensed and the business genuinely serves the town. A standalone town page needs regular local work, a specific local job detail, cleared proof from that town and a distinct first screen; otherwise HOLD the page or use an honest areas-served mention. Deduplicate staged invoices; payment is not proof of success. Use localized SERPs and separate map results from organic; profile location/distance is not fixed by prose. Never infer the client's capability from a competitor.

## Technical triage: read-only evidence, then hand off

Inspect the exact page and context. A missing server-rendered element may be delivered by client rendering: compare raw HTML with a browser-rendered view and index inspection before claiming Google cannot see it. Inspect response/redirects, canonical, robots and X-Robots-Tag/noindex, relevant sitemap and internal links; corroborate index status in the authorized GSC URL Inspection tool. A 200 response, sitemap inclusion, one H1 or self-canonical is not proof of indexing or ranking. A canonical may deliberately point elsewhere; hreflang needs valid locale equivalents and reciprocal links, not blind self-canonicalization. Structured data must reflect visible facts and pass the relevant current validator; schema and `llms.txt` are not universal requirements or shortcuts.

If shell access is already available and the target is authorized, these are **optional read-only** checks; replace placeholders and keep output out of logs if sensitive:

```sh
PAGE='https://example.com/page'
SITE='https://example.com'
curl -sS -L -D /tmp/scout-headers.txt -o /tmp/scout-page.html "$PAGE"
printf 'Final URL: '; curl -sS -L -o /dev/null -w '%{url_effective} | HTTP %{http_code}\n' "$PAGE"
grep -iE '^(HTTP/|location:|x-robots-tag:|content-type:)' /tmp/scout-headers.txt
curl -sS "$SITE/robots.txt" | head -100
```

The files are local scratch; do not run arbitrary downloaded scripts or infer authenticated bot behavior from spoofed `User-Agent`. For a public HTML page inspect title/canonical, headings and robots with an HTML parser; see `search-production.md` for a standard-library example and sitemap caveats. If a robots/WAF conflict appears, identify the exact path, policy group, bot purpose and evidence, then route a reversible, least-change recommendation to Patch. Search retrieval and model-training choices can differ; verify each provider's current documentation and stakeholder objective. Do not automatically allow or block all bots, change firewall rules, submit indexing, or publish.

## Read-only page inspection

A local scratch example, standard-library Python 3 only; first run the `curl` commands above, then:

```sh
python3 - /tmp/scout-page.html <<'PY'
import sys
from html.parser import HTMLParser
class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(); self.heading = None; self.title = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title': self.title = True
        if tag in ('h1', 'h2'): self.heading = tag
        if tag == 'link' and 'canonical' in a.get('rel', '').lower().split():
            print('canonical:', a.get('href', ''))
        if tag == 'meta' and a.get('name', '').lower() in ('robots', 'googlebot', 'description'):
            print('meta', a.get('name'), ':', a.get('content', ''))
    def handle_data(self, data):
        if self.title and data.strip(): print('title:', data.strip())
        if self.heading and data.strip(): print(self.heading + ':', data.strip())
    def handle_endtag(self, tag):
        if tag == 'title': self.title = False
        if tag == self.heading: self.heading = None
p = Inspector()
with open(sys.argv[1], encoding='utf-8', errors='replace') as f: p.feed(f.read())
PY
```

Parser text can be fragmented by nested tags; use browser inspection for visual completeness and a proper DOM tool if available. `robots.txt` is not access control and a simple grep cannot resolve group precedence/wildcards. Sitemap can be an index of other sitemaps, compressed XML, or a collection at a non-default location; use its declared locations and parse XML rather than assuming one flat file. Network, browser, index and page observations may differ by locale, time and client. Check official platform guidance before bot-specific claims.

## Execution artifacts and heuristics

- SERP worksheet: query, locale/device/time, rank, URL, page type, first useful element, headings/questions, facts/proof/date, unique gap, accessible/not. Capture up to 10; number observed is not assumed complete. Distill KEEP / MAKE OURS / AVOID.
- Brief: target decision, current URL, offer, intended user, observed page format, one-sentence promise, unique contribution, proof inventory and restrictions, outline with each question/answer/evidence, next step, internal links and acceptance check. If the exact feature or screenshot is not proven, mark it MISSING rather than fabricate.
- Existing-page experiment: page/query/country/device, current title and preview, baseline dates and clicks/impressions/CTR, evidence of mismatch, proposed exact title/answer modification, owner, release date, a matched comparison window and limits. The title's displayed form is controlled by the search engine; a changed title is not proof of a changed result.
- Same source uses 40–55 characters for titles (Illyism on-page), while 131 uses under 60. These are editorial aids, not eligibility rules; check an actual rendered snippet and intent, not a character-only score. Five related links from 131 is a process-specific target, not a minimum. Add links based on useful navigational context and available pages.
- For programmatic opportunities, require genuine distinct needs, verifiable per-page facts, one small editorial batch, duplicate-intent review and meaningful internal links before scaling. A substitutable phrase is not evidence of a useful page. Evaluate local variants under the stricter local proof rule above.


## Source-specific bounded acquisition recipes

### Message-matched comparison journey (007)

Prepare both routes, without launching ads or publishing: **category Search → relevant comparison → matching product-detail page (PDP)**; and **Discover / YouTube ad introducing the alternative → comparison → matching PDP**. Treat placement availability and current ad/platform features as UNKNOWN until separately verified. For a cold/top-of-funnel reader, open with the buyer's category problem, real options and an explanation of this alternative; for a mid-funnel reader already considering another option, open with the decision criteria and why/when either option fits. Do not substitute a brand-first sales pitch for the comparison.

For each route hand off a carry-through checklist: clicked query/ad promise; comparison promise and evidence; matching PDP opening; gallery sequence; benefit order; buying questions; and dated, attributable proof. Mark each MATCH / MISMATCH / UNKNOWN against the same reason to click; a generic PDP that abandons that reason is not ready. Preserve the criterion → own/alternative fact → source/date → limitation → who should choose the alternative record above. No invented competitor weakness or implied test.

Keep category-query and competitor-name-query cohorts separate, and record cold versus mid-funnel entry and channel. Compare the proposed route with the existing destination using the same offer, customer-eligibility rule, attribution model/window and dates. Report qualified visits and new customers separately; **new-customer CAC = attributable acquisition cost / eligible new customers** for each defined cohort, only when both inputs are observed and comparably allocated. Zero eligible customers makes CAC undefined; missing spend/customer linkage makes it UNKNOWN, not zero. Organic traffic is not proof of zero acquisition cost. Deliver a route/PDP gap sheet and one proposed test with its baseline, owner and recheck; no ad spend or release is authorized.

### Optional Bluesky / Whitewind native-post test (012)

Preparation only by default. Record owner, target audience, relevant platform policy and verified account/access state; the pinned source describes Bluesky access for Whitewind, but current login, integration, posting and link behavior are UNKNOWN until checked. Use only an already-authorized account; account creation, connecting a service and publication require their own appropriate authorization. If access/policy cannot be verified, HOLD with the exact check required. SomePoster is optional, not a dependency; its price, capabilities and DR/dofollow/ranking claims remain unverified.

Draft one useful, native item answering a genuine audience question, with a contextual source link to a relevant owned target and a clear reason to follow it. Preview the exact text and target; obtain explicit authorization for that exact publication before posting. Do not bulk syndicate, disguise self-publication as earned coverage, or send anything merely because the draft is ready.

Only after a separately authorized post, record: platform/account; authorization reference; post URL; target URL; actual rendered anchor text and href; actual link `rel` tokens (or inspected absent attribute), redirects/canonical and observation time; observed indexing status/method/date (UNKNOWN if not observable); tagged referral sessions and qualified referrals under a declared qualification rule, attribution window and consent limits; minutes spent; and any tool cost. Never label a link dofollow from vendor copy or assume indexing from a successful fetch. Before the test choose a bounded observation window, effort cap and qualified-referral/value threshold. At recheck compare observed qualified referrals/value with effort/cost; CONTINUE only with evidence meeting the threshold, STOP when not useful, or INCONCLUSIVE when indexing/measurement/access is unavailable. Do not infer ranking lift or guaranteed future value from one post. Output the unsent draft/test card first, then an observed post→target/effort record only if authorization and observations exist.

### Conditional small-app search acquisition route (060)

Use only when the product is a verified useful app in an established utility/software category with defensible buyer demand. Check that the claimed task is genuinely solved and that older App Store competitors actually neglect the relevant web intent; age or an App Store presence alone is not evidence of an opportunity. If utility, demand, competitor coverage or conversion measurement is unverified, HOLD the claim and name the collection needed; do not build a product or automate a workflow under this skill.

At a bounded, agreed research interval, distinguish **Keyword Planner or another keyword source's ideas/volume estimates** from **the owned site's GSC observed impressions, clicks, page and query rows**. A planner estimate is not the site's performance, and GSC is not total market demand. Select one high-intent neglected query, inspect its buyer task and current results, and check existing URLs first. Refresh the matching page where possible; otherwise prepare one genuinely useful intent-specific guide with verified product steps/proof, contextual internal links from relevant existing pages and a natural app-download CTA matching the reader's task. No daily publication quota, paid connector, new automation or revenue/conversion promise follows from the source case.

Map one consistent cohort and observation window through **reader/page views → CTA clicks → app downloads → purchases**. Record page/guide URL, query/channel/country/device where observed, CTA destination/tag, event definitions, event counts, app-store/deep-link attribution method and window, and purchase eligibility/refunds. Keep page views distinct from unique readers; calculate CTA click rate, download conversion and purchase conversion only with explicit compatible denominators and linked events. Do not join aggregate web and app counts as if they were the same people. Cross-device gaps, consent, store privacy, delayed purchase, repeat visits and unlinked downloads stay explicit UNKNOWN or unlinked; downloads are not purchases, activation or revenue. Deliver one guide/CTA brief plus a cohort worksheet and a scheduled-by-owner recheck proposal; no scheduling, publishing or app changes are implied.

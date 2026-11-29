---
repo: "boringmarketer/boring-marketing-skills"
url: "https://github.com/boringmarketer/boring-marketing-skills"
description: "(none)"
commit: "bd5aaedab443"
source_items: []
---

<a id="repo-boringmarketer-boring-marketing-skills"></a>

# boringmarketer/boring-marketing-skills

- **URL:** https://github.com/boringmarketer/boring-marketing-skills
- **Description:** (none)
- **Requested directly by Vijay** (29 Nov 2026) for this compendium. README, every `SKILL.md`, and every other file inside the skill folders (references, templates, assets, scripts) are included in full. Only `evals/` test-case data is left out.
- **Fetched at commit:** `bd5aaedab443` (2026-11-17T17:53:58-05:00)

##### README (README.md)

###### Boring Marketing Skills

Free marketing skills for your AI agent: research, positioning, copy, pages, SEO, AI search, ads, email and content, plus a deep pack for local businesses and the people who market them.

32 skills for Claude Code, Codex, Cursor and other agents. They were built from real campaigns, and every one works without a paid tool. MIT licensed.

Made by James Dickerson ([@boringmarketer](https://x.com/boringmarketer)). More at [boringmarketing.com](https://boringmarketing.com). Need clients to use this on? [boringfunnels.com](https://boringfunnels.com) finds local businesses losing customers (I make it). Want agents built for your team? [Work with us](https://boringmarketing.com/#work).

Want the bigger picture? The free [forward-deployed marketing playbook](https://boringmarketing.com/playbook) is 49 boards on building the marketing brain your agents run on, with these skills as the context layer.

###### Install

Any agent (Claude Code, Codex, Cursor and others):

```bash
npx skills add boringmarketer/boring-marketing-skills
```

Claude Code plugin:

```
/plugin marketplace add boringmarketer/boring-marketing-skills
/plugin install boring-marketing@boring-marketing-skills
```

Then type `/start-here` and name the business. It reads the site and the reviews, writes the brand files every other skill uses, and tells you which skill to run next. The first run takes about 3 minutes.

###### The skills

Grouped by stage, in the order a customer meets a business.

###### Start here

| Skill | What it does |
|---|---|
| `start-here` | Reads the business (yours or a client's), writes the brand files, and routes you to the next skill |
| `brand-voice` | Pulls the voice from the site and reviews so every page and post sounds like the business |
| `positioning-angles` | Finds the angle and the offer that make them the obvious call |
| `audience-research` | Reads reviews, forums and competitors for the words customers actually use |
| `competitive-intel` | Sizes up the rivals that show up first, including what their customers complain about |

###### Get found

| Skill | What it does |
|---|---|
| `google-business-profile` | Checks the Google profile against the top 3 in the map pack and writes a month of posts |
| `local-seo-plan` | Decides which services and towns get a page, which get a section, and which to skip |
| `service-area-pages` | Writes town and service pages that aren't the same page with the city swapped |
| `ai-search` | Checks whether ChatGPT, Perplexity and Google's AI name the business, and what to fix if they don't |
| `site-audit` | Crawls the site like Google and the AI crawlers do and ranks the few technical fixes that stop it being found |
| `keyword-research` | Maps what people search, from free autocomplete data, as topics instead of a 5,000-row list |
| `seo-content` | Writes the articles and guides that answer those searches |
| `programmatic-seo` | Builds many pages from one template and a data set, without thin pages |

###### Get chosen

| Skill | What it does |
|---|---|
| `reviews` | Finds where reviews stall, writes the owner replies, and sets up the ask after every job |
| `first-screen-check` | Looks at the site on a phone the way a customer does: is the number, the promise and the proof on the first screen? |
| `landing-page` | Builds a page for one service and one offer, phone first |
| `direct-response-copy` | Writes headlines, offers and pages that get the call |
| `lead-magnet` | Makes the checklist, quote calculator or guide people trade an email for |

###### Get the call

| Skill | What it does |
|---|---|
| `paid-ads` | Writes Google and Meta ads and the test plan for them |
| `google-ads-tracking` | Makes Google Ads count calls and form fills, so it bids on real leads |
| `ads-incrementality-check` | Runs a pause test against the phone log to see if the ads make the phone ring or only take credit |
| `meta-ads` | Sets up the Meta API, launches the campaign and proves the tracking fires |
| `speed-to-lead` | Finds missed calls and slow replies, then sets up the text-back and follow-up |
| `creative` | Makes ad images and short videos with AI image and video models |

###### Bring them back

| Skill | What it does |
|---|---|
| `email-sequences` | Writes the welcome, quote follow-up, review ask and seasonal emails |
| `newsletter` | Plans and writes a newsletter people open |
| `performance-review` | Reads the numbers each month and says what to keep, cut and test |

###### Win clients (for agencies and freelancers)

| Skill | What it does |
|---|---|
| `find-local-clients` | Picks a trade and a town, then ranks the businesses losing the most customers |
| `pitch-the-fix` | Finds the owner and writes a short email about one thing that's broken, with a fix you can sell |

Every skill can keep a separate folder per client. Tell `/start-here` "new client" and it sets one up.

###### Market yourself

| Skill | What it does |
|---|---|
| `social-content` | Writes posts from your own best posts, not generic hooks |
| `long-form-article` | Plans and drafts a long guide with real numbers and named sources |
| `content-atomizer` | Turns one piece into posts for every platform |

###### Found in the work

These skills came out of real campaigns. Three of the findings behind them:

- **The promise isn't on the page.** Most local businesses running ads that promise 24/7 or same-day service don't say it on the first screen of the page the ad opens (hundreds of local sites checked on a phone, Nov 2026). That's `first-screen-check`.
- **The ads were taking credit.** Google credited a Performance Max campaign with most of an account's conversions. Paused, the phone log didn't move. That's `ads-incrementality-check`.
- **One campaign beat three.** On the same small budget, one broad campaign brought leads at a fraction of the cost of the same money split three ways by city. That's in `paid-ads`.

###### What we use

Every skill works with your agent's own web access. When you want more, this is the stack we run, and each skill names the pick at the step where it helps, with the free way first.

| Job | What we use | Cost |
|---|---|---|
| Web search for agents | Exa | Free tier, then pay as you go |
| Read, crawl and extract pages | Firecrawl | Free tier |
| Search volumes, SERPs, keyword data | DataForSEO | Pay as you go |
| Images and GIFs | GPT Image 2.6 (OpenAI) | Pay per image |
| Video | Seedance 2.5, through Higgsfield or Replicate | Pay per clip |
| Presenter and UGC-style ad video | Higgsfield Marketing Studio | Plans with credits |
| Voiceover | ElevenLabs | Free tier, then plans |
| Meta ads | Meta's official Ads MCP server and Ads CLI | Free with an ad account |
| Google Ads | Google Ads API | Free |
| Posting and scheduling | Zernio | Plans |
| Many data APIs, one key | treg | Pay per call |
| Search Console, Business Profile | Google | Free |
| Finding local businesses to pitch | boringfunnels (mine) | Free search, paid Pro |

Keys, setup and what each one unlocks: [TOOLS.md](TOOLS.md).

**About boringfunnels.** I make it, so every skill that mentions it says so on the same line. It never replaces the free path, and no skill needs it.

###### Work with me

The skills are free. If you want more than the skills:

- **Have it built and run for you.** My team embeds with a few companies at a time and builds goal-tied AI agents that run their marketing. [boringmarketing.com](https://boringmarketing.com)
- **Learn to do it and sell it.** The [Boring Marketing community](https://www.skool.com/the-vibe-marketers) is where I teach marketers and agencies the whole playbook.
- **Find clients to use it on.** [boringfunnels.com](https://boringfunnels.com) finds local businesses losing customers (I make it).
- **Read the guides.** Long breakdowns on X at [@boringmarketer](https://x.com/boringmarketer).

###### Updates

New skills land here first. Watch the repo to hear about them, and follow [@boringmarketer](https://x.com/boringmarketer) for the guides.

Found a bug or a skill that gave bad advice? Open an issue with what you asked and what it did.

###### License

MIT. Use it for your business, your clients or your own product.

##### Skill files (32)

- [`skills/ads-incrementality-check/SKILL.md`](skills/01-ads-incrementality-check.md)
- [`skills/ai-search/SKILL.md`](skills/02-ai-search.md)
- [`skills/audience-research/SKILL.md`](skills/03-audience-research.md)
- [`skills/brand-voice/SKILL.md`](skills/04-brand-voice.md)
- [`skills/competitive-intel/SKILL.md`](skills/05-competitive-intel.md)
- [`skills/content-atomizer/SKILL.md`](skills/06-content-atomizer.md)
- [`skills/creative/SKILL.md`](skills/07-creative.md)
- [`skills/direct-response-copy/SKILL.md`](skills/08-direct-response-copy.md)
- [`skills/email-sequences/SKILL.md`](skills/09-email-sequences.md)
- [`skills/find-local-clients/SKILL.md`](skills/10-find-local-clients.md)
- [`skills/first-screen-check/SKILL.md`](skills/11-first-screen-check.md)
- [`skills/google-ads-tracking/SKILL.md`](skills/12-google-ads-tracking.md)
- [`skills/google-business-profile/SKILL.md`](skills/13-google-business-profile.md)
- [`skills/keyword-research/SKILL.md`](skills/14-keyword-research.md)
- [`skills/landing-page/SKILL.md`](skills/15-landing-page.md)
- [`skills/lead-magnet/SKILL.md`](skills/16-lead-magnet.md)
- [`skills/local-seo-plan/SKILL.md`](skills/17-local-seo-plan.md)
- [`skills/long-form-article/SKILL.md`](skills/18-long-form-article.md)
- [`skills/meta-ads/SKILL.md`](skills/19-meta-ads.md)
- [`skills/newsletter/SKILL.md`](skills/20-newsletter.md)
- [`skills/paid-ads/SKILL.md`](skills/21-paid-ads.md)
- [`skills/performance-review/SKILL.md`](skills/22-performance-review.md)
- [`skills/pitch-the-fix/SKILL.md`](skills/23-pitch-the-fix.md)
- [`skills/positioning-angles/SKILL.md`](skills/24-positioning-angles.md)
- [`skills/programmatic-seo/SKILL.md`](skills/25-programmatic-seo.md)
- [`skills/reviews/SKILL.md`](skills/26-reviews.md)
- [`skills/seo-content/SKILL.md`](skills/27-seo-content.md)
- [`skills/service-area-pages/SKILL.md`](skills/28-service-area-pages.md)
- [`skills/site-audit/SKILL.md`](skills/29-site-audit.md)
- [`skills/social-content/SKILL.md`](skills/30-social-content.md)
- [`skills/speed-to-lead/SKILL.md`](skills/31-speed-to-lead.md)
- [`skills/start-here/SKILL.md`](skills/32-start-here.md)

##### Other skill files (154: references, templates, scripts and system files)

- [`SYSTEM-GUIDE.md`](files/001-system-guide-md.md)
- [`TOOLS.md`](files/002-tools-md.md)
- [`_system/CONVENTIONS.md`](files/003-system-conventions-md.md)
- [`_system/brand-memory.md`](files/004-system-brand-memory-md.md)
- [`_system/output-format.md`](files/005-system-output-format-md.md)
- [`agents/research.md`](files/006-agents-research-md.md)
- [`automations/routines/ai-citation-monitor.md`](files/007-automations-routines-ai-citation-monitor-md.md)
- [`automations/routines/brand-health-check.md`](files/008-automations-routines-brand-health-check-md.md)
- [`automations/routines/monthly-performance-review.md`](files/009-automations-routines-monthly-performance-review-md.md)
- [`automations/routines/weekly-competitor-watch.md`](files/010-automations-routines-weekly-competitor-watch-md.md)
- [`automations/routines/weekly-content-ritual.md`](files/011-automations-routines-weekly-content-ritual-md.md)
- [`automations/workflows/campaign-fanout.md`](files/012-automations-workflows-campaign-fanout-md.md)
- [`automations/workflows/full-funnel-build.md`](files/013-automations-workflows-full-funnel-build-md.md)
- [`skills/ads-incrementality-check/references/pause-test-worksheet.md`](files/014-skills-ads-incrementality-check-references-pause-test-worksheet-md.md)
- [`skills/ads-incrementality-check/scripts/call_log.py`](files/015-skills-ads-incrementality-check-scripts-call-log-py.md)
- [`skills/ai-search/references/aeo-facts.md`](files/016-skills-ai-search-references-aeo-facts-md.md)
- [`skills/ai-search/references/aeo-judgment.md`](files/017-skills-ai-search-references-aeo-judgment-md.md)
- [`skills/ai-search/references/audit-examples.md`](files/018-skills-ai-search-references-audit-examples-md.md)
- [`skills/ai-search/references/local-ai-facts.md`](files/019-skills-ai-search-references-local-ai-facts-md.md)
- [`skills/ai-search/references/local-prompt-sets.md`](files/020-skills-ai-search-references-local-prompt-sets-md.md)
- [`skills/audience-research/references/voc-mining-judgment.md`](files/021-skills-audience-research-references-voc-mining-judgment-md.md)
- [`skills/brand-voice/references/ai-tells.md`](files/022-skills-brand-voice-references-ai-tells-md.md)
- [`skills/brand-voice/references/voice-extraction-judgment.md`](files/023-skills-brand-voice-references-voice-extraction-judgment-md.md)
- [`skills/competitive-intel/references/local-teardown.md`](files/024-skills-competitive-intel-references-local-teardown-md.md)
- [`skills/competitive-intel/references/teardown-judgment.md`](files/025-skills-competitive-intel-references-teardown-judgment-md.md)
- [`skills/content-atomizer/references/platform-facts.md`](files/026-skills-content-atomizer-references-platform-facts-md.md)
- [`skills/content-atomizer/references/platform-templates.md`](files/027-skills-content-atomizer-references-platform-templates-md.md)
- [`skills/content-atomizer/references/slop-patterns.md`](files/028-skills-content-atomizer-references-slop-patterns-md.md)
- [`skills/creative/modes/ad-creative.md`](files/029-skills-creative-modes-ad-creative-md.md)
- [`skills/creative/modes/motion-ads.md`](files/030-skills-creative-modes-motion-ads-md.md)
- [`skills/creative/modes/product-photo.md`](files/031-skills-creative-modes-product-photo-md.md)
- [`skills/creative/modes/product-video.md`](files/032-skills-creative-modes-product-video-md.md)
- [`skills/creative/modes/social-graphics.md`](files/033-skills-creative-modes-social-graphics-md.md)
- [`skills/creative/modes/talking-head.md`](files/034-skills-creative-modes-talking-head-md.md)
- [`skills/creative/references/MODEL_REGISTRY.md`](files/035-skills-creative-references-model-registry-md.md)
- [`skills/creative/references/VISUAL_INTELLIGENCE.md`](files/036-skills-creative-references-visual-intelligence-md.md)
- [`skills/creative/references/ad-formats.md`](files/037-skills-creative-references-ad-formats-md.md)
- [`skills/creative/references/api-workflow.md`](files/038-skills-creative-references-api-workflow-md.md)
- [`skills/creative/references/hooks.md`](files/039-skills-creative-references-hooks-md.md)
- [`skills/creative/references/model-routing.md`](files/040-skills-creative-references-model-routing-md.md)
- [`skills/creative/references/motion-ads-starter.html`](files/041-skills-creative-references-motion-ads-starter-html.md)
- [`skills/creative/scripts/ad_library.py`](files/042-skills-creative-scripts-ad-library-py.md)
- [`skills/creative/scripts/verify_models.sh`](files/043-skills-creative-scripts-verify-models-sh.md)
- [`skills/direct-response-copy/references/COPYWRITING_PLAYBOOK.md`](files/044-skills-direct-response-copy-references-copywriting-playbook-md.md)
- [`skills/direct-response-copy/references/block-grammar.md`](files/045-skills-direct-response-copy-references-block-grammar-md.md)
- [`skills/direct-response-copy/references/calibration-anchors.md`](files/046-skills-direct-response-copy-references-calibration-anchors-md.md)
- [`skills/direct-response-copy/references/local-patterns.md`](files/047-skills-direct-response-copy-references-local-patterns-md.md)
- [`skills/direct-response-copy/references/worked-example.md`](files/048-skills-direct-response-copy-references-worked-example-md.md)
- [`skills/email-sequences/references/cold-outbound.md`](files/049-skills-email-sequences-references-cold-outbound-md.md)
- [`skills/email-sequences/references/deliverability-2026.md`](files/050-skills-email-sequences-references-deliverability-2026-md.md)
- [`skills/email-sequences/references/esp-apis.md`](files/051-skills-email-sequences-references-esp-apis-md.md)
- [`skills/email-sequences/references/local-templates.md`](files/052-skills-email-sequences-references-local-templates-md.md)
- [`skills/email-sequences/scripts/deliverability_check.sh`](files/053-skills-email-sequences-scripts-deliverability-check-sh.md)
- [`skills/find-local-clients/references/free-sources-facts.md`](files/054-skills-find-local-clients-references-free-sources-facts-md.md)
- [`skills/find-local-clients/references/scoring.md`](files/055-skills-find-local-clients-references-scoring-md.md)
- [`skills/find-local-clients/scripts/places_search.py`](files/056-skills-find-local-clients-scripts-places-search-py.md)
- [`skills/find-local-clients/scripts/site_check.py`](files/057-skills-find-local-clients-scripts-site-check-py.md)
- [`skills/first-screen-check/references/checks.md`](files/058-skills-first-screen-check-references-checks-md.md)
- [`skills/first-screen-check/references/site-faults.md`](files/059-skills-first-screen-check-references-site-faults-md.md)
- [`skills/first-screen-check/scripts/page_facts.py`](files/060-skills-first-screen-check-scripts-page-facts-py.md)
- [`skills/google-ads-tracking/references/api-path.md`](files/061-skills-google-ads-tracking-references-api-path-md.md)
- [`skills/google-ads-tracking/references/google-ads-facts.md`](files/062-skills-google-ads-tracking-references-google-ads-facts-md.md)
- [`skills/google-business-profile/references/audit-fields.md`](files/063-skills-google-business-profile-references-audit-fields-md.md)
- [`skills/google-business-profile/references/gbp-facts.md`](files/064-skills-google-business-profile-references-gbp-facts-md.md)
- [`skills/google-business-profile/references/post-craft.md`](files/065-skills-google-business-profile-references-post-craft-md.md)
- [`skills/keyword-research/references/coverage-map.md`](files/066-skills-keyword-research-references-coverage-map-md.md)
- [`skills/keyword-research/references/facts.md`](files/067-skills-keyword-research-references-facts-md.md)
- [`skills/keyword-research/references/topic-plays.md`](files/068-skills-keyword-research-references-topic-plays-md.md)
- [`skills/keyword-research/scripts/suggest.py`](files/069-skills-keyword-research-scripts-suggest-py.md)
- [`skills/landing-page/references/landing-page-build.md`](files/070-skills-landing-page-references-landing-page-build-md.md)
- [`skills/landing-page/references/local-pages.md`](files/071-skills-landing-page-references-local-pages-md.md)
- [`skills/lead-magnet/references/ai-era-magnets.md`](files/072-skills-lead-magnet-references-ai-era-magnets-md.md)
- [`skills/lead-magnet/references/info-product-magnets.md`](files/073-skills-lead-magnet-references-info-product-magnets-md.md)
- [`skills/lead-magnet/references/interactive-build.md`](files/074-skills-lead-magnet-references-interactive-build-md.md)
- [`skills/lead-magnet/references/local-magnets.md`](files/075-skills-lead-magnet-references-local-magnets-md.md)
- [`skills/lead-magnet/references/psychology.md`](files/076-skills-lead-magnet-references-psychology-md.md)
- [`skills/lead-magnet/references/report-zap.md`](files/077-skills-lead-magnet-references-report-zap-md.md)
- [`skills/lead-magnet/references/saas-magnets.md`](files/078-skills-lead-magnet-references-saas-magnets-md.md)
- [`skills/lead-magnet/references/services-magnets.md`](files/079-skills-lead-magnet-references-services-magnets-md.md)
- [`skills/local-seo-plan/references/decision-examples.md`](files/080-skills-local-seo-plan-references-decision-examples-md.md)
- [`skills/local-seo-plan/references/quality-bar.md`](files/081-skills-local-seo-plan-references-quality-bar-md.md)
- [`skills/local-seo-plan/references/reading-local-data.md`](files/082-skills-local-seo-plan-references-reading-local-data-md.md)
- [`skills/local-seo-plan/references/recovery-lessons.md`](files/083-skills-local-seo-plan-references-recovery-lessons-md.md)
- [`skills/long-form-article/references/images.md`](files/084-skills-long-form-article-references-images-md.md)
- [`skills/long-form-article/references/platform-notes.md`](files/085-skills-long-form-article-references-platform-notes-md.md)
- [`skills/long-form-article/references/research-sources.md`](files/086-skills-long-form-article-references-research-sources-md.md)
- [`skills/long-form-article/references/structure.md`](files/087-skills-long-form-article-references-structure-md.md)
- [`skills/long-form-article/references/writing-rules.md`](files/088-skills-long-form-article-references-writing-rules-md.md)
- [`skills/long-form-article/references/x-articles-build.md`](files/089-skills-long-form-article-references-x-articles-build-md.md)
- [`skills/long-form-article/scripts/scan.py`](files/090-skills-long-form-article-scripts-scan-py.md)
- [`skills/meta-ads/references/browser.md`](files/091-skills-meta-ads-references-browser-md.md)
- [`skills/meta-ads/references/creative.md`](files/092-skills-meta-ads-references-creative-md.md)
- [`skills/meta-ads/references/meta-facts.md`](files/093-skills-meta-ads-references-meta-facts-md.md)
- [`skills/meta-ads/references/publishing.md`](files/094-skills-meta-ads-references-publishing-md.md)
- [`skills/meta-ads/references/setup.md`](files/095-skills-meta-ads-references-setup-md.md)
- [`skills/meta-ads/references/tracking.md`](files/096-skills-meta-ads-references-tracking-md.md)
- [`skills/meta-ads/scripts/campaign.example.json`](files/097-skills-meta-ads-scripts-campaign-example-json.md)
- [`skills/meta-ads/scripts/campaign.mjs`](files/098-skills-meta-ads-scripts-campaign-mjs.md)
- [`skills/meta-ads/scripts/preflight.mjs`](files/099-skills-meta-ads-scripts-preflight-mjs.md)
- [`skills/meta-ads/scripts/verify-tracking.js`](files/100-skills-meta-ads-scripts-verify-tracking-js.md)
- [`skills/newsletter/references/archetype-patterns.md`](files/101-skills-newsletter-references-archetype-patterns-md.md)
- [`skills/newsletter/references/newsletter-strategy.md`](files/102-skills-newsletter-references-newsletter-strategy-md.md)
- [`skills/paid-ads/references/ads-judgment.md`](files/103-skills-paid-ads-references-ads-judgment-md.md)
- [`skills/paid-ads/references/platform-specs.md`](files/104-skills-paid-ads-references-platform-specs-md.md)
- [`skills/performance-review/references/metrics-judgment.md`](files/105-skills-performance-review-references-metrics-judgment-md.md)
- [`skills/pitch-the-fix/references/email-rubric.md`](files/106-skills-pitch-the-fix-references-email-rubric-md.md)
- [`skills/pitch-the-fix/references/fix-menu.md`](files/107-skills-pitch-the-fix-references-fix-menu-md.md)
- [`skills/pitch-the-fix/references/owner-lookup.md`](files/108-skills-pitch-the-fix-references-owner-lookup-md.md)
- [`skills/positioning-angles/references/aeo-positioning.md`](files/109-skills-positioning-angles-references-aeo-positioning-md.md)
- [`skills/positioning-angles/references/angle-frameworks.md`](files/110-skills-positioning-angles-references-angle-frameworks-md.md)
- [`skills/positioning-angles/references/dunford-positioning.md`](files/111-skills-positioning-angles-references-dunford-positioning-md.md)
- [`skills/positioning-angles/references/hormozi-offer.md`](files/112-skills-positioning-angles-references-hormozi-offer-md.md)
- [`skills/positioning-angles/references/schwartz-sophistication.md`](files/113-skills-positioning-angles-references-schwartz-sophistication-md.md)
- [`skills/positioning-angles/references/unique-mechanism.md`](files/114-skills-positioning-angles-references-unique-mechanism-md.md)
- [`skills/programmatic-seo/references/pseo-judgment.md`](files/115-skills-programmatic-seo-references-pseo-judgment-md.md)
- [`skills/reviews/references/ask-playbook.md`](files/116-skills-reviews-references-ask-playbook-md.md)
- [`skills/reviews/references/reply-playbook.md`](files/117-skills-reviews-references-reply-playbook-md.md)
- [`skills/reviews/references/review-policy-facts.md`](files/118-skills-reviews-references-review-policy-facts-md.md)
- [`skills/seo-content/references/ai-search-facts.md`](files/119-skills-seo-content-references-ai-search-facts-md.md)
- [`skills/seo-content/references/eeat-examples.md`](files/120-skills-seo-content-references-eeat-examples-md.md)
- [`skills/seo-content/references/humanize.md`](files/121-skills-seo-content-references-humanize-md.md)
- [`skills/seo-content/references/worked-example.md`](files/122-skills-seo-content-references-worked-example-md.md)
- [`skills/service-area-pages/references/page-anatomy.md`](files/123-skills-service-area-pages-references-page-anatomy-md.md)
- [`skills/service-area-pages/references/technical-checks.md`](files/124-skills-service-area-pages-references-technical-checks-md.md)
- [`skills/service-area-pages/scripts/overlap.py`](files/125-skills-service-area-pages-scripts-overlap-py.md)
- [`skills/site-audit/references/checks.md`](files/126-skills-site-audit-references-checks-md.md)
- [`skills/site-audit/references/crawler-facts.md`](files/127-skills-site-audit-references-crawler-facts-md.md)
- [`skills/site-audit/references/schema-and-entity.md`](files/128-skills-site-audit-references-schema-and-entity-md.md)
- [`skills/site-audit/scripts/crawl_audit.py`](files/129-skills-site-audit-scripts-crawl-audit-py.md)
- [`skills/social-content/references/pattern-extraction.md`](files/130-skills-social-content-references-pattern-extraction-md.md)
- [`skills/social-content/references/platform-facts.md`](files/131-skills-social-content-references-platform-facts-md.md)
- [`skills/social-content/references/post-craft.md`](files/132-skills-social-content-references-post-craft-md.md)
- [`skills/speed-to-lead/references/call-log-recipe.md`](files/133-skills-speed-to-lead-references-call-log-recipe-md.md)
- [`skills/speed-to-lead/references/speed-evidence.md`](files/134-skills-speed-to-lead-references-speed-evidence-md.md)
- [`skills/speed-to-lead/references/text-back-and-follow-up.md`](files/135-skills-speed-to-lead-references-text-back-and-follow-up-md.md)
- [`skills/speed-to-lead/scripts/call_log.py`](files/136-skills-speed-to-lead-scripts-call-log-py.md)
- [`skills/start-here/references/brand-memory.md`](files/137-skills-start-here-references-brand-memory-md.md)
- [`skills/start-here/references/deep-foundation.md`](files/138-skills-start-here-references-deep-foundation-md.md)
- [`skills/start-here/references/output-format.md`](files/139-skills-start-here-references-output-format-md.md)
- [`skills/start-here/references/proposal-template.md`](files/140-skills-start-here-references-proposal-template-md.md)
- [`skills/start-here/references/schemas/ad-matrix.schema.json`](files/141-skills-start-here-references-schemas-ad-matrix-schema-json.md)
- [`skills/start-here/references/schemas/brand-manifest.schema.json`](files/142-skills-start-here-references-schemas-brand-manifest-schema-json.md)
- [`skills/start-here/references/schemas/campaign-brief.schema.json`](files/143-skills-start-here-references-schemas-campaign-brief-schema-json.md)
- [`skills/start-here/references/schemas/content-brief.schema.json`](files/144-skills-start-here-references-schemas-content-brief-schema-json.md)
- [`skills/start-here/references/schemas/email-sequence-summary.schema.json`](files/145-skills-start-here-references-schemas-email-sequence-summary-schema.md)
- [`skills/start-here/references/schemas/keyword-plan.schema.json`](files/146-skills-start-here-references-schemas-keyword-plan-schema-json.md)
- [`skills/start-here/references/schemas/voc.schema.json`](files/147-skills-start-here-references-schemas-voc-schema-json.md)
- [`skills/start-here/references/schemas/voice-profile.schema.json`](files/148-skills-start-here-references-schemas-voice-profile-schema-json.md)
- [`skills/start-here/references/site-review.md`](files/149-skills-start-here-references-site-review-md.md)
- [`skills/start-here/references/taste-loop.md`](files/150-skills-start-here-references-taste-loop-md.md)
- [`skills/start-here/references/workflows.md`](files/151-skills-start-here-references-workflows-md.md)
- [`skills/start-here/scripts/brand_context.py`](files/152-skills-start-here-scripts-brand-context-py.md)
- [`skills/start-here/scripts/capability.py`](files/153-skills-start-here-scripts-capability-py.md)
- [`skills/start-here/scripts/route.py`](files/154-skills-start-here-scripts-route-py.md)


---

Linked from: requested directly by Vijay · [← All repos](../README.md)

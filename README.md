# Autonomous Companies: marketing, sales, copy, content, video & design compendium

Internal reference archive for **Autonomous Companies**: marketing, growth, SEO/AEO and AI visibility, sales/GTM, paid ads, copywriting,
content, video and design material shared in the private Slack channel #autonomous-companies, plus the GitHub repos and agent skills those
posts link to. It is a navigable split of a single compendium file; nothing has been summarised or rewritten.

> Third-party content. All rights stay with the original authors. Internal reference only; do not redistribute. See [ATTRIBUTION.md](ATTRIBUTION.md).

## Provenance

*Compiled 29 Nov 2026 from the private Slack channel #autonomous-companies (Pass 2 + Pass 3). Companion file: `pass1-categorized.md` (every item in the channel, categorised).*

The unsplit original is kept byte-for-byte at [`source/compendium-v1.md`](source/compendium-v1.md)
(sha256 `de3eaad26350d45287a5a11877b5caad957bc995932fd68a2e2c86acb9ac03b8`).

Vijay has been dropping reference material for Autonomous Companies into #autonomous-companies since 17 Nov 2026. The channel holds **132 items** (132 messages, one link or file each). Pass 1 sorted every item into one of 15 categories. This file is Pass 2 and Pass 3, covering the **88 items** about marketing, growth, SEO/AEO, sales/GTM, paid ads, copywriting, content and social, video and motion, and design/UI.

Each item has the date it was shared, Vijay's note, the full post text verbatim, the author's own follow-up thread posts, any quoted post, and any X Article (shared or quoted) in full. Images and videos are saved in `images/` and embedded where they appear. Nothing is summarised or deduplicated: re-shares and repeated quotes are reproduced each time. Anything that couldn't be retrieved is marked where it would go and listed under [Gaps and limits](#gaps).

**Counts**

- Channel items: 132 · Pass-2 subset: 88
- Subset by category: Marketing & Growth: 13 · SEO, AEO & AI visibility: 13 · Sales, GTM & outbound: 4 · Paid ads & ad creative: 12 · Copywriting: 7 · Content & Social: 14 · Video & motion creative: 17 · Design/UI: 5 · MCP/tooling & dev infra: 2 · Other: 1
- X Articles reproduced in full (shared + quoted, counting repeats): 43
- Media saved: 370 images and 86 videos (456 files)
- Linked repos (Pass 3): 118 repos (including the 3 skill repos Vijay asked for: Illyism/seo-skills, boringmarketer/boring-marketing-skills, coreyhaines31/marketingskills), 118 READMEs, 432 SKILL.md files in full, 513 other skill-folder files from the 3 requested repos, and 1273 developer/template SKILL.md files listed by path
- Length: about 1,916,404 words in total (Pass-2 items about 172,200 words of source text, plus OCR and the Pass-3 READMEs and skills)

## Counts

- Items: **88** across 10 category folders, plus **1** standalone X Article in [`articles/`](articles/)
- Linked repos: **118**, with **432** full `SKILL.md` files and **513** other skill-folder files
- Media: images with a recorded original URL link to it; images and videos without one are marked `[image: … — not included in this export]` / `[video: …]` and listed in [`data/missing-assets.json`](data/missing-assets.json) (161 entries)

## Start here

- [How I Rank in AI Everywhere (432,000 AI Mentions) — Julian Goldie SEO](articles/juliangoldie--how-i-rank-in-ai-everywhere/article.md) (standalone article, added 29 Nov 2026)
- [#24. X Article: "10/10 AI Visibility Growth with Fable 5.2": 232 SEO/AI-visibility tactics behind 170,000 AI mentions, ranked (also re-shared on 22 Nov)](items/02-seo-aeo-ai-visibility/024-x-article-10-10-ai-visibility-growth-with-fable-5-2-232-seo.md)
- [#131. X Article: "SEO Engineering: One Bot, Five Departments, an Entire Agency" (note: include with the "SEO swarm")](items/02-seo-aeo-ai-visibility/131-x-article-seo-engineering-one-bot-five-departments-an.md)
- [#58. X Article: "Breakdown Of Ramp's $60B Outbound GTM Strategy"](items/03-sales-gtm-outbound/058-x-article-breakdown-of-ramp-s-60b-outbound-gtm-strategy.md)
- [#91. X Article: "Breakdown Of Databricks' $190B GTM Strategy"](items/03-sales-gtm-outbound/091-x-article-breakdown-of-databricks-190b-gtm-strategy.md)
- [#75. Attached memo (40 KB .md): "How Instinct launched, and how Autonomous Companies can use the playbook", a founder research memo for Vijay](items/01-marketing-growth/075-attached-memo-40-kb-md-how-instinct-launched-and-how.md)
- [#21. X Article: "How to Build an AI Head of Content (The Full Playbook)": an AI that researches your market, pitches what to publish and preps the week's content](items/06-content-social/021-x-article-how-to-build-an-ai-head-of-content-the-full.md)
- [#79. X Article: "How to Build an In-House AI Ad Team (Full Playbook)" (Pixar, claymation, AI avatars, song ads)](items/04-paid-ads-ad-creative/079-x-article-how-to-build-an-in-house-ai-ad-team-full-playbook.md)
- [#84. X Article: "How $100M brands build listicles (the king of DTC pre-sell pages)"](items/05-copywriting/084-x-article-how-100m-brands-build-listicles-the-king-of-dtc.md)
- [#30. X Article: "Motion Design with Fable 5.2: From One Prompt to a Finished Film (Full Course)"](items/07-video-motion-creative/030-x-article-motion-design-with-fable-5-2-from-one-prompt-to-a.md)
- [Illyism/seo-skills](repos/Illyism--seo-skills/README.md) (31 skills)
- [boringmarketer/boring-marketing-skills](repos/boringmarketer--boring-marketing-skills/README.md) (32 skills)
- [coreyhaines31/marketingskills](repos/coreyhaines31--marketingskills/README.md) (53 skills)

## How to navigate

- [INDEX.md](INDEX.md): one table of all 88 items (title, category, author, date shared, source link, file).
- [REPOS.md](REPOS.md): one table of all 118 repos (description, skill count, which items link to it).
- `items/<NN-category>/`: one file per item, named `<item number>-<slug>.md`, with YAML front matter (id, title, category, author, handle,
  posted, source_url, saved_note). Each folder has a README listing its items.
- `repos/<owner>--<repo>/`: upstream README plus `skills/` (full SKILL.md files) and `files/` (other skill-folder files).
- `data/`: `items.json`, `repos.json`, `missing-assets.json` for scripts and agents.

Headings inside each item and repo file are demoted one level so the file title is the only H1. Links between items and repos
(`#item-N`, `#repo-…`) have been rewritten to relative file links.

| Folder | Category | Items |
|---|---|---:|
| [`items/01-marketing-growth/`](items/01-marketing-growth/README.md) | Marketing & Growth | 13 |
| [`items/02-seo-aeo-ai-visibility/`](items/02-seo-aeo-ai-visibility/README.md) | SEO, AEO & AI visibility | 13 |
| [`items/03-sales-gtm-outbound/`](items/03-sales-gtm-outbound/README.md) | Sales, GTM & outbound | 4 |
| [`items/04-paid-ads-ad-creative/`](items/04-paid-ads-ad-creative/README.md) | Paid ads & ad creative | 12 |
| [`items/05-copywriting/`](items/05-copywriting/README.md) | Copywriting | 7 |
| [`items/06-content-social/`](items/06-content-social/README.md) | Content & Social | 14 |
| [`items/07-video-motion-creative/`](items/07-video-motion-creative/README.md) | Video & motion creative | 17 |
| [`items/08-design-ui/`](items/08-design-ui/README.md) | Design/UI | 5 |
| [`items/09-mcp-tooling-dev-infra/`](items/09-mcp-tooling-dev-infra/README.md) | MCP/tooling & dev infra (marketing-relevant) | 2 |
| [`items/10-other/`](items/10-other/README.md) | Unretrievable | 1 |

## Gaps and limits

- **Videos are saved, not transcribed.** Every attached or embedded video is downloaded as an MP4 next to its thumbnail, but what is said or shown in it is not written out.
- **Images in posts carry OCR text** in a collapsible block under each image (machine-read with Tesseract; errors are possible, and the image itself is the source). Article images are embedded without OCR.
- **Embedded posts inside Articles** are shown as quoted text with their media; when an embedded post is itself an Article, only its title and link are given.
- **Same-author threads:** follow-up replies by the original author were found with an X full-archive search and are included in order; replies by other people are not.

- [Item 20](items/04-paid-ads-ad-creative/020-gethookd-shared-ad-board-ugc-consumer-app-ads-4-5-alex-olim.md): GetHookd board ads load client-side; only the board title was retrievable
- [Item 63](items/04-paid-ads-ad-creative/063-applovin-mobile-ad-network-reaching-a-billion-daily-users.md): homepage only; AppLovin's site blocks most automated fetches, so the text is from the page HTML
- [Item 111](items/10-other/111-post-by-ryangrowthh-protected-account-content-not.md): protected account; post not retrievable
- Repo nexu-io/open-design: 530 SKILL.md files listed by path, not reproduced
- Repo remotion-dev/remotion: 83 SKILL.md files listed by path, not reproduced
- Repo BabylonJS/Babylon.js: 4 SKILL.md files listed by path, not reproduced
- Repo nexu-io/openmotion: 432 SKILL.md files listed by path, not reproduced
- Repo penpot/penpot: 27 SKILL.md files listed by path, not reproduced
- Repo tldraw/tldraw: 30 SKILL.md files listed by path, not reproduced
- Repo vercel-labs/agent-browser: 12 SKILL.md files listed by path, not reproduced
- Repo activepieces/activepieces: 16 SKILL.md files listed by path, not reproduced
- Repo All-Hands-AI/OpenHands: 8 SKILL.md files listed by path, not reproduced
- Repo block/goose: 1 SKILL.md files listed by path, not reproduced
- Repo ComposioHQ/composio: 23 SKILL.md files listed by path, not reproduced
- Repo langgenius/dify: 5 SKILL.md files listed by path, not reproduced
- Repo modelcontextprotocol/servers: 11 SKILL.md files listed by path, not reproduced
- Repo triggerdotdev/trigger.dev: 17 SKILL.md files listed by path, not reproduced
- Repo windmill-labs/windmill: 70 SKILL.md files listed by path, not reproduced
- Repo atuinsh/atuin: 2 SKILL.md files listed by path, not reproduced
- Repo shadcn-ui/ui: 2 SKILL.md files listed by path, not reproduced

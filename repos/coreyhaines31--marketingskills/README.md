---
repo: "coreyhaines31/marketingskills"
url: "https://github.com/coreyhaines31/marketingskills"
description: "Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering."
commit: "2bf95edb4ebd"
source_items: [10, 13]
---

<a id="repo-coreyhaines31-marketingskills"></a>

# coreyhaines31/marketingskills

- **URL:** https://github.com/coreyhaines31/marketingskills
- **Description:** Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering.
- **Requested directly by Vijay** (29 Nov 2026) for this compendium. README, every `SKILL.md`, and every other file inside the skill folders (references, templates, assets, scripts) are included in full. Only `evals/` test-case data is left out.
- **Linked from:** [item 10](../../items/01-marketing-growth/010-marketing-skills-com-corey-haines-free-mit-library-of-53.md) — marketing-skills.com: Corey Haines' free MIT library of 53 marketing agent skills (SEO, AI search, copy, CRO, ; [item 13](../../items/01-marketing-growth/013-corey-haines-adds-20-more-ai-agent-marketing-use-cases-win.md) — Corey Haines adds 20 more AI-agent marketing use cases (win-loss mining, pSEO…), quoting @businessbarista's "1
- **Fetched at commit:** `2bf95edb4ebd` (2026-11-26T09:50:38-08:00)

##### README (README.md)

###### Marketing Skills for AI Agents

A collection of AI agent skills focused on marketing tasks. Built for technical marketers and founders who want AI coding agents to help with conversion optimization, copywriting, SEO, analytics, and growth engineering. Works with Claude Code, OpenAI Codex, Cursor, Windsurf, and any agent that supports the [Agent Skills spec](https://agentskills.io).

Built by [Corey Haines](https://corey.co?ref=marketingskills). Need hands-on help? Check out [Conversion Factory](https://conversionfactory.co?ref=marketingskills) — Corey's agency for conversion optimization, landing pages, and growth strategy. Want to learn more about marketing? Subscribe to [Swipe Files](https://swipefiles.com?ref=marketingskills). Want to get dangerously good at using AI for marketing? Check out [AI Marketing Training](https://conversionfactory.co/offers/ai-marketing-training?ref=marketingskills). Want an autonomous AI agent that uses these skills to be your CMO? Try [Magister](https://magistermarketing.com?ref=marketingskills).

New to the terminal and coding agents? Check out the companion guide [Coding for Marketers](https://codingformarketers.com?ref=marketingskills).

Want your agent to read your marketing accounts? Follow the [guided tool connection workflow](tools/SETUP.md) for scoped credentials and a first read-only result.

**Contributions welcome!** Found a way to improve a skill or have a new one to add? [Open a PR](#contributing).

Run into a problem or have a question? [Open an issue](https://github.com/coreyhaines31/marketingskills/issues) — we're happy to help.

###### Partners

The library is free and MIT-licensed. [Verified Partners](tools/REGISTRY.md#verified-partners) fund the work — vetted, disclosed tool integrations, listed alongside the neutral options and never influencing what the core skills recommend. The full rules and boundaries are in [tools/PARTNERS.md](tools/PARTNERS.md). [Become a partner →](https://marketing-skills.com/sponsorship)

<!-- PARTNERS:START -->
> ◆ **[Converly](https://converly.io)** — *Conversion tracking / attribution.* Server-side conversion tracking that fires when someone submits a form, books a meeting, or starts a chat — passing click IDs and identifiers for Enhanced Conversions (Google) and stronger match quality (Meta), across about 100 tools. CLI + MCP so your agent sets it up in minutes. → [Integration guide](tools/integrations/converly.md)

> ◆ **[Ploy](https://ploy.ai)** — *AI website & growth platform.* AI marketing platform built around a hosted website builder — an in-app agent that builds and publishes pages, PloyDB for pages at scale, routing to add pages to an existing site, built-in analytics and visitor identification, and a CLI for coding agents. → [Integration guide](tools/integrations/ploy.md)

> ◆ **[AIsa](https://aisa.one)** — *SEO, search & social data.* One AIsa key, pay as you go, instead of a subscription to every data platform. Agents get SEO, search, social, and market data from Similarweb, Semrush, Ahrefs, DataForSEO, Tavily, Reddit, X, and more through REST or MCP, and pay only for the calls they make. → [Integration guide](tools/integrations/aisa.md)

> ◆ **[Omnia](https://www.useomnia.com)** — *AI search visibility (AEO).* Omnia tracks how AI engines answer your customers' questions every day: visibility, citations, Share of Voice and sentiment for your brand and competitors. Connect the Omnia MCP to Claude and these skills run on real AI answers data instead of guesses. Or let your Omnia Agent turn it into prioritized work that you review and approve. → [Integration guide](tools/integrations/omnia.md)

> ◆ **[Livestorm](https://livestorm.co)** — *Webinars & virtual events.* Browser-based platform for webinars, virtual events, and online meetings, with registration pages, live engagement, recordings, and analytics. A REST API, webhooks, and an official MCP server let agents create events, manage registrants, and pull attendance data. → [Integration guide](tools/integrations/livestorm.md)
<!-- PARTNERS:END -->

<!-- The Partners block above is generated from partners.json — run `node scripts/sync-partners.mjs` after editing it. -->

###### What are Skills?

Skills are markdown files that give AI agents specialized knowledge and workflows for specific tasks. When you add these to your project, your agent can recognize when you're working on a marketing task and apply the right frameworks and best practices.

###### How Skills Work Together

Skills reference each other and build on shared context. The `product-marketing` skill is the foundation — every other skill checks it first to understand your product, audience, and positioning before doing anything.

```
                            ┌──────────────────────────────────────┐
                            │          product-marketing           │
                            │    (read by all other skills first)  │
                            └──────────────────┬───────────────────┘
                                               │
    ┌──────────────┬─────────────┬─────────────┼─────────────┬──────────────┬──────────────┐
    ▼              ▼             ▼             ▼             ▼              ▼              ▼
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────────┐ ┌──────────┐ ┌─────────────┐ ┌───────────┐
│  SEO &   │ │   CRO    │ │Content & │ │  Paid &    │ │ Growth & │ │  Sales &    │ │ Strategy  │
│ Content  │ │          │ │   Copy   │ │Measurement │ │Retention │ │    GTM      │ │           │
├──────────┤ ├──────────┤ ├──────────┤ ├────────────┤ ├──────────┤ ├─────────────┤ ├───────────┤
│seo-audit │ │cro       │ │copywritin│ │ads         │ │referrals │ │revops       │ │mktg-ideas │
│ai-seo    │ │signup    │ │copy-edit │ │ad-creative │ │free-tools│ │sales-enable │ │mktg-psych │
│site-arch │ │onboarding│ │cold-email│ │ab-testing  │ │churn-    │ │launch       │ │customer-  │
│programm  │ │popups    │ │emails    │ │analytics   │ │ prevent  │ │pricing      │ │ research  │
│schema    │ │paywalls  │ │social    │ │            │ │community │ │competitors  │ │reverse-   │
│content   │ │          │ │video     │ │            │ │lead-magnt│ │comp-profile │ │ eng-mktg  │
│aso       │ │          │ │image     │ │            │ │co-mktg   │ │directory    │ │           │
│link-build│ │          │ │sms       │ │            │ │          │ │prospecting  │ │           │
└────┬─────┘ └────┬─────┘ └────┬─────┘ └─────┬──────┘ └────┬─────┘ └──────┬──────┘ └─────┬─────┘
     │            │            │              │             │              │              │
     └────────────┴─────┬──────┴──────────────┴─────────────┴──────────────┴──────────────┘
                        │
         Skills cross-reference each other:
           copywriting ↔ cro ↔ ab-testing
           revops ↔ sales-enablement ↔ cold-email
           seo-audit ↔ schema ↔ ai-seo
           customer-research → copywriting, cro, competitors
```

See each skill's **Related Skills** section for the full dependency map.

###### Available Skills

<!-- SKILLS:START -->
| Skill | Description |
|-------|-------------|
| [ab-testing](skills/ab-testing/) | When the user wants to plan, run, or read A/B tests, or asks a judgement call on one: is the result real, can we stop,... |
| [ad-creative](skills/ad-creative/) | When the user wants to write or judge ad creative, or asks which ad, hook, or angle to run or kill: headlines, primary... |
| [ads](skills/ads/) | When the user wants to plan, run, or fix paid ads on Google, Meta, and LinkedIn, or asks a judgement call on them: are... |
| [ai-seo](skills/ai-seo/) | When the user wants to get cited and recommended in AI answers (ChatGPT, Perplexity, AI Overviews), or asks why AI... |
| [analytics](skills/analytics/) | When the user wants to set up or audit analytics, or asks whether a metric or number is calculated right, what to... |
| [aso](skills/aso/) | When the user wants to audit or optimize an App Store or Google Play listing, or asks which title, keywords, or... |
| [attribution](skills/attribution/) | When the user wants to work out which marketing drives revenue, or asks whether a channel is really working, which... |
| [churn-prevention](skills/churn-prevention/) | When the user wants to reduce churn, or asks why customers cancel, whether to offer a discount or pause: cancellation... |
| [co-marketing](skills/co-marketing/) | When the user wants co-marketing partners or joint campaigns, or asks whether a partner fits, a size mismatch matters,... |
| [cold-email](skills/cold-email/) | When the user wants to write or run B2B cold outbound, or asks whether an opener, reason to reach out, or email works... |
| [community-marketing](skills/community-marketing/) | When the user wants to build or grow an online community, or asks whether a community is worth it, where to host it, or... |
| [competitor-profiling](skills/competitor-profiling/) | When the user wants to research competitors into dated profiles, or asks what a rival charges, claims, or is doing, or... |
| [competitors](skills/competitors/) | When the user wants to create or audit comparison and alternative pages ('X vs Y', 'X alternative', 'best X... |
| [content-strategy](skills/content-strategy/) | When the user wants to plan content, or asks which topic or piece to prioritize, what to write about, or why posts... |
| [conversion-tracking](skills/conversion-tracking/) | When the user wants to set up, audit, or fix conversion tracking to Google Ads, Meta, GA4, LinkedIn, and TikTok, or... |
| [copy-editing](skills/copy-editing/) | When the user wants to edit, tighten, proofread, or refresh existing copy, or asks whether to keep, cut, or change a... |
| [copywriting](skills/copywriting/) | When the user wants to write or rewrite page copy (homepage, landing, pricing, feature), or asks which headline,... |
| [cro](skills/cro/) | When the user wants more conversions from a page or form, or asks why a page isn't converting, what to change first, or... |
| [customer-research](skills/customer-research/) | When the user wants to run or synthesize customer research, or asks what customer quotes, reviews, or feedback really... |
| [directory-submissions](skills/directory-submissions/) | When the user wants to list a product in startup, SaaS, AI, MCP, and review directories, or asks which directories are... |
| [emails](skills/emails/) | When the user wants to create or improve automated email sequences, or asks what to send, when, or whether an email or... |
| [events](skills/events/) | When the user wants to plan, run, sponsor, or speak at events, or asks whether an event or booth is worth the money:... |
| [free-tools](skills/free-tools/) | When the user wants to plan or build a free tool as marketing, or asks whether a tool idea is worth building or which... |
| [image](skills/image/) | When the user wants to create, generate, edit, or optimize marketing images, or asks which approach to take (generate,... |
| [influencer-marketing](skills/influencer-marketing/) | When the user wants creator, influencer, or ambassador partnerships, or asks which creators fit, what to pay, which... |
| [launch](skills/launch/) | When the user wants to plan a product or feature launch, or asks whether it's ready, when to announce, or how to get... |
| [lead-magnets](skills/lead-magnets/) | When the user wants to plan or improve a lead magnet, or asks what to give away for emails or how much to ask in return... |
| [link-building](skills/link-building/) | When the user wants backlinks and mentions that lift rankings and AI citations, or asks how to get sites to link,... |
| [marketing-council](skills/marketing-council/) | When the user wants several expert takes on a marketing decision, or asks what a famous marketer would say about it: a... |
| [marketing-ideas](skills/marketing-ideas/) | When the user wants marketing ideas or growth tactics for a software product, or asks what to try to get attention or... |
| [marketing-loops](skills/marketing-loops/) | When the user wants a recurring marketing job an AI agent runs on a cadence or trigger, or asks what a weekly or daily... |
| [marketing-plan](skills/marketing-plan/) | When the user wants a full marketing or go-to-market plan for a client, an advised company, or their own product, or... |
| [marketing-psychology](skills/marketing-psychology/) | When the user wants to apply psychology to marketing, or asks why buyers behave or value things as they do, or whether... |
| [offers](skills/offers/) | When the user wants to design or improve the offer itself, or asks why it isn't selling or how to add urgency honestly:... |
| [onboarding](skills/onboarding/) | When the user wants better onboarding and activation, or asks why new users don't stick or what the first session... |
| [paywalls](skills/paywalls/) | When the user wants to create or improve in-app paywalls and upgrade moments, or asks when or how hard to ask free... |
| [popups](skills/popups/) | When the user wants to create or improve popups, modals, slide-ins, sticky bars, and banners, or asks whether one will... |
| [pricing](skills/pricing/) | When the user wants to set pricing and packaging, or asks what to charge, whether to raise prices, or how to move... |
| [product-marketing](skills/product-marketing/) | When the user wants to create or update the product marketing context doc (.agents/product-marketing.md), or asks what... |
| [programmatic-seo](skills/programmatic-seo/) | When the user wants SEO pages at scale from templates and data, or asks whether a page set will rank or look thin:... |
| [prospecting](skills/prospecting/) | When the user wants to find and qualify prospects for outbound, or asks who to target first, which signal to... |
| [public-relations](skills/public-relations/) | When the user wants press and media coverage, or asks what to say to a reporter, whether a story is newsworthy, or how... |
| [referrals](skills/referrals/) | When the user wants referral and affiliate programs or word of mouth, or asks what to reward, how much to pay, or which... |
| [reverse-engineer-marketing](skills/reverse-engineer-marketing/) | When the user wants to know how another company grew and what to copy, or asks what a competitor did and when: a dated... |
| [revops](skills/revops/) | When the user wants to design revenue operations, or asks when a lead is ready for sales or why sales and marketing... |
| [sales-enablement](skills/sales-enablement/) | When the user wants sales collateral, or asks what to give a champion or rep, or how to answer an objection or make the... |
| [schema](skills/schema/) | When the user wants to add, fix, or validate schema markup (JSON-LD), or asks which type fits a page or whether some... |
| [seo-audit](skills/seo-audit/) | When the user wants to audit or diagnose SEO, or asks why traffic dropped, a page won't rank, or whether a setup like... |
| [signup](skills/signup/) | When the user wants better signup, registration, and trial start flows, or asks which fields or steps to cut or whether... |
| [site-architecture](skills/site-architecture/) | When the user wants to plan or restructure a website, or asks which pages they need or where something belongs:... |
| [sms](skills/sms/) | When the user wants SMS, MMS, or WhatsApp marketing, or asks whether texting is worth it or a message is allowed:... |
| [social](skills/social/) | When the user wants organic social content for LinkedIn, X, Instagram, TikTok, or Facebook, or asks what to post, which... |
| [video](skills/video/) | When the user wants to create video with AI tools or code, or asks which approach to use (screen recording, AI avatar,... |
<!-- SKILLS:END -->

###### Installation

###### Option 1: CLI Install (Recommended)

Use [npx skills](https://github.com/vercel-labs/skills) to install skills directly:

```bash
# Install all skills
npx skills add coreyhaines31/marketingskills

# Install specific skills
npx skills add coreyhaines31/marketingskills --skill cro copywriting

# List available skills
npx skills add coreyhaines31/marketingskills --list
```

The CLI detects which agents you have installed and asks where to install. For Claude Code it installs into `.claude/skills/`; universal agents share `.agents/skills/`.

> [!TIP]
> If you run the command from **inside** an agent session (e.g., asking Claude Code to install the skills for you), the CLI runs non-interactively and may only install to the universal `.agents/skills/` directory, which Claude Code does not read. Pass the agent explicitly:
>
> ```bash
> npx skills add coreyhaines31/marketingskills -a claude-code
> ```

###### Option 2: Claude Code Plugin

Install via Claude Code's built-in plugin system:

```bash
# Add the marketplace
/plugin marketplace add coreyhaines31/marketingskills

# Install all marketing skills
/plugin install marketing-skills
```

> **Note:** `/plugin` is only available in an interactive Claude Code CLI session. It is **not** available in Claude Code on the web, GitHub Actions, or other non-interactive/remote environments — in those cases you'll see `/plugin isn't available in this environment`. Use **Option 1 (`npx skills`)** instead, or the equivalent CLI commands:
>
> ```bash
> claude plugin marketplace add coreyhaines31/marketingskills
> claude plugin install marketing-skills@marketingskills
> ```

###### Option 3: OpenAI Codex Plugin

Install via Codex's plugin system:

```bash
# Add the marketplace
codex plugin marketplace add coreyhaines31/marketingskills

# Then browse and install from inside a Codex session
/plugins
```

Select **marketing-skills** to install all skills. To pick up new releases later, run `codex plugin marketplace upgrade`.

###### Option 4: Clone and Copy

Clone the entire repo and copy the skills folder:

```bash
git clone https://github.com/coreyhaines31/marketingskills.git
cp -r marketingskills/skills/* .agents/skills/
```

###### Option 5: Git Submodule

Add as a submodule for easy updates:

```bash
git submodule add https://github.com/coreyhaines31/marketingskills.git .agents/marketingskills
```

Then reference skills from `.agents/marketingskills/skills/`.

###### Option 6: Fork and Customize

1. Fork this repository
2. Customize skills for your specific needs
3. Clone your fork into your projects

###### Option 7: SkillKit (Multi-Agent)

Use [SkillKit](https://github.com/rohitg00/skillkit) to install skills across multiple AI agents (Claude Code, Cursor, Copilot, etc.):

```bash
# Install all skills
npx skillkit install coreyhaines31/marketingskills

# Install specific skills
npx skillkit install coreyhaines31/marketingskills --skill cro copywriting

# List available skills
npx skillkit install coreyhaines31/marketingskills --list
```

###### Option 8: Claude Web Skill ZIPs

Download the desired `<name>-claude-web.zip` from [Releases](https://github.com/coreyhaines31/marketingskills/releases/latest), then use **Customize → Skills → + Create skill → Upload a skill** in Claude. Each archive contains one skill. Account permissions and code execution must allow skills.

The web-target archive uses an explicitly reviewed shorter description; its instructions and resources are preserved. The attached web manifest lists any skills whose description still needs review; newly created release notes also summarize omissions. Installing a ZIP does not configure local CLIs, MCP servers, credentials, or related skills. See [release packaging and verification](docs/skill-release-packaging.md) for archive contents, source variants, and unverified client limitations.

###### Option 9: Perplexity Computer Skill ZIPs

Download the desired `<name>-perplexity.zip` from [Releases](https://github.com/coreyhaines31/marketingskills/releases/latest), then in Perplexity Computer use **Plugins → Add custom → Skill → Upload skill**. These archives keep the original skill files with `SKILL.md` at the root, which Perplexity requires; the source and Claude web ZIPs nest the skill in a folder and won't upload there. Installing a ZIP doesn't configure local CLIs, MCP servers, or related skills.

###### Upgrading from v1.x to v2.0

v2.0 renames 17 skills and consolidates `page-cro` + `form-cro` into a single `cro` skill. If you installed the v1.x skills, you'll have **stale old-name folders** in your install directory after upgrading — the new skills install alongside the old ones, so you'll see both `skills/page-cro/` and `skills/cro/`, etc. Clean them up:

```bash
# From the directory where you installed the skills (e.g., .agents/skills/ or .claude/skills/)
rm -rf page-cro form-cro \
       ab-test-setup analytics-tracking aso-audit competitor-alternatives \
       email-sequence free-tool-strategy launch-strategy onboarding-cro \
       paid-ads paywall-upgrade-cro popup-cro pricing-strategy \
       product-marketing-context referral-program schema-markup \
       signup-flow-cro social-content
```

Then reinstall the v2.0 skills via your usual method (e.g., `npx skills add coreyhaines31/marketingskills`).

###### Migrate the product marketing context file

In v2.0 the context file moved from `.claude/` to `.agents/` and was renamed from `product-marketing-context.md` to `product-marketing.md`. Move your existing context file:

```bash
mkdir -p .agents
# v2.0 file (or pre-v2.0 file with new name)
mv .claude/product-marketing.md .agents/product-marketing.md 2>/dev/null
# pre-v2.0 file with legacy name
mv .claude/product-marketing-context.md .agents/product-marketing.md 2>/dev/null
```

Skills will still check `.claude/` and the legacy `product-marketing-context.md` filename as fallbacks, so nothing breaks if you don't migrate.

###### Full rename map

| Old | New |
|-----|-----|
| `ab-test-setup` | `ab-testing` |
| `analytics-tracking` | `analytics` |
| `aso-audit` | `aso` |
| `competitor-alternatives` | `competitors` |
| `email-sequence` | `emails` |
| `form-cro` | merged into `cro` |
| `free-tool-strategy` | `free-tools` |
| `launch-strategy` | `launch` |
| `onboarding-cro` | `onboarding` |
| `page-cro` | `cro` |
| `paid-ads` | `ads` |
| `paywall-upgrade-cro` | `paywalls` |
| `popup-cro` | `popups` |
| `pricing-strategy` | `pricing` |
| `product-marketing-context` | `product-marketing` |
| `referral-program` | `referrals` |
| `schema-markup` | `schema` |
| `signup-flow-cro` | `signup` |
| `social-content` | `social` |

###### Usage

Once installed, just ask your agent to help with marketing tasks:

```
"Help me optimize this landing page for conversions"
→ Uses cro skill

"Write homepage copy for my SaaS"
→ Uses copywriting skill

"Set up GA4 tracking for signups"
→ Uses analytics skill

"Create a 5-email welcome sequence"
→ Uses emails skill
```

You can also invoke skills directly:

```
/cro
/emails
/seo-audit
```

###### Skill Categories

###### Conversion Optimization
- `cro` - Pages and forms
- `signup` - Registration flows
- `onboarding` - Post-signup activation
- `popups` - Modals and overlays
- `paywalls` - In-app upgrade moments

###### Content & Copy
- `copywriting` - Marketing page copy
- `copy-editing` - Edit and polish existing copy
- `cold-email` - B2B cold outreach emails and sequences
- `emails` - Automated email flows
- `social` - Social media content
- `image` - AI image generation, design tools, and optimization

###### SEO & Discovery
- `seo-audit` - Technical and on-page SEO
- `ai-seo` - AI search optimization (AEO, GEO, LLMO)
- `link-building` - Earned links and mentions on AI-cited pages
- `programmatic-seo` - Scaled page generation
- `site-architecture` - Page hierarchy, navigation, URL structure
- `competitors` - Comparison and alternative pages
- `schema` - Structured data

###### Paid & Distribution
- `ads` - Google, Meta, LinkedIn ad campaigns
- `events` - Webinars, conferences, sponsorships, speaking
- `ad-creative` - Bulk ad creative generation and iteration
- `social` - Social media scheduling and strategy

###### Measurement & Testing
- `analytics` - Event tracking setup
- `conversion-tracking` - Pixels, conversion tags, server-side delivery, and tracking audits
- `ab-testing` - Experiment design

###### Retention
- `churn-prevention` - Cancel flows, save offers, dunning, payment recovery

###### Growth Engineering
- `co-marketing` - Partner identification and joint campaigns
- `free-tools` - Marketing tools and calculators
- `referrals` - Referral and affiliate programs

###### Strategy & Monetization
- `marketing-ideas` - 140 SaaS marketing ideas
- `marketing-psychology` - Mental models and psychology
- `launch` - Product launches and announcements
- `pricing` - Pricing, packaging, and monetization
- `reverse-engineer-marketing` - Growth teardowns of any company, with plays to copy

###### Sales & RevOps
- `revops` - Lead lifecycle, scoring, routing, pipeline management
- `sales-enablement` - Sales decks, one-pagers, objection docs, demo scripts

###### Related Libraries

- [design-skills](https://github.com/zstvns/design-skills) by Zach Stevens: brand, logo, web, collateral, and motion design skills. It reads `.agents/product-marketing.md` for audience, voice, and competitors, and writes `.agents/brand.md` and `.agents/design.md`, which `image`, `ad-creative`, `video`, `social`, and `sales-enablement` read for colors, type, and logo files.

###### Contributing

Found a way to improve a skill? Have a new skill to suggest? PRs and issues welcome!

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding or improving skills.

###### License

[MIT](LICENSE) - Use these however you want.

<br />
<br />
<a href="https://vercel.com/open-source-program">
  <img alt="Vercel OSS Program" src="https://vercel.com/oss/program-badge-2026.svg" />
</a>

##### Skill files (53)

- [`skills/ab-testing/SKILL.md`](skills/01-ab-testing.md)
- [`skills/ad-creative/SKILL.md`](skills/02-ad-creative.md)
- [`skills/ads/SKILL.md`](skills/03-ads.md)
- [`skills/ai-seo/SKILL.md`](skills/04-ai-seo.md)
- [`skills/analytics/SKILL.md`](skills/05-analytics.md)
- [`skills/aso/SKILL.md`](skills/06-aso.md)
- [`skills/attribution/SKILL.md`](skills/07-attribution.md)
- [`skills/churn-prevention/SKILL.md`](skills/08-churn-prevention.md)
- [`skills/co-marketing/SKILL.md`](skills/09-co-marketing.md)
- [`skills/cold-email/SKILL.md`](skills/10-cold-email.md)
- [`skills/community-marketing/SKILL.md`](skills/11-community-marketing.md)
- [`skills/competitor-profiling/SKILL.md`](skills/12-competitor-profiling.md)
- [`skills/competitors/SKILL.md`](skills/13-competitors.md)
- [`skills/content-strategy/SKILL.md`](skills/14-content-strategy.md)
- [`skills/conversion-tracking/SKILL.md`](skills/15-conversion-tracking.md)
- [`skills/copy-editing/SKILL.md`](skills/16-copy-editing.md)
- [`skills/copywriting/SKILL.md`](skills/17-copywriting.md)
- [`skills/cro/SKILL.md`](skills/18-cro.md)
- [`skills/customer-research/SKILL.md`](skills/19-customer-research.md)
- [`skills/directory-submissions/SKILL.md`](skills/20-directory-submissions.md)
- [`skills/emails/SKILL.md`](skills/21-emails.md)
- [`skills/events/SKILL.md`](skills/22-events.md)
- [`skills/free-tools/SKILL.md`](skills/23-free-tools.md)
- [`skills/image/SKILL.md`](skills/24-image.md)
- [`skills/influencer-marketing/SKILL.md`](skills/25-influencer-marketing.md)
- [`skills/launch/SKILL.md`](skills/26-launch.md)
- [`skills/lead-magnets/SKILL.md`](skills/27-lead-magnets.md)
- [`skills/link-building/SKILL.md`](skills/28-link-building.md)
- [`skills/marketing-council/SKILL.md`](skills/29-marketing-council.md)
- [`skills/marketing-ideas/SKILL.md`](skills/30-marketing-ideas.md)
- [`skills/marketing-loops/SKILL.md`](skills/31-marketing-loops.md)
- [`skills/marketing-plan/SKILL.md`](skills/32-marketing-plan.md)
- [`skills/marketing-psychology/SKILL.md`](skills/33-marketing-psychology.md)
- [`skills/offers/SKILL.md`](skills/34-offers.md)
- [`skills/onboarding/SKILL.md`](skills/35-onboarding.md)
- [`skills/paywalls/SKILL.md`](skills/36-paywalls.md)
- [`skills/popups/SKILL.md`](skills/37-popups.md)
- [`skills/pricing/SKILL.md`](skills/38-pricing.md)
- [`skills/product-marketing/SKILL.md`](skills/39-product-marketing.md)
- [`skills/programmatic-seo/SKILL.md`](skills/40-programmatic-seo.md)
- [`skills/prospecting/SKILL.md`](skills/41-prospecting.md)
- [`skills/public-relations/SKILL.md`](skills/42-public-relations.md)
- [`skills/referrals/SKILL.md`](skills/43-referrals.md)
- [`skills/reverse-engineer-marketing/SKILL.md`](skills/44-reverse-engineer-marketing.md)
- [`skills/revops/SKILL.md`](skills/45-revops.md)
- [`skills/sales-enablement/SKILL.md`](skills/46-sales-enablement.md)
- [`skills/schema/SKILL.md`](skills/47-schema.md)
- [`skills/seo-audit/SKILL.md`](skills/48-seo-audit.md)
- [`skills/signup/SKILL.md`](skills/49-signup.md)
- [`skills/site-architecture/SKILL.md`](skills/50-site-architecture.md)
- [`skills/sms/SKILL.md`](skills/51-sms.md)
- [`skills/social/SKILL.md`](skills/52-social.md)
- [`skills/video/SKILL.md`](skills/53-video.md)

##### Other skill files (356: references, templates, scripts and system files)

- [`skills/ab-testing/references/sample-size-guide.md`](files/001-skills-ab-testing-references-sample-size-guide-md.md)
- [`skills/ab-testing/references/test-templates.md`](files/002-skills-ab-testing-references-test-templates-md.md)
- [`skills/ad-creative/assets/creative-review-template.html`](files/003-skills-ad-creative-assets-creative-review-template-html.md)
- [`skills/ad-creative/references/awareness-headlines.md`](files/004-skills-ad-creative-references-awareness-headlines-md.md)
- [`skills/ad-creative/references/creative-review-page.md`](files/005-skills-ad-creative-references-creative-review-page-md.md)
- [`skills/ad-creative/references/creative-roadmap.md`](files/006-skills-ad-creative-references-creative-roadmap-md.md)
- [`skills/ad-creative/references/generative-tools.md`](files/007-skills-ad-creative-references-generative-tools-md.md)
- [`skills/ad-creative/references/hook-system.md`](files/008-skills-ad-creative-references-hook-system-md.md)
- [`skills/ad-creative/references/imessage-video-ads.md`](files/009-skills-ad-creative-references-imessage-video-ads-md.md)
- [`skills/ad-creative/references/meta-creative-formats.md`](files/010-skills-ad-creative-references-meta-creative-formats-md.md)
- [`skills/ad-creative/references/motion-video-ads.md`](files/011-skills-ad-creative-references-motion-video-ads-md.md)
- [`skills/ad-creative/references/platform-specs.md`](files/012-skills-ad-creative-references-platform-specs-md.md)
- [`skills/ad-creative/references/short-form-video-specs.md`](files/013-skills-ad-creative-references-short-form-video-specs-md.md)
- [`skills/ad-creative/references/static-ad-templates.md`](files/014-skills-ad-creative-references-static-ad-templates-md.md)
- [`skills/ads/references/abm-playbook.md`](files/015-skills-ads-references-abm-playbook-md.md)
- [`skills/ads/references/ad-copy-templates.md`](files/016-skills-ads-references-ad-copy-templates-md.md)
- [`skills/ads/references/audience-targeting.md`](files/017-skills-ads-references-audience-targeting-md.md)
- [`skills/ads/references/audit-guardrails.md`](files/018-skills-ads-references-audit-guardrails-md.md)
- [`skills/ads/references/b2b-paid-playbook.md`](files/019-skills-ads-references-b2b-paid-playbook-md.md)
- [`skills/ads/references/creative-research-automation.md`](files/020-skills-ads-references-creative-research-automation-md.md)
- [`skills/ads/references/google-ads-audit-checklist.md`](files/021-skills-ads-references-google-ads-audit-checklist-md.md)
- [`skills/ads/references/google-search-playbook.md`](files/022-skills-ads-references-google-search-playbook-md.md)
- [`skills/ads/references/linkedin-b2b-playbook.md`](files/023-skills-ads-references-linkedin-b2b-playbook-md.md)
- [`skills/ads/references/meta-andromeda-playbook.md`](files/024-skills-ads-references-meta-andromeda-playbook-md.md)
- [`skills/ads/references/meta-decision-system.md`](files/025-skills-ads-references-meta-decision-system-md.md)
- [`skills/ads/references/operating-check.md`](files/026-skills-ads-references-operating-check-md.md)
- [`skills/ads/references/payback-period.md`](files/027-skills-ads-references-payback-period-md.md)
- [`skills/ads/references/platform-setup-checklists.md`](files/028-skills-ads-references-platform-setup-checklists-md.md)
- [`skills/ads/references/reading-google-ads-data.md`](files/029-skills-ads-references-reading-google-ads-data-md.md)
- [`skills/ads/references/rsa-output-spec.md`](files/030-skills-ads-references-rsa-output-spec-md.md)
- [`skills/ai-seo/references/agent-defaults.md`](files/031-skills-ai-seo-references-agent-defaults-md.md)
- [`skills/ai-seo/references/agent-readiness.md`](files/032-skills-ai-seo-references-agent-readiness-md.md)
- [`skills/ai-seo/references/ai-attribution.md`](files/033-skills-ai-seo-references-ai-attribution-md.md)
- [`skills/ai-seo/references/answer-accuracy.md`](files/034-skills-ai-seo-references-answer-accuracy-md.md)
- [`skills/ai-seo/references/citations-vs-recommendations.md`](files/035-skills-ai-seo-references-citations-vs-recommendations-md.md)
- [`skills/ai-seo/references/content-patterns.md`](files/036-skills-ai-seo-references-content-patterns-md.md)
- [`skills/ai-seo/references/content-types.md`](files/037-skills-ai-seo-references-content-types-md.md)
- [`skills/ai-seo/references/format-volatility.md`](files/038-skills-ai-seo-references-format-volatility-md.md)
- [`skills/ai-seo/references/linkedin-ai-citations.md`](files/039-skills-ai-seo-references-linkedin-ai-citations-md.md)
- [`skills/ai-seo/references/multilingual-and-commerce.md`](files/040-skills-ai-seo-references-multilingual-and-commerce-md.md)
- [`skills/ai-seo/references/okf.md`](files/041-skills-ai-seo-references-okf-md.md)
- [`skills/ai-seo/references/platform-ranking-factors.md`](files/042-skills-ai-seo-references-platform-ranking-factors-md.md)
- [`skills/ai-seo/references/positioning-and-consensus.md`](files/043-skills-ai-seo-references-positioning-and-consensus-md.md)
- [`skills/ai-seo/references/prompt-portfolio.md`](files/044-skills-ai-seo-references-prompt-portfolio-md.md)
- [`skills/ai-seo/references/youtube-ai-citations.md`](files/045-skills-ai-seo-references-youtube-ai-citations-md.md)
- [`skills/analytics/references/event-library.md`](files/046-skills-analytics-references-event-library-md.md)
- [`skills/analytics/references/ga4-implementation.md`](files/047-skills-analytics-references-ga4-implementation-md.md)
- [`skills/analytics/references/gtm-implementation.md`](files/048-skills-analytics-references-gtm-implementation-md.md)
- [`skills/aso/references/apple-specs.md`](files/049-skills-aso-references-apple-specs-md.md)
- [`skills/aso/references/benchmarks.md`](files/050-skills-aso-references-benchmarks-md.md)
- [`skills/aso/references/google-play-specs.md`](files/051-skills-aso-references-google-play-specs-md.md)
- [`skills/aso/references/report-template.md`](files/052-skills-aso-references-report-template-md.md)
- [`skills/aso/references/scoring-criteria.md`](files/053-skills-aso-references-scoring-criteria-md.md)
- [`skills/attribution/references/attribution-models.md`](files/054-skills-attribution-references-attribution-models-md.md)
- [`skills/attribution/references/by-business-type.md`](files/055-skills-attribution-references-by-business-type-md.md)
- [`skills/attribution/references/first-party-tracking.md`](files/056-skills-attribution-references-first-party-tracking-md.md)
- [`skills/attribution/references/measurement-paradigms.md`](files/057-skills-attribution-references-measurement-paradigms-md.md)
- [`skills/churn-prevention/references/cancel-flow-patterns.md`](files/058-skills-churn-prevention-references-cancel-flow-patterns-md.md)
- [`skills/churn-prevention/references/dunning-playbook.md`](files/059-skills-churn-prevention-references-dunning-playbook-md.md)
- [`skills/co-marketing/references/partnership-types.md`](files/060-skills-co-marketing-references-partnership-types-md.md)
- [`skills/cold-email/references/benchmarks.md`](files/061-skills-cold-email-references-benchmarks-md.md)
- [`skills/cold-email/references/deliverability.md`](files/062-skills-cold-email-references-deliverability-md.md)
- [`skills/cold-email/references/follow-up-sequences.md`](files/063-skills-cold-email-references-follow-up-sequences-md.md)
- [`skills/cold-email/references/frameworks.md`](files/064-skills-cold-email-references-frameworks-md.md)
- [`skills/cold-email/references/linkedin-outreach.md`](files/065-skills-cold-email-references-linkedin-outreach-md.md)
- [`skills/cold-email/references/multichannel-cadence.md`](files/066-skills-cold-email-references-multichannel-cadence-md.md)
- [`skills/cold-email/references/outbound-plays.md`](files/067-skills-cold-email-references-outbound-plays-md.md)
- [`skills/cold-email/references/personalization.md`](files/068-skills-cold-email-references-personalization-md.md)
- [`skills/cold-email/references/reply-handling.md`](files/069-skills-cold-email-references-reply-handling-md.md)
- [`skills/cold-email/references/subject-lines.md`](files/070-skills-cold-email-references-subject-lines-md.md)
- [`skills/community-marketing/references/community-models.md`](files/071-skills-community-marketing-references-community-models-md.md)
- [`skills/competitor-profiling/references/templates.md`](files/072-skills-competitor-profiling-references-templates-md.md)
- [`skills/competitor-profiling/references/tool-reference.md`](files/073-skills-competitor-profiling-references-tool-reference-md.md)
- [`skills/competitors/references/content-architecture.md`](files/074-skills-competitors-references-content-architecture-md.md)
- [`skills/competitors/references/templates.md`](files/075-skills-competitors-references-templates-md.md)
- [`skills/content-strategy/references/content-distribution.md`](files/076-skills-content-strategy-references-content-distribution-md.md)
- [`skills/content-strategy/references/headless-cms.md`](files/077-skills-content-strategy-references-headless-cms-md.md)
- [`skills/conversion-tracking/assets/gtm-recipes/README.md`](files/078-skills-conversion-tracking-assets-gtm-recipes-readme-md.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-acuity-scheduling.json`](files/079-skills-conversion-tracking-assets-gtm-recipes-detect-detect-acuity.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-cal-com.json`](files/080-skills-conversion-tracking-assets-gtm-recipes-detect-detect-cal-com.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-calendly.json`](files/081-skills-conversion-tracking-assets-gtm-recipes-detect-detect-calendly.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-contact-form-7.json`](files/082-skills-conversion-tracking-assets-gtm-recipes-detect-detect-contact.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-divi-forms.json`](files/083-skills-conversion-tracking-assets-gtm-recipes-detect-detect-divi.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-elementor-forms.json`](files/084-skills-conversion-tracking-assets-gtm-recipes-detect-detect-elementor.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-file-download.json`](files/085-skills-conversion-tracking-assets-gtm-recipes-detect-detect-file.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-fluent-forms.json`](files/086-skills-conversion-tracking-assets-gtm-recipes-detect-detect-fluent.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-formidable-forms.json`](files/087-skills-conversion-tracking-assets-gtm-recipes-detect-detect.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-forminator.json`](files/088-skills-conversion-tracking-assets-gtm-recipes-detect-detect.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-framer-forms.json`](files/089-skills-conversion-tracking-assets-gtm-recipes-detect-detect-framer.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-generic-ajax-form.json`](files/090-skills-conversion-tracking-assets-gtm-recipes-detect-detect-generic.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-gravity-forms.json`](files/091-skills-conversion-tracking-assets-gtm-recipes-detect-detect-gravity.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-hubspot-forms.json`](files/092-skills-conversion-tracking-assets-gtm-recipes-detect-detect-hubspot.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-jotform.json`](files/093-skills-conversion-tracking-assets-gtm-recipes-detect-detect-jotform.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-ninja-forms.json`](files/094-skills-conversion-tracking-assets-gtm-recipes-detect-detect-ninja.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-phone-click.json`](files/095-skills-conversion-tracking-assets-gtm-recipes-detect-detect-phone.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-squarespace-forms.json`](files/096-skills-conversion-tracking-assets-gtm-recipes-detect-detect.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-tally.json`](files/097-skills-conversion-tracking-assets-gtm-recipes-detect-detect-tally-json.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-thank-you-page.json`](files/098-skills-conversion-tracking-assets-gtm-recipes-detect-detect-thank-you.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-typeform.json`](files/099-skills-conversion-tracking-assets-gtm-recipes-detect-detect-typeform.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-webflow-forms.json`](files/100-skills-conversion-tracking-assets-gtm-recipes-detect-detect-webflow.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-wix-forms.json`](files/101-skills-conversion-tracking-assets-gtm-recipes-detect-detect-wix-forms.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-wix-scheduling.json`](files/102-skills-conversion-tracking-assets-gtm-recipes-detect-detect-wix.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-wpforms.json`](files/103-skills-conversion-tracking-assets-gtm-recipes-detect-detect-wpforms.md)
- [`skills/conversion-tracking/assets/gtm-recipes/detect/detect-ws-form.json`](files/104-skills-conversion-tracking-assets-gtm-recipes-detect-detect-ws-form.md)
- [`skills/conversion-tracking/assets/gtm-recipes/event-map.json`](files/105-skills-conversion-tracking-assets-gtm-recipes-event-map-json.md)
- [`skills/conversion-tracking/assets/gtm-recipes/send/ga4.json`](files/106-skills-conversion-tracking-assets-gtm-recipes-send-ga4-json.md)
- [`skills/conversion-tracking/assets/gtm-recipes/send/google-ads.json`](files/107-skills-conversion-tracking-assets-gtm-recipes-send-google-ads-json.md)
- [`skills/conversion-tracking/assets/gtm-recipes/send/linkedin.json`](files/108-skills-conversion-tracking-assets-gtm-recipes-send-linkedin-json.md)
- [`skills/conversion-tracking/assets/gtm-recipes/send/meta.json`](files/109-skills-conversion-tracking-assets-gtm-recipes-send-meta-json.md)
- [`skills/conversion-tracking/assets/gtm-recipes/send/microsoft.json`](files/110-skills-conversion-tracking-assets-gtm-recipes-send-microsoft-json.md)
- [`skills/conversion-tracking/assets/gtm-recipes/send/tiktok.json`](files/111-skills-conversion-tracking-assets-gtm-recipes-send-tiktok-json.md)
- [`skills/conversion-tracking/assets/snippets/README.md`](files/112-skills-conversion-tracking-assets-snippets-readme-md.md)
- [`skills/conversion-tracking/assets/snippets/acuity-scheduling-field.html`](files/113-skills-conversion-tracking-assets-snippets-acuity-scheduling-field.md)
- [`skills/conversion-tracking/assets/snippets/acuity-scheduling.js`](files/114-skills-conversion-tracking-assets-snippets-acuity-scheduling-js.md)
- [`skills/conversion-tracking/assets/snippets/cal-com.js`](files/115-skills-conversion-tracking-assets-snippets-cal-com-js.md)
- [`skills/conversion-tracking/assets/snippets/calendly.js`](files/116-skills-conversion-tracking-assets-snippets-calendly-js.md)
- [`skills/conversion-tracking/assets/snippets/contact-form-7.js`](files/117-skills-conversion-tracking-assets-snippets-contact-form-7-js.md)
- [`skills/conversion-tracking/assets/snippets/divi-forms.js`](files/118-skills-conversion-tracking-assets-snippets-divi-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/elementor-forms.js`](files/119-skills-conversion-tracking-assets-snippets-elementor-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/file-download.js`](files/120-skills-conversion-tracking-assets-snippets-file-download-js.md)
- [`skills/conversion-tracking/assets/snippets/fluent-forms.js`](files/121-skills-conversion-tracking-assets-snippets-fluent-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/formidable-forms.js`](files/122-skills-conversion-tracking-assets-snippets-formidable-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/forminator.js`](files/123-skills-conversion-tracking-assets-snippets-forminator-js.md)
- [`skills/conversion-tracking/assets/snippets/framer-forms.js`](files/124-skills-conversion-tracking-assets-snippets-framer-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/generic-ajax-form.js`](files/125-skills-conversion-tracking-assets-snippets-generic-ajax-form-js.md)
- [`skills/conversion-tracking/assets/snippets/gravity-forms.js`](files/126-skills-conversion-tracking-assets-snippets-gravity-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/hubspot-forms.js`](files/127-skills-conversion-tracking-assets-snippets-hubspot-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/jotform.js`](files/128-skills-conversion-tracking-assets-snippets-jotform-js.md)
- [`skills/conversion-tracking/assets/snippets/ninja-forms.js`](files/129-skills-conversion-tracking-assets-snippets-ninja-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/phone-click.js`](files/130-skills-conversion-tracking-assets-snippets-phone-click-js.md)
- [`skills/conversion-tracking/assets/snippets/squarespace-forms.js`](files/131-skills-conversion-tracking-assets-snippets-squarespace-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/tally.js`](files/132-skills-conversion-tracking-assets-snippets-tally-js.md)
- [`skills/conversion-tracking/assets/snippets/thank-you-page.js`](files/133-skills-conversion-tracking-assets-snippets-thank-you-page-js.md)
- [`skills/conversion-tracking/assets/snippets/typeform.js`](files/134-skills-conversion-tracking-assets-snippets-typeform-js.md)
- [`skills/conversion-tracking/assets/snippets/webflow-forms.js`](files/135-skills-conversion-tracking-assets-snippets-webflow-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/wix-forms.js`](files/136-skills-conversion-tracking-assets-snippets-wix-forms-js.md)
- [`skills/conversion-tracking/assets/snippets/wix-scheduling.js`](files/137-skills-conversion-tracking-assets-snippets-wix-scheduling-js.md)
- [`skills/conversion-tracking/assets/snippets/wpforms.js`](files/138-skills-conversion-tracking-assets-snippets-wpforms-js.md)
- [`skills/conversion-tracking/assets/snippets/ws-form.js`](files/139-skills-conversion-tracking-assets-snippets-ws-form-js.md)
- [`skills/conversion-tracking/references/audit-playbook.md`](files/140-skills-conversion-tracking-references-audit-playbook-md.md)
- [`skills/conversion-tracking/references/browser-side.md`](files/141-skills-conversion-tracking-references-browser-side-md.md)
- [`skills/conversion-tracking/references/conversion-moments.md`](files/142-skills-conversion-tracking-references-conversion-moments-md.md)
- [`skills/conversion-tracking/references/discrepancies.md`](files/143-skills-conversion-tracking-references-discrepancies-md.md)
- [`skills/conversion-tracking/references/ecommerce-platforms.md`](files/144-skills-conversion-tracking-references-ecommerce-platforms-md.md)
- [`skills/conversion-tracking/references/google-ads.md`](files/145-skills-conversion-tracking-references-google-ads-md.md)
- [`skills/conversion-tracking/references/meta.md`](files/146-skills-conversion-tracking-references-meta-md.md)
- [`skills/conversion-tracking/references/other-platforms.md`](files/147-skills-conversion-tracking-references-other-platforms-md.md)
- [`skills/conversion-tracking/references/server-side.md`](files/148-skills-conversion-tracking-references-server-side-md.md)
- [`skills/conversion-tracking/scripts/build_recipe.py`](files/149-skills-conversion-tracking-scripts-build-recipe-py.md)
- [`skills/conversion-tracking/scripts/check_recipes.py`](files/150-skills-conversion-tracking-scripts-check-recipes-py.md)
- [`skills/copy-editing/references/checklist.md`](files/151-skills-copy-editing-references-checklist-md.md)
- [`skills/copy-editing/references/content-refresh.md`](files/152-skills-copy-editing-references-content-refresh-md.md)
- [`skills/copy-editing/references/plain-english-alternatives.md`](files/153-skills-copy-editing-references-plain-english-alternatives-md.md)
- [`skills/copywriting/references/ai-tells.md`](files/154-skills-copywriting-references-ai-tells-md.md)
- [`skills/copywriting/references/copy-frameworks.md`](files/155-skills-copywriting-references-copy-frameworks-md.md)
- [`skills/copywriting/references/natural-transitions.md`](files/156-skills-copywriting-references-natural-transitions-md.md)
- [`skills/cro/references/experiments.md`](files/157-skills-cro-references-experiments-md.md)
- [`skills/cro/references/form.md`](files/158-skills-cro-references-form-md.md)
- [`skills/customer-research/references/interviews-and-surveys.md`](files/159-skills-customer-research-references-interviews-and-surveys-md.md)
- [`skills/customer-research/references/source-guides.md`](files/160-skills-customer-research-references-source-guides-md.md)
- [`skills/directory-submissions/references/agent-registry-files.md`](files/161-skills-directory-submissions-references-agent-registry-files-md.md)
- [`skills/directory-submissions/references/directory-list.md`](files/162-skills-directory-submissions-references-directory-list-md.md)
- [`skills/directory-submissions/references/listing-kit.md`](files/163-skills-directory-submissions-references-listing-kit-md.md)
- [`skills/directory-submissions/references/positioning-variations.md`](files/164-skills-directory-submissions-references-positioning-variations-md.md)
- [`skills/directory-submissions/references/submission-tracker-template.csv`](files/165-skills-directory-submissions-references-submission-tracker-template.md)
- [`skills/emails/references/copy-guidelines.md`](files/166-skills-emails-references-copy-guidelines-md.md)
- [`skills/emails/references/email-types.md`](files/167-skills-emails-references-email-types-md.md)
- [`skills/emails/references/sequence-templates.md`](files/168-skills-emails-references-sequence-templates-md.md)
- [`skills/events/references/event-portfolio-strategy.md`](files/169-skills-events-references-event-portfolio-strategy-md.md)
- [`skills/events/references/speaking.md`](files/170-skills-events-references-speaking-md.md)
- [`skills/events/references/sponsorship-roi.md`](files/171-skills-events-references-sponsorship-roi-md.md)
- [`skills/events/references/webinar-funnel.md`](files/172-skills-events-references-webinar-funnel-md.md)
- [`skills/free-tools/references/tool-benchmarks.md`](files/173-skills-free-tools-references-tool-benchmarks-md.md)
- [`skills/free-tools/references/tool-types.md`](files/174-skills-free-tools-references-tool-types-md.md)
- [`skills/image/references/ai-image-prompting.md`](files/175-skills-image-references-ai-image-prompting-md.md)
- [`skills/influencer-marketing/references/newsletter-sponsorships.md`](files/176-skills-influencer-marketing-references-newsletter-sponsorships-md.md)
- [`skills/influencer-marketing/references/paid-ads-creator-program.md`](files/177-skills-influencer-marketing-references-paid-ads-creator-program-md.md)
- [`skills/influencer-marketing/references/telegram-channels.md`](files/178-skills-influencer-marketing-references-telegram-channels-md.md)
- [`skills/influencer-marketing/references/ugc-creator-program.md`](files/179-skills-influencer-marketing-references-ugc-creator-program-md.md)
- [`skills/launch/references/shipped-changes.md`](files/180-skills-launch-references-shipped-changes-md.md)
- [`skills/launch/references/site-launch-qa.md`](files/181-skills-launch-references-site-launch-qa-md.md)
- [`skills/lead-magnets/references/benchmarks.md`](files/182-skills-lead-magnets-references-benchmarks-md.md)
- [`skills/lead-magnets/references/content-to-skill-corpus-design.md`](files/183-skills-lead-magnets-references-content-to-skill-corpus-design-md.md)
- [`skills/lead-magnets/references/content-to-skill-release.md`](files/184-skills-lead-magnets-references-content-to-skill-release-md.md)
- [`skills/lead-magnets/references/content-to-skill.md`](files/185-skills-lead-magnets-references-content-to-skill-md.md)
- [`skills/lead-magnets/references/format-guide.md`](files/186-skills-lead-magnets-references-format-guide-md.md)
- [`skills/link-building/references/prospecting-and-outreach.md`](files/187-skills-link-building-references-prospecting-and-outreach-md.md)
- [`skills/link-building/references/risk-policy.md`](files/188-skills-link-building-references-risk-policy-md.md)
- [`skills/link-building/references/tactics.md`](files/189-skills-link-building-references-tactics-md.md)
- [`skills/marketing-council/references/advisor-template.md`](files/190-skills-marketing-council-references-advisor-template-md.md)
- [`skills/marketing-council/references/advisors/alex-hormozi.md`](files/191-skills-marketing-council-references-advisors-alex-hormozi-md.md)
- [`skills/marketing-council/references/advisors/ann-handley.md`](files/192-skills-marketing-council-references-advisors-ann-handley-md.md)
- [`skills/marketing-council/references/advisors/april-dunford.md`](files/193-skills-marketing-council-references-advisors-april-dunford-md.md)
- [`skills/marketing-council/references/advisors/byron-sharp.md`](files/194-skills-marketing-council-references-advisors-byron-sharp-md.md)
- [`skills/marketing-council/references/advisors/claude-hopkins.md`](files/195-skills-marketing-council-references-advisors-claude-hopkins-md.md)
- [`skills/marketing-council/references/advisors/david-ogilvy.md`](files/196-skills-marketing-council-references-advisors-david-ogilvy-md.md)
- [`skills/marketing-council/references/advisors/eugene-schwartz.md`](files/197-skills-marketing-council-references-advisors-eugene-schwartz-md.md)
- [`skills/marketing-council/references/advisors/gary-halbert.md`](files/198-skills-marketing-council-references-advisors-gary-halbert-md.md)
- [`skills/marketing-council/references/advisors/gary-vaynerchuk.md`](files/199-skills-marketing-council-references-advisors-gary-vaynerchuk-md.md)
- [`skills/marketing-council/references/advisors/rory-sutherland.md`](files/200-skills-marketing-council-references-advisors-rory-sutherland-md.md)
- [`skills/marketing-council/references/advisors/russell-brunson.md`](files/201-skills-marketing-council-references-advisors-russell-brunson-md.md)
- [`skills/marketing-council/references/advisors/seth-godin.md`](files/202-skills-marketing-council-references-advisors-seth-godin-md.md)
- [`skills/marketing-ideas/references/guerrilla-marketing.md`](files/203-skills-marketing-ideas-references-guerrilla-marketing-md.md)
- [`skills/marketing-ideas/references/ideas-by-category.md`](files/204-skills-marketing-ideas-references-ideas-by-category-md.md)
- [`skills/marketing-loops/references/loop-catalog.md`](files/205-skills-marketing-loops-references-loop-catalog-md.md)
- [`skills/marketing-loops/references/loop-guardrails.md`](files/206-skills-marketing-loops-references-loop-guardrails-md.md)
- [`skills/marketing-loops/references/loop-orchestration.md`](files/207-skills-marketing-loops-references-loop-orchestration-md.md)
- [`skills/marketing-loops/references/loop-state.md`](files/208-skills-marketing-loops-references-loop-state-md.md)
- [`skills/marketing-loops/references/loop-template.md`](files/209-skills-marketing-loops-references-loop-template-md.md)
- [`skills/marketing-loops/references/outbound-operator.md`](files/210-skills-marketing-loops-references-outbound-operator-md.md)
- [`skills/marketing-loops/references/seo-operator.md`](files/211-skills-marketing-loops-references-seo-operator-md.md)
- [`skills/marketing-plan/references/aarrr-framework.md`](files/212-skills-marketing-plan-references-aarrr-framework-md.md)
- [`skills/marketing-plan/references/budget-planning.md`](files/213-skills-marketing-plan-references-budget-planning-md.md)
- [`skills/marketing-plan/references/client-types.md`](files/214-skills-marketing-plan-references-client-types-md.md)
- [`skills/marketing-plan/references/current-state-rubric.md`](files/215-skills-marketing-plan-references-current-state-rubric-md.md)
- [`skills/marketing-plan/references/example-quietude.md`](files/216-skills-marketing-plan-references-example-quietude-md.md)
- [`skills/marketing-plan/references/funding-stage-unlocks.md`](files/217-skills-marketing-plan-references-funding-stage-unlocks-md.md)
- [`skills/marketing-plan/references/growth-patterns.md`](files/218-skills-marketing-plan-references-growth-patterns-md.md)
- [`skills/marketing-plan/references/idea-cross-reference.md`](files/219-skills-marketing-plan-references-idea-cross-reference-md.md)
- [`skills/marketing-plan/references/market-sizing.md`](files/220-skills-marketing-plan-references-market-sizing-md.md)
- [`skills/marketing-plan/references/measurement-framework.md`](files/221-skills-marketing-plan-references-measurement-framework-md.md)
- [`skills/marketing-plan/references/methodology.md`](files/222-skills-marketing-plan-references-methodology-md.md)
- [`skills/marketing-plan/references/ops-stack-mapping.md`](files/223-skills-marketing-plan-references-ops-stack-mapping-md.md)
- [`skills/marketing-plan/references/plan-template.md`](files/224-skills-marketing-plan-references-plan-template-md.md)
- [`skills/marketing-plan/references/team-and-agency-model.md`](files/225-skills-marketing-plan-references-team-and-agency-model-md.md)
- [`skills/offers/references/bonus-stacking.md`](files/226-skills-offers-references-bonus-stacking-md.md)
- [`skills/offers/references/examples.md`](files/227-skills-offers-references-examples-md.md)
- [`skills/offers/references/guarantee-design.md`](files/228-skills-offers-references-guarantee-design-md.md)
- [`skills/offers/references/offer-anatomy.md`](files/229-skills-offers-references-offer-anatomy-md.md)
- [`skills/offers/references/offer-formats.md`](files/230-skills-offers-references-offer-formats-md.md)
- [`skills/offers/references/saas-offers.md`](files/231-skills-offers-references-saas-offers-md.md)
- [`skills/offers/references/scarcity-urgency.md`](files/232-skills-offers-references-scarcity-urgency-md.md)
- [`skills/offers/references/value-equation.md`](files/233-skills-offers-references-value-equation-md.md)
- [`skills/onboarding/references/activation-models.md`](files/234-skills-onboarding-references-activation-models-md.md)
- [`skills/onboarding/references/experiments.md`](files/235-skills-onboarding-references-experiments-md.md)
- [`skills/onboarding/references/minimum-path-to-value.md`](files/236-skills-onboarding-references-minimum-path-to-value-md.md)
- [`skills/paywalls/references/experiments.md`](files/237-skills-paywalls-references-experiments-md.md)
- [`skills/paywalls/references/mobile-subscription-paywalls.md`](files/238-skills-paywalls-references-mobile-subscription-paywalls-md.md)
- [`skills/pricing/references/pricing-models.md`](files/239-skills-pricing-references-pricing-models-md.md)
- [`skills/pricing/references/pricing-page-teardown.md`](files/240-skills-pricing-references-pricing-page-teardown-md.md)
- [`skills/pricing/references/research-methods.md`](files/241-skills-pricing-references-research-methods-md.md)
- [`skills/pricing/references/tier-structure.md`](files/242-skills-pricing-references-tier-structure-md.md)
- [`skills/product-marketing/references/brand-voice.md`](files/243-skills-product-marketing-references-brand-voice-md.md)
- [`skills/programmatic-seo/references/implementation-platforms.md`](files/244-skills-programmatic-seo-references-implementation-platforms-md.md)
- [`skills/programmatic-seo/references/playbooks.md`](files/245-skills-programmatic-seo-references-playbooks-md.md)
- [`skills/prospecting/references/account-research.md`](files/246-skills-prospecting-references-account-research-md.md)
- [`skills/prospecting/references/b2b-prospecting.md`](files/247-skills-prospecting-references-b2b-prospecting-md.md)
- [`skills/prospecting/references/compliance.md`](files/248-skills-prospecting-references-compliance-md.md)
- [`skills/prospecting/references/data-sources.md`](files/249-skills-prospecting-references-data-sources-md.md)
- [`skills/prospecting/references/demand-signals.md`](files/250-skills-prospecting-references-demand-signals-md.md)
- [`skills/prospecting/references/enrichment-playbook.md`](files/251-skills-prospecting-references-enrichment-playbook-md.md)
- [`skills/prospecting/references/local-prospecting.md`](files/252-skills-prospecting-references-local-prospecting-md.md)
- [`skills/prospecting/references/saas-prospecting.md`](files/253-skills-prospecting-references-saas-prospecting-md.md)
- [`skills/prospecting/references/signal-plays.md`](files/254-skills-prospecting-references-signal-plays-md.md)
- [`skills/prospecting/references/sourcing-and-enrichment.md`](files/255-skills-prospecting-references-sourcing-and-enrichment-md.md)
- [`skills/public-relations/references/crisis-communications.md`](files/256-skills-public-relations-references-crisis-communications-md.md)
- [`skills/public-relations/references/journalist-pitching.md`](files/257-skills-public-relations-references-journalist-pitching-md.md)
- [`skills/public-relations/references/media-outlets.md`](files/258-skills-public-relations-references-media-outlets-md.md)
- [`skills/public-relations/references/newsjacking.md`](files/259-skills-public-relations-references-newsjacking-md.md)
- [`skills/public-relations/references/podcast-guest-prep.md`](files/260-skills-public-relations-references-podcast-guest-prep-md.md)
- [`skills/public-relations/references/press-platforms.md`](files/261-skills-public-relations-references-press-platforms-md.md)
- [`skills/public-relations/references/press-releases.md`](files/262-skills-public-relations-references-press-releases-md.md)
- [`skills/public-relations/references/statement-templates.md`](files/263-skills-public-relations-references-statement-templates-md.md)
- [`skills/public-relations/references/story-angles.md`](files/264-skills-public-relations-references-story-angles-md.md)
- [`skills/referrals/references/affiliate-operations.md`](files/265-skills-referrals-references-affiliate-operations-md.md)
- [`skills/referrals/references/affiliate-programs.md`](files/266-skills-referrals-references-affiliate-programs-md.md)
- [`skills/referrals/references/program-examples.md`](files/267-skills-referrals-references-program-examples-md.md)
- [`skills/referrals/references/review-platform-rules.md`](files/268-skills-referrals-references-review-platform-rules-md.md)
- [`skills/referrals/references/review-program-operations.md`](files/269-skills-referrals-references-review-program-operations-md.md)
- [`skills/referrals/references/review-programs.md`](files/270-skills-referrals-references-review-programs-md.md)
- [`skills/referrals/references/viral-mechanisms.md`](files/271-skills-referrals-references-viral-mechanisms-md.md)
- [`skills/reverse-engineer-marketing/references/content-teardown.md`](files/272-skills-reverse-engineer-marketing-references-content-teardown-md.md)
- [`skills/reverse-engineer-marketing/references/data-sources.md`](files/273-skills-reverse-engineer-marketing-references-data-sources-md.md)
- [`skills/reverse-engineer-marketing/references/funnel-hack.md`](files/274-skills-reverse-engineer-marketing-references-funnel-hack-md.md)
- [`skills/reverse-engineer-marketing/references/go-inside.md`](files/275-skills-reverse-engineer-marketing-references-go-inside-md.md)
- [`skills/reverse-engineer-marketing/references/hidden-signals.md`](files/276-skills-reverse-engineer-marketing-references-hidden-signals-md.md)
- [`skills/reverse-engineer-marketing/references/industries/agencies-b2b-services.md`](files/277-skills-reverse-engineer-marketing-references-industries-agencies-b2b.md)
- [`skills/reverse-engineer-marketing/references/industries/automotive.md`](files/278-skills-reverse-engineer-marketing-references-industries-automotive-md.md)
- [`skills/reverse-engineer-marketing/references/industries/care-services.md`](files/279-skills-reverse-engineer-marketing-references-industries-care-services.md)
- [`skills/reverse-engineer-marketing/references/industries/consumer-hardware.md`](files/280-skills-reverse-engineer-marketing-references-industries-consumer.md)
- [`skills/reverse-engineer-marketing/references/industries/cpg-food-beverage.md`](files/281-skills-reverse-engineer-marketing-references-industries-cpg-food.md)
- [`skills/reverse-engineer-marketing/references/industries/crypto-web3.md`](files/282-skills-reverse-engineer-marketing-references-industries-crypto-web3-md.md)
- [`skills/reverse-engineer-marketing/references/industries/ecommerce-dtc.md`](files/283-skills-reverse-engineer-marketing-references-industries-ecommerce-dtc.md)
- [`skills/reverse-engineer-marketing/references/industries/education.md`](files/284-skills-reverse-engineer-marketing-references-industries-education-md.md)
- [`skills/reverse-engineer-marketing/references/industries/events-entertainment.md`](files/285-skills-reverse-engineer-marketing-references-industries-events.md)
- [`skills/reverse-engineer-marketing/references/industries/finance.md`](files/286-skills-reverse-engineer-marketing-references-industries-finance-md.md)
- [`skills/reverse-engineer-marketing/references/industries/fitness-wellness.md`](files/287-skills-reverse-engineer-marketing-references-industries-fitness.md)
- [`skills/reverse-engineer-marketing/references/industries/franchising.md`](files/288-skills-reverse-engineer-marketing-references-industries-franchising-md.md)
- [`skills/reverse-engineer-marketing/references/industries/gambling-betting.md`](files/289-skills-reverse-engineer-marketing-references-industries-gambling.md)
- [`skills/reverse-engineer-marketing/references/industries/games-pc-console.md`](files/290-skills-reverse-engineer-marketing-references-industries-games-pc.md)
- [`skills/reverse-engineer-marketing/references/industries/govtech-public-sector.md`](files/291-skills-reverse-engineer-marketing-references-industries-govtech.md)
- [`skills/reverse-engineer-marketing/references/industries/healthcare.md`](files/292-skills-reverse-engineer-marketing-references-industries-healthcare-md.md)
- [`skills/reverse-engineer-marketing/references/industries/hospitality-travel.md`](files/293-skills-reverse-engineer-marketing-references-industries-hospitality.md)
- [`skills/reverse-engineer-marketing/references/industries/insurance.md`](files/294-skills-reverse-engineer-marketing-references-industries-insurance-md.md)
- [`skills/reverse-engineer-marketing/references/industries/legal-professional-services.md`](files/295-skills-reverse-engineer-marketing-references-industries-legal.md)
- [`skills/reverse-engineer-marketing/references/industries/local-services.md`](files/296-skills-reverse-engineer-marketing-references-industries-local.md)
- [`skills/reverse-engineer-marketing/references/industries/logistics-transportation.md`](files/297-skills-reverse-engineer-marketing-references-industries-logistics.md)
- [`skills/reverse-engineer-marketing/references/industries/manufacturing-industrial.md`](files/298-skills-reverse-engineer-marketing-references-industries-manufacturing.md)
- [`skills/reverse-engineer-marketing/references/industries/marketplaces.md`](files/299-skills-reverse-engineer-marketing-references-industries-marketplaces.md)
- [`skills/reverse-engineer-marketing/references/industries/media-creators.md`](files/300-skills-reverse-engineer-marketing-references-industries-media.md)
- [`skills/reverse-engineer-marketing/references/industries/mobile-apps-games.md`](files/301-skills-reverse-engineer-marketing-references-industries-mobile-apps.md)
- [`skills/reverse-engineer-marketing/references/industries/nonprofit.md`](files/302-skills-reverse-engineer-marketing-references-industries-nonprofit-md.md)
- [`skills/reverse-engineer-marketing/references/industries/real-estate.md`](files/303-skills-reverse-engineer-marketing-references-industries-real-estate-md.md)
- [`skills/reverse-engineer-marketing/references/industries/regulated-goods.md`](files/304-skills-reverse-engineer-marketing-references-industries-regulated.md)
- [`skills/reverse-engineer-marketing/references/industries/retail.md`](files/305-skills-reverse-engineer-marketing-references-industries-retail-md.md)
- [`skills/reverse-engineer-marketing/references/industries/saas.md`](files/306-skills-reverse-engineer-marketing-references-industries-saas-md.md)
- [`skills/reverse-engineer-marketing/references/industries/solar-home-energy.md`](files/307-skills-reverse-engineer-marketing-references-industries-solar-home.md)
- [`skills/reverse-engineer-marketing/references/landscape.md`](files/308-skills-reverse-engineer-marketing-references-landscape-md.md)
- [`skills/reverse-engineer-marketing/references/play-routing.md`](files/309-skills-reverse-engineer-marketing-references-play-routing-md.md)
- [`skills/reverse-engineer-marketing/references/playbook-template.md`](files/310-skills-reverse-engineer-marketing-references-playbook-template-md.md)
- [`skills/reverse-engineer-marketing/references/team-voices.md`](files/311-skills-reverse-engineer-marketing-references-team-voices-md.md)
- [`skills/reverse-engineer-marketing/references/timeline-analysis.md`](files/312-skills-reverse-engineer-marketing-references-timeline-analysis-md.md)
- [`skills/reverse-engineer-marketing/references/weak-spots.md`](files/313-skills-reverse-engineer-marketing-references-weak-spots-md.md)
- [`skills/reverse-engineer-marketing/scripts/teardown.mjs`](files/314-skills-reverse-engineer-marketing-scripts-teardown-mjs.md)
- [`skills/revops/references/automation-playbooks.md`](files/315-skills-revops-references-automation-playbooks-md.md)
- [`skills/revops/references/inbound-routing.md`](files/316-skills-revops-references-inbound-routing-md.md)
- [`skills/revops/references/lifecycle-definitions.md`](files/317-skills-revops-references-lifecycle-definitions-md.md)
- [`skills/revops/references/routing-rules.md`](files/318-skills-revops-references-routing-rules-md.md)
- [`skills/revops/references/scoring-models.md`](files/319-skills-revops-references-scoring-models-md.md)
- [`skills/sales-enablement/references/cold-call-scripts.md`](files/320-skills-sales-enablement-references-cold-call-scripts-md.md)
- [`skills/sales-enablement/references/deck-frameworks.md`](files/321-skills-sales-enablement-references-deck-frameworks-md.md)
- [`skills/sales-enablement/references/demo-scripts.md`](files/322-skills-sales-enablement-references-demo-scripts-md.md)
- [`skills/sales-enablement/references/objection-library.md`](files/323-skills-sales-enablement-references-objection-library-md.md)
- [`skills/sales-enablement/references/one-pager-templates.md`](files/324-skills-sales-enablement-references-one-pager-templates-md.md)
- [`skills/sales-enablement/references/win-loss-analysis.md`](files/325-skills-sales-enablement-references-win-loss-analysis-md.md)
- [`skills/schema/references/schema-examples.md`](files/326-skills-schema-references-schema-examples-md.md)
- [`skills/seo-audit/references/ai-writing-detection.md`](files/327-skills-seo-audit-references-ai-writing-detection-md.md)
- [`skills/seo-audit/references/international-seo.md`](files/328-skills-seo-audit-references-international-seo-md.md)
- [`skills/seo-audit/references/local-seo-pages-and-measurement.md`](files/329-skills-seo-audit-references-local-seo-pages-and-measurement-md.md)
- [`skills/seo-audit/references/local-seo-profile-and-citations.md`](files/330-skills-seo-audit-references-local-seo-profile-and-citations-md.md)
- [`skills/seo-audit/references/local-seo.md`](files/331-skills-seo-audit-references-local-seo-md.md)
- [`skills/seo-audit/references/rankings-push.md`](files/332-skills-seo-audit-references-rankings-push-md.md)
- [`skills/seo-audit/references/title-tags.md`](files/333-skills-seo-audit-references-title-tags-md.md)
- [`skills/site-architecture/references/mermaid-templates.md`](files/334-skills-site-architecture-references-mermaid-templates-md.md)
- [`skills/site-architecture/references/navigation-patterns.md`](files/335-skills-site-architecture-references-navigation-patterns-md.md)
- [`skills/site-architecture/references/platforms-and-migration.md`](files/336-skills-site-architecture-references-platforms-and-migration-md.md)
- [`skills/site-architecture/references/site-type-templates.md`](files/337-skills-site-architecture-references-site-type-templates-md.md)
- [`skills/sms/references/compliance.md`](files/338-skills-sms-references-compliance-md.md)
- [`skills/sms/references/platforms.md`](files/339-skills-sms-references-platforms-md.md)
- [`skills/sms/references/sequence-templates.md`](files/340-skills-sms-references-sequence-templates-md.md)
- [`skills/sms/references/whatsapp.md`](files/341-skills-sms-references-whatsapp-md.md)
- [`skills/social/references/carousel-frameworks.md`](files/342-skills-social-references-carousel-frameworks-md.md)
- [`skills/social/references/chinese-platforms.md`](files/343-skills-social-references-chinese-platforms-md.md)
- [`skills/social/references/listening-sources-template.md`](files/344-skills-social-references-listening-sources-template-md.md)
- [`skills/social/references/listening.md`](files/345-skills-social-references-listening-md.md)
- [`skills/social/references/platform-limits.md`](files/346-skills-social-references-platform-limits-md.md)
- [`skills/social/references/platforms.md`](files/347-skills-social-references-platforms-md.md)
- [`skills/social/references/post-templates.md`](files/348-skills-social-references-post-templates-md.md)
- [`skills/social/references/reverse-engineering.md`](files/349-skills-social-references-reverse-engineering-md.md)
- [`skills/social/references/ship-post.md`](files/350-skills-social-references-ship-post-md.md)
- [`skills/social/references/short-form-video.md`](files/351-skills-social-references-short-form-video-md.md)
- [`skills/social/references/x-algorithm.md`](files/352-skills-social-references-x-algorithm-md.md)
- [`skills/video/references/ai-video-prompting.md`](files/353-skills-video-references-ai-video-prompting-md.md)
- [`skills/video/references/code-rendered-product-films.md`](files/354-skills-video-references-code-rendered-product-films-md.md)
- [`skills/video/references/edit-anatomy.md`](files/355-skills-video-references-edit-anatomy-md.md)
- [`skills/video/references/product-demo-recording.md`](files/356-skills-video-references-product-demo-recording-md.md)


---

Linked from: [#10](../../items/01-marketing-growth/010-marketing-skills-com-corey-haines-free-mit-library-of-53.md), [#13](../../items/01-marketing-growth/013-corey-haines-adds-20-more-ai-agent-marketing-use-cases-win.md) · [← All repos](../README.md)

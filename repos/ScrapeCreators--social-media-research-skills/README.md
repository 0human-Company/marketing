---
repo: "ScrapeCreators/social-media-research-skills"
url: "https://github.com/ScrapeCreators/social-media-research-skills"
description: "AI agent skills for social media research. Outlier posts, comment mining, competitor teardowns, ad libraries & trends across TikTok, Instagram, YouTube, Reddit, X, LinkedIn & more. Powered by ScrapeCreators. Works with Claude Code, Cursor, Codex, Gemini CLI."
commit: "64ba7b4dea71"
source_items: [49]
---

<a id="repo-scrapecreators-social-media-research-skills"></a>

# ScrapeCreators/social-media-research-skills

- **URL:** https://github.com/ScrapeCreators/social-media-research-skills
- **Description:** AI agent skills for social media research. Outlier posts, comment mining, competitor teardowns, ad libraries & trends across TikTok, Instagram, YouTube, Reddit, X, LinkedIn & more. Powered by ScrapeCreators. Works with Claude Code, Cursor, Codex, Gemini CLI.
- **Linked from:** [item 49](../../items/06-content-social/049-github-scrapecreators-social-media-research-skills-agent.md) — GitHub ScrapeCreators/social-media-research-skills: agent skills for outlier posts, comment mining, competitor
- **Fetched at commit:** `64ba7b4dea71` (2026-08-26T12:26:01-05:00)

##### README (README.md)

###### Social Media Research Skills for AI Agents

Practical AI agent skills for social media research, powered by [ScrapeCreators](https://scrapecreators.com).

These skills help agents find outlier posts, mine comments, summarize transcripts, tear down competitors, analyze ad libraries, and turn public social data into useful business artifacts.

This is not just endpoint routing. The goal is to give your AI agent complete research workflows it can run across TikTok, Instagram, YouTube, Reddit, X/Twitter, LinkedIn, Facebook, Threads, Bluesky, Pinterest, Rumble, ad libraries, and more.

###### Install

```bash
npx skills add ScrapeCreators/social-media-research-skills
```

Works with Claude Code, Cursor, OpenAI Codex, GitHub Copilot, Gemini CLI, Windsurf, VS Code, and other agents that support the [Agent Skills spec](https://agentskills.io).

###### Setup

Set your ScrapeCreators API key:

```bash
export SCRAPECREATORS_API_KEY=sk_...
```

Get a key at [scrapecreators.com](https://scrapecreators.com).

###### Available Skills

| Skill | Use it when you want to... | Output |
|---|---|---|
| [`outlier-post-finder`](skills/outlier-post-finder/) | Find posts, reels, shorts, tweets, or videos that beat a creator's baseline | Outlier table, repeatable patterns, hooks to steal |
| [`transcript-intelligence`](skills/transcript-intelligence/) | Analyze video transcripts from TikTok, Instagram, YouTube, Facebook, X, LinkedIn, Rumble, or Reddit | Summary, hooks, claims, quotes, content atoms |
| [`comment-mining`](skills/comment-mining/) | Mine comments for questions, objections, pain points, product ideas, and audience language | VOC report, themes, quotes, content ideas |
| [`competitor-social-research`](skills/competitor-social-research/) | Compare competitors' social strategy and find what is working | Competitor brief, content pillars, gaps, recommendations |
| [`ad-library-teardown`](skills/ad-library-teardown/) | Analyze active Meta, Google, and LinkedIn ads | Messaging angles, hooks, CTAs, offers, test ideas |
| [`trend-discovery`](skills/trend-discovery/) | Find trending topics, hashtags, sounds, posts, and short-form formats in a niche | Trend brief, evidence table, suggested content angles |
| [`influencer-prospecting`](skills/influencer-prospecting/) | Build creator or influencer prospect lists from public social data | Prospect CSV/table, fit score, outreach notes |
| [`audience-research`](skills/audience-research/) | Evaluate creator or brand audience fit from public profile and demographic signals | Audience-fit report, market/country notes, confidence labels |
| [`social-listening-brief`](skills/social-listening-brief/) | Research what people are saying about a brand, topic, product category, or niche | Multi-source brief, themes, cited examples, sentiment caveats |
| [`product-demand-research`](skills/product-demand-research/) | Validate product ideas and find pain points from social posts, comments, and Reddit | Demand signals, pains, objections, exact language, ideas |
| [`creator-profile-teardown`](skills/creator-profile-teardown/) | Analyze why a creator or brand account works and what to copy | Positioning teardown, content pillars, outliers, playbook |
| [`content-repurposing`](skills/content-repurposing/) | Turn social videos, transcripts, and posts into reusable content assets | LinkedIn posts, X threads, scripts, newsletter/blog ideas |
| [`scrapecreators-api`](skills/scrapecreators-api/) | Route a raw scraping/fetching request to the right ScrapeCreators endpoint | API calls, endpoint references, pagination guidance |

###### Example Prompts

```text
Find the outlier posts for @starterstory on YouTube Shorts from the latest page of videos.
```

```text
Analyze the transcripts from these 12 TikToks and pull out the best hooks, claims, and reusable content angles.
```

```text
Mine the comments on this viral Instagram Reel. I want objections, questions, buying intent, and exact audience language.
```

```text
Compare these five brands on TikTok and Instagram. What formats and topics are working for each one?
```

```text
Tear down the active Facebook, Google, and LinkedIn ads for this competitor. Give me hooks, offers, CTAs, and what to test.
```

###### How the Skills Work Together

```text
scrapecreators-api
        │
        ▼
social research workflows
 ├─ outlier-post-finder
 ├─ transcript-intelligence
 ├─ comment-mining
 ├─ competitor-social-research
 ├─ ad-library-teardown
 ├─ trend-discovery
 ├─ influencer-prospecting
 ├─ audience-research
 ├─ social-listening-brief
 ├─ product-demand-research
 ├─ creator-profile-teardown
 └─ content-repurposing
```

The workflow skills should use `scrapecreators-api` as the data layer when they need endpoint details. Each workflow produces a useful artifact, not just raw JSON.

###### Design Principles

1. **Workflow-first, API-second** — users ask for a business outcome, not an endpoint.
2. **Public-data only** — ScrapeCreators extracts public social data. Do not promise logged-in/private data.
3. **Cited outputs** — include source URLs for posts, videos, ads, and comments whenever possible.
4. **Baseline-aware analysis** — judge performance against a creator's own normal performance, not only raw vanity metrics.
5. **Exact language matters** — preserve useful comments, hooks, captions, and transcript quotes verbatim.
6. **Keep outputs actionable** — end with patterns, recommendations, test ideas, or a CSV when useful.

###### Links

- [ScrapeCreators](https://scrapecreators.com)
- [API Documentation](https://docs.scrapecreators.com)
- [MCP Integration](https://docs.scrapecreators.com/integrations/mcp)
- [Agent Skill Docs](https://docs.scrapecreators.com/integrations/agent-skill)

##### Skill files (13)

- [`skills/ad-library-teardown/SKILL.md`](skills/01-ad-library-teardown.md)
- [`skills/audience-research/SKILL.md`](skills/02-audience-research.md)
- [`skills/comment-mining/SKILL.md`](skills/03-comment-mining.md)
- [`skills/competitor-social-research/SKILL.md`](skills/04-competitor-social-research.md)
- [`skills/content-repurposing/SKILL.md`](skills/05-content-repurposing.md)
- [`skills/creator-profile-teardown/SKILL.md`](skills/06-creator-profile-teardown.md)
- [`skills/influencer-prospecting/SKILL.md`](skills/07-influencer-prospecting.md)
- [`skills/outlier-post-finder/SKILL.md`](skills/08-outlier-post-finder.md)
- [`skills/product-demand-research/SKILL.md`](skills/09-product-demand-research.md)
- [`skills/scrapecreators-api/SKILL.md`](skills/10-scrapecreators-api.md)
- [`skills/social-listening-brief/SKILL.md`](skills/11-social-listening-brief.md)
- [`skills/transcript-intelligence/SKILL.md`](skills/12-transcript-intelligence.md)
- [`skills/trend-discovery/SKILL.md`](skills/13-trend-discovery.md)


---

Linked from: [#49](../../items/06-content-social/049-github-scrapecreators-social-media-research-skills-agent.md) · [← All repos](../README.md)

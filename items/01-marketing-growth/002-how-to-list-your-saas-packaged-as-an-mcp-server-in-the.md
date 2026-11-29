---
id: 2
title: "How to list your SaaS (packaged as an MCP server) in the Gemini CLI extension marketplace (DR 80) for discovery; quotes his own Cursor Marketplace (DR 91) version of the hack"
category: "Marketing & Growth"
author: "Taras"
handle: "@tarasshyn"
posted: "Tue 17 Nov 2026, 13:56 WET (UTC+0)"
source_url: "https://x.com/tarasshyn/status/2122690332856844337"
saved_note: "Gemini CLI submission for AC:"
---

<a id="item-2"></a>

# 2. How to list your SaaS (packaged as an MCP server) in the Gemini CLI extension marketplace (DR 80) for discovery; quotes his own Cursor Marketplace (DR 91) version of the hack

> **Shared:** Tue 17 Nov 2026, 21:29 WET (UTC+0) · **Category:** Marketing & Growth · **Source:** https://x.com/tarasshyn/status/2122690332856844337

- **Shared in #autonomous-companies:** Tue 17 Nov 2026, 21:29 WET (UTC+0)
- **Vijay's note:** “Gemini CLI submission for AC:”
- **Category:** Marketing & Growth
- **Link:** https://x.com/tarasshyn/status/2122690332856844337

- **Author:** Taras (@tarasshyn)
- **Type:** Long-form post
- **Posted:** Tue 17 Nov 2026, 13:56 WET (UTC+0)
- **Link:** https://x.com/tarasshyn/status/2122690332856844337
- **Metrics (as of 29 Nov 2026):** 3,301 views · 24 likes · 0 reposts · 6 replies · 1 quotes · 48 bookmarks

##### Post text

Another great visibility hack for your SaaS is to get listed in the Gemini CLI extension marketplace (DR 80). Your SaaS becomes an extension people can discover and install right inside Gemini CLI.

Here is how:

1. Package your MCP server as a Gemini CLI extension with a gemini-extension.json file at the root (ask Claude to build it for you).  
2. Publish it in a public GitHub repo.  
3. Add the gemini-cli-extension topic in the repo's About section.  
4. Create a version tag and GitHub release. Make sure that tagged version contains your gemini-extension.json file.  
5. Wait for the daily crawler to pick it up. There is no submission form. Your extension gets listed automatically if it passes validation.

A few notes:

You get a listing in their marketplace, not a dedicated page for your SaaS. People can see what your extension does and copy the install command.

![002-img-01](https://pbs.twimg.com/media/HXVPmvFWQAALEqt?format=jpg&name=orig)

<details><summary>Text in this image (machine OCR, may contain recognition errors)</summary>

```text
adaptlypost
7h @adaptlypost/agent

‘Schedule, publish and measure social posts from Gemini CLI

Install this extension

| $gemini extensions install https://github.com/a... oO)

The extensions listed here are sourced from public repositories and created
by third-party developers. Google does not vet, endorse, or quarantee the
functionality or security of these extensions. Please carefully inspect any
extension and its source code before installing to understand the permissions
it requires and the actions it may perform.

1.22.0

mop
D Context file

© View in Github

——
```

</details>

##### Quoted post — Taras (@tarasshyn)

- **Author:** Taras (@tarasshyn)
- **Type:** Long-form post
- **Posted:** Mon 16 Nov 2026, 16:14 WET (UTC+0)
- **Link:** https://x.com/tarasshyn/status/2122362757525692880
- **Metrics (as of 29 Nov 2026):** 2,769 views · 15 likes · 0 reposts · 2 replies · 1 quotes · 17 bookmarks

###### Post text

Another great visibility hack for your SaaS is to get listed on the Cursor Marketplace (DR 91). Your SaaS becomes a plugin people can install right inside Cursor.

Here is how:

1. Host a remote MCP server with OAuth sign-in (ask Claude to build it for you).  
2. Sign in at http://cursor.com/marketplace/publish and add your company details and logo.  
3. Tick Cursor, paste your MCP URL and add a short description.  
4. Add testing steps with a test account for their reviewers, then submit.

A few notes:

The Cursor Marketplace is curated, with only a handful of big players on it like Slack, Notion and Google Drive. Get in the queue early and you could be one of the first SaaS listed, which is a massive visibility boost.

![002q-img-01](https://pbs.twimg.com/media/HXQllwsWUAEbJ2Q?format=jpg&name=orig)

<details><summary>Text in this image (machine OCR, may contain recognition errors)</summary>

```text
@ cuRSOR

Marketplace / Research

Created by Context.dev
Verified by Cursor

View Source 7

Product Enterprise Pricing Resources

<€ Back

@ contextdev a=

Search, scrape, crawl, extract, parse, monitor, and process the live web with Context.dev.

/add-plugin context-dev

o

Dashboard
```

</details>

###### Post quoted inside the quoted post — Taras (@tarasshyn)

- **Posted:** Sun 15 Nov 2026, 14:01 WET (UTC+0)
- **Link:** https://x.com/tarasshyn/status/2121966924728823877

Another great visibility hack for your SaaS is to get listed on Meta's Muse (DR 82). Your SaaS becomes a connector people can use right inside Muse.

Here is how:

1. Host a remote MCP server with OAuth sign-in  
2. Go to http://muse.ai/platform, click "Submit a connector" and pick "Existing MCP".  
3. Add your MCP URL, docs URL, example prompts and a test account for their reviewers.  
4. Answer the intake questions about what your connector does, what data it touches and how users can delete it.  
5. Tick the security measures you have. Only the ones you actually have.  
6. Verify your server by publishing their challenge file under /.well-known/muse-challenge/ on your MCP domain.  
7. Run their sign-in test. Your access tokens have to last at least an hour, so raise the lifetime in your auth provider if it's shorter.

A few notes:

Muse is very exclusive right now, with only a handful of big players on it. Get in the queue early and you could be one of the first SaaS listed, which is a massive visibility boost.

![002qq-img-01](https://pbs.twimg.com/media/HXK9q2yW4AAzNym?format=jpg&name=orig)

<details><summary>Text in this image (machine OCR, may contain recognition errors)</summary>

```text
Submissions

AdaptlyPost
f Taras Shynkarenko
e e
Submitted In review
Oct 5, 2026 Nov 9, 2026

Submission requirements

Business verification

Vv
Approved
Data processing questionnaire
v
Completed
Technical details
In review
MCP server

81 tools, 1 resource, 0 prompts
View listing

Testing Approved

3/3 completed

View

View

View
```

</details>

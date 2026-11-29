---
id: 95
title: "LinkedIn (Alex Lieberman): Cody Schneider made 40 Facebook ads, 100 landing pages, 4 podcast bookings and 3 guest posts in one day, live"
category: "Marketing & Growth"
author: "Alex Lieberman"
handle: ""
posted: "Wed 18 Nov 2026, 15:30 WET (UTC+0)"
source_url: "https://lnkd.in/p/e2AKmkKQ"
saved_note: ""
---

<a id="item-95"></a>

# 95. LinkedIn (Alex Lieberman): Cody Schneider made 40 Facebook ads, 100 landing pages, 4 podcast bookings and 3 guest posts in one day, live

> **Shared:** Fri 27 Nov 2026, 21:16 WET (UTC+0) · **Category:** Marketing & Growth · **Source:** https://lnkd.in/p/e2AKmkKQ

- **Shared in #autonomous-companies:** Fri 27 Nov 2026, 21:16 WET (UTC+0)
- **Category:** Marketing & Growth
- **Link:** https://lnkd.in/p/e2AKmkKQ

- **Author:** Alex Lieberman — https://www.linkedin.com/in/alex-lieberman
- **Posted:** Wed 18 Nov 2026, 15:30 WET (UTC+0)
- **Resolved post URL:** https://www.linkedin.com/posts/alex-lieberman_this-guy-made-40-facebook-ads-100-landing-activity-7528842050822389760-Ojt7
- **Engagement:** 302 reactions · 69 comments

##### Post text

This guy made 40 Facebook ads, 100 landing pages, booked himself on 4 podcasts, and wrote 3 guest blog posts. In a single day. 

People called him a fraud. There was literally a Polymarket bet on whether he's a con artist.  
So i asked him to prove it live. And he did. 

Here's Cody Schneider's actual system for running 15,000+ paid ads per month entirely with AI: 

1. Give the agent one live source of truth.  
Airbyte pulls Facebook Ads, Google Analytics,  
HubSpot and payments into ClickHouse, syncing every hour. The agent reads from the warehouse, not the APIs, so no rate limits and no million rows stuffed into its context window.

2. Only write through the Facebook Ads API.  
Upload creative, turn ads on and off, move ads around. Never read. His take on the "my ad account got banned" stories: it's not the agent, it's breaking the API's terms of service.

3. Research before making anything.  
One skill uses Exa and Firecrawl to scrape Reddit, Inc. and social for your customer's pain points and desired outcomes, then writes 5 ad concepts and a brand style guide.

4. Make the statics in ChatGPT Images.  
Circle what you don't like and send it back. Then save the JSON prompt behind each ad to a Postgres database and tie it to the Facebook ad data, so the next batch starts from what worked. Cost: pennies.

5. Make the video in a chain.  
A voice model reads the script into an MP3. The script, the MP3 and a reference image go to Seedance, which renders at 480p. Word-by-word transcription fixes the pacing and any mispronounced words, then it's upscaled to 1080, FFmpeg adds phone-camera texture, and Tesseract adds the motion graphics. His fix for the uncanny valley: start from a real creator's photo, not a generated one.

The stack: Claude Code, Airbyte, ClickHouse, Exa, Firecrawl, ChatGPT Images, Seedance, FFmpeg, Tesseract. He runs it on his own platform Graphed, but says you can piece it together open source.

His best line: "all marketing is now just code and tokens."

Watch the full conversation here: https://lnkd.in/e3zdE-rH

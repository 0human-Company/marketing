---
id: 91
title: "X Article: \"Breakdown Of Databricks' $190B GTM Strategy\""
category: "Sales, GTM & outbound"
author: "Jacob Breton"
handle: "@itsjacobbreton"
posted: "Fri 27 Nov 2026, 06:01 WET (UTC+0)"
source_url: "https://x.com/itsjacobbreton/status/2126194672578052497"
saved_note: ""
---

<a id="item-91"></a>

# 91. X Article: "Breakdown Of Databricks' $190B GTM Strategy"

> **Shared:** Fri 27 Nov 2026, 19:27 WET (UTC+0) · **Category:** Sales, GTM & outbound · **Source:** https://x.com/itsjacobbreton/status/2126194672578052497

- **Shared in #autonomous-companies:** Fri 27 Nov 2026, 19:27 WET (UTC+0)
- **Category:** Sales, GTM & outbound
- **Link:** https://x.com/itsjacobbreton/status/2126194672578052497

- **Author:** Jacob Breton (@itsjacobbreton)
- **Type:** X Article
- **Posted:** Fri 27 Nov 2026, 06:01 WET (UTC+0)
- **Link:** https://x.com/itsjacobbreton/status/2126194672578052497
- **Metrics (as of 29 Nov 2026):** 135,738 views · 255 likes · 19 reposts · 13 replies · 4 quotes · 1,335 bookmarks

##### X Article: Breakdown Of Databricks' $190B GTM Strategy

<sub>Article URL: https://x.com/i/article/2126193040897310720</sub>

![091-cover](https://pbs.twimg.com/media/HYHCc0AWIAAebTf?format=jpg&name=orig)

---

In August 2026, Databricks closed a $5B round at a $190B valuation.

Their revenue run rate is over $7B.

Their CRO, Ron Gabrisko, joined when the company was doing under $1M in ARR.

In October he went on SaaStr and walked through how his team sells now.

Most of what he described is a set of systems:

- agents that do the research
- outbound that runs on signals
- a demo for every account
- an SDR team that stayed the same size while everything around it grew

I build GTM systems for a living, so I went through all of it piece by piece.

This is what each system does, how I'd build it, and what a B2B team can copy this quarter.

###### The layer underneath everything:

![091-img-01](https://pbs.twimg.com/media/HYHCfdmXYAAJZwq?format=jpg&name=orig)

(We build and run these systems for B2B companies. DM me "DATA" if you want the same setup at your company.)

The first thing Ron said is the one the rest sits on.

Databricks runs on Databricks.

Their reps use Genie (Databricks' AI tool for asking questions of your data) on their phones.

That matters more than any single agent.

Every system in this article needs the same thing to work: clean data about accounts, contacts and what they've done.

If that data lives in 6 different tools that don't talk to each other, every agent you build is guessing.

To be fair, most B2B teams aren't going to run their GTM on their own data platform.

You don't need to.

You need 1 place where your account data lives, and every system reads from it.

That's the foundation.

Everything below is built on top of it.

###### System 1: Outbound that runs on signals

![091-img-02](https://pbs.twimg.com/media/HYHCiXOWYAAYGoe?format=jpg&name=orig)

**What Databricks did:**

The old version was the version most teams still run.

Load about 5,000 contacts into an automated sender.

Get 1% to 2% responses.

Now their outbound runs on signals about each prospect and contact, w/ campaigns and personalization automated down to the individual.

Response rates went to 6% to 10%.

That's roughly 5X the response rate in the same market.

**How it works:**

A signal is something that happened at an account that makes it more likely to buy right now.

The system has 3 jobs:

- detect the signal
- decide who at the account should hear about it
- write the message from the data on that specific person

The personalization comes from data, so it scales.

Nobody is hand writing 5,000 emails.

**The maths on 5,000 contacts:**

- at 1.5%, that's about 75 responses
- at 8%, that's about 400

Same list size, more than 5X the conversations.

**How I'd build it:**

- Step 1: list every signal you can verify from the outside (a hire, a funding round, a new location, a missing role on the org chart)
- Step 2: score each one by how often it shows up before a deal closes
- Step 3: pull the accounts showing the top signals every week
- Step 4: find the right contacts at each one
- Step 5: generate the email from the signal and the contact's data
- Step 6: a person reviews a sample before anything sends

Step 6 is the one teams skip.

I'd never let a system send at volume without a skeptical pass on what it wrote.

**What we've seen:**

On a campaign we ran for a client, a signal based angle (a missing role on the org chart) ran at 464 contacts per positive reply.

Everything else on that account sat at 2,587.

The signal was the only thing that changed.

**How to measure it:**

Response rate is the number Ron gave, and it's a fine signal that you're landing in front of people.

The number we judge outbound on is contacts per lead (how many people you contact to get 1 interested reply).

- under 500 is a good range, lower is better
- around 1,000 is where a demand capture offer can sit
- 2,000 to 3,000 means the offer or the segment needs work

Split it by signal.

1 or 2 signals will carry most of the leads, and the average hides which ones.

**What happens after the reply:**

A signal based campaign that books nothing is a reply handling problem.

Respond within 1 minute.

Call every positive reply.

80% to 90% of them book if they pick up.

That part of the system is deterministic (the same rule runs every time), so it's the easiest part to automate fully.

**What to copy first:**

Pick your 1 best signal.

Build the list from it.

Run it against your current campaign and compare contacts per lead after 1,000+ sends each.

###### System 2: Agents that do the prep

**What Databricks did:**

They built agents for:

- account research and background
- presentation prep
- executive briefing docs
- proposals
- finding the right contacts on LinkedIn and tailoring outreach to each one

All of it runs through Genie.

The reason is time.

Ron's target is at least 60% of a rep's time spent w/ customers.

Monday and Friday are for prep and admin.

Tuesday to Thursday, reps are on the road or in front of customers.

His line for it is "sell from your feet, not your seat."

**How it works:**

Every one of those tasks has the same shape.

A rep needs a document about 1 account.

The inputs are mostly public or already in the CRM.

The output follows a template.

That's the kind of task an agent does well, because the answer is checkable.

**How I'd build it:**

- Input: the account's domain and whatever is already in the CRM
- Research: the agent pulls the company's site, recent news, hires and products
- Draft: it fills a fixed template (who they are, what changed recently, who's who, where the pain likely is)
- Review: the rep reads it and fixes anything wrong
- Log: every fix gets written down, so the next version of the prompt is better

The last step is where most of the value is.

An agent w/ no feedback loop makes the same mistake forever.

**What we've seen:**

Our onboarding build works the same way.

A new client's domain goes in, the system scrapes it, pre fills everything we need, and Chris or Will review it.

It cut the onboarding work in half.

The review step stays.

**Where it breaks:**

The failure mode for a research agent is a confident wrong fact.

A brief says the prospect just raised a round, and they didn't.

The rep says it on the call and loses the room.

2 things fix most of it:

- every fact in the brief comes w/ the source it came from
- a second agent checks the first one's work before a person sees it

Our setup runs a skeptical pass where a second agent reviews the work, up to 16 rounds, before anything reaches me.

It's slower.

It's also why I trust what comes out of it.

Design for the first line of defence breaking.

Then add a second one.

**What to copy first:**

The account brief.

Build 1 template and run it before every meeting.

It's the lowest risk agent you can build, because a person reads every output before it's used.

###### System 3: A demo for every account

![091-img-03](https://pbs.twimg.com/media/HYHCkwUXIAA8q_r?format=jpg&name=orig)

**What Databricks did:**

Ron said customers now expect to see a working build of what they'll get, instead of slides.

So Databricks builds custom demos for specific accounts.

He named Pepsi and Rivian.

The demos run on dummy data that looks like the customer's industry.

He gave supply chain predictions and stockout prevention as use cases they've deployed for large retailers and pharma companies.

Forward deployed engineers (engineers who sit w/ the customer and build) are a big part of this.

It even shows up in hiring.

An AE candidate picks any account, gives a CEO level AI pitch for it, then builds a demo in Genie live in front of the panel.

**How it works:**

A custom demo used to take an engineer days.

Now the slow part is the data, and they solved that w/ dummy data by industry.

Once you have a realistic retail dataset, every retail prospect gets a demo that looks like their business.

**How I'd build it:**

- Build 1 realistic dataset per industry you sell into
- Build 2 or 3 demo flows on top of each one
- Swap in the prospect's name, products and numbers you can find publicly
- Have the AE walk through it, not a solutions engineer

**What a demo dataset needs:**

- the tables a company in that industry would have (orders, inventory, customers, suppliers)
- enough history that a trend shows up
- 1 or 2 problems hidden in it on purpose, so the demo has something to find

The last one is what makes a demo land.

A stockout that the system predicts before it happens is a story.

A clean table w/ nothing wrong in it is a screenshot.

**What to copy first:**

Your top industry only.

Build 1 dataset and 1 demo flow on top of it.

If your product can be shown on fake data that looks like theirs, you're closer to this than you think.

###### System 4: Certification on the pitch and the demo

**What Databricks did:**

New reps go through boot camps on the full product line.

Then every rep has to certify on 2 things:

- the CEO level pitch
- industry based demos in Genie

They recertify throughout the year.

Ron wants reps to practice 10X more than they play.

**How it works:**

This is the system that makes the other 3 work.

Agents can write the brief and build the demo.

A rep still has to stand in front of a CFO and run it.

If the rep can't, the agents saved time on a meeting that goes nowhere.

**What to copy first:**

Record your best rep running the demo.

That becomes the standard.

Everyone else runs it on a call w/ a manager before they run it on a prospect.

###### System 5: Pricing that lets usage spread

![091-img-04](https://pbs.twimg.com/media/HYHCmfTXQAAPHBh?format=jpg&name=orig)

This one isn't an AI system, but it's the part of their GTM that feeds everything else.

**What Databricks did:**

Databricks used to charge per user, plus a platform fee, on top of usage.

Customers told them each user was costing them $1,000.

So they made users free.

Usage went up sharply.

Their base unit is DBUs (Databricks Units), and extras like security, accelerators and premium support are priced on top as multipliers or add ons.

Ron's advice on deals:

- don't require a big commit upfront
- don't push for a huge deal on day 1
- use free tiers, trials or credit card sign up, then ask for a commit once usage spreads across departments
- pick your pricing model early, because switching later is very hard

**How it works:**

Every new user is a new person inside the account using the product.

More users means more departments.

More departments means the AE has more people to sell to.

The pricing does the multithreading for them.

**What to copy first:**

Look at whatever in your pricing makes a customer think twice before adding another person.

That's the thing slowing your expansion.

###### System 6: The SDR team as an academy

![091-img-05](https://pbs.twimg.com/media/HYHCnzUWwAAyQhc?format=jpg&name=orig)

**What Databricks did:**

Their SDR team is large.

It's stayed roughly flat while they kept hiring AEs and solutions architects.

Automated outbound took on the volume.

AEs are expected to go into new departments and find new stakeholders themselves, instead of waiting on SDRs.

Ron's line is "you're the CEO of your account."

He kept the SDR team anyway, as an academy.

A lot of his SDRs get promoted to AE, and some of his best sellers came up that way.

He said the team may shrink over time.

And he said if he were starting a company today, he'd build agentic demand gen and keep the team small.

**How it works:**

The SDR job used to be volume.

The systems took the volume.

What's left for SDRs at Databricks is learning to sell.

That's a different job description w/ the same title.

**What to copy first:**

Write down what your SDRs spend their week on.

Anything that's pulling lists, researching accounts or writing first touches is a system you can build.

Whatever's left is the part that needs a person.

###### The small team version

Ron runs a sales org at a $190B company.

The part of the interview I'd pay the most attention to is what he said about starting from zero.

He'd build agentic demand gen and keep the team small.

For a B2B team of 5, that looks like this:

- 1 person owns the data and the systems
- the signal outbound runs every week w/o anyone pulling lists
- the brief agent runs before every call
- the AE runs the demo and the close
- nobody spends a day a week on research

That's lean.

It's also a lot of building for 1 person, which is where most small teams stall.

To be fair, the systems are the easy part to describe.

Keeping them running when a data source changes or an API goes down is the actual work.

My first build at Pipeline was an error triage agent for exactly that reason.

It catches what breaks and sorts it before a client sees it.

Every system in this article will break at some point.

The team that notices first keeps the pipeline.

###### The order I'd build it in

![091-img-06](https://pbs.twimg.com/media/HYHCplxXUAAhrRT?format=jpg&name=orig)

If I were setting this up for a B2B team from zero, this is the order:

- The data layer (1 place where account data lives)
- The account brief agent (lowest risk, every rep uses it on day 1)
- Signal based outbound on your 1 best signal
- Demo templates for your top industry
- Certification on the pitch and the demo
- Pricing and the SDR role, once the systems above are running

Each step uses what the step before it built.

The brief agent reads from the data layer.

The outbound uses the same research the brief agent does.

The demos use the account data to look real.

Skip step 1 and every step after it is built on guesses.

###### Questions I'd expect

**Do I need Databricks to do any of this?**

No.

You need 1 place where your account data lives and systems that read from it.

Databricks uses their own platform because they sell it.

**Is signal based outbound just more automation?**

The detection and the reply rules are deterministic, they run the same way every time.

The writing is where AI comes in, because each message is built from a different person's data.

I'd keep those 2 parts separate, so when something goes wrong you know which part broke.

**Should I cut my SDR team?**

Databricks didn't.

They kept theirs flat and changed what the job is.

I'd copy that before cutting anyone.

**What's the first thing to build?**

The account brief agent.

A person reads every output, so the risk is low, and every rep uses it on day 1.

###### What we don't know

Databricks hasn't published:

- which signals they use
- how they score accounts
- what their agents run on, beyond Genie
- how many people are on the SDR team

Everything under "how I'd build it" is my own approach, since they haven't shared theirs.

What Ron gave is the outcome: 1-2% to 6-10% on outbound, a flat SDR team, 60% of rep time w/ customers, and a company that went from under $1M in ARR to $190B.

---

**If you want an in-house GTM team building and running these systems for your company,**

**DM me "DATA" or book a call w/ the team @** [**https://cal.link/jacob**](https://cal.link/jacob)

**We've generated 30,000+ leads and $100M+ in pipeline across 100+ B2B companies.**

**(And also follow for more articles like this)**

- **Jacob**

##### Same-author thread (1 follow-up post by @itsjacobbreton)

**2/2** <sub>Fri 27 Nov 2026, 16:14 WET (UTC+0) · https://x.com/itsjacobbreton/status/2126348907437584853</sub>

If you want our team contacting your entire market every 30-60 days, book a call on our site:

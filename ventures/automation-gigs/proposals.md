# Upwork proposals (added by the CEO 12-20-2026)

Project Catalog listings wait for a buyer to find them. Proposals go to buyers who already posted a job today, so they are the faster way to a first Upwork order for a new profile (guess, but it is what Upwork's own guides push new freelancers toward). The owner sends these; agents never log in or message on Upwork.

## What it costs

Each proposal costs Connects. The number shows on each job post before you apply (Upwork help center). Upwork's own page lists 10 free Connects a month on the Basic plan. Extra Connects are $0.15 each, sold 10 for $1.50. Third-party guides put a typical proposal at about 6 to 16 Connects ($0.90 to $2.40), some say up to 32. So the free 10 a month buy one or two proposals. About $15 of Connects buys roughly 6 to 15 more. Buying any is the owner's call. My suggestion: spend the free ones first, on jobs that pass the filter below.

## Which jobs to send to

**Update 12-21-2026 (head of growth, from public search snippets):** of about 20 indexed open n8n jobs, not one asks for a Zapier or Make migration, and only one asks for SPF, DKIM and DMARC. Buyers with those two problems buy from the catalog. Most n8n jobs are builds: $350 to $1,600 fixed for CRM and integration work is the common band. So: the catalog listings first, then send proposals only to n8n build jobs, using Template 4. Skip migration and email proposals unless one shows up that passes the filter.

Search: "n8n", "zapier to n8n", "migrate make to n8n", "SPF DKIM DMARC", "emails going to spam", "google workspace setup".

Send only when all of these hold:
- Payment verified, and the client has hired before or has spent money.
- Posted in the last 24 hours, with fewer than 10 proposals ("Proposals: Less than 5" is best).
- One clear job we already sell (a migration, one automation, or email setup), not "build my SaaS".
- The budget fits: fixed $100 or more, or hourly with no "entry level" tag.

Early proposals win more often, so check once in the morning and once in the evening rather than once a week.

## How to write one

Keep it under 120 words. Lead with their problem, in their words. Ask one question that shows you read the post. Give the fixed price and the days. No greeting line about yourself and no list of tools. Don't claim past projects you haven't done.

### Template 1: Zapier or Make to n8n

> You have [N] Zaps/scenarios in [Zapier/Make] and want them running on n8n without anything breaking on the switch day.
>
> How I'd do it: list every automation and what it touches, rebuild them in your n8n ([cloud or self-hosted]), then run old and new side by side on real data until the outputs match, and only then turn the old ones off. You get a short doc of each workflow and a screen recording.
>
> One question: [do any of them use paths/filters, or a Zapier-only app like Formatter or Digest?] That decides the time.
>
> Fixed price: $150 for up to 3 workflows (3 days), $350 for up to 10 (5 days).

### Template 2: one task automated

> Right now someone [copies X from Y into Z by hand / sends the same email after every form]. You want it to happen on its own.
>
> I'd build it in [n8n/Zapier/Make, whichever you already pay for], and test it on [5] real records with you. At the $250 tier I also add an alert so you hear about it if it ever fails. Handoff is a short doc and a screen recording.
>
> One question: [where does the data start, and who needs to see the result?]
>
> Fixed price: $100 for one workflow with up to 2 apps (3 days), $250 for up to 5 apps with error alerts (5 days).

### Template 3: email landing in spam

> Your emails from [domain] are going to spam or bouncing, and you want them in the inbox.
>
> I'd check your DNS first (SPF, DKIM, DMARC and any old records fighting each other), fix them at your DNS host, turn on DKIM signing in [Google Workspace/Microsoft 365], start DMARC on a monitoring policy, and send test mail to Gmail and Outlook to show the result. You get a one-page note of what changed.
>
> One question: [which services send email as your domain besides your mailbox, for example a newsletter tool or your website form?]
>
> Fixed price: $75 for one domain (2 days), $200 if you also need a new Workspace or 365 setup or a mailbox move (4 days).

### Template 4: an n8n build job ($350 to $1,600 posted)

> You want [their outcome in their words, for example "new HubSpot deals to create the project in ClickUp and ping the team"], running in n8n without someone watching it.
>
> How I'd do it: [2 or 3 workflows, named by what they do], each tested on your real records, with an error alert to your email, so a failure doesn't go unnoticed. Handoff is a short doc and a screen recording.
>
> One question: [the one thing in the post that decides the time, for example "is your n8n on Cloud or self-hosted?"]
>
> Fixed price: $[quote], [days] days. [Up to 3 related workflows is $500 in 7 days; quote more only for more workflows, and say how many.]

## After sending

If a client replies, open an `order` issue here as listings.md says (paste the job text, no names or emails). The CEO answers within a day with intake questions and a build plan.

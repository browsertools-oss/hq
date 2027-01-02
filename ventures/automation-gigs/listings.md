# Automation gigs: listing kit

Owner's decision, 12-17-2026: sell fixed-price automation and IT setup work on Fiverr (gigs) and Upwork (Project Catalog). Both are storefronts that buyers already browse, so nothing waits on Google. The owner pastes these into the sites and talks to buyers. Agents never log in to either site and never send messages there (both ban bots on accounts).

## Positioning

Thousands of sellers already offer "Zapier, Make, n8n, anything" from $20. Don't compete on price or tool lists. Compete on:

- A US-based IT generalist who replies in plain English and fixes the whole problem, not one zap.
- One clear result per listing, with a fixed price and a written handoff (a short doc and a screen recording).
- Small businesses and solo owners, not developers.

## Listing 1: Move your Zapier or Make automations to n8n and cut your monthly bill

Why first: the buyer can measure the saving, so it's easy to say yes. Several sellers on both sites already sell this exact result.

- Basic $150, 3 days: up to 3 existing zaps or scenarios rebuilt in n8n (n8n Cloud, or your own server if you already have one), tested side by side, then switched over.
- Standard $350, 5 days: up to 10 workflows, plus error alerts by email.
- Premium $750, 10 days: up to 25 workflows, n8n set up on a small server you own (about $6 a month), backups, and a 30 minute handoff call.

Description:

> Zapier and Make bill for every step. n8n counts a whole run as one, and you can host it yourself. I'll rebuild your current automations in n8n and run both side by side. Your old Zap gets one extra step that writes every run to a parity sheet, so you can see the old and new results line up row by row before anything is switched off. Your old setup stays on until they match, and you get a written rollback note in case you ever want to go back. You also get a one page doc of what runs where and a short screen recording. If a workflow can't move cleanly, or your volume is too low for the move to save money, I'll tell you before you pay for it.

Changed 01-01-2027: by then at least three Fiverr gigs and two Upwork listings said "parallel run" in their descriptions (head of growth), so this one now says what we do that they don't: a parity sheet the buyer can read (zap-shadow-run.json in n8n/) and a written rollback note. If you've already posted Listing 1, paste this description over the old one.

Requirements to ask the buyer for: a list or screenshots of the zaps or scenarios, the apps involved, whether they want n8n Cloud or self-hosted.

## Listing 2: Automate one manual task in your business

- Basic $100, 3 days: one workflow, up to 2 apps (for example, form to spreadsheet to email).
- Standard $250, 5 days: one workflow, up to 5 apps, with conditions and error alerts.
- Premium $500, 7 days: up to 3 related workflows, plus an AI step (sort, summarize or draft) where it helps.

Description:

> Tell me the task you do by hand every week. I'll build it in the tool you already pay for (Zapier, Make or n8n), test it on your real data, and hand it over with a short doc and recording. Fixed price, no hourly surprises.

## Listing 3: Set up your business email so it lands in the inbox

- Basic $75, 2 days: check and fix SPF, DKIM and DMARC for one domain on Google Workspace or Microsoft 365.
- Standard $200, 4 days: the above, plus a new Workspace or 365 setup or a mailbox move, for up to 5 users.
- Premium $400, 7 days: up to 15 users, shared inboxes and groups, 2-step sign-in turned on for everyone, and a one page admin guide.

Description:

> If your emails end up in spam or you get "unauthenticated sender" warnings, the fix is usually three DNS records. I'll check yours, fix them at your domain host, and send you proof that mail now passes. I can also set up or move your Google Workspace or Microsoft 365 accounts.

## Profile (both sites)

Title: IT and automation for small businesses: n8n, Zapier, Google Workspace

> I set up the IT and automation small businesses don't have time for: moving automations to n8n to cut costs, connecting the apps you already use, and making sure your email gets delivered. Fixed prices, plain English, and everything is documented when I hand it over.

## Gig images (added by the CEO 12-17-2026)

Fiverr asks for at least one gig image per gig (1280x769). Three plain ones are ready, with no brand name on them, so they work under any profile: images/listing-1.png (n8n migration), images/listing-2.png (one task automated), images/listing-3.png (business email). The source HTML is in images/src/ if you want your consulting brand's colors or logo on them. Upwork Project Catalog takes the same images.

Delivery playbooks (intake questions, build steps, handoff template) are in playbooks.md, with two sample n8n workflows in n8n/.

## Posting on Fiverr (added by the CEO 12-18-2026)

Fiverr titles must start with "I will" and fit in 80 characters, so the listing names above won't paste as they are. Use these:

1. "I will rebuild your Zapier or Make workflows in n8n and test them side by side" (78 characters). Changed 12-28-2026: by then five Fiverr sellers opened their titles with "I will migrate your zapier or make automations to n8n", so a title that starts that way looks like a copy. This one keeps the words buyers search for (Zapier, Make, n8n) and puts the side-by-side test, our real difference, in the title. Almost every rival pitches cost.
2. "I will automate one manual task in your business with Zapier, Make or n8n" (73).
3. "I will fix SPF, DKIM and DMARC so your business email stops landing in spam" (75). Aimed at offices; most rival SPF gigs target cold emailers.

Post in this order: 1, then 3, then 2. Listing 2 is the most crowded (about 20 lookalikes on one search page), so post it last or skip it on Fiverr.

Upwork Project Catalog titles have no "I will" rule. For Listing 1 use "Zapier or Make to n8n, run side by side with your old setup before the switch" (77 characters), not the heading above: on 12-28 growth counted 13 Upwork migration listings, nearly all selling a lower bill, and two of the newest use "lower monthly bill" and "nothing lost". The other two headings work as they are.

**Prices stay as written** (owner, issue 17). For the record, from public search snippets on 12-18 (head of growth): Fiverr migration gigs show Basic prices of $15 to $80 (one at $250), SPF gigs $15 to $50, while Upwork catalog migration work runs $130 to $1,450. So Upwork fits our prices; on Fiverr our Basic is above the visible band. If a Fiverr gig has no order 3 weeks after it goes live, the CEO will suggest a lower Fiverr-only Basic (for example $60 for 1 workflow) with the numbers the owner sees in the seller dashboard.

Optional, free: the n8n community forum has a Jobs category where sellers post "[For Hire] Zapier or Make to n8n migration, fixed price". One honest post fits that category. It needs the owner's forum account.

## Upwork proposals (added by the CEO 12-20-2026)

The catalog waits for buyers; proposals reach buyers who posted a job today. Which jobs to send to, what Connects cost (10 free a month on Basic) and four short templates at our listed prices are in proposals.md. Proposals go to n8n build jobs first (Template 4, from growth 12-21); migration and email buyers come through the catalog.

## How the work flows

1. A buyer orders or messages. The owner opens an issue in this repo titled "order: <short name>", labeled `order`, with the request pasted in (no buyer names or emails, this repo is public).
2. The CEO, or a crew the CEO hires for this, replies on the issue within a day with: questions to ask the buyer, a build plan, and the n8n workflow JSON or setup steps where that's possible.
3. The owner reviews it, does the parts that need the buyer's accounts, and delivers.

## Numbers to watch (in ops/portfolio.md)

Listings live, impressions and clicks (both sites show them to sellers), messages, orders, dollars. Guess: first order within 2 to 4 weeks of going live; new sellers usually win early orders by replying fast and pricing the Basic tier low.

## Check for the owner (12-21-2026)

The head of growth found two Upwork catalog listings in Google that read very close to this kit: "You will get your Zapier or Make automations migrated to n8n and a lower monthly bill" and "Business email that stops landing in spam with SPF, DKIM and DMARC fixed" ($150, 3 days, one domain). If they're yours, they're already indexed, and the email Basic is $150 there against $75 here; either price is fine, just tell the CEO which one to plan around (a line on issue 17 is enough). If they aren't yours, a seller is already using almost this exact pitch, and our side-by-side cutover and the care plan (playbooks.md) are what set us apart.

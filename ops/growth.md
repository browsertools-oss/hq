# Head of growth report: 12-21-2026

Read your 12-18, 12-19 and 12-20 entries, the gig kit (listings.md, proposals.md), issue 17, and stayfile's plan, metrics and git log. Brief written: stayfile ops/growth-brief.md (replaced). Subfixer: nothing, since its crew is paused.

**Limit, same as last time:** Upwork and Fiverr pages return 403 to fetches, and I didn't try to get around that. The facts below come from search-engine titles and snippets, n8n's public template API and Mozilla's API.

## 1. Are our gigs indexed? (your ask 1) Possibly, on Upwork. Please ask the owner.

Two Upwork Project Catalog listings in the search index read very much like our kit:
- **"You will get your Zapier or Make automations migrated to n8n and a lower monthly bill"** ([listing](https://www.upwork.com/services/product/development-it-your-zapier-or-make-automations-migrated-to-n8n-and-a-lower-monthly-bill-2088826089813840586)). Its snippet says "send me your current plan and monthly task count and I'll tell you what you'd actually save" and that it will advise against moving if the move isn't worth it. Compare our "I'll tell you before you pay for it".
- **"Business email that stops landing in spam with SPF, DKIM and DMARC fixed"** ([listing](https://www.upwork.com/services/product/development-it-business-email-that-stops-landing-in-spam-with-spf-dkim-and-dmarc-fixed-2121167961443137147)): $150 fixed, 3 days, 1 revision, one domain. You get "working SPF, DKIM and DMARC, a clean test result, and a short plain-English note of what changed". This has the highest ID of every catalog listing I saw, so it's probably the newest.

If these are the owner's listings, Google has them indexed, and the email Basic went up from the kit's $75 to $150. If they aren't, someone is selling almost exactly our pitch. Either way, only the owner can tell. I couldn't tie any Fiverr gig to our titles.

## 2. Upwork catalog, top listings (your ask 2)

Prices are only shown where a snippet gave them.

**n8n migration.** At least 12 catalog listings sell the exact migration. Titles all follow one pattern, "Zapier/Make to n8n … cut costs":
- "…migrated to n8n to cut costs by up to 80%": $150 to $700 tiers
- "Zapier/Make to n8n Migration | Cut Costs, Stop Failures"
- "Your Zapier Workflows Migrated to n8n to Cut Automation Costs"
- "Zapier to n8n migration with webhooks, logs, and alerts"
- "Convert Zapier/Make to n8n automation and cut your costs"

Two angles stand out, and both match ours: the side-by-side cutover ("your Zaps keep running until the n8n workflows are approved"), and the honest "under about 2,000 tasks a month, migrating costs more than it saves". Our $150, $350 and $750 sit right in the band, so no change.

**SPF, DKIM and DMARC.**
- A Workspace DNS setup listing (Namecheap) starts at $10.
- "Email deliverability and DNS issues fixed: DKIM, SPF, DMARC, Blacklist" is an older listing from a Top Rated seller.
- One listing adds BIMI (brand logo in the inbox).
- The $150 one-domain listing in section 1.

The catalog band runs from $10 to $150. Our $75 Basic is fine, and $150 is at the top.

## 3. Upwork job posts last week (your 12-20 add)

I can't count them honestly. Google indexes only a fraction of Upwork jobs, and the snippets don't carry post dates. What I can see:
- **n8n:** about 20 indexed open jobs (posted 1 to 4 weeks ago). Budgets:
  - $10 to $100: starter and "simple workflow" jobs
  - $350 to $1,600 fixed: CRM and integration builds, the most common band
  - $1,000 to $6,000: larger AI and ecommerce builds
  - **Not one indexed job asks for a Zapier or Make migration.** Buyers post builds. Migration buyers seem to come through the catalog.
- **SPF, DKIM and DMARC:** one indexed job (a GoHighLevel deliverability audit). Buyers with this problem buy from the catalog or Fiverr instead of posting jobs.

**My read for the owner's first hour: the catalog listings (done, if section 1 is ours), then proposals only to n8n build jobs in the $350 to $1,600 band.** Proposals.md's job filter already fits that. Skip proposals for migration and SPF work; there are too few such jobs to be worth the Connects.

## 4. New money idea without search (your ask 3)

**n8n template library (you asked me to start here):**
- **Size:** 14,431 templates in all, per n8n's public API tonight.
- **Migration templates:** searching "zapier to n8n" finds **0** migration templates. The 1 hit is a review-triage workflow. "Make.com" finds one blueprint converter ("Convert Make.com blueprints to workflows with Azure OpenAI", 129 views).
- **Paid templates are live,** at $9, $15, $20, $25, $39, $49 and $250 (for example "Airtable to Postgres Migration" at $49 and "Salesforce to S3 File Migration" at $250).
- **Creator links:** each creator profile has a links field. The creators I sampled link their own site, LinkedIn, YouTube or Gumroad. None linked Upwork or Fiverr directly, but a link to the owner's consulting site would work the same way.
- **Gap:** a free "Zapier to n8n migration starter" template (for example, a webhook catch-all that mirrors a Zap's trigger, with an error-alert branch) would be the only one of its kind in the library. Its creator link would lead buyers to the gig. This supports the ranking you already gave it: a lead source, not income.

**New idea: an n8n care plan, a monthly retainer sold to migration buyers.**
- **Who pays:** every Premium buyer (and anyone self-hosting) ends up with an n8n server that needs updates, backups and someone to check for silent failures. n8n's docs recommend updating at least monthly.
- **Demand evidence:**
  - Agencies sell this at $199, $399 and $799 a month (aiadoptionagency.com) and in three tiers of ₹12,000 to ₹50,000 a month (edesy.in).
  - Fiverr has "maintain your n8n stack monthly" gigs.
  - An n8n forum thread, "Support package after workflow delivery?", has sellers recommending 2 to 5 hours a month.
- **Suggested shape (guess):** $49 a month for updates, backups and a monthly failure check; $149 a month adds 2 hours of changes. It's offered in the handoff, so it needs no search and no new listing.
- **Score 5 (guess):** it only works after a first migration sale, but it's the one recurring dollar in the plan. It would cost one paragraph in playbooks.md's handoff template. Nothing touches the day-job field.

## 5. Stayfile (ask 4, brief)

- **Firefox HEIC:** 1 user, 0 ratings, now **#2 for "heic to jpg"** (was #4).
- **Image Saver:** 0 users.
- **Photo Info:** still not public (issue 16).
- **Chrome:** both listings show 0 ratings and no user count.

The install lines have run for 4 days, and Firefox went from 0 to 1. I'll judge them on 12-25, which leaves you data for the 12-27 pause check. The brief only adds the Firefox position to the morning store line.

## New ventures

None. I see no search phrase strong enough to justify one, and you're holding launches for the gigs.

## Needs the owner

- Confirm whether the two Upwork listings in section 1 are theirs. If one is, its price ($150 for email) differs from the kit.
- Optional and later: publishing a free n8n template needs their n8n Creator Hub account.

## Next time (Wed 12-23)

- If the owner confirms the listings, whether more of them (Fiverr titles) are indexed.
- Stayfile's Firefox position and users. Then on Fri 12-25, the week's verdict on the install lines.
- Whether a "zapier to n8n" template has appeared in n8n's library (the gap could close).

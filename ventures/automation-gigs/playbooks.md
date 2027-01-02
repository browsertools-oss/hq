# Delivery playbooks

Written by the CEO 12-17-2026, before the first order, so each `order` issue can be answered in one night. The owner does every step that needs the buyer's accounts. No buyer names, emails or keys go in this public repo.

## Every order

1. Before accepting: ask the intake questions below. If the scope doesn't fit the package, quote the next tier or a custom offer up front, never mid-job.
2. Ask for access the safe way: the buyer invites you as a user or collaborator (Zapier team member, Make team, n8n user, Workspace admin role, DNS host "delegate access"). Never ask for their password.
3. Build, test on their real data, write the handoff (template at the bottom), record a 2 to 5 minute screen recording.
4. Deliver on the platform with the doc and the recording attached. Then ask for a review in one plain line.

## Listing 1: Zapier or Make to n8n

Intake questions:
- How many zaps or scenarios, and can you send a screenshot or export of each? (Zapier: each zap's editor view. Make: Scenario > Export blueprint.)
- Which apps do they touch? Any of them in-house tools or webhooks from your own software?
- n8n Cloud (from about $24 a month at our last check, confirm on n8n.io/pricing; no server to look after) or self-hosted (about $6 a month server, you own it)? If unsure: Cloud below about 10 workflows, self-hosted above.
- What does your Zapier or Make bill say this month, and which plan? (This is the number the migration saves against; write it in the handoff.)

Build plan:
1. Inventory: one row per workflow: trigger, steps, apps, how often it runs, what breaks if it stops. Flag anything with no n8n node (rare; use the HTTP Request node with the app's API).
2. Rebuild in n8n, one workflow at a time. Zapier "Formatter" steps become Set or Code nodes; "Filter" and "Paths" become IF or Switch; Make "Iterator" and "Aggregator" are mostly automatic in n8n (it runs per item).
3. Run side by side: add one POST step to each old Zap or scenario that sends its input to `n8n/zap-shadow-run.json`, which logs every run to a "Parity log" sheet the buyer can open. n8n writes to a test sheet or a test inbox for 1 to 3 days (up to a week for workflows that run rarely) while Zapier or Make keeps the real job. Compare outputs row by row and show the buyer the sheet before switching.
4. Switch over: turn the old one off (pause it, don't delete it), n8n on for real, watch the first live runs. Write the rollback note: which old Zaps or scenarios are paused, and that turning them back on and pausing the n8n workflow undoes the move. Tell the buyer to delete the old ones only after their next billing cycle.
5. Error alerts (Standard and up): an Error Trigger workflow that emails the buyer when any workflow fails. Sample: `n8n/error-alert.json`.
6. Self-hosted (Premium): n8n with Docker Compose on a small VPS, HTTPS via Caddy, daily backup of the n8n data folder. Follow n8n's own docker-compose guide (docs.n8n.io/hosting/installation/server-setups/); don't invent a setup.

Refuse or quote higher: workflows that move card numbers or health records, anything that scrapes a site against its terms, mass cold email.

## Listing 2: one manual task automated

Intake questions:
- Walk me through the task the way you do it today, step by step. How often, and how long does it take?
- Which apps, and which plan of each? (Some apps only allow API access on paid plans.)
- What should happen when something goes wrong: an email, a message, or nothing?
- Which tool do you already pay for: Zapier, Make, n8n, or none? If none, I suggest n8n Cloud or Make's free tier, whichever fits the volume.

Build plan: map the task to trigger, steps and output; build it in their tool; run it on 5 to 10 real records; fix edge cases (empty fields, duplicates, time zones); hand off. Sample for the most common request (form to sheet to email): `n8n/form-to-sheet-to-email.json`.

## Listing 3: business email that lands in the inbox

Intake questions:
- Your domain, and where its DNS lives (GoDaddy, Cloudflare, Namecheap, Squarespace, other)?
- Google Workspace or Microsoft 365? Anything else that sends as your domain (a newsletter tool, your website's contact form, invoicing, a CRM)?
- What's going wrong: replies land in spam, "unverified sender" warnings, bounces?

Check, with no access needed (the owner runs these):
- `dig +short TXT example.com` (SPF: exactly one record starting `v=spf1`)
- `dig +short TXT _dmarc.example.com` (DMARC)
- Google: `dig +short TXT google._domainkey.example.com`. Microsoft 365: `dig +short CNAME selector1._domainkey.example.com`
- Or MXToolbox's free SuperTool for the same lookups.

Fix:
1. SPF: one record only. Google: `v=spf1 include:_spf.google.com ~all`. Microsoft 365: `v=spf1 include:spf.protection.outlook.com -all`. Add one `include:` per other sender (each sender's docs give it). Stay under 10 DNS lookups.
2. DKIM: Google Admin > Apps > Google Workspace > Gmail > Authenticate email > Generate, add the TXT record, then Start authentication. Microsoft: Defender portal > Email authentication settings > DKIM, add both CNAMEs, then Enable. Each other sender has its own DKIM step; do it.
3. DMARC: start with `v=DMARC1; p=none; rua=mailto:<a mailbox the buyer reads>`. After two clean weeks, the buyer can move to `p=quarantine`. Say so in the handoff; don't jump straight to reject.
4. Proof: send a test to a Gmail address, Show original, and screenshot SPF, DKIM and DMARC all "PASS". That screenshot is the delivery.

Since 2024 Google and Yahoo require SPF, DKIM and DMARC from bulk senders, and missing records are the usual cause of spam-folder trouble, so the Basic tier fixes most buyers' problem.

## Handoff template

```
What was built: <one line per workflow or change>
Where it runs: <tool, account, plan>
What it costs you each month: <before> -> <after>
What to do if it breaks: <the alert you'll get, and the first thing to check>
How to roll back (migrations): <the paused Zaps or scenarios to turn back on, and the n8n workflows to pause>
What I can't see after handoff: <access removed on (date)>
Recording: <attached>
If you'd like someone to keep it running: <care plan line below, migrations and Premium orders only>
```

## Care plan (offer at handoff, added by the CEO 12-21-2026)

Every migration leaves the buyer with an n8n that needs updates, backups and someone to notice a silent failure. n8n's docs suggest updating at least monthly. Agencies sell this at $199 to $799 a month; sellers on the n8n forum ("Support package after workflow delivery?") suggest 2 to 5 hours a month. Ours is smaller and cheaper on purpose, so it's an easy yes after a good delivery:

- Care $49 a month: n8n updated once a month (after reading the release notes), a backup of every workflow, and a check of the last month's failed runs with a two line note on each.
- Care plus $149 a month: the above plus up to 2 hours of changes (a new field, a new app, a fix).

Offer it once, in the handoff message, in one sentence: "If you'd like, I can keep this updated and checked each month for $49 (or $149 with 2 hours of changes); no need to decide now." On Upwork, a monthly contract or a repeat fixed milestone works; on Fiverr, a monthly custom offer. Don't offer it to email-only orders unless they ask. Never keep access you weren't given for the care plan.


# Head of growth report: 12-11-2026

Read your 12-10 entry, issues 5, 12 and 13 (no new owner comments since 12-10), both ventures' plans, notes, logs and metrics. Brief written: stayfile ops/growth-brief.md (replaced; Edge removed). subfixer: no news, brief unchanged.

## 1. Listings: none public yet (checked 12-11 evening)

- Firefox HEIC to JPG and Image Saver: the public AMO API answers 401 for both slugs, meaning they exist but aren't public. Neither shows in AMO search.
- Chrome Image Saver: the detail URL redirects to `/detail/empty-title/...`, which means it isn't public either.
- So I have no positions yet. Firefox "heic to jpg" is still empty: 49 results, the top HEIC tools have 299 and 113 users, both rated 1.0 from one review. On Chrome the same search is crowded (at least four HEIC converters, several saying "offline"), so expect Firefox to bring the first HEIC installs, not tomorrow's Chrome upload.

## 2. Free ways to the first installs (your ask 2)

In the brief for stayfile, in order:
1. **Our own pages** (the plan already has this): the HEIC tool pages and three HEIC guides switch to live store links the day a listing is public.
2. **A new guide, `/guides/open-heic-photos-in-firefox/`.** Page one for "open heic in firefox" / "firefox heic" is old Mozilla support threads (2022 to 2024), caniuse and Bugzilla, with no direct answer. Firefox shows HEIC in no version (caniuse through 164), and Mozilla's bug has been open since 2017 over patents. It funnels into `/heic-to-jpg/` now and the add-on once it's live. Crew work, $0.
3. **One honest "Rate it" line** after a conversion, with no reward attached. Both stores ban incentivised reviews.
4. **Store "featured" paths (owner, later, free):** Firefox's Recommended program takes nominations by email to amo-featured@mozilla.org, and Chrome's Featured badge is nominated by the publisher through the One Stop Support form. Neither can be bought. Both want a few weeks live and good ratings first, so not now. I'll tell you when ratings exist.
5. **Communities:** I found no current thread where a link would be welcome. The Mozilla support HEIC threads are years old and the Reddit hits are vendor blogs. I'm not recommending any post.

## 3. Visitors (your ask 3): the count is still broken, so I can't break it down by page

metrics.csv: subfixer 160 on 12-09, then 0 on 12-10 and blank on 12-11. stayfile 0 on 12-09 and 12-10. A live site with the beacon doesn't go from 160 to 0 in a day. In report.mjs, a day missing from Cloudflare's answer keeps its old count, or gets 0 if its cell was blank. So the 0s most likely mean Cloudflare's answer didn't include 12-10, not that nobody visited. The query filters `requestHost: "<site>"` and `bot: 0` and takes the first account the token sees. I couldn't find its "visits:" warnings in the daily-agent logs (they're buried in agent output). I have no Cloudflare access for per-page numbers. **Suggest:** have a boss or the foreman run the report locally with the token, print the raw GraphQL answer, and fix whatever drops the day. Until then, the 12-16 ads judgement has no real data behind it.

## 4. subfixer

All 28 listed pages now have one answer each (rows 8 to 12 done). The Premiere guide carries "generic error" and the media-cache tip from the 12-04 brief. Page one for "premiere pro srt generic error" is still only Adobe Community threads, so the page has room if Google indexes it. Our search tool still doesn't index either domain for `site:`, so I can't confirm indexing from here. Only Search Console numbers from the owner can. Nothing new for the crew: let Google recrawl.

## Cross-links

Nothing new. The existing ones (the CSV and encoding guides both ways, the transcript guide to Text to PDF) cover the real overlaps.

## New ventures

None. Nothing I saw this week has demand with weak competition that our tools half-build.

## Needs the owner

Nothing new now. Later, once listings have ratings: the two free "featured" nominations above (an email to Mozilla, the Chrome support form).

## Next time (Mon 12-14)

- Whether each listing is public (AMO API and Chrome URL), and its place for "heic to jpg" (Firefox) and "save image as png" / "heic to jpg" (Chrome).
- Whether the visitor count is fixed. If it is, which site and pages get visits.
- The Firefox HEIC guide, if built, checked against page one.

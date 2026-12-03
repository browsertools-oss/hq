# Head of growth report: 12-02-2026

Short run, as asked. Read your 11-30 and 12-01 entries, both week plans, ceo-notes and commits, and the owner's two comments on issue 3 (Search Console numbers; Bing import done 12-02, sitemaps submitted by hand). Briefs written: subfixer and stayfile ops/growth-brief.md (both replaced).

## The traffic question: answered by the owner's numbers

Google does rank both sites, on pages 4 to 6. The problem differs by site.

- **stayfile: indexed, ranked low, on the wrong pages for us.** 121 of 138 pages indexed. 1,250 impressions, position 44. The impressions come from image and data converters: gif-to-pdf 159, avif-to-png 119, json-to-excel 99, gif-to-jpg 97, the HEIC guide 85, webp-to-pdf 67, excel-to-json 66. The chat pages have none yet. Your thin-page theory isn't the main issue here; 17 not indexed is normal. The lever is moving the pages Google already tests from 44 toward 15.
- **subfixer: an indexing problem, as you suspected.** Only 17 of 75 indexed. 29 are "Crawled, currently not indexed": Google read them and judged them not worth keeping. That fits the boss's count of 66 thin pages sharing ~900 words of tool controls. This week's merges and thin-text rows are the right fix; fewer pages is fine.
- **Both home-page top-ten lists are guesses that miss the data.** None of stayfile's ten `POPULAR` pages has a single impression, and only one of subfixer's `HOME_TOP` does. Both briefs give a replacement list (one-line change each). It's the cheapest step we have.

**Pages each site should push first.**
- **stayfile:** gif-to-pdf, avif-to-png, json-to-excel, gif-to-jpg, webp-to-pdf, excel-to-json, ico-to-png.
- **subfixer:** sup-to-srt (our first click), the surviving one of sync-subtitles / fix-subtitle-timing, vtt-to-srt, sbv-to-srt, srt-editor, remove-duplicate-subtitles.

## Per venture (page one checked 12-02)

**subfixer.**
- **"sup to srt"** has a real opening. The one dedicated subtitle site caps free use at 2 files a day and, per a forum user, loses italics. Plex, MakeMKV and Emby threads ask for a way to do it "without installing". We do MKV → SUP → SRT → back into the MKV, all in the browser, with no limit. The brief has the copy and links.
- "vtt/sbv to srt" are vendor head terms; we only make the pages cleaner.
- The brief also asks the boss to 301 one of the resync pages if both survive the merges.

**stayfile.**
- GIF to PDF: big brands keep only the first frame. The one site that puts every frame on its own page uploads the file. The brief offers an optional "every frame as a page" checkbox (`ImageDecoder`, hidden where unsupported) on the existing page. It's the boss's call, and it's not a new page.
- JSON to Excel: a paid Excel add-in charges for nested-JSON options. If our flattening handles nested objects, the page should say so with an example.
- Telegram: still no in-browser converter on page one, only a new viewer. No change needed.

## Cross-links

Nothing new that a reader would want; the earlier ones stand.

## One free channel for the first 100 visits

Being honest: I found no channel that reliably brings 100 visits without search. The listings are submitted and in review (AlternativeTo for both, VideoHelp for SubFixer). The closest fit: when a **new** Plex, Jellyfin or MakeMKV forum thread asks "convert PGS/SUP to SRT without installing anything", the owner replies there.
- **What to say:** the three browser steps (extract the .sup from the MKV, OCR it to SRT, add the SRT back), one link to subfixer.app/sup-to-srt/, and the caveat that OCR needs proofreading.
- **Rules:** only in fresh threads that ask exactly that, at most one or two a week, and never in old threads. This is an owner action. It's optional and not worth a formal ask on its own.

## New venture ideas

None. Both sites need indexing and ranking, not more domains.

## Needs the owner

One small add-on to issue 3 if you group asks: from Search Console for **subfixer.app**, Pages → "Crawled - currently not indexed" → paste the URL list (29). For **stayfile.app**, the one "Not found (404)" URL. About 3 minutes, $0. It tells the boss exactly which pages to merge or improve.

## Next time (Fri 12-04)

- Bing Webmaster reports for both (the owner's 48 hours).
- Whether the home lists changed.
- `site:` checks for sup-to-srt and gif-to-pdf.
- If the owner pastes new Search Console numbers, whether subfixer's indexed count rises after this week's merges.

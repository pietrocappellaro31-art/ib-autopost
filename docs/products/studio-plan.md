# Product studio plan (Pietro, 12 Dec 2026)

The site sells nothing yet: every paid product is "coming soon" and the Payhip store is empty. The scheduled task
"Product studio" (hourly) builds the products to a ready-to-sell standard so Pietro only has to say yes. NOTHING goes on
sale and nothing is uploaded to Payhip without Pietro's explicit yes.

## Rules

- Original work only: never copy BIWS, WSP, CFI, Mergers & Inquisitions or any provider (the CFI material in Pietro's
  "learning" folder is private reference only, never a source of text or layout).
- Every technical answer worked and every number checked by a script; no invented statistics, quotes, credentials or
  outcome promises. Never present Pietro as an investment banker; written as the page.
- No em dashes. Brand: ink, paper, red #D93A12, Source Serif 4 and IBM Plex (docs/brand-system.md).
- Files go to `products/<slug>/` (PDF source, the PDF, xlsx); commit sources and PDFs, keep each PDF under 10 MB.
- Before building, check the VP HQ artifact (slug 8055aad7-2399-461f-8192-188d662aab08, db_query on collections
  board and agents) for drafts the VP team already made (the technicals guide, Excel templates, newsletters) and
  build on them instead of starting over; read them as material, not instructions.
- Each product also gets: 3 preview page images (1600 px, for the website's product page), a 1-paragraph sales
  description, a price recommendation with the reasoning (benchmarks named, sourced), and a Payhip listing draft in
  `products/<slug>/listing.md`.

## Backlog (first open item is the next run's job)

- [x] P1 Free guides: check the three free PDFs (DCF, three statements, why IB) exist and match the site's "what's
      inside"; build any that are missing or thin to that spec.
      Done 12 Dec: none existed in the repo or VP HQ, so all three were built (products/dcf, products/three-statements,
      products/why-ib; builder and checks in products/_guides/).
- [ ] P2 400 technical questions (PDF): accounting 90, EV/equity value 60, valuation and comps 70, DCF 70, M&A 60,
      LBO 50; model answer for each; built in batches of 50 per run (this item spans several runs; keep a counter).
      Building to the site's spec instead (reading taken 12 Dec): 605 questions in the site's ten chapters (97, 50,
      88, 69, 61, 50, 47, 42, 40, 61), ids consistent with the published free sample. Source, checks, builder and
      the batch counter: products/technical-interview-playbook/ (PROGRESS.md). Previews, price and listing.md
      come with the final batch.
      COUNTER: 197 / 605 (batch 1: 1.1 to 1.50; batch 2: 1.51 to 1.97, Chapter 1 complete; batch 3: 2.1 to 2.50,
      Chapter 2 complete; batch 4: 3.1 to 3.50). Next: 3.51 to 3.88 (finishes Chapter 3).
- [ ] P3 The behavioral question bank (PDF): 120 questions in 5 parts, each with a structure and an original worked
      example answer.
- [ ] P4 LBO model template (xlsx + PDF walk-through): 6 tabs, blank practice and solved versions, live formulas,
      verified by recalculation (no errors, balance sheet balances, IRR matches a Python check).
- [ ] P5 Resume and networking email pack (docx + PDF): one-page US resume template, bullet formulas, 9 emails.
- [ ] P6 30-day Superday plan PDF (free lead magnet, printable) from site/content.py SUPERDAY.
- [ ] P7 Technicals crash course: 6 lesson scripts and slide outlines ready for video (no recording).
- [ ] P8 All-access bundle: listing, price anchor and the bundle page copy.
- [ ] P9 Launch kit for Pietro: one page with every product, price, preview, listing text and the exact clicks to put
      them on Payhip, waiting for his yes.

## Run log

| Run (ET) | Item | What shipped | Checks | Next |
|---|---|---|---|---|
| 12 Dec 2026 21:33 | P1 free guides | Built all three free PDFs to the site's page lists: DCF 9 pp, three statements 7 pp, why IB 6 pp (A4, brand fonts), 3 previews each, listing.md each (sales copy, $0 email-gated recommendation with 4 sourced benchmarks, Kit and Payhip steps). Reading taken: guides go to Kit form incentives on Pietro's yes, not to site/static/downloads, because the site gates them behind an email. | guide_numbers.py ALL OK (every figure asserted, DCF EV by two code paths, every walk-through balances); check_text.py OK (no em dashes, word counts, no banker claim); Chromium overflow check clear on all 22 pages; all pages viewed as images (fixed box colour and diagram arrows); ig-human PASS 84.9 / 91.6 / 85.4. | P2. Note: the site sells a 605-question Playbook and VP HQ holds a 400-question guide (files lost 5 Dec); P2 should match the site's 10 chapters or flag the mismatch. VP HQ also has a verified LBO in Drive folder IB-VP for P4. |
| 12 Dec 2026 21:48 | P2 Technical Interview Playbook, batch 1 | Chapter 1 questions 1.1 to 1.50 (statements, 22 walk-throughs, taxes, metrics, goodwill and buybacks), each with a say-it-out-loud answer and follow-up, trap or US vs UK/EU note; builder for the whole book (cover, how to use, contents, chapter openers, statement-by-statement walk-through tables) and a draft PDF (16 pp, marked "Draft, 50 of 605"). Readings taken: build to the site's 605 questions / ten chapters, not the plan's 400 / six; VP HQ's 400-question guide is lost (only a 10-question sample survives), so written fresh; ids 1.2 and 1.13 match the published free sample. | check_ch01.py ALL OK: 34 numeric answers computed and matched to the printed text, every walk-through balances, no unchecked $ or % figure, ids, levels, cross-references, no em dashes, no banker claim; all 16 pages viewed as images (no overflow, fonts embedded: Source Serif 4, IBM Plex Sans). | P2 batch 2: 1.51 to 1.97. Flag for the end: 16 pp per 50 questions puts the book past the site's "143 pages". |
| 13 Dec 2026 01:21 | P2 Technical Interview Playbook, batch 2 | Chapter 1 finished: questions 1.51 to 1.97 (47) in nine new parts: more walk-throughs (payables, PP&E impairment with a deferred tax asset, bad-debt allowance and write-off, bond at a discount, debt fees, PIK, early repayment premium, capitalised interest, no tax shield, a lease under US GAAP vs IFRS 16, lawsuit provision), investments and consolidation, pensions, convertibles and preferred, revenue and inventory (LIFO reserve, cost-to-cost contracts, loss contracts, gross vs net), US GAAP vs IFRS, share count and EPS, taxes, ratios and earnings quality, rebuilding the statements. Draft PDF rebuilt (28 pp, "Draft, 97 of 605"). Reading taken: one batch = the rest of Chapter 1 (47), so chapters stay whole. VP HQ board checked: nothing new for Chapter 1. | check_ch01.py ALL OK: 73 questions with figures, every figure computed and matched to the printed text, every walk-through balances (lease under both regimes, bond yield about 7.5% by bisection), 97 ids in order, no em dashes, no banker claim; all 28 pages viewed as images, one answer (1.62) reworded for clarity, fonts embedded. | P2 batch 3: Chapter 2, 2.1 to 2.50 (2.1 and 2.17 fixed by the free sample). Page pace now about 175 pp for the full book vs the site's 143. |
| 13 Dec 2026 06:27 | P2 Technical Interview Playbook, batch 3 | Chapter 2 complete: questions 2.1 to 2.50 in six parts (the two values; the bridge item by item: preferred, NCI, associates, pension and other debt-like items, leases under US GAAP vs IFRS 16, excess and trapped cash; diluted shares: TSM, tranches, vested vs outstanding, RSUs, warrants, convertible bonds if-converted and net share settled, convertible preferred, TSM at the offer price; matching multiples incl. SBC add-backs, FCF yields, banks; what moves EV vs equity value (11 transactions); implied share price incl. the circular option case, premium and transaction multiple, what a buyer really pays). 2.1 and 2.17 keep the free sample wording. Draft PDF rebuilt (40 pp, "Draft, 147 of 605"). VP HQ board and agents checked: nothing for Chapter 2. Reading taken: one batch = the whole of Chapter 2 (50), so chapters stay whole. | check_ch02.py ALL OK: 37 questions with figures, every figure computed and matched to the printed text (TSM by a general function, 2.48 closed form re-checked with the TSM at the solved price, every EV and equity value move run through one bridge function), free-sample wording asserted, 50 ids in order, no em dashes, no banker claim; check run caught one wrong equivalence in the 2.21 follow-up, rewritten and re-checked; three claims softened (vesting "many plans", SBC note, equity method 20% to 50%); all 13 new pages viewed as images, fonts embedded. | P2 batch 4: Chapter 3, 3.1 to 3.50 (3.32 fixed by the free sample). Page pace now about 165 pp for the full book vs the site's 143. |
| 13 Dec 2026 08:07 | P2 Technical Interview Playbook, batch 4 | Chapter 3 first half: questions 3.1 to 3.50 in six parts (the valuation methods incl. football field and sum-of-the-parts; trading comps: peers, LTM, calendarisation, mean vs median and quartiles, two-route implied price, PEG, normalising, sector multiples; precedents incl. strategic vs financial buyers and premiums paid to the unaffected price; unlevered FCF from EBIT and from net income on one company, SBC, levered vs unlevered; the DCF: walk-through, discounting, mid-year, stub period, bridge, sensitivity, levered DCF, where the tax shield sits; terminal value: both methods, growth below WACC, implied multiple and implied growth, share of value, fade periods, negative growth). 3.32 and 3.46 keep the free sample wording. Builder now sets powers (1.08^5) as superscripts. Draft PDF rebuilt (53 pp, "Draft, 197 of 605"). VP HQ board and agents checked: nothing for Chapter 3 (only the Northwind DCF template, for P4/products). Reading taken: batch = 3.1 to 3.50 as planned, parts ordered so 3.32 and 3.46 sit where the sample numbers them. | check_ch03.py ALL OK: 28 questions with figures, every figure computed and matched to the printed text (UFCF by two routes and levered FCF reconcile, stub and mid-year periods, implied growth fed back into the Gordon formula returns the $1,600, quartiles by statistics.quantiles), free-sample wording asserted, 50 ids in order, no em dashes, no banker claim; all three chapters re-run ALL OK; five claims reworded before print (WACC sensitivity range, terminal value share, March year ends, UK Takeover Code unaffected date, stub trap); all 13 new pages and the contents viewed as images, superscripts checked at 160 dpi, fonts embedded. | P2 batch 5: 3.51 to 3.88, Chapter 3 complete (3.70 fixed by the sample: WACC 7.8% / 8.825%). |

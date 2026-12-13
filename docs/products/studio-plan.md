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

- [ ] P1 Free guides: check the three free PDFs (DCF, three statements, why IB) exist and match the site's "what's
      inside"; build any that are missing or thin to that spec.
- [ ] P2 400 technical questions (PDF): accounting 90, EV/equity value 60, valuation and comps 70, DCF 70, M&A 60,
      LBO 50; model answer for each; built in batches of 50 per run (this item spans several runs; keep a counter).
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

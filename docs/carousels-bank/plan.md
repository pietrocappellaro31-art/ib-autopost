# Carousel bank

Job "Carousel bank". LOCK: docs/carousels-bank/LOCK. Folders: docs/carousels-bank/, build/bank_*.py, build/out/bank/ (renders
are not committed; commit the builder, captions and the 1080x1350 JPGs under docs/carousels-bank/decks/<slug>/).
Skills: ib-carousel, ib-caption, ig-human.

Ready-made carousel decks for the 08:00 ET slot, NOT queued (the weekly "Backup Creator" task and Pietro decide what
gets queued). Follow the 3 Dec look: a drawn cover (the Reels' characters and sets, reel_film.cover_art or cine stills)
with the hook question large, at least half the slides with a drawn scene or diagram, brand type and colours, every word
inside the safe area, captions with the hook under 125 characters, one ask, the share line, 4 hashtags, PASS on ig-human.
Topics must not repeat any carousel or caption topic in posts.json or in this bank. Render, check (problems: none),
look at a contact sheet of every deck.

## Backlog
- [x] C1 4 decks: Technical of the Day (accounting, EV, DCF, LBO): c1-prepaid-expense, c1-negative-ev, c1-wacc-or-growth,
  c1-lbo-leverage (build/bank_c1.py on build/bank_lib.py; decks/<slug>/ has the 8 JPGs, caption.txt, alt.txt)
- [ ] C2 4 decks: Recruiting Playbook (networking email, resume line, superday day, thank-you note)
- [ ] C3 4 decks: Technical of the Day (comps, precedents, M&A, WACC)
- [ ] C4 4 decks: "Wrong vs right answer" carousels
- [ ] C5 4 decks: Technical of the Day (working capital, deferred tax, stock comp, dividends)
- [ ] C6 A one-page index docs/carousels-bank/README.md with every deck, its cover and topic, for Pietro and Backup Creator

## Run log
| Run (ET) | Item | What shipped | Checks | Next |
|---|---|---|---|---|
| 13 Dec 01:40 | C1 | 4 decks x 8 slides: prepaid expense (accounting), negative EV, 1% lower WACC vs 1% higher growth (DCF), LBO leverage both ways; build/bank_lib.py (drawn cover from the Reels' sets and rigged people, safe-area text measurement, caption lint) | problems: none on all 4 (8 slides, 5 of 8 drawn, every text box inside 120 px on covers / brand padding elsewhere); numbers asserted in bank_c1._check() (c1-checks.json); captions: hook under 125, 1 ask, 1 share line, 4 hashtags, ig-human PASS 76 to 85; contact sheets looked at; topics checked against all posts.json captions; worked examples only, no outside facts | C2 Recruiting Playbook decks |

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
- [x] C2 4 decks: Recruiting Playbook (networking email, resume line, superday day, thank-you note): c2-update-email,
  c2-resume-bullet, c2-superday-day, c2-rejection-reply (build/bank_c2.py; the cold email, networking call and interview
  thank-you note are already posts n2-18, w1-14, n2-21, so the email is the later update and the thank-you is the reply to a no)
- [x] C3 4 decks: Technical of the Day (comps, precedents, M&A, WACC): c3-ltm-ebitda, c3-deal-multiple,
  c3-breakeven-synergies, c3-whose-wacc (build/bank_c3.py; the comp set, WACC terms, cost of debt, beta, premium,
  all-stock accretion and the merger model walk are already posts, so C3 takes LTM, offer to multiple, break-even
  synergies and whose WACC)
- [ ] C4 4 decks: "Wrong vs right answer" carousels
- [ ] C5 4 decks: Technical of the Day (working capital, deferred tax, stock comp, dividends)
- [ ] C6 A one-page index docs/carousels-bank/README.md with every deck, its cover and topic, for Pietro and Backup Creator

## Run log
| Run (ET) | Item | What shipped | Checks | Next |
|---|---|---|---|---|
| 13 Dec 01:40 | C1 | 4 decks x 8 slides: prepaid expense (accounting), negative EV, 1% lower WACC vs 1% higher growth (DCF), LBO leverage both ways; build/bank_lib.py (drawn cover from the Reels' sets and rigged people, safe-area text measurement, caption lint) | problems: none on all 4 (8 slides, 5 of 8 drawn, every text box inside 120 px on covers / brand padding elsewhere); numbers asserted in bank_c1._check() (c1-checks.json); captions: hook under 125, 1 ask, 1 share line, 4 hashtags, ig-human PASS 76 to 85; contact sheets looked at; topics checked against all posts.json captions; worked examples only, no outside facts | C2 Recruiting Playbook decks |
| 13 Dec 11:40 | C2 | 4 Recruiting Playbook decks x 8 slides: the update email weeks after a call, one resume bullet from duty to result, how to run the superday day, replying to a rejection; build/bank_c2.py on bank_lib and the C1 slide helpers (covers in the café, deal room, an interview room with an added board, the vault) | problems: none on all 4 (5 of 8 drawn each; two 3-line hooks shortened after the first render pushed the cover art into the bottom row); counts asserted in bank_c2.checks() (c2-checks.json: bullet 8 to 18 words, 6 to 4 days = 33.3%, update 4 lines 42 words, reply 3 sentences 41 words); captions: hook under 125 (73 to 112), 1 ask, 1 share line, 4 hashtags, ig-human PASS 75 to 92; contact sheets looked at; topics checked against every posts.json caption (no resume, rejection, update-email or superday-day post); advice only, examples invented and labelled, no outside facts | C3 Technical of the Day (comps, precedents, M&A, WACC) |
| 13 Dec 16:31 | C3 | 4 Technical of the Day decks x 8 slides: LTM EBITDA (comps), the multiple from a $25 offer (precedents), break-even synergies for a dilutive all-stock deal (M&A), buyer's or target's WACC; build/bank_c3.py on bank_lib and the C1/C2 helpers (covers on the trading floor with an added board, deal room, factory, vault) | problems: none on all 4 (5 of 8 drawn each; two 3-line hooks shortened and the trading floor's front desk dropped after the first render hid the bubble); numbers asserted in bank_c3.checks() (c3-checks.json: LTM 80+66-60 = 86, 10.0x vs 10.75x; $25 x 40M = $1,000M, +400 -100 = $1,300M, 13.0x, shortcuts 10.0x and 11.0x; EPS $2.00 to $1.92 (-4.2%), $10M after tax = $13.3M pre-tax; $625M at 10% vs $1,000M at 7%, +$375M (60%)); captions: hook under 125 (92 to 111), 1 ask, 1 share line, 4 hashtags, ig-human PASS 77 to 87 (two rewritten for burstiness); contact sheets looked at; topics checked against every posts.json caption; worked examples only, invented and labelled, no outside facts | C4 "Wrong vs right answer" carousels |

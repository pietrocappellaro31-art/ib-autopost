# 3D carousels (from 31 Dec 2026)

Pietro, 31 Dec: "restart with carousels but same graphics line as the reels, in 3d. In each carousels posted we also need to sponsorize one
of the products we sell", "three extra carousels per week about internship that opened or specific finance / consulting companies", and on
the card, 4 regular ones a week. So one a day at 08:00 ET:

| Day | Kind | What |
|---|---|---|
| Mon, Wed, Fri, Sun | `regular` | an interview question, worked in 3D (accounting, valuation, DCF, LBO, M&A, fit, resume) |
| Tue | `company` | one finance or consulting firm: how it hires, tests or trains, from its own careers pages |
| Thu | `opening` | internships open now (Thursday follows the morning openings check) |
| Sat | the other | opening if there is a new or closing window not shown in the last 7 days, else a second firm |

Alternate finance and consulting firms. No firm twice in 60 days.

## Building one

`pip install bpy playwright pillow fonttools brotli numpy`, then write `build/carousel3d/decks/<name>.py` and:

```
cd build/carousel3d
python3 deck.py <name> --draft             # half size, under a minute. LOOK at build/out/<slug>/sheet.jpg, fix, repeat
python3 deck.py <name>                     # full size. Must print OK. LOOK again
python3 deck.py <name> --queue 2027-01-05  # images/ and posts.json, 08:00 ET that day
```

Reference decks: `ev_below_zero.py` (regular), `five_deadlines.py` (opening), `mckinsey_tests.py` (company). The bar is these three.

- `look.py` is the palette, shared with the Reels. `kit.py` is the set of 3D pieces: box, block, text, card, coin, coins, ring, ghost, arrow,
  rod, picture, calendar, tower, sheet, laptop, door. Add pieces when a story needs one. No flat slide: every slide has a scene.
- 7 to 9 slides: cover, one idea a slide, a save slide, the product. Cover: the viewer first ("You have 5 seconds."), 9 words or fewer.
  Headline white, one accent line, at most one short line under it. Real numbers stand on the objects, and heights are to scale.
- A new scene for each story. Do not re-letter an old deck.
- The last slide is always `products.slide(PRODUCT, ...)`: the product that fits the deck, price from the site. No product twice in a row.
  Technical: tech-400 (LBO topics: lbo). Fit or firm: behavioral. Opening or resume: resume. About one in six: all-access.
- Work every number in code with asserts. Regular topics: check `docs/daily/topics.md` and posts.json, nothing from the last 30 days. The 20
  decks in `docs/carousels-bank/` have checked numbers and unused topics: a good source, rebuilt in 3D.
- Captions: question first, the working, then the product with its price and "link in bio", one share or save line, 4 hashtags,
  ig-human PASS. No em dashes.

## Facts about firms

Only the firm's own pages, opened in that run, listed in SOURCES. Openings come from `docs/growth/recruiting-calendar.json`, with asserts on
status, date and `checked` (at most 8 days old on the posting day); a date the firm calls an estimate is called one on the slide.
Never: a logo, a real building, a pass rate, a salary or an acceptance rate without the firm's own source, a promise that a
product gets anyone hired, a hint that the firm is involved. Caption: "Not affiliated with ...". Our own examples say they are ours.

## Posting

publish.py posts at most one a day, never on another day than its own, beside the Reels, trial and Stories. The scheduled task "Carousel: post
today's, build tomorrow's" re-reads the pages of an opening or company deck, starts the publisher and builds the next one.
`"carousels_paused": true` in posts.json stops them all. Test: `python3 -m unittest tests/carousel3d_test.py`.

## Log

| Date | Kind | Deck | Topic | Product | Next improvement |
|---|---|---|---|---|---|
| 2027-01-01 | regular | c3d-ev-below-zero | negative enterprise value | tech-400 | |
| 2027-01-02 | opening | c3d-five-deadlines-jan | 5 US deadlines by 1 Feb | resume | |
| 2027-01-05 | company | c3d-mckinsey-three-tests | McKinsey's three tests | behavioral | |
| 2027-01-03 | regular | c3d-dcf-vs-price | DCF $50, stock $40: the growth the price assumes | tech-400 | The sums on slide 5 are the smallest type in the deck: next time put a sum on the floor or a wide card, never above the number on a narrow block. Product: 2 of the last 4 decks sell tech-400, so use lbo or all-access next. |

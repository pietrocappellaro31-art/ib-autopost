# The two daily Stories (from 30 Dec 2026)

Pietro, 30 Dec: a daily automated Story that sells the website's products ("Question, answer, product"), and one internship
or application opening a day that leads to the right product. "No need to show me": no preview. "Make it so for people is
easy or necessary to buy."

| Story | From (ET) | Frames |
|---|---|---|
| Question | 12:00 | a question, its worked answer, the product with its price |
| Opening | 15:00 | firm and date, what to have ready, the product that fits |

- `build/product_stories.py` holds the text, renders `images/product-stories/` and writes `product_stories.json`.
- `publish.py` adds both to posts.json on the first publishing run after their time (the 12:33, 15:33 and 18:33 ET runs), one
  of each per Eastern day, posts the frames in order, and never posts one on a later day. `"enabled": false` in
  `product_stories.json` stops both. The older "Question of the day" Stories stay paused (`stories_paused`).
- The API takes no link stickers, so frame 3 says "link in our bio". `/links/` opens with the shop (each Buy button goes
  straight to Payhip); `/shop` leads there too.
- The bio link is the bare home page (Pietro, 30 Dec), so `site/gen.py` opens a visit that comes from Instagram on `/links/`, once per visit.
- Numbers (reach, navigation, profile visits, replies) are read while a Story is up and kept in its posts.json entry.

## Keeping the openings right

A wrong date hurts a follower. An opening is shown only if its row in `docs/growth/recruiting-calendar.json` is dated,
not marked verify, read from the firm's own page in the last 8 days, and still inside its window. With none valid, the
calendar Story (FALLBACK) posts instead. At a refresh:

1. Re-read the firms' official pages, correct the rows, set `checked` only on pages really read, add a `changes` line, run
   `python3 docs/growth/recruiting_check.py` (ERRORS: none).
2. Edit OPENINGS: remove closed windows, add new ones, soonest closing date first, at least 8 valid sets. A programme that
   opens on a known day gets `on` that date and "opens today"; afterwards re-read the page and use "is open" or "closes".
   Match the product to the stage: applying = resume pack, first round = Playbook or behavioral bank, final round = LBO
   model, whole season = bundle; about one in five leads to a free guide.
3. `python3 build/product_stories.py`, LOOK at every new frame, `python3 -m unittest tests/product_story_test.py`, commit.

Never: a logo, "affiliated" wording, an invented deadline or scarcity, a claim that a product gets anyone hired, an em dash.

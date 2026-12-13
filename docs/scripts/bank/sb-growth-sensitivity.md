# Growth from 2% to 3%: does the value rise 1%, or 20%?

- Slug for the daily run: sb-growth-sensitivity
- Kind: main, "Superday in 40s" (slot A or B)
- Family: DCF, the growing perpetuity (terminal value sensitivity)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 118 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: trading floor (a big dial for growth, a screen for value)

## Hook (frame 0)

Spoken: "Growth goes from two percent to three. Does your value rise only one percent, or twenty?"

On screen: `Growth: 2% to 3%` / `Value: +1% or +20%?`

Why this hook: one small change and two very different amounts, 16 words. The intuitive answer ("a little") is wrong
by a factor of twenty, and the payoff (+20%) is held to line 6. Different from the 13 Nov terminal value Reel (which
was about TV's share of a DCF); this one is about how sensitive the formula is.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Growth goes from two percent to three. Does your value rise only one percent, or twenty? | Growth: 2% to 3% / Value: +1% or +20%? | An analyst at a trading desk turns a big GROWTH dial from 2% to 3%; a VALUE screen above flickers "+1%? +20%?" |
| 2 | Most people say a little. One point of growth, a small change. That's wrong. | "A little" (struck) | "+1%" written in the screen's corner, then struck in red |
| 3 | Value a cash flow that grows forever: next year's cash, over the discount rate minus growth. | Value = cash / (rate - growth) | The formula inked onto a glass board, the bottom gap (rate - growth) boxed |
| 4 | Ten million next year, an eight percent rate, two percent growth. Ten over six percent: about a hundred and sixty seven million. | $10M / (8% - 2%) = $167M | A $10M coin stack; the gap bar reads 6%; the screen counts up to $167M |
| 5 | Now three percent growth. Ten over five percent: two hundred million. | $10M / (8% - 3%) = $200M | The dial clicks to 3%; the gap bar shrinks from 6% to 5%; the screen jumps to $200M |
| 6 | One point of growth, twenty percent more value. The gap shrank from six to five, and you divide by it. | +20% | The two bars side by side (6% and 5%); +20% circled on the screen (the payoff) |
| 7 | Your turn: what if growth hit four percent? Comment below, and follow for a new interview question every day. | Growth: 4%? | The dial nudges toward 4%; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: growth 4%: 10 / (8% - 4%) = $250M, +50% on the 2% case.
- Bonus comment: back at 2% growth, the discount rate rises from 8% to 9%. Value? (10 / 7% = $142.9M, about -14%.)

## Caption

```text
Superday in 40s #N: Growth goes from 2% to 3%. Does your value rise only 1%, or 20%?

Most people say a little, because one point of growth sounds like nothing and the cash flow itself hasn't changed at all. Wrong.

A cash flow that grows forever is worth next year's cash divided by (discount rate - growth). It's the perpetuity growth method for a DCF's terminal value.

$10M next year, an 8% discount rate, 2% growth: $10M / 6% = about $167M.
Same thing at 3% growth: $10M / 5% = $200M.

One point of growth, 20% more value. Why? The gap between the discount rate and growth went from 6% to 5%, and you divide by that gap, so a small change at the bottom moves everything on top. That's why interviewers ask how you picked your growth rate.

(Our example. CFI on the growth model: "Intrinsic Value = D1 / (k - g)" and its "high sensitivity ... to the growth rate and discount factor used.")

Your turn: what if growth hit 4%? Tell me below.

Send this to a friend who's building their first DCF.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #dcf #valuation #ibinterview
```

## Bonus comment

Bonus: back to 2% growth, but the discount rate goes from 8% to 9%. What's it worth now?

## Sources (opened 13 Dec 2026)

- CFI, "Gordon Growth Model": "Intrinsic Value = D1 / (k - g)" (the page writes the minus as a dash; written here with a
  hyphen); "Another issue is the high sensitivity of the model to the growth rate and discount factor used."
  https://corporatefinanceinstitute.com/resources/valuation/gordon-growth-model
- The $10M, 8%, 2% and 3% are our example.
- CFI, "Terminal Value": two methods, the exit multiple and "The perpetuity growth model assumes that cash flow values
  grow at a constant rate ad infinitum", TV = (Free Cash Flow x (1 + g)) / (WACC - g), i.e. next year's cash over
  (rate - growth). https://corporatefinanceinstitute.com/resources/valuation/terminal-value/

## Numbers check

`python3 docs/scripts/bank/checks/sb-growth-sensitivity.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 67.3 OK (weakest: length); first draft "Your growth goes from two
percent to three. Does your value rise one percent, or twenty?" 44.5 WEAK.

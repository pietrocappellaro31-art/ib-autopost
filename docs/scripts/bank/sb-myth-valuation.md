# Myth or fact? 3 valuation claims (discount rate, EBITDA, P/E vs EV/EBITDA)

- Slug for the daily run: sb-myth-valuation
- Kind: format trial, myth-vs-fact (slot D, 15:30 ET, a Trial Reel)
- Format: #5 "Myth vs fact", 23 to 25 Dec 2026. Suggested: day 1 (23 Dec).
- Family: valuation (discounting, non-GAAP EBITDA, equity vs EV multiples)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 44 s)
- Suggested set: one claim card per beat on a big board; a rubber stamp slams MYTH (red) or FACT (green) with a thud
  (no whoosh); the one-line proof draws under the stamp

## Hook (frame 0)

Spoken: "Three valuation claims. Myth or fact? At least one of them is wrong."

On screen: `3 valuation claims` / `Myth or fact?`

Why this hook: a quiz with a promise that something you believe is wrong, 13 words. The order MYTH, MYTH, FACT keeps
the viewer guessing for the third stamp, the format's test (do bold true/false claims get shared more?).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three valuation claims. Myth or fact? At least one of them is wrong. | 3 valuation claims / Myth or fact? | Three blank claim cards slide onto the board; a stamp hovers |
| 2 | One: a higher discount rate means a higher value. Myth. A hundred ten next year is worth a hundred at ten percent, about one hundred five at five. | 1. Higher rate, higher value? MYTH / $110 at 10% = $100 / at 5% = $104.76 | Card 1 flips up; MYTH stamps in red; a $110 parcel slides back to today and shrinks more at 10% than at 5% |
| 3 | Two: EBITDA is an official accounting number. Myth. It's a non GAAP measure, covered by the SEC's non GAAP rules. | 2. EBITDA is GAAP? MYTH / Non-GAAP (SEC rules) | Card 2; MYTH stamps; a rulebook marked GAAP closes and a second folder marked NON-GAAP opens with EBITDA inside |
| 4 | Three: two companies on the same EV to EBITDA can show very different P/Es. Fact. | 3. Same EV/EBITDA, different P/E? FACT | Card 3; FACT stamps in green |
| 5 | Both at ten times. The one with five hundred million of debt pays interest, so its P/E is about eleven, not thirteen. | Both 10x EV/EBITDA / No debt: P/E 13.3x / $500M debt: P/E 11.1x | Two identical towers of $1B; one has a $500M debt block at its base and a stream of interest coins leaving; their P/E tags read 13.3x and 11.1x |
| 6 | Which one did you get wrong? Comment below, and follow for a new interview question every day. | Which one fooled you? | The three stamped cards line up; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment which claim fooled them.
- Bonus comment: at 10%, what's $121 two years from now worth today? ($121 / 1.1 / 1.1 = $100.)

## Caption

```text
Myth or fact? 3 valuation claims. At least one fooled you.

1. A higher discount rate gives a higher value. MYTH.
$110 a year from now is worth $100 today at 10%. At 5% it's worth about $104.76. Higher rate, lower value.

2. EBITDA is an official accounting (GAAP) number. MYTH.
It's a non-GAAP measure. The SEC covers it in its guidance on non-GAAP measures, where "earnings" means GAAP net income.

3. Two companies on the same EV/EBITDA can have very different P/Es. FACT.
Both worth $1B on 10x EBITDA. The one with $500M of debt pays interest, so its P/E is about 11x, while the one with none sits near 13x. (Our example: 25% tax, 8% interest, no D&A.)

Which one did you get wrong?

Send this to the friend in your group chat who's always "pretty sure" about these.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Sources: SEC, Non-GAAP Financial Measures C&DIs, Question 103.01 (sec.gov/corpfin/non-gaap-financial-measures); CFI, Price Multiples (corporatefinanceinstitute.com/resources/valuation/price-multiples)

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: at 10% a year, what's $121 two years from now worth today?

## Sources (opened 13 Dec 2026)

- SEC, "Non-GAAP Financial Measures" (Compliance and Disclosure Interpretations), Question 103.01: the Release defines
  EBITDA as "earnings before interest, taxes, depreciation and amortization", "'Earnings' means net income as presented
  in the statement of operations under GAAP", and EBIT and EBITDA are not exempt from the Item 10(e)(1)(ii)(A)
  prohibition (the non-GAAP rules); measures calculated differently need other names such as "Adjusted EBITDA".
  https://www.sec.gov/corpfin/non-gaap-financial-measures
- CFI, "Price Multiples": "Two companies might have the same EV/EBITDA multiple, but if one is heavily indebted, its
  P/E ratio could be much lower." https://corporatefinanceinstitute.com/resources/valuation/price-multiples
- Claim 1 is arithmetic (worked in the check). The companies in claim 3 are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-myth-valuation.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Three valuation claims. Myth or fact? At least one of them is wrong." 59.8 OK;
"Three valuation claims you hear in every superday prep group. Myth or fact?" 55.6 OK.

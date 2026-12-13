# Losing 15% but growing 60%: do you still pass the rule of 40?

- Slug for the daily run: sb-rule-of-40
- Kind: main, "Superday in 40s" (slot A or B)
- Family: valuation, software (the rule of 40: growth plus margin)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 120 spoken words in 7 lines, about 46 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (two software founders at a pitch table, a scoreboard that adds growth and margin, a line at 40)

## Hook (frame 0)

Spoken: "You're losing fifteen percent but growing sixty. Do you still pass the rule of forty?"

On screen: `Growth 60%` / `Margin -15%` / `Rule of 40: pass?`

Why this hook: "you" plus a loss against growth, a clash with the instinct that losing money fails any health check;
three numbers in frame 0. 15 words; hookscore 73.0 STRONG. Startup-flavoured topics drew the most shares on the page
(#7 pre and post money, 9 shares).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You're losing fifteen percent but growing sixty. Do you still pass the rule of forty? | Growth 60% / Margin -15% / Rule of 40: pass? | A founder at a pitch table; her growth bar shoots up to 60, her margin bar dips below the floor to -15 |
| 2 | Most say no. You can't lose money and pass a health check. | Losing money = fail? (struck) | An investor reaches for a red FAIL stamp; the tag is struck before it lands |
| 3 | The rule comes from a twenty fifteen post by investor Brad Feld: growth rate plus profit margin should add up to forty percent. | Growth + margin >= 40% | A scoreboard lights up with GROWTH + MARGIN and a bold line at 40 |
| 4 | You: sixty minus fifteen. Forty five. You pass, with five to spare. | 60 - 15 = 45 | Her two bars stack on the scoreboard and clear the line at 45 |
| 5 | Now a rival grows fifteen percent and earns twenty. Fifteen plus twenty: thirty five. | 15 + 20 = 35 | A second founder's bars stack: 15 and 20, stopping at 35 |
| 6 | The profitable one misses by five. Growth buys you room to lose money, as long as it keeps coming. | 45 vs 35 | The line at 40 glows; 45 above it, 35 below (the payoff circled) |
| 7 | Your turn: you're growing twenty five percent. What margin do you need to pass? Comment below, and follow for a new interview question every day. | Growth 25% / Margin needed? | A third founder, a 25 bar and an empty margin slot; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 40 - 25 = a 15% margin.
- Bonus comment: does passing the rule tell you what the company is worth? (No: it is a quick health check, not a
  valuation.)

## Caption

```text
Superday in 40s #N: you're losing 15% but growing 60%. Do you still pass the rule of 40?

You do.

The rule of 40 comes from a 2015 post by investor Brad Feld: a software company's growth rate plus its profit margin should add up to 40% or more. He used EBITDA as the profit measure and wrote it for SaaS companies at scale.

You: 60% - 15% = 45%. You pass with 5 to spare.

A rival growing 15% with a 20% margin: 15% + 20% = 35%. The profitable one misses.

That's the point of the rule. Fast growth buys room to lose money, and a slow grower has to earn its way over the line. Feld's own example: "If you are growing at 50%, you can lose 10%."

It's a health check, not a valuation. Both companies here are made up.

Your turn: you're growing 25%. What margin do you need to pass?

Send this to a friend who's interviewing with a tech coverage group.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: you pass the rule of 40 with room to spare. Does that tell you what the company is worth?

(Worked: no. It adds two rates; it says nothing about the price, the size or the risk. A health check, not a valuation.)

## Sources (opened 13 Dec 2026)

- Brad Feld, "The Rule of 40% For a Healthy SaaS Company", Feld Thoughts, 3 February 2015: "The 40% rule is that your
  growth rate + your profit should add up to 40%"; EBITDA as the baseline profit measure; "If you are growing at 50%,
  you can lose 10%"; meant for SaaS companies at scale (about $50M of revenue).
  https://feld.com/archives/2015/02/rule-40-healthy-saas-company/
- Our companies (60% growth, -15% margin; 15% growth, 20% margin) are invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-rule-of-40.py`

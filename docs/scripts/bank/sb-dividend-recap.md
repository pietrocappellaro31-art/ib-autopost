# The fund borrows $50M and pays itself: still 2.5x, but a better return?

- Slug for the daily run: sb-dividend-recap
- Kind: main, "Superday in 40s" (slot A or B)
- Family: LBO / private equity, the dividend recapitalization (MOIC unchanged, IRR up)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 119 spoken words in 8 lines, about 46 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (the fund's vault and the company's vault, a five-year track of floor tiles between them)

## Hook (frame 0)

Spoken: "Your fund borrows fifty million, pays itself, still two point five x. But a better return?"

On screen: `Recap: $50M` / `Still 2.5x` / `Better return?`

Why this hook: a move that sounds like a trick (borrow money and pay it to yourself) and a yes or no, 16 words;
hookscore 67.3 OK. Pairs with the S1 script sb-irr-moic but is a different question: there the whole return arrives
later; here part of the same money is pulled forward by new debt. If the voice stumbles on "two point five x", say
"two point five times" (same word count).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your fund borrows fifty million, pays itself, still two point five x. But a better return? | Recap: $50M / Still 2.5x / Better return? | A company vault; a lender hands it a $50M bag, which is carried straight across to the fund's vault; a 2.5x tag stays still above both |
| 2 | The fund puts in a hundred million, sells five years later for two fifty. | In: $100M / Out: $250M in year 5 | Five floor tiles marked Year 0 to Year 5; $100M goes in at Year 0, $250M comes out at Year 5 |
| 3 | Two point five x, about twenty percent a year. | 2.5x / 20.1% a year | Two gauges on the fund's wall: MOIC 2.5x, IRR 20.1% |
| 4 | In year two, the company borrows fifty million and pays it to the fund. A dividend recap. | Year 2: +$50M to the fund | On the Year 2 tile a lender's chain is added to the company and a $50M bag rolls to the fund |
| 5 | Now it owes fifty more, so the exit pays two hundred, not two fifty. | Exit: $200M (not $250M) | At Year 5 the extra $50M chain is paid off first; the fund's exit bag shrinks from $250M to $200M |
| 6 | Fifty plus two hundred: still two fifty, still two point five x. | $50M + $200M = $250M / 2.5x | The two bags stack to $250M; the MOIC gauge doesn't move |
| 7 | But fifty came back three years early. The yearly return jumps to about twenty four percent. | IRR: 20.1% to 24.2% | The IRR gauge swings from 20.1% to 24.2% (the payoff circled) |
| 8 | Your turn: the recap pays a hundred million. What happens? Comment below, and follow for a new interview question every day. | Recap: $100M? | The Year 2 bag doubles to $100M; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: recap $100M in year 2, exit $150M in year 5: still 2.5x, IRR about 29.8%.
- Bonus comment: the $50M recap comes in year 1 instead of year 2: still 2.5x, IRR about 27.0%.
- Left out on purpose: the interest on the new $50M (it would shrink the exit a little, and the IRR gain with it) and
  the risk of the extra debt. Both said in the caption.

## Caption

```text
Superday in 40s #N: Your fund borrows $50M, pays itself, and it's still 2.5x. Is the return any better?

The fund puts in $100M and sells five years later for $250M. That's 2.5x, about 20% a year.

Now, in year 2, the company takes on $50M of new debt and pays it straight out to the fund as a dividend. That's a dividend recap.

At the exit the company owes $50M more, so the fund gets $200M, not $250M.

$50M + $200M = $250M. Still 2.5x.

But $50M came back three years early, and IRR counts time. It rises to about 24% a year.

We've kept it simple: the interest on the new loan would shave a bit off the exit, and the extra debt makes the company riskier if trading turns. Our fund and numbers are invented.

Your turn: the recap pays $100M instead. What happens to the multiple and the IRR? Tell me below.

Send this to a friend who's got a PE interview coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #ibinterview #lbo
```

## Bonus comment

Bonus: the same $50M recap comes in year 1 instead. What's the IRR?

(Answer: still 2.5x; about 27.0% a year.)

## Sources (opened 13 Dec 2026)

- Carta, "The dividend recapitalization process for fund managers": "a company takes on additional debt to pay a large,
  one-time dividend to its common shareholders"; "By providing a significant cash distribution to the fund early in the
  holding period, it improves the time-sensitive internal rate of return (IRR) metric"; risks: "By taking on new debt, a
  portco becomes more vulnerable to business downturns."
  https://carta.com/learn/private-funds/management/dividend-recapitalization/
- Our fund ($100M in, $250M out, a $50M recap in year 2) is invented. IRRs solved in the check: 20.1%, 24.2%, 29.8%,
  27.0%.

## Numbers check

`python3 docs/scripts/bank/checks/sb-dividend-recap.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 67.3 OK (weakest: length); drafts "Your fund borrows fifty million
and pays it to itself. Same two point five x. Better return?" 46.8 WEAK (no stake word); with "Still ... But a better
return?" 50.1 OK (too long).

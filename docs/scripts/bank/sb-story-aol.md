# AOL Time Warner: a $98.7B loss in 2002, and most of it never was cash

- Slug for the daily run: sb-story-aol
- Kind: format trial, story-deal (slot D, 15:30 ET, a Trial Reel)
- Format: #12 "Story time: a famous deal", 13 to 15 Jan 2027. Suggested: day 3 (15 Jan).
- Family: M&A history (AOL Time Warner, goodwill write-downs)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 123 spoken words in 8 lines (see the check's output)
- Suggested set: Drawn period scenes with dates on screen; a 2000 announcement stage, drawn; a goodwill block on a balance sheet; 2002 calendar pages; a shredder
- Neighbours: sb-myth-deals says goodwill is tested, not amortized; this is the real case where the test bit, told as a story, and its close is the cash flow question.

## Hook (frame 0)

Spoken: "You lose ninety nine billion in a year, but most of it never was cash. How?"

On screen: `$98.7B loss` / `2002`

Why this hook: 'you lose' and the contrast with cash; 67.3 on hookscore.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You lose ninety nine billion in a year, but most of it never was cash. How? | $98.7B loss / 2002 | A scoreboard counts down to -$98.7B; a cash register beside it barely moves |
| 2 | January two thousand: AOL and Time Warner announce the biggest merger in US history. | January 2000 / AOL + Time Warner | A stage, two logos replaced by plain name boards; confetti |
| 3 | Pay more than the fair value of what you get, and the extra becomes goodwill. | Price - fair value = goodwill | A balance sheet; a big GOODWILL block lowers onto the asset side |
| 4 | In two thousand two, under new goodwill rules, the company wrote off fifty four billion. | 2002: -$54.2B | A calendar on 2002; a slab of the goodwill block slides into a shredder |
| 5 | At year end, another forty five and a half billion, mostly for AOL. | Q4 2002: -$45.5B | A second slab, labelled AOL, goes into the shredder |
| 6 | The total loss: ninety eight point seven billion, roughly what AOL had paid for Time Warner. | 2002 net loss: $98.7B | The scoreboard lands on -$98.7B |
| 7 | The lesson: a write-off cuts profit, not cash. The price was paid the day the deal closed. | Write-off: profit down, cash unchanged | The profit bar drops; the cash bar stays level |
| 8 | Comment where it shows up in cash flow, and follow for a new interview question every day. | Where does it go in cash flow? | A cash flow statement with a blank line; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: where the write-off shows up in the cash flow statement (added back, a non-cash charge; not answered on screen).
- Bonus comment: The two 2002 write-downs together: more or less than the $98.7B loss? (more ($54.2B + $45.5B = $99.7B).)

## Caption

```text
Story time: AOL Time Warner lost $98.7B in 2002, a record at the time. Most of it never touched cash.

AOL and Time Warner announced their merger in January 2000, and it was called the biggest in US history.

Here's the bit you'll need. Pay more than the fair value of what you get, and the extra sits on your balance sheet as goodwill.

2002 came. The US goodwill rules had changed, and the company took a $54.2B charge. In the fourth quarter it wrote off another $45.5B, about $33.5B of it for AOL. The year's loss: $98.7B. CNN noted that's roughly what AOL had paid for Time Warner.

So what'd you say in an interview? A write-down cuts profit and the asset. It doesn't cut cash. The price was paid when the deal was done.

Where does a write-off show up in the cash flow statement? Comment your answer, and tell us why.

Send this to a friend who thinks a loss always means cash went out.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mergersandacquisitions #accounting
```

## Bonus comment

Bonus: The two 2002 write-downs together: more or less than the $98.7B loss?

## Sources (opened 13 Dec 2026)

- CNN Money, 30 Jan 2003: 2002 loss $98.7B ($22.15 a share), "a corporate record"; fourth-quarter write-off $45.5B including about $33.5B for AOL; an earlier 2002 charge of $54.2B; the loss "roughly equal to the price that America Online paid for Time Warner Inc." https://money.cnn.com/2003/01/30/technology/aol/index.htm
- Pinsent Masons Out-Law, Jan 2003: the $98.7B loss "is the biggest in US corporate history"; the $54B first-quarter write-down was required by a change in US accounting rules on goodwill; the merger was the largest in US history. https://www.pinsentmasons.com/out-law/news/aol8217s-987-billion-loss-is-biggest-in-us-corporate-history
- PBS NewsHour, 11 Jan 2001: the FCC approved the merger "a year and a day after the companies announced their intention to merge" (so January 2000). https://www.pbs.org/newshour/nation/media-jan-june01-aol-time_01-11
- CFI, Purchase Price Allocation: goodwill is the difference between the purchase price and the fair value of the assets and liabilities acquired. https://corporatefinanceinstitute.com/resources/valuation/purchase-price-allocation/

## Numbers check

`python3 docs/scripts/bank/checks/sb-story-aol.py`

Hook score (ig-reel hookscore.py, 13 Dec): 67.3 OK.

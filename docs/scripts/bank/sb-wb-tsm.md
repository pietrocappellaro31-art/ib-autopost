# 100M shares plus 10M options: 110M diluted shares? (the treasury stock method)

- Slug for the daily run: sb-wb-tsm
- Kind: format trial, whiteboard (slot D, 15:30 ET, a Trial Reel)
- Format: #10 "Whiteboard drawing", 7 to 9 Jan 2027. Suggested: day 3 (9 Jan).
- Family: equity value, diluted shares (treasury stock method)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 108 spoken words in 7 lines (see the check's output)
- Suggested set: Whiteboard, a hand with a marker draws it as it is said; a whiteboard; a row of share blocks; option tickets turned into blocks; a buyback arrow taking blocks off
- Neighbours: The 9 Nov Reel covered dilution; 61 days before 9 Jan, so outside the 60-day rule. Told here as a drawing with a new close (options under water).

## Hook (frame 0)

Spoken: "A hundred million shares plus ten million options. If you say a hundred ten million, you're wrong."

On screen: `100M shares` / `+ 10M options` / `= 110M?`

Why this hook: the wrong answer said out loud in the hook ('you're wrong'); 61.6 on hookscore.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | A hundred million shares plus ten million options. If you say a hundred ten million, you're wrong. | 100M shares / + 10M options / = 110M? | '100M' and '+10M options' written; '= 110M?' then a red X |
| 2 | Draw it. Ten million options with a strike price of twenty dollars. The share trades at fifty. | 10M options, strike $20 / share price $50 | An option ticket drawn with '$20'; a price tag '$50' |
| 3 | They're in the money, so they count. But exercising them pays the company two hundred million. | 10M x $20 = $200M paid in | An arrow of cash into the company: $200M |
| 4 | The treasury stock method assumes that cash buys back shares at fifty dollars: four million of them. | $200M / $50 = 4M bought back | The cash arrow loops out and pulls 4 blocks off the row |
| 5 | Ten million new, four million bought back. Six million net. | 10M - 4M = 6M | The sum written; 6M circled |
| 6 | Diluted shares: a hundred six million, not a hundred ten. | Diluted: 106M | '106M' in the answer colour; the 110M crossed out |
| 7 | Now the share falls to fifteen, below the strike. How many? Comment, and follow for a new interview question every day. | Share at $15? | The price tag rubbed out and '$15' written, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: share price $15, below the $20 strike (100M: the options are out of the money and add nothing).
- Bonus comment: Share at $40 instead. Diluted shares? (105M (10M x (1 - 20/40) = 5M).)

## Caption

```text
Whiteboard: 100M shares and 10M options. The diluted count isn't 110M.

The options' strike is $20. The share trades at $50, so they're in the money and you count them.

But exercising them means the holders pay the company 10M x $20 = $200M. The treasury stock method assumes that cash buys shares back at the market price, $200M / $50 = 4M shares.

So you've got 10M new and 4M bought back. 6M net. Diluted: 106M.

If you'd like a shortcut, CFI's formula is new shares = n x (1 - K / P), which here is 10M x (1 - 20/50) = 6M.

Your turn: the share drops to $15, below the strike. How many diluted shares now?

(All figures are our example.)

Send this to a friend who adds every option to the share count.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: Share at $40 instead. Diluted shares?

## Sources (opened 13 Dec 2026)

- CFI, Treasury Stock Method: the company "repurchases common shares using an average price dictated by the market" with the exercise proceeds; additional shares = n(1 - K/P). https://corporatefinanceinstitute.com/resources/valuation/treasury-stock-method/
- All figures are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-wb-tsm.py`

Hook score (ig-reel hookscore.py, 13 Dec): 61.6 OK.

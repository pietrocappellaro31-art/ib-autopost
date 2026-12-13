# Their stock $30, yours $60, a 20% premium in stock: half a share each?

- Slug for the daily run: sb-wr-exchange-ratio
- Kind: format trial, wrong-vs-right (slot D, 15:30 ET, a Trial Reel)
- Format: #2 "Wrong answer vs right answer", 14 to 16 Dec 2026. Suggested: day 2 (15 Dec).
- Family: M&A, the exchange ratio in an all-stock deal
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (85 to 115 words, about 40 s)
- Suggested set: split screen, two candidates; between them two share certificates, TARGET $30 and BUYER $60, on a
  deal-room table

## Hook (frame 0)

Spoken: "Their stock: thirty. Yours: sixty. Plus a twenty percent premium. How many of your shares per theirs?"

On screen: `Target $30` / `Buyer $60` / `+20% premium` / `Shares each?`

Why this hook: an M&A mechanic that sounds hard and is one line of arithmetic, with an obvious wrong answer (0.5)
for the left half to say. Comment bait: the close asks for a ratio, which people post as a number.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Their stock: thirty. Yours: sixty. Plus a twenty percent premium. How many of your shares per theirs? | Target $30 / Buyer $60 / +20% premium / Shares each? | Two certificates land on the table as the prices are said; a 20% tag clips onto the target's |
| 2 | The wrong answer: thirty over sixty. Half a share each. | Left: 30 / 60 = 0.5 | Left half: the red candidate cuts a buyer certificate in half and slides it over |
| 3 | Buzzer. That pays no premium at all. | (buzzer) | A buzzer; the 20% tag falls off the half certificate; 0.5 struck in red |
| 4 | The right answer: first the offer price. Thirty plus twenty percent is thirty six dollars. | Right: $30 x 1.2 = $36 | Right half: the green candidate writes $36 on the target certificate |
| 5 | Then divide by your share price. Thirty six over sixty is zero point six of your shares for each of theirs. | $36 / $60 = 0.6 | 0.6 of a buyer certificate (a bar filled to 60%) slides across for each target share |
| 6 | The premium goes into the price before you divide. That number is the exchange ratio. | Exchange ratio: 0.6 | The words EXCHANGE RATIO stamp under 0.6 |
| 7 | Your turn: a fifty percent premium. What's the ratio? Comment below, and follow for a new interview question every day. | 50% premium? | The 20% tag flips to 50%?; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 50% premium: $30 x 1.5 = $45; $45 / $60 = 0.75.
- Bonus comment: the target has 10M shares. How many new shares does the buyer issue at 0.6? (6M.)

## Caption

```text
Wrong answer vs right answer: their stock is $30, yours is $60, and you're paying a 20% premium in stock. How many of your shares do they get for each of theirs?

Wrong: $30 / $60 = 0.5. Half a share each.

That pays no premium at all.

Right: put the premium into the price first. $30 x 1.2 = $36 a share. Then divide by your share price: $36 / $60 = 0.6 of your shares for every one of theirs.

That 0.6 is the exchange ratio. Premium first, then divide.

(Our example: invented companies and prices. CFI: "Exchange Ratio = Offer Price for Target's Shares / Acquirer's Share Price," the number of shares the buyer "has to issue for each individual share" of the target.)

Your turn: same prices, a 50% premium. What's the ratio?

Send this to a friend who's got an M&A group interview coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mergersandacquisitions #finance
```

## Bonus comment

Bonus: the target has 10M shares. At a 0.6 ratio, how many new shares does the buyer issue?

## Sources (opened 13 Dec 2026)

- CFI, "Exchange Ratio": the ratio "measures the number of shares the acquiring company has to issue for each
  individual share"; "Exchange Ratio = Offer Price for Target's Shares / Acquirer's Share Price"; its example adds a
  25% premium to the target's price before dividing.
  https://corporatefinanceinstitute.com/resources/valuation/exchange-ratio/
- The companies and prices are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-wr-exchange-ratio.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Their stock is thirty, yours is sixty, plus a twenty percent premium. Half
a share each? Wrong." 53.8 OK; "Their stock is thirty. Yours is sixty. Pay a twenty percent premium in stock. How many
shares do you give?" 38.4 (length). Chosen: the question form, so the left half can say the 0.5 out loud; 17 spoken
words.

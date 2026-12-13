# Retail at 6x, software at 20x: is the whole company worth 13x, or only 10x?

- Slug for the daily run: sb-sotp
- Kind: main, "Superday in 40s" (slot A or B)
- Family: valuation, sum of the parts
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 102 spoken words in 7 lines, about 39 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (two building models on the table, a shop and a server tower, joined by a bridge)

## Hook (frame 0)

Spoken: "Retail at six times, software at twenty. Is your company worth thirteen times, or only ten?"

On screen: `Retail: 6x` / `Software: 20x` / `Whole: 13x or 10x?`

Why this hook: two multiples and a two-amount choice in 16 words (the shape that held viewers longest: #14, the 9 Dec
tie). The wrong answer (the plain average, 13x) is the one most people reach for, so the strike-out lands.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Retail at six times, software at twenty. Is your company worth thirteen times, or only ten? | Retail: 6x / Software: 20x / Whole: 13x or 10x? | A model shop and a model server tower on the deal-room table, each with a price flag (6x, 20x); a bigger flag "13x or 10x?" rises between them |
| 2 | Most people average the two. Six plus twenty, over two. Thirteen. That's wrong. | (6 + 20) / 2 = 13x (struck) | The sum written on the board, then struck in red |
| 3 | Value each part on its own. That's a sum of the parts. | Sum of the parts | The bridge between the two models unclips; they slide apart |
| 4 | Retail makes fifty million of EBITDA. At six times, three hundred million. | Retail: $50M x 6 = $300M | Five tall coin stacks beside the shop ($50M); a stack of six multiplies into a $300M block |
| 5 | Software makes twenty million. At twenty times, four hundred million. | Software: $20M x 20 = $400M | Two coin stacks beside the tower ($20M); they grow into a taller $400M block |
| 6 | Together, seven hundred million, on seventy million of EBITDA. Ten times, not thirteen. The bigger earner pulls the average. | $700M / $70M = 10x | The two blocks stack ($700M); the seven coin stacks line up below ($70M); 10x circled (the payoff) |
| 7 | Your turn: what if software made fifty million too? Comment below, and follow for a new interview question every day. | Software: $50M? | The tower's coin stacks grow to five, a tag "$50M?"; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: software at $50M of EBITDA: 300 + 50 x 20 = $1,300M on $100M of EBITDA = 13x. (With equal earnings the plain
  average is right; that's the lesson.)
- Bonus comment: what multiple would retail need for the whole company to be worth 12x? (12 x 70 = 840; 840 - 400 =
  440; 440 / 50 = 8.8x.)

## Caption

```text
Superday in 40s #N: Retail at 6x, software at 20x. Is your company worth 13x, or only 10x?

Most people average the two: (6 + 20) / 2 = 13x. That's wrong.

You value each part on its own and add them up. That's a sum of the parts.

Retail makes $50M of EBITDA. At 6x that's $300M.
Software makes $20M. At 20x that's $400M.

Together: $700M on $70M of EBITDA. That's 10x, not 13x. The bigger earner pulls the blended multiple toward its own.

(Our example: an invented company and invented multiples. CFI describes sum of the parts as "separately assessing the value of each business segment or subsidiary and adding them up.")

Your turn: what if software made $50M too? Tell me below.

Send this to a friend who'd have said 13x.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: what multiple would retail need for the whole company to be worth 12x?

## Sources (opened 13 Dec 2026)

- CFI, "Sum of the Parts (SOTP) Valuation": "separately assessing the value of each business segment or subsidiary and
  adding them up"; each segment can get its own multiple (EV / EBITDA in its example).
  https://corporatefinanceinstitute.com/resources/knowledge/valuation/sum-of-the-parts-sotp-valuation
- The company, the EBITDA figures and the 6x / 20x multiples are our example, not market data. No claim about a
  "conglomerate discount" (the page doesn't discuss one).

## Numbers check

`python3 docs/scripts/bank/checks/sb-sotp.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 67.3 OK (weakest: length); first draft "... Is your whole company
worth thirteen times, or ten?" 51.7 OK.

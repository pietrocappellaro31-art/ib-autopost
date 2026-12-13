# Earnings double, the P/E falls from 15x to 10x: up or down?

- Slug for the daily run: sb-pause-pe-rerate
- Kind: format trial, pause-and-answer (slot D, 15:30 ET, a Trial Reel)
- Format: #8 "Pause and answer", 1 to 3 Jan 2027. Suggested: day 2 (2 Jan).
- Family: valuation, multiples (price = EPS x P/E; re-rating)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 91 spoken words in 7 lines (see the check's output)
- Suggested set: a share price board; two dials, EPS and P/E, that turn as they are said
- Neighbours: The 24 Nov Reel was multiple expansion in a buyout (EV, debt); this is a listed share, both moving at once.

## Hook (frame 0)

Spoken: "Earnings double, but the P/E falls from fifteen to ten. Did you make money or lose it?"

On screen: `EPS x2` / `P` / `E 15x to 10x` / `Up or down?`

Why this hook: the two-way choice ('make money or lose it') with a 'but'; the answer flips intuition both ways.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Earnings double, but the P/E falls from fifteen to ten. Did you make money or lose it? | EPS x2 / P/E 15x to 10x / Up or down? | The EPS dial spins up; the P/E dial drops; the price board flickers |
| 2 | Pause the video and answer. Three, two, one. | PAUSE / 3, 2, 1 | A big PAUSE icon; a clock ticks 3, 2, 1 with a tick sound on each number; no voice under the ticks |
| 3 | You made money. A third more. | Up 33% | The board settles green; the answer card stamps |
| 4 | Say earnings were two dollars a share, at fifteen times. That's a thirty dollar stock. | $2 x 15 = $30 | The board writes $2 x 15 = $30 |
| 5 | Earnings double to four dollars. Four times ten is forty. | $4 x 10 = $40 | The EPS dial to $4, the P/E dial to 10; the board writes $40 |
| 6 | Thirty to forty is up a third. Price is earnings times the multiple: two, times two thirds, is four thirds. | 2 x 2/3 = 4/3 / +33% | A bar grows from 30 to 40; the fractions write themselves |
| 7 | Earnings triple, the P/E halves? Comment, and follow for a new interview question every day. | EPS x3, P/E x1/2? | The dials reset, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: earnings triple and the P/E halves (up 50%; not answered on screen).
- Bonus comment: Earnings up 20%, P/E down 20%. Up, down or flat? (down 4% (1.2 x 0.8 = 0.96).)

## Caption

```text
Pause and answer: earnings double, but the P/E falls from 15x to 10x. Is the stock up or down?

Up. By a third.

Say earnings were $2 a share at 15x, so you've got a $30 stock. Earnings double to $4. At 10x that's $40. $30 to $40 is +33%.

The rule underneath it all: price = earnings per share x P/E. So when both move, you multiply the changes, 2 x 10/15 = 4/3, and you don't even need the starting price.

We like this one because half the room hears "the multiple fell" and stops thinking.

Your go: earnings triple and the P/E halves. Up or down, and by how much?

(Our example: $2 of EPS at 15x. Any starting numbers give you the same +33%.)

Send this to the friend who thinks a lower P/E always means a lower price.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: Earnings up 20%, P/E down 20%. Up, down or flat?

## Sources (opened 13 Dec 2026)

- Price = EPS x P/E is the definition of the P/E ratio (price / earnings per share); the rest is arithmetic in the check. Our example numbers.

## Numbers check

`python3 docs/scripts/bank/checks/sb-pause-pe-rerate.py`

Hook score (ig-reel hookscore.py, 13 Dec): 59.4 OK.

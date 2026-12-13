# Peers at 6x, 7x, 8x, 9x and 30x: use 12x, or 8x?

- Slug for the daily run: sb-wr-median-comps
- Kind: format trial, wrong-vs-right (slot D, 15:30 ET, a Trial Reel)
- Format: #2 "Wrong answer vs right answer", 14 to 16 Dec 2026. Suggested: day 3 (16 Dec).
- Family: valuation, trading comps (mean vs median, outliers)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (85 to 115 words, about 40 s)
- Suggested set: split screen; between the two candidates a shelf of five company jars labelled 6x, 7x, 8x, 9x and a
  tall 30x jar

## Hook (frame 0)

Spoken: "Five peers trade at six, seven, eight, nine and thirty times EBITDA. What multiple do you use?"

On screen: `Peers: 6x 7x 8x 9x 30x` / `Your multiple?`

Why this hook: five numbers on screen with one that sticks out, so the eye finds the problem before the voice does.
A comps question every analyst meets in the first month, and the $200M gap in line 5 is the share reason.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five peers trade at six, seven, eight, nine and thirty times EBITDA. What multiple do you use? | Peers: 6x 7x 8x 9x 30x / Your multiple? | Five jars drop onto the shelf one per number; the 30x jar towers over the rest |
| 2 | The wrong answer: the average. Sixty over five, twelve times. | Left: (6+7+8+9+30) / 5 = 12x | Left half: the red candidate adds the jars on a calculator: 60 / 5 = 12x |
| 3 | Buzzer. One company at thirty times pulled it up. | (buzzer) | A buzzer; the 30x jar wobbles; 12x struck in red |
| 4 | The right answer: start with the median, the middle one. Eight times. | Right: median = 8x | Right half: the green candidate lines the jars up by height and taps the middle one, 8x |
| 5 | On fifty million of EBITDA, twelve times says six hundred million. Eight times says four hundred. | $50M x 12 = $600M / $50M x 8 = $400M | Two towers of $50M blocks: 12 tall on the left, 8 tall on the right |
| 6 | That outlier added two hundred million of value you can't defend. Bankers often drop outliers, or use the median. | Gap: $200M | The top four blocks of the left tower glow red, labelled $200M |
| 7 | Your turn: drop the thirty times. What's the average now? Comment below, and follow for a new interview question every day. | Without 30x? | The 30x jar is lifted off the shelf; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: without the 30x, the average of 6, 7, 8 and 9 is 30 / 4 = 7.5x.
- Bonus comment: what's the median of those four? (Also 7.5x: the middle two are 7 and 8.)

## Caption

```text
Wrong answer vs right answer: five peers trade at 6x, 7x, 8x, 9x and 30x EBITDA. Which multiple do you use?

Wrong: the average. 60 / 5 = 12x.

Right: start with the median, the middle one: 8x.

One company at 30x drags the average up by half. On $50M of EBITDA, 12x says the company is worth $600M and 8x says $400M. That's $200M of value you can't defend in a pitch.

Analysts take the average or the median, and they often throw out an outlier like that 30x first.

(Our example: invented peers and EBITDA. CFI: analysts "will typically take the average or median of the comparable companies' multiples," and they "often remove or exclude outliers.")

Your turn: drop the 30x. What's the average now?

Send this to a friend who's building their first comps table.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: drop the 30x. What's the MEDIAN of the four that are left?

## Sources (opened 13 Dec 2026)

- CFI, "Comparable Company Analysis": analysts "will typically take the average or median of the comparable companies'
  multiples" and "often remove or exclude outliers".
  https://corporatefinanceinstitute.com/resources/uncategorized/comparable-company-analysis
- The peers, multiples and EBITDA are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-wr-median-comps.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Peers trade at six, seven, eight, nine and thirty times. Use twelve times and
you're wrong. Why?" 61.6 OK; "Five peers. Average multiple twelve times. Use it and you could be two hundred million
wrong." 67.3 OK. Chosen: the plain question (17 spoken words), because the format's wrong answer must be said by the
left half, not by the hook; the stake ($200M) lands in line 6.

# 16% of 50 in 2 seconds: flip it

- Slug for the daily run: sb-loop-percent
- Kind: format trial, loop-7 (slot D, 15:30 ET, a Trial Reel)
- Format: #18 "The 7-second loop", 31 Jan to 2 Feb 2027. Suggested: day 1 (31 Jan).
- Family: mental math (x% of y = y% of x)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (14 to 30 words; about 9 s with the follow ask)
- Suggested set: One shot. A notepad: "16% of 50" written in frame 0; the two numbers swap places with a flip; "8" circles; the last frame is the first frame again ("16% of 50" on the clean pad), so the replay is seamless
- Loop: the last spoken words are the hook's opening words ("sixteen percent of fifty"), and the last frame matches frame 0. The follow ask (said and shown since 27 Nov) sits just before the repeated words, so the loop point stays clean.
- Neighbours: sb-mm-* (22 to 24 Jan) are the mental math format; this is a single trick at loop length.

## Hook (frame 0)

Spoken: "Sixteen percent of fifty. You've got two seconds, no calculator."

On screen: `16% of 50 = ?`

Why this hook: the shortest sum in the bank and a 2-second dare; 83.0 STRONG, the top hook of this batch.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Sixteen percent of fifty. You've got two seconds, no calculator. | 16% of 50 = ? | The sum on a clean notepad, a tiny 2 s timer |
| 2 | Flip it: fifty percent of sixteen. Eight. Follow for one every day, and again: sixteen percent of fifty. | 50% of 16 = 8 | The 16 and 50 swap with a flip; 8 circles; follow_ask() for 1.7 s; the pad wipes back to "16% of 50 = ?" exactly as in frame 0 |

## Close and bonus (asked, not answered on screen)

- Close: the loop is the close (the repeated question); no second question on screen.
- Bonus comment: 12% of 25? (25% of 12 = 3.)

## Caption

```text
7 seconds: 16% of 50, in your head, no calculator.

Flip it. 16% of 50 is the same as 50% of 16, which is 8.

It works every time, because x% of y and y% of x are both x times y over 100. So when you're asked for 4% of 75, go for 75% of 4 instead, and you'll have 3 before they've finished the question.

Your turn: 8% of 25?

Send this to a friend who still does percentages the long way.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mentalmath #ibinterview #finance
```

## Bonus comment

Bonus: 12% of 25? Flip it.

## Sources (opened 14 Dec 2026)

- Arithmetic only, checked by the script below.

## Numbers check

`python3 docs/scripts/bank/checks/sb-loop-percent.py`

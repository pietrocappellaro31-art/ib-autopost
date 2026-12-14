# Interviewer red flags: 3 in a technical answer (the first one sounds correct)

- Slug for the daily run: sb-rf-technical
- Kind: format trial, red-flags (slot D, 15:30 ET, a Trial Reel)
- Format: #21 "Interviewer red flags", 9 to 11 Feb 2027. Suggested: day 1 (9 Feb).
- Family: technicals, how to answer (numbers, follow-ups, sense checks); the example is depreciation and cash
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (90 to 120 words)
- Suggested set: the interviewer's side of the desk (we see the notepad, not a face); a red flag pole by the notepad raises a flag at each mistake, then a green fix card slides over it; the cash jar and the depreciation lever from the 27 Nov set can be reused
- Neighbours: the 27 Nov depreciation Reel used the same $10M example (74 days before 9 Feb): here it's only the example inside a lesson on how to answer, not the topic. sb-3m-dcf and sb-3m-cash-flow are the "mistakes" cousins (topic mistakes, not answer habits).

## Hook (frame 0)

Spoken: "Three red flags in your technical answer. The first one sounds correct."

On screen: `3 red flags` / `in your technical answer`

Why this hook: the format's promise from the other side of the table, plus a tease ("sounds correct") that keeps people for flag 1. Hookscore 83.0 STRONG (14 Dec), up from 61.2 without "your"; 12 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three red flags in your technical answer. The first one sounds correct. | 3 red flags / in your technical answer | The interviewer's notepad; a flag pole with three folded red flags |
| 2 | Red flag one: no number. Depreciation goes up ten million. What happens to cash? You say: up. | Flag 1: no number / "Cash goes up." | Flag 1 rises; a speech bubble "Cash goes up." with no figure in it |
| 3 | How much? At a twenty five percent tax rate, two and a half million. Say the number. | $10M x 25% = +$2.5M | A green card slides over the flag; the cash jar fills by $2.5M |
| 4 | Red flag two: a memorized line that dies on the first follow up. | Flag 2: memorized, no follow-up | Flag 2 rises; a recorded tape plays, then snaps at a "?" |
| 5 | The fix: learn every answer with one what if. At forty percent tax? Four million. | What if tax = 40%? +$4M | The green card turns: the tax dial moves to 40%, the jar fills to $4M |
| 6 | Red flag three: no sense check. Fifty million of EBITDA, and you value it at five billion. | Flag 3: no sense check / $5B on $50M EBITDA | Flag 3 rises; a tiny factory with a giant $5B price tag |
| 7 | That's a hundred times EBITDA. Say the multiple, and you'll catch the zero. | 5,000 / 50 = 100x | The tag's last zero blinks red and falls off: $500M, 10x |
| 8 | Which one have you done? Comment, and follow for a new interview question every day. | Which one? 1, 2 or 3 | The three flags line up; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: which one have you done?
- Bonus comment: depreciation goes up $10M at a 21% tax rate. What happens to cash? (+$2.1M, before any other change.)

## Caption

```text
Interviewer red flags: 3 in a technical answer. The first one sounds correct.

1. No number. "Depreciation goes up $10M, what happens to cash?" "It goes up." True. But how much? At a 25% tax rate it's $2.5M (the extra depreciation cuts taxable income by $10M, so tax falls by $2.5M). Say the number.

2. A memorized line that falls over at the first follow-up. The fix is to learn every answer with one "what if" attached. At a 40% tax rate? $4M.

3. No sense check. You value a business with $50M of EBITDA at $5B and keep talking, straight past the moment where anyone listening has already done the division in their head. That's 100x EBITDA. Say the multiple out loud and you'll hear the extra zero yourself.

Which one have you done?

Send this to a friend who's prepping technicals this week.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: depreciation goes up $10M and the tax rate is 21%. What happens to cash?

## Sources (opened 14 Dec 2026)

- None needed beyond the arithmetic (worked in the check): depreciation is a non-cash expense that lowers taxable income, so cash rises by depreciation x tax rate, the same mechanics as the 27 Nov Reel. The red flags are our advice in our own words; no claim is made about what any real interviewer writes or how often.

## Numbers check

`python3 docs/scripts/bank/checks/sb-rf-technical.py`

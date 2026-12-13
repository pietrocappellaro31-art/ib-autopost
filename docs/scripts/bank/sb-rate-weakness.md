# Rate this answer: "Your biggest weakness?" "I'm a perfectionist."

- Slug for the daily run: sb-rate-weakness
- Kind: format trial, rate-this-answer (slot D, 15:30 ET, a Trial Reel)
- Format: #4 "Rate this answer", 20 to 22 Dec 2026. Suggested: day 3 (22 Dec), a fit question after two technicals,
  so the format is tested on both.
- Family: fit / behavioural (the weakness question)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 45 s)
- Suggested set: as sb-rate-value-company; the fix card shows a notepad sketch beside a laptop with a model, and a
  clock face going from 5 hours to 2

## Hook (frame 0)

Spoken: Biggest weakness? "I'm a perfectionist, I care too much." Score this answer out of ten.

On screen: `"Biggest weakness?"` / `"I'm a perfectionist"` / `Score: ?/10`

Why this hook: the most recognisable cliché in interviews, so almost every viewer has an opinion within a second,
which is what a comment-your-score format needs. 15 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Biggest weakness? "I'm a perfectionist, I care too much." Score this answer out of ten. | "Biggest weakness?" / "I'm a perfectionist" / Score: ?/10 | The candidate leans back, confident; the dial spins with a ? |
| 2 | The full answer: honestly, I'm a perfectionist. I care a lot about getting things right, so I work late. | (the speech bubble types the answer) | The bubble fills; a desk lamp on, a clock at 11 pm behind the candidate |
| 3 | Three out of ten. This line lost the points: I care too much. It's a strength dressed up as a weakness. | 3/10 / "I care too much" (struck) | The dial settles on 3; a red strike-through; a cardboard "weakness" mask falls off a gold "strength" badge |
| 4 | It sounds rehearsed, and it doesn't answer the question. | Rehearsed. Not an answer. | The bubble's text fades to grey |
| 5 | The fix: a real weakness, what you changed, and proof. Say: I used to build the whole model before checking the question. | 1. Real weakness / 2. What you changed / 3. Proof | The green fix card writes the three parts; a laptop fills with a huge model while a question card sits unread |
| 6 | Now I sketch the answer on paper first. My last case study took two hours, not five. | Case study: 5 hours to 2 | A notepad sketch appears before the laptop opens; a clock face winds from 5 hours to 2 |
| 7 | What would you give it? Comment your score, and follow for a new interview question every day. | Your score? /10 | The dial spins back to ?; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment their own score.
- Bonus comment: what's YOUR real weakness, and what did you change? (Invites story comments; no answer given.)

## Caption

```text
Rate this answer: "What's your biggest weakness?" The candidate says: "Honestly, I'm a perfectionist. I care a lot about getting things right, so I work late."

We gave it 3/10. Harsh?

"I care too much" is a strength dressed up as a weakness, and to the person across the desk it sounds rehearsed, because it never actually answers the question you were asked.

Try three parts. A real weakness. What you changed. Proof. For example:

"I used to build the whole model before checking what the question actually needed. Now I sketch the answer on paper first. My last case study took 2 hours instead of 5."

Use your own weakness, a true one, with your own numbers. Made-up stories die at the first follow-up.

(The candidate, the answer and the example are invented. The 3/10 is our judgement.)

What would you give it out of 10?

Send this to a friend who's still using "perfectionist".

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #interviewtips #finance
```

## Bonus comment

Bonus: what's a real weakness you've worked on, and what did you change? We'll pick a few to rewrite in a future Reel.

## Sources (opened 13 Dec 2026)

- None needed for facts: the script makes no factual claim about firms, interviewers or hiring rates. The candidate,
  the answer, the example weakness and the score are invented and labelled so in the caption. (If the daily run wants
  a source line, leave it out rather than cite a page that does not say this.)

## Numbers check

`python3 docs/scripts/bank/checks/sb-rate-weakness.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Biggest weakness? 'I'm a perfectionist.' This answer costs offers. Score it
out of ten." 57.5 OK; "Biggest weakness? This candidate says perfectionist. Out of ten, what's that worth?" 42.0.
Chosen: the quote said out loud (15 words) without the unproven "costs offers" claim.

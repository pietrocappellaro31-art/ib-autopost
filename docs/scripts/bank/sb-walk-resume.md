# "Walk me through your resume": 2 minutes, 4 parts

- Slug for the daily run: sb-walk-resume
- Kind: main, "Superday in 40s" (slot A or B)
- Family: fit / behavioural ("Walk me through your resume", the opening question)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 120 spoken words in 8 lines, about 46 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: the interview room (a resume on the desk that folds itself from a long list into four cards)

## Hook (frame 0)

Spoken: "Walk me through your resume. Two minutes, four parts, and don't start in high school."

On screen: `"Walk me through your resume"` / `2 min` / `4 parts`

Why this hook: the first question of nearly every interview, a clock, a count and a "don't", 15 words; hookscore 69.4
OK. The bank's second fit script after sb-why-banking (spark, proof, fit for "Why IB?"); this one is the resume story,
and its close asks for a different comment (the viewer's top three experiences).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Walk me through your resume. Two minutes, four parts, and don't start in high school. | "Walk me through your resume" / 2 min / 4 parts | An interview room; the interviewer (invented) taps a resume; a 2-minute clock on the wall starts; a candidate (invented student) sits up |
| 2 | It isn't a list of every line. It's a story that ends in this job. | Every line (struck) / A story | The resume unrolls into a long scroll down to the floor, gets struck, and folds back into a short path that ends at the room's door |
| 3 | Part one, the beginning. One sentence: where you're from, what you study. | 1. Beginning: 1 sentence | Card 1 flips onto the desk: a small town sketch and a university crest (generic, no real names) |
| 4 | Part two, the spark. The moment finance pulled you in. | 2. Spark | Card 2: a lamp clicks on over a newspaper deal page (no real names) |
| 5 | Part three, what you did about it. Three experiences at most, each one building a skill. | 3. What you did: max 3 | Card 3: three small tiles stack up (club, internship, model on a laptop); a fourth tile tries to join and is waved off |
| 6 | Part four, why you're here. What you want long term, and why this bank gets you there. | 4. Why here, why now | Card 4: the path from shot 2 reaches the door, which opens on a deal team at work |
| 7 | Outline it in about a hundred and fifty words. Then say it in under two minutes. | ~150-word outline / under 2 min | The four cards slide into one line; the wall clock still has time left (the payoff) |
| 8 | Your turn: which experience makes your top three? Comment below, and follow for a new interview question every day. | Your top 3? | The three tiles glow; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: the viewer's top three experiences (comments are the answer; the run replies to the best few).
- Bonus comment: "Where should your story end? On this job, not on your last one."

## Caption

```text
Superday in 40s #N: Walk me through your resume. Two minutes, four parts, and don't start in high school.

It isn't a list of every line on the page. It's a story that ends with you in this seat.

1. The beginning: one sentence.
2. The spark: the moment finance pulled you in.
3. What you did about it: three experiences at most.
4. Why you're here: your long-term goal, and why this bank gets you there.

Here's a fill-in outline (about 110 words):

"I grew up in [town] and I'm studying [subject] at [university]. What pulled me toward finance was [one moment: a class, a deal you followed, a conversation]. After that I wanted to test it, so I [experience 1], where I learned [skill]. Then I [experience 2], which taught me [skill]. Most recently I [experience 3], and that's where I got comfortable with [the work you'd do here]. Long term I want to [goal]. Banking is the fastest way I can see to get there, because you learn how companies are valued and how deals get done. And I'm here because of [one specific reason about this bank or group]."

Say it out loud. Time it. If it runs past 2 minutes, cut the beginning first, because the 30 seconds you spend on where you grew up are 30 seconds you don't get to spend on the 3 things you actually did.

Your turn: which experience makes your top three? Tell me below.

Send this to a friend whose first interview is coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #recruiting #finance
```

## Bonus comment

Bonus: where should your story end? (Our answer: on this job and what you want from it, not on your last internship.)

## Sources (opened 13 Dec 2026)

- Mergers & Inquisitions, "Walk Me Through Your Resume": "a 4-point structure is better because it encourages
  brevity"; the points are the beginning, the finance "spark", growing interest, and why you're here today and your
  future; "Limit yourself to 3 experiences"; "We recommend a 100-150-word outline and a 200-300-word full version for a
  maximum length of 1-2 minutes"; "do not include information that doesn't help your case."
  https://mergersandinquisitions.com/walk-me-through-your-resume/
- The fill-in outline is our own template; the candidate is nobody in particular. Nothing here describes Pietro.

## Numbers check

`python3 docs/scripts/bank/checks/sb-walk-resume.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 69.4 OK (weakest: length); drafts "Walk me through your resume.
You get two minutes. Here are the four parts that fit." 44.5 WEAK (no stake word); "Walk me through your resume. You
get two minutes, four parts. Don't start in high school." 58.5 OK.

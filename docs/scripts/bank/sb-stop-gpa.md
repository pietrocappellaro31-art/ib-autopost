# Stop doing this: rounding a 3.43 GPA up to 3.5

- Slug for the daily run: sb-stop-gpa
- Kind: format trial, stop-doing (slot D, 15:30 ET, a Trial Reel)
- Format: #20 "Stop doing this", 6 to 8 Feb 2027. Suggested: day 1 (6 Feb).
- Family: resume (GPA, rounding, major GPA)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (80 to 115 words)
- Suggested set: a drawn resume header with "GPA 3.5" in it; a big red STOP slams down on the 3.5; then the better version side by side (left: 3.5 struck out, right: 3.43, and a second line "Major GPA 3.71" marked as an example); a rounding ruler from 3.40 to 3.50 with the 3.45 midpoint marked
- Neighbours: sb-walk-resume (talking through the resume) and sb-3m-why-bank (fit) are cousins; no Reel has covered the GPA line.

## Hook (frame 0)

Spoken: "Your GPA is a three point four three. Stop writing three point five."

On screen: `GPA 3.43` / `STOP writing 3.5`

Why this hook: the exact case the source names, aimed at the viewer, with the format's STOP up front. Hookscore 62.4 OK (14 Dec); 13 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your GPA is a three point four three. Stop writing three point five. | GPA 3.43 / STOP writing 3.5 | A resume header shows "GPA 3.5"; a red STOP stamp slams onto the 3.5 |
| 2 | Duke's economics department says rounding a three point four three up to three point five isn't acceptable. | Duke Economics: 3.43 to 3.5 = not OK | A drawn university notice board (no crest) with the rule pinned up |
| 3 | It may be treated as academic dishonesty. | "May be considered academic dishonesty" | The pin drops; the 3.5 on the resume cracks |
| 4 | Normal rounding to one decimal is fine. Three point four two becomes three point four. | 3.42 = 3.4 (fine) | A ruler from 3.40 to 3.50; 3.42 slides to 3.4, a green tick |
| 5 | Three point four six becomes three point five. Three point four three never does. | 3.46 = 3.5 / 3.43 = 3.4 | The 3.45 midpoint lights up; 3.46 rolls right to 3.5, 3.43 rolls left to 3.4 |
| 6 | Do this instead: write the real number, and add your major GPA if it's quantitative and clearly higher. | GPA 3.43 / Major GPA 3.71 (example) | Side by side: the old line struck out on the left, the honest two-line version on the right |
| 7 | If a firm sees your transcript, the real number's right there. | Transcript: 3.43 | A transcript slides in under the resume; the 3.43 matches |
| 8 | Know someone who rounded up? Send them this, and follow for a new interview question every day. | Send it to them | The fixed resume goes into an envelope; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: send it to a friend who rounded up.
- Bonus comment: your GPA is 3.45 exactly. To one decimal, is it 3.4 or 3.5? (Standard rounding takes a 5 up: 3.5. Check your school's own rule, or simply write 3.45.)

## Caption

```text
Stop doing this: rounding a 3.43 GPA up to 3.5 on your resume.

That's not our rule. Duke's economics department says rounding a 3.43 to 3.5 is not acceptable and may be considered academic dishonesty.

What's fine: standard rounding to one decimal. 3.42 becomes 3.4. 3.46 becomes 3.5. 3.43 stays 3.4, however much you want that 5.

Do this instead. Write the real number (two decimals is fine), and if your major is analytical or quantitative and its GPA is clearly higher, Duke says you can add it next to your cumulative one.

And remember that a transcript shows the real number anyway, so the bump can cost you far more than the tenth of a point ever bought.

Source: Duke University Economics, Recruiting FAQs (resumes).

Send this to a friend who rounded up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #resumetips #ibinterview #finance
```

## Bonus comment

Bonus: your GPA is exactly 3.45. Written to one decimal, is it 3.4 or 3.5?

## Sources (opened 14 Dec 2026)

- Duke University, Department of Economics, Recruiting FAQs: "For investment banks (and finance firms in general) you should include your cumulative GPA on your resume."; "You might also include your major GPA if (1) your major is in an analytical/quantitative discipline, and (2) it is significantly higher than your cumulative GPA."; "Yes, rounding your GPA to one decimal place using the standard mathematical rounding system is acceptable. For example: if your GPA is a 3.42 you will round to 3.4."; "rounding a 3.43 GPA to 3.5 is not acceptable and may be considered academic dishonesty". https://econ.duke.edu/recruiting-faqs
- "Clearly higher" in line 6 stands for Duke's "significantly higher"; the 3.71 major GPA is an invented example, labelled on screen.
- The transcript line is conditional ("if a firm sees"); no claim is made about how often firms ask for one.

## Numbers check

`python3 docs/scripts/bank/checks/sb-stop-gpa.py`

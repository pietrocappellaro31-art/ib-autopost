# Creative Compliance Report: studio-twoclocks (18 Dec 2026)

Evidence from the actual files only (v5.2 §25). Not posted. **Status: REJECTED by the independent review.** It trips two
automatic rejection conditions (repeat of a previous video's story; generic stock imagery). Kept as the reference for the
next attempt.

1. **Angle chosen and why:** the timing of cash vs profit in a real write-down (Microsoft/Nokia). Chosen because a real
   case beats an abstract example, and timing is the insight. **Error of judgement:** the previous film (studio-microsoft,
   the same day) used the same case and the same moral, so the concept failed the creative-distance test (§22).
2. **Share motivation:** a viewer sends it to a friend with a finance interview, because it explains in one picture when
   a write-down costs cash and when it doesn't.
3. **Alternatives considered:**
   - conceptual type-only;
   - the calendar first;
   - the phone crack (chosen);
   - earlier: the glass tower world (retired as generic).
4. **Visual world / asset plan:**
   - rendered phone, bright polycarbonate, no logo (`build/studio/phone.html`);
   - licensed clip `calendar_flip_35332817.mp4` (IB Picture Library, Pexels per Pietro 1 Dec);
   - licensed clip `signing_documents.mp4` (same);
   - custom 2D timeline drawn in `build/studio/cut.py`.

   **Shortfall:** no authentic subject imagery was available in the library (no Nokia or Microsoft material; the library
   rules forbid product marketing). Sourcing new pictures was not attempted.
5. **Opening alternatives:** three motion tests rendered (`video_openA/B/C.mp4`, 3.4 s each), compared on a contact sheet
   at phone size. B was chosen: something visibly happens at 0.3 s and the subject is clear. A had no event in the first
   second; in C the page only turned at 2.6 s.
6. **Final attention timeline (s):**

   | Time | Beat |
   |---|---|
   | 0.0 | −$7.5B over a cracked phone; crack runs at 0.3 |
   | 3.9 | Cut, tight on the fracture |
   | 5.3 | "When did the cash go?" over the turning calendar |
   | 8.4 | "2015" struck out |
   | 10.5 | "2014" (deal closes) |
   | 15.0 | The two-clocks timeline: cash steps down at 2014; profit steps down at 2015 |
   | ~20 | The add-back |
   | 23.4 | "Cash pays when you buy. Profit pays when you admit it." |
   | 27 | The ask |
   | 30.3 | End |

7. **Hero frames:** `build/out/studio-twoclocks/cut_*.jpg`; review pack in `/tmp/review/` (session only).
8. **Signature moment:** the two-clocks timeline, 15–23 s (the reviewer's most memorable element).
9. **Durations:** main edit 30.3 s (28.4 s before the year fix); shorter edit 19.9 s (`studio-twoclocks-short.mp4`).
10. **Why this duration:** the shorter edit dropped the add-back (the mechanism an interviewer asks about), and its
    diagram headline did not match the voice. It was also hit by the digit bug below, so the full edit was kept.
11. **Ending duration:** last insight about 26.4 s → end 30.3 s = **3.9 s**. Over the 1 to 3 s target.
12. **Factual verification (opened 18 Dec 2026):**
    - Microsoft FY15 Q4 earnings release, 21 Jul 2015: "$7.5 billion non-cash impairment charge related to assets
      associated with the acquisition of the Nokia Devices and Services (NDS) business".
    - Microsoft, 25 Apr 2014: completed the acquisition.
    - Microsoft, 3 Sep 2013: "EUR 5.44 billion in cash". The 2014 release notes adjustments before closing, so the amount
      is shown only as the 2013 agreed price.
13. **Asset rights:**
    - Both clips: IB Picture Library, Pexels per Pietro's 1 Dec record.
    - Music: "Motivation" by AtlasAudio (Pixabay), library class LICENSED_FOR_ALL_REQUIRED_PLATFORMS.
    - Phone and diagram: ours. Fonts: ours.
14. **Technical verification:** 1080x1920, 30 fps, H.264 12 Mbps, AAC 48 kHz; −14.2 LUFS, TP −1.8 dBTP; peak 0.79;
    recogniser WER 0.029 on words; years present in the transcript.

    **Defect found and fixed during the review:** the narrator silently skipped digits ("Not in 2015" was spoken "Not in").
    Now numbers must be written as words in `film.py`, enforced by a guard, and the check confirms the years are heard.
15. **Timestamped review:** independent reviewer (a fresh subagent with no production context): see the summary below.
    The self-review before it found: the phone hold 1–5 s, the calendar not turning, "2014" shown early, and the ending
    length.
16. **Remaining limitations:**
    - same story as the previous film;
    - stock clips are generic (the signing clip reads "HOME INSURANCE POLICY"; the calendar is a German diary with no
      year);
    - the strike line crosses "2014" at 10.5 s;
    - an empty chart beat at 15.0 s;
    - small sub-lines unreadable;
    - the cursor overlaps "cash out";
    - the add-back is visually faint;
    - the chart is not labelled schematic;
    - sound judged by measurement only.

**Scores (independent reviewer):**
- Viral creative 60/100.
- Professional production 50/90 assessed (sound design unassessed; normalised about 56/100).

**Independent review summary:**

| Category | Score |
|---|---|
| Concept | 13/20 |
| Opening | 8/15 |
| Retention | 12/20 |
| Payoff | 7/10 |
| Shareability | 9/15 |
| Visual | 5/10 |
| Sound | 3/5, partly unassessed |
| Technical | 3/5 |

Rejection conditions met:
- looks like a previous video (studio-microsoft);
- generic imagery;
- partly, little relation between visuals and subject at 5.5 to 15 s.

**Top fixes:**
1. A new case, not this one.
2. Subject-relevant authentic imagery, and the add-back as the visual climax.
3. Opening question with motion by 1.5 s, and the finishing defects.

**Repetition register row added:** yes.

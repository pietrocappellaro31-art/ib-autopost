# People hooks: how every main Reel opens (30 Dec 2026)

Pietro, 30 Dec: "our reels do not have hooks - we need to build and add some". On a first set that described deals:
"It needs to be hooks for the people". So a hook speaks to the VIEWER about their own career; the finance question comes
after it. He approved the six below. Nothing else is approved: a new wording goes to him first.

| Kind | Words | Who said yes |
|---|---|---|
| goldman | "Wanna get into Goldman Sachs? Try this one." | his own idea ("Wanna get into Goldman Sachs?") |
| clock | "You have five seconds. What's <the thing asked>?" | "This is good" |
| night | "Your interview is tomorrow. Can you answer this?" | "This is also good" |
| rejection | "Got rejected after the interview? It might be this question." | "Yes" |
| nontarget | "Not at a target school? Then you can't miss this one." | "Yes" |
| salary | "You want the banker salary? Prove it." | "Yes" |

Voiced and timed in `build/studio/hooks.py` (its docstring shows the wiring), drawn in 3D in `build/studio/hooks3d.py` since 31 Dec.

## Rules

1. Every NEW main Reel (slots A and B) opens on one of the six. Never re-cut a Reel that is already queued or posted just to
   add one: changing only the opening of posted Reels lost to the original in all 7 measured tests
   (`docs/daily/hook-trials.md`). The trial Reels (slot D, Playbook) keep their own hook, "If I wanted to ...".
2. **Rotation:** take the first kind in the table order that the last five rows of the log below did not use; skip it only when
   the question does not fit, and say why in the log. Slot A of 31 Dec starts with `clock`.
3. The hook is the first spoken line and is on screen from frame 0. No kicker, title or chart before it.
4. The question follows at once, in ONE short line of at most about 6 seconds: hook plus question under 10 seconds. The
   other givens go on screen, not in the voice. The two-answer choice ("$0 or $30M?") stays, as that question.
   While the question is said the picture keeps changing, at least every 2 seconds (each given arrives or lights up on its
   word). Not a still card: 31 Dec B held one card from about 3.3 to 10 s, right after the hook.
   `clock` replaces the question line: givens on screen, five real seconds, the obvious wrong answer crossed out, then
   straight into the working. Use it only when the question fits in four givens or fewer.
5. Honesty: a firm's name never suggests the firm is involved, and never that it asks this question unless a source says so.
   Keep "Not affiliated with Goldman Sachs" on screen, no logos, no real building. No salary figure, no pass rate, no "most
   candidates" without a source. "It might be this question" stays "might".
6. The words stay; the picture must not go stale. The first use of each kind may be the drawing as it is. From its second
   use on, change something the viewer sees (another set, prop or palette) and improve hooks.py for the next run. This is a
   deliberate series element for the repetition register and the fresh reviewer; the film after it still has to differ.
7. The caption's first line is still the finance question (it is what people search for). The cover may use the hook.

## Measure

After day 3 write reach and average watch in the log, from `docs/daily/performance.md`. Compare hooks only once each has run
three times, against the 24 to 28 Dec Reels without a hook (average watch 5.7 to 9.1 s). Tell Pietro which to keep or drop then.

## Log

| Date | Slot | Slug | Hook | Reach | Avg watch | Note |
|---|---|---|---|---|---|---|
| 2026-12-31 | A | studio-unlever-beta | clock | | | first use, drawing as it is; ask "the unlevered beta", three givens, trap 0.93 |
| 2026-12-31 | B | studio-rate-match | goldman | | | first use, drawing as it is (rotation: first kind not in the last five rows); "Not affiliated with Goldman Sachs" raised from 36 to 42 px ivory in hooks.py (reviewers read 36 grey as small), also on the end card; question line after it: "$10M of levered cash flow forever: $100M or $125M?" |
| 2027-01-01 | A | studio-wc-peg | night | | | first use, drawing as it is (rotation: first kind not in the last five rows); question line after it: "Five hundred million, cash-free, debt-free. Sellers get four twenty, or four ten?" |
| 2027-01-01 | B | studio-price-cut | rejection | | | first use, drawing as it is (rotation: clock, goldman and night in the last five rows); question line after it: "Cut the price ten percent. How much more volume keeps profit the same? Ten percent, or sixty seven?" |

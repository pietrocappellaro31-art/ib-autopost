# Creative Compliance Report: studio-synergy-risk (30 Dec 2026 slot B, built 29 Dec 21:49 ET run)

Evidence from the actual files only.

1. Angle chosen and why: who carries the synergy risk in a stock deal vs a cash deal (pillar A, investment banking; slot B's last pillar was E; complementary to the same day's slot A, goodwill in a stock deal). Binary numeric opening ("$300M, in stock. Synergies vanish." with Lose $0 / Lose $30M). Five angles scored in the docstring of build/studio/synergyrisk.py (46/55 over accretion/dilution, asset vs stock deal and treasury-stock style topics used inside 60 days, a dividend recap inside a week of LBO V6, and relevering beta). Never used: topics.md has premium-vs-synergies (1 Dec) and revenue-vs-cost synergies (8 Dec), not who bears the risk.
2. Share motivation: "the sellers already sold, they can't lose" is the instinct; the board shows three of their squares falling.
3. Alternatives: above.
4. Visual world: our own cairo/OpenCV render only (deep green-black palette; a 10 x 10 board of $10M squares, rows by source, columns by owner; a loss tray; a separate cash world). No real images, brand fonts only.
5. Opening: question, both answers and "HYPOTHETICAL" on screen from frame 0; the board builds row by row from 0.1 s, the synergy row lands on "synergies" and flickers on "vanish".
6. Attention timeline: 0 to 7.8 s question; 8.3 s "A $1B company", source bands on "seven hundred", "two hundred", "synergies"; 1 square = $10M; 16.3 to 18.8 s the column repaint to 30% gold / 70% sky; 23 s the sellers' three synergy squares; 25.5 to 26 s the sellers' squares fall (Sellers $270M, quiz closes); 28.4 to 28.8 s the buyer's seven fall (Buyer $630M); 31 s "What if cash?"; 33.6 to 34.6 s $300M flies out, the buyer re-flows into 7 rows; 37.2 to 37.7 s the synergy row falls (Buyer $600M, -$100M); 39.9 s back to the stock board; "Stock shares risk", "30% x $100M = $30M", "Unsure? Pay stock. Sellers want cash."; ask and end card.
7. Hero frames: build/out/studio-synergy-risk/sp_*.jpg and review sheets r1 to r9 (not committed).
8. Signature moment: the synergy row falling straight down through its owners' columns into the tray, three gold then seven sky.
9. Duration: 52.4 s.
10. Why: the answer ($30M) has a visible cause (30% of the board's columns) and a contrast (cash: the buyer's row alone falls), and the payoff is a rule the viewer can repeat.
11. Ending: one ask ("Send this to a friend with a superday coming up."), "Synergies vanish, who pays?", two rows (Cash: the buyer, all of it; Stock: shared, 30/70), "Hypothetical; a fixed number of shares, issued at the buyer's value."
12. Factual verification: hypothetical model asserted in code: BUYER 700, TARGET 200, SYN 100, PRICE 300; stake 300 / 1,000 = 30%; stock losses 30 / 70; cash: sellers 300, buyer 700 then 600; readouts computed from the board at every commit (asserted). The stock-vs-cash risk-sharing point is a standard M&A principle (no statistic or real deal is claimed); "sellers want cash" is framed as a preference, not a rule.
13. Asset rights: music "Business Promotion" by MickeysCat (Pixabay Content License, LICENSED_FOR_ALL_REQUIRED_PLATFORMS, sha256 78417de4... checked after loading from the IB Music Library artifact); voice Kokoro af_heart; sound effects synthesised in build/studio/film.py.
14. Technical: 1080x1920, 30 fps, H.264 Rec.709, AAC 48 kHz stereo, -14.5 LUFS, true peak -2.2 dBTP, no clipped samples (peak 0.776), voice about 11.7 dB over the music before ducking; recogniser WER 0.000 on words (numbers excluded); freezedetect (0.001, 2 s) clean; safe-area audit 0 text boxes outside x 120 to 860, y 240 to 1450 or under 40 px; encoded frames either side of the commits checked (25.90/25.97, 28.77/28.83, 34.60/34.68, 37.65/37.72, 39.80/39.95 s).
15. Review: a fresh general-purpose subagent each round, contact sheets (2 fps; 1/3 scale rounds 1 to 4, half scale from round 5) and the transcript only: 74 (gate), 78, 80 (gate), 78, 74, 78, 75 (gate), 77, 81 (round 9, no gate). The queued file re-renders round 9 with two frame-sync fixes and no other change.
16. AI disclosure: recommended ON (AI narration); caption carries the narration line.

Scores: reel rubric 81/100, every hard gate passed. Cover 82/100 (build/covers/synergy_risk_cover.py; cover_check mechanical gates OK). Caption ig-human PASS 78.9.
Repetition register row added: yes.
SHA-256 a9fbe8defa19457e896ae2bad54fdc049ac380487fabf5564833f9f853091b13 on branch reel/studio-synergy-risk with its cover.

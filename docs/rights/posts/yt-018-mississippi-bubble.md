# yt-018-mississippi-bubble (YouTube long-form #18, 1 Dec 2026)

- Platform: YouTube long-form (16:9), uploaded by hand by Pietro. Nothing posted or scheduled by Claude.
- Concept: a finance documentary (the documentary day after the 30 Nov what-if): John Law and the Mississippi Bubble.
  One share of the company went from about 250 livres in 1718 to about 10,000 in January 1720 (forty times), was given
  a fixed price of 9,000 livres on 5 March 1720, and fell to about 1,000 by December 1720 (about -90%). The mechanism:
  a bank issuing paper notes (1716), a company with the Louisiana trade whose shares were paid for in old government
  bonds at face value (1717), the takeover of the royal debt at 3% (1719), and the turn, a fixed share price held with
  notes the bank could print (notes 2,359m livres at the end of June 1720; money stock x2.6). The decree of 21 May 1720
  and its reversal six days later. Our reading, labelled on screen: the promise to hold the price with printed notes
  broke it. Velde's own view (overvalued 2 to 5 times at the peak) is given as his. No advice.
- Script: ours. Every figure sourced in `build/youtube_ep018.py` (docstring: Velde, Federal Reserve Bank of Chicago WP
  2003-31; Moen, Mississippi History Now (MDAH), 2001; Greenwald, The Historic New Orleans Collection; Britannica,
  "John Law" and "Mississippi Bubble") and linked in the description. Arithmetic in `build/plans/ep018_checks.py` (13
  checks). The word "millionaire" is said as "often said to have caught on" (anecdote, not fact). The duel's victim is
  not named (not in a source opened in this run).
- Real people named as facts only: John Law, Louis XIV, Francois Velde (an economist, quoted by his published paper).
  Law is never shown as a portrait: the banker in the study is a generic figure badged "the banker is our
  illustration". No historical person is given a voice or words.
- Reconstructions: the Paris street (rue Quincampoix, 1719 and late 1720) and the banker's study (1716 to 1720), badged
  "Reconstruction" on screen; the price boards show only sourced prints (blank before the first one); the two
  parchment charts are labelled approximate, with "the lines between them are not prices". One filmed document: Velde
  (2003) p. 30, the sentence "on May 27 the devaluation of May 21 was rescinded" shown exactly as printed.
- Voice: EMMA, synthetic (Kokoro bf_emma, speed 0.97, Apache 2.0), the narrator Pietro chose for 27 Nov to 4 Dec. Not
  a real person, no cloning. The narrator does not claim to be a person.
- Music: from Pietro's library (the private artifact "IB Music Library"), mood dramatic, two Pixabay tracks under the
  Pixabay Content License, class LICENSED_FOR_ALL_REQUIRED_PLATFORMS (`music_library.mixable(t, "youtube")` true):
  "Finance" by Paul Yudin (paulyudin-finance-finance-music-632476, from 0:00, sha256 checked against library.json) and
  "War Hearts" by CloudSystem (cloudsystem-war-hearts-epic-trailer-cinematic-64, from its calm start 0:09, one 2.5 s
  crossfade, sha256 checked). Proof (library.json, each track's note): Pixabay; credit lines "Music: Finance by Paul
  Yudin (Pixabay)" and "Music: War Hearts by CloudSystem (Pixabay)", both in the description. Audio never committed
  (build/music_library/audio is gitignored); only the finished video leaves the session. If YouTube shows a Content ID
  claim, Pietro disputes it with the track's Pixabay page and the track leaves the library. Masters: <slug>-music.mp4 is
  the one delivered file; the clean and score.py files stay in build/out/ as gate references.
- Sound effects and ambience: synthesised in `build/sfx.py`.
- Visuals: drawn in `build/sketch.py` and `build/youtube.py` (new today: number cards re-act on their key word), filmed
  in `build/cine.py` with `build/cine_1720.py` (new: seven shots on the 1720 street and study sets of `build/cine_lib.py`,
  the street dressed for Paris) and `cine_lib.document_shot`. Thumbnails: frames from our own filmed scenes on the
  spark-yellow ground. Fonts: Source Serif 4, IBM Plex Sans (SIL OFL).
- Disclosure: description ends with the music lines, the AI-narration line and the not-financial-advice line, and says
  the channel is not affiliated with any body named. Studio: Altered or synthetic content / AI use = Yes recommended
  (reason in `docs/production/quality-gates.md` section 6; the period scenes are clearly drawn, the narrator is
  synthetic); Made for kids = No.
- Approval: Pietro reviews the file before uploading.

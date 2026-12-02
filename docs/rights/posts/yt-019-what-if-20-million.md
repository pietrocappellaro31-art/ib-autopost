# yt-019-what-if-20-million (YouTube long-form #19, 2 Dec 2026)

- Platform: YouTube long-form (16:9), uploaded by hand by Pietro. Nothing posted or scheduled by Claude.
- Concept: the second "what if" film (Pietro's list, 27 Nov, item 2): what if you inherited $20 million tomorrow?
  Scale (almost 230 years of the 2025 median household income of $87,460), the US federal estate tax in 2026 (first
  $15M excluded; in our example, the whole estate to one heir, about $5M above the line at the 40% top rate = $2M, so
  about $18M received; an inheritance is not income under 26 USC 102, what it earns is; five states levy an
  inheritance tax), what $18M earns at an assumed 4% a year after inflation (range 2% to 6%, named on screen and in
  the narration as "our assumption, not a promise"), how long it lasts at three spending rates ($720K forever, $1M
  about 32 years, $2M about 11), the turn (a $5M house also costs the income it would have earned; a perpetuity's
  value is payment over rate), and three generations of splits (two children a generation, our example: $2.25M each,
  about $90K a year). Our reading, labelled: $20M is a rate, not a pile. No advice; no product, investment or return
  recommended; the description says it isn't tax advice and real estates differ.
- Script: ours. Every figure sourced in `build/youtube_ep019.py` (docstring: IRS "What's new: Estate and gift tax";
  26 USC 2001(c) on Cornell LII; 26 USC 102 on uscode.house.gov; Tax Foundation, 12 Oct 2026; US Census Bureau press
  release, 15 Sept 2026; Morningstar / Dow Jones, 10 Nov 2026), all opened in this run and linked in the description.
  Every calculation in `build/plans/ep019_checks.py` (tax $2,000,000 exactly; paths simulated year by year).
  "Shirtsleeves to shirtsleeves in three generations" is presented as an old saying, attributed to nobody.
- Real people, companies and places named as facts only: the IRS, the US Census Bureau, the US Treasury, the Tax
  Foundation, Pennsylvania and New Jersey. No logo, seal or likeness.
- Reconstructions: none of a real event. The streets, offices, kitchen and boardroom are our illustrations (badged
  "Our illustration"); nobody is a likeness; nobody speaks. Looks: office_2023, office_2023b, office_2023c, staff_2001,
  the 2001 directors and the street looks of 2021.
- Voice: EMMA, synthetic (Kokoro bf_emma, speed 0.97, Apache 2.0), the narrator Pietro chose for 27 Nov to 4 Dec. Not
  a real person, no cloning. The narrator does not claim to be a person.
- Music: from Pietro's library (the private artifact "IB Music Library"), mood reflective, two Pixabay tracks under the
  Pixabay Content License, class LICENSED_FOR_ALL_REQUIRED_PLATFORMS (`music_library.mixable(t, "youtube")` true):
  "Time" by SergePavkinMusic (sergepavkinmusic-time-151115, from 0:00, sha256 3fb5f5c9...6c01c8, checked) and "Real
  Estate Architecture" by Viacheslav Starostin (viacheslavstarostin-real-estate-construction-arc, from 0:03 of the
  track, one 2.5 s crossfade near 2:52, sha256 d8e1c982...2dce1, checked). Proof (library.json): "ledger: Pixabay
  Content License, Pietro confirmed source 27 Nov 2026". Credited in the description: "Music: Time by SergePavkinMusic
  (Pixabay)", "Music: Real Estate Architecture by Viacheslav Starostin (Pixabay)". Audio never committed
  (build/music_library/audio is gitignored); only the finished video leaves the session. If YouTube shows a Content
  ID claim, Pietro disputes it with the track's Pixabay page and the track leaves the library. Masters:
  <slug>-music.mp4 is the one delivered file; the clean and score.py files stay in build/out/ as gate references.
- Sound effects and ambience: synthesised in `build/sfx.py`.
- Visuals: drawn in `build/sketch.py` and `build/youtube.py` (new: a statement re-acts on its highlighted word),
  filmed in `build/cine.py` with `build/cine_20m.py` (new: six shots: the $20M billboard, the median-pay laptop, the
  estate-tax screen, the 2/4/6% laptop, the runway chart on one true axis, the family tree) on the sets of
  `build/cine_2021.py`, `build/cine_2023.py` and `build/cine_2001.py`. Thumbnails: frames from our own filmed scenes on
  the spark-yellow ground. Fonts: Source Serif 4, IBM Plex Sans (SIL OFL).
- Disclosure: description ends with the music lines, the AI-narration line and the not-financial-advice line, and says
  the channel is not affiliated with any body named. Studio: Altered or synthetic content / AI use = Yes recommended
  (reason in `docs/production/quality-gates.md` section 6); Made for kids = No.
- Approval: Pietro reviews the file before uploading.

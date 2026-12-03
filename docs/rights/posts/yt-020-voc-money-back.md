# yt-020-voc-money-back (YouTube long-form #20, 3 Dec 2026)

- Platform: YouTube long-form (16:9), uploaded by hand by Pietro. Nothing posted or scheduled by Claude.
- Concept: the documentary of the day (what-if films alternate with documentaries; #19 on 2 Dec was the what-if): the
  Dutch East India Company (VOC), 1602 to 1612. 1,143 people in Amsterdam bought in (1602); the charter promised to
  wind the company up after ten years and return the capital; shares were lines in the chamber's book, moved by the
  bookkeeper; the oldest known VOC share document (Pieter Harmensz, Enkhuizen, f150, paid 9 Sept 1606, dividends noted
  to 1650); the price at about 140% of face value in 1605 and about 80% in 1606; Le Maire's 1609 bear raid and the 1610
  ban on naked short selling; the first dividend (75%, 30 Aug 1610, could be taken in mace, mostly refused); 162.5% in
  1610 to 1612; July 1612, the States General let the company skip the liquidation and the capital stayed for good;
  the 1611 exchange on the Rokin; the account still not closed in 1622; today, a share is bought from another
  investor and has no date to be paid back. Our reading, labelled: the stock market was not designed; it grew out of
  a dropped promise. No advice.
- Script: ours. Every figure sourced in `build/youtube_ep020.py` (docstring: Gelderblom, de Jong and Jonker 2012 and
  2010 (ERIM working papers); Gelderblom and Jonker 2004 (abstract); Ekama 2018 (Leiden); Euronews, 13 Apr 2025;
  Westfries Archief; Beurs van Berlage; investor.gov; SEC), all opened in this run and linked in the description.
  Calculations in `build/plans/ep020_checks.py` (f1,400 / f800 / f1,625 on our f1,000 example; 162.5% of f6.4M =
  f10.4M, as the paper gives). Quotes on screen are word for word from the sources: the charter's article 10 (as
  quoted and translated by Euronews), "share trading gave investors a very convenient exit option" (Gelderblom, de
  Jong and Jonker 2010, p.27) and "In spite of initial promises, that account was still not closed in 1622" (Ekama,
  p.192).
- Real people and bodies named as facts only: Pieter Harmensz, Isaac Le Maire, Hendrick de Keyser, the States General,
  the VOC, the city of Amsterdam, the Westfries Archief, the historians cited. No portrait, logo or likeness.
- Reconstructions (badged "Reconstruction"): the Amsterdam streets, the notice boards, the study and the bookkeeper
  are our illustrations of the period (the boards are a device to show sourced numbers, not a claim that such boards
  stood in the street); nobody is a likeness; nobody speaks. The receipt on screen is our own drawing of a document like
  the Enkhuizen one, badged "Our illustration, not the document"; no image of the archive's document is used. The
  f3,000 book entry and the f1,000 share are our examples, labelled. The modern office is badged "Our illustration".
- Voice: EMMA, synthetic (Kokoro bf_emma, speed 0.97, Apache 2.0), the narrator Pietro chose for 27 Nov to 4 Dec. Not
  a real person, no cloning. The narrator does not claim to be a person.
- Music: from Pietro's library (the private artifact "IB Music Library"), mood story, two Pixabay tracks under the
  Pixabay Content License, class LICENSED_FOR_ALL_REQUIRED_PLATFORMS (`music_library.mixable(t, "youtube")` true):
  "Inspiring Minimal" by PenguinMusic (penguinmusic-inspiring-minimal-434823, sha256 a454cc9a...3bdf90, checked) and
  "Corporate" by Eliveta (eliveta-corporate-491206, sha256 afd687f9...eb5e, checked), one 2.5 s crossfade. Proof
  (library.json): note "Pixabay", rights LICENSED_FOR_ALL_REQUIRED_PLATFORMS, Pietro confirmed the source on 27 Nov
  2026. Credited in the description: "Music: Inspiring Minimal by PenguinMusic (Pixabay)", "Music: Corporate by Eliveta
  (Pixabay)". Audio never committed (build/music_library/audio is gitignored); only the finished video leaves the
  session. If YouTube shows a Content ID claim, Pietro disputes it with the track's Pixabay page and the track leaves
  the library. Masters: <slug>-music.mp4 is the one delivered file; the clean and score files stay in build/out/ as
  gate references.
- Sound effects and ambience: synthesised in `build/sfx.py`.
- Visuals: drawn in `build/sketch.py` and `build/youtube.py` (new: a quote card re-acts on its highlighted word, and a
  chapter card's drawing re-acts on the title's last word), filmed in `build/cine.py` with `build/cine_1602.py` (new:
  seven shots: the 1,143 notice board, the capital book, the receipt that turns over, the 140% to 80% board, the mace
  dividend, the 1612 charter board, the primary and secondary market screen) on the sets of `build/cine_lib.py`
  (street_1720 without the London dome) and `build/cine_2023.py`. Thumbnails: frames from our own filmed scenes on the
  spark-yellow ground. Fonts: Source Serif 4, IBM Plex Sans (SIL OFL).
- Disclosure: description ends with the music lines, the AI-narration line and the not-financial-advice line, and says
  the channel is not affiliated with any body named. Studio: Altered or synthetic content / AI use = Yes recommended
  (reason in `docs/production/quality-gates.md` section 6: a synthetic narrator and reconstructed historical scenes
  that a viewer could take for a depiction of real events); Made for kids = No.
- Approval: Pietro reviews the file before uploading.

# Reel standard from 2 Dec 2026: the launch film

Pietro, 1 Dec, sending a reference video (an Apple-style launch film: "Everything we make evolves ... Light. Money.
Computers ... Half your inbox took 50 years. The other half starts today."): "This!!! This is gonna be the standard -
you are gonna ask me at the start of each week for pictures or stuff that you may need - and then you will create one
reel a day with this standard. We can stop carousels to save credits in this trial period." Then: "This last one is
the standard, not the previous one" (an earlier reference, a kinetic-type Claude video, is NOT the model).
His answers the same evening: vertical 9:16, 45 to 60 s; small captions like the reference plus the big single words;
he sends this week's pictures now; try a calm male voice (samples sent: ONYX am_onyx, MICHAEL am_michael, FENRIR
am_fenrir, GEORGE bm_george; his pick goes in voice_clone and here).

This file wins over reel-film-standard.md wherever they differ (that one remains for the engine, checks, Trial Reels,
hidden counts and the YouTube Short copy).

## What the reference does (studied 1 Dec: 104 s, 16:9, about 40 shots)

1. **Big idea first.** One sentence about the world ("Everything we make evolves. It's not a choice.") on black.
2. **Montage of real things through time**, a new picture every 1 to 2 s, each carrying ONE huge white word in a clean
   bold sans ("Light", "Money", "Computers"): street lights, a phone in a hand, a record, old computers, a globe, a mail
   icon. Real photographs and footage, warm and tactile, against black.
3. **The turn**: the one thing that has NOT changed, said quietly ("Not one in 50 years made getting started any easier").
4. **The reveal**: the idea or answer, shown clean and bright (in the reference, a product logo and its interface on
   white with a soft glow).
5. **Proof in three quick beats** ("The doc, created. The time, found. The reply, drafted.").
6. **Close that echoes the opening** in a calm, grand place (a museum gallery: objects on pedestals, the new one last),
   then the name and one call to action.
7. Sound: a calm, deep, unhurried voice; music that builds to the reveal; silence or a single hit on the big words.
8. Small captions at the bottom of the frame (the reference uses a small yellow line).

## Our version (every Reel, one a day, 18:00 ET)

- **Format**: 1080 x 1920, 45 to 60 s, 30 fps. Black ground between pictures.
- **Story shape** (finance, for IB candidates): big idea (one line) -> montage of how something changed through time
  (5 to 8 pictures, 1 to 2 s each, one big word each) -> the turn (what never changed) -> the reveal (the finance
  idea, with one worked number, built clean on white or deep navy with a soft glow) -> proof in three short beats ->
  a close that echoes the opening (our museum: the objects of the montage on pedestals, the idea's object last) ->
  the follow ask (spoken and shown).
- **Pictures**: from Pietro's picture library (below), full bleed, slow push-in or drift on each (never static), cut
  on the voice. Where no picture fits, build the shot in our engine (the museum, the reveal, the interface cards).
- **Big words**: one per montage picture, white, bold sans (IBM Plex Sans 700 or the heaviest available), 150 to 220 px,
  centred, with a soft dark shadow; it lands on the spoken word.
- **Captions**: small, one line, bottom band (about y 1450 to 1530), the brand's mustard yellow #F2C35B, 38 to 44 px,
  word-timed, no box. This replaces "no subtitles" for Reels (Pietro, 1 Dec).
- **Voice**: Pietro's pick from the male samples (until he picks: EMMA, per the 27 Nov window). Calm, unhurried, short
  sentences, pauses before the turn and the reveal.
- **Music**: a track from Pietro's library (the IB Music Library, 28 Nov rule: in the Instagram file too, credited in the
  caption), chosen for a slow build to the reveal (cinematic, story or hopeful moods), at the 27 Nov level (about 3 dB
  under the voice). The YouTube Short copy uses the same mix.
- **Blur**: none on the shots. A soft glow behind the reveal is allowed (it is light, not a blurred background).
- **Numbers**: every figure worked in the docstring; dates of historical pictures checked; never invent.

## Pictures: the weekly request and the library

- At the start of each week Pietro is asked for the pictures (or clips) the week's Reels need: the week's topics, then
  a short list grouped by topic. He sends them in the chat.
- Allowed sources only: his own photos; free stock (Pexels, Unsplash, Pixabay; record the site or link);
  public-domain archives (Library of Congress, Wikimedia Commons public-domain items). Never screenshots of films,
  news sites, search results or other creators' videos. A picture with a recognisable private person is used only if
  it comes from a stock site with a model release or Pietro took it with consent.
- Storage: the private artifact "IB Picture Library" (like the music library): files plus pictures.json (file, what
  it shows, source, licence, orientation, tags, used dates). This repository is public: pictures never go in it.
  Daily runs read the library with read_file and save what they need under build/pictures/ (gitignored).
- Rights record per Reel lists every picture with its source.

## Cadence

One Reel a day (publish.py MAX_REELS_PER_EASTERN_DAY = 1, reel_queue.py refuses a second), 18:00 ET. Carousels paused
for the trial (posts.json "carousels_paused": the queued decks stay, publish.py skips them; Stories continue).

# Virality standard v4 + v5.2 (Pietro, 18 Dec 2026): the rule for every video

Pietro's "Mandatory Virality Override, v4.0" supersedes earlier production instructions where they conflict. The
Kinetic standard (`kinetic-standard.md`) and the studio renderer (`build/studio/`) are execution tools under it.
Priority order: **subject and concept > immediate curiosity > retention > payoff > shareability > visual storytelling >
execution > finishing.** Never trade a higher one for a lower one.

## Before any script: the concept gate (written in the episode's docstring)

Five distinct angles. For each, one line on each of the following:
- the stranger's reason to stop;
- what is surprising;
- the open question;
- the reward;
- what is different from existing videos;
- the share reason;
- "works without animation?"

Pick one. Then complete: **"A viewer will send this to ___ because ___."** Weak answers are not allowed: "it looks
good", "it's interesting", "it's well animated".

**Design for the stranger.** A typical viewer is a student who does not follow us. The first thought must be about the
subject, not about us.

## The attention timeline (before rendering)

Second by second, for each segment:
- what the viewer sees, learns and feels;
- what is still open;
- why they stay;
- the next reward.

Mark the likely drop-offs and redesign them. Any stretch of more than 2 s with no visual, narrative or emotional change
must justify itself.

## Duration

Find the shortest version that still lands. Before rendering, test whether the script survives a 10%, 20% and 30% cut.
Remove words and scenes; never speed the voice up. Target for an interview Reel: about 20 to 35 s.

## The video

- **Frame 0 is already compelling**, and something meaningful happens in the first second. No intro, no fade-in, no
  slowly appearing title.
- **A curiosity ladder:** curiosity, a partial answer, a new discovery, a deeper question, the payoff. Every promise is
  kept.
- **Visuals explain, never decorate.** Important subjects are large in the frame. The scale and composition change
  when that reveals something.
- **One unforgettable moment,** chosen before production. It should be an insight, not only an animation.
- **Human storytelling:** varied sentence length, specific words, no presentation template.
- **The close is ONE ask, integrated, then end** (about 1 to 2 s; the default is "Send this to a friend with a superday
  coming up."). No follow card, no button, no end screen, no second ask. *This replaces the 14 Dec two-line close.*

## Score (v4 §20): score what the viewer experiences, mark anything unassessed as unassessed

| Category | Points |
|---|---|
| Concept and relevance | 20 |
| Opening | 15 |
| Retention and efficiency | 20 |
| Payoff | 10 |
| Shareability | 15 |
| Visual originality and execution | 10 |
| Sound and narration | 5 |
| Technical | 5 |

**Non-compensatory gates (any one fails the video):**
- weak subject;
- an opening with no curiosity;
- padding;
- decorative visuals;
- it looks like a presentation;
- a weak payoff;
- no real share reason;
- a promotional ending;
- generic execution;
- a misleading claim;
- an open rights issue.

**Before handing over:**
1. Would a stranger want to watch it?
2. Would they feel rewarded at the end?
3. Would they have a reason to send it on?

A weak answer to any of these means the video goes back to the concept.

**Honesty:**
- Never invent viewer feedback or the performance of reference videos.
- A self-review is a self-review; say so.
- Real numbers (views, completion, shares per reach, follows) are judged at matching ages once a video is posted.


---

# v5.2 additions (Pietro, 18 Dec 2026, "Creative Originality, Authenticity & Editorial Precision")

v5.2 supersedes conflicting lines above. **Reuse the infrastructure, never the creative execution.**

## Before the script

1. **Repetition register** (`docs/production/repetition-register.md`): read the last five rows. For each of the
   following, the new video must differ from the previous three unless it is a deliberate series element (the
   "Superday in 40s" kicker, the brand colours and fonts, the one closing ask):
   - opening composition;
   - main visual metaphor;
   - hero objects;
   - scene sequence;
   - signature moment;
   - ending.
2. **Real-world first** (§16): try a documented case (a real deal, filing or company decision, verified at a primary
   source) before a hypothetical. Never attach a famous name only for attention.
3. **Format** (§19): pick the format that fits the subject from the list below. Do not force every topic into the
   chat → list → bridge → arrows → circles → lock sequence.
   - surprising real-world case;
   - rapid visual explanation;
   - editorial data visualisation;
   - minimalist kinetic typography;
   - interactive challenge;
   - short investigative explanation.
4. **Visual world and asset plan** (§4, §7): written in the episode docstring before building:
   - hero objects, environment, camera, light, graphic system and the signature sequence;
   - for each asset: its purpose, source, rights and how it is made.
   Authentic imagery comes from the IB Picture Library artifact (`b88aa1e8-c602-45cb-91dd-943a47c37985`;
   `pictures.json` records source and licence for every item), used through the Kinetic `footage` scene. Never use
   product marketing images, and never imagery that is not in the library or not cleared. Look at every clip first:
   reject anything that shows unrelated text, places or products (e.g. "signing_documents" shows a home-insurance form,
   so it is not an acquisition). If the ideal asset does not exist, design a meaningful alternative and say so.
5. **Subject recognition test** (§2): with all text and voice removed, would the pictures still belong to this subject?
   If not, rethink.

## The cut

- **First reward by 3 to 5 s** (§13): question, then partial answer, then deeper discovery, then explanation, then the
  memorable payoff.
- **One dominant typographic message per composition** (§17); type only on the discoveries; nothing stays after its
  purpose.
- **Fact vs illustration** (§15): real figures labelled with their source; the switch to an example is said and
  shown ("our example").
- **Ending** (§18): at most about 3 s from the last insight to the end, including the ask.
- **Compulsory shorter edit** (§12): render a version 20 to 35% shorter; compare opening, time to first reward,
  comprehension, pacing and likely retention; keep the one with more value per second.
- **Second-by-second value audit** (§11) on the rendered file.

## Review and evidence

- **Independent review** (§24): a separate session that did not make the video. In the daily run, a fresh subagent
  receives ONLY the rendered contact sheets, the transcript and the timeline. It returns timestamps, weaknesses and fixes,
  and a score in both systems. If that is not possible, say "self-review".
- **Two scores** (§26): viral creative (table above) and professional production:

  | Category | Points |
  |---|---|
  | Art direction | 15 |
  | Composition and cinematography | 15 |
  | Motion | 15 |
  | Transitions and rhythm | 10 |
  | Typography | 10 |
  | Colour, light and materials | 10 |
  | Sound | 10 |
  | Authenticity | 10 |
  | Technical | 5 |

  Mark anything unassessed; disclose any normalisation.
- **Below 90:** fix the three highest-impact weaknesses before anything cosmetic (§28).
- **Creative Compliance Report** (§25): `docs/daily/compliance/<slug>.md`, the 16 points, with evidence from the actual
  files.
- **Automatic rejections** (§27), in addition to v4:
  - looks like a previous video with different text;
  - generic imagery;
  - authentic imagery not considered;
  - an unchanged opening composition;
  - a delayed payoff;
  - a long ending;
  - fact and example blurred;
  - poor sync;
  - no shorter edit;
  - a slideshow;
  - nothing memorable.

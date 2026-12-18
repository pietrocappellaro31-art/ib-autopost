# Studio-standard example: "A $100 loss. Zero cash." (18 Dec 2026)

Made to Pietro's Master System Prompt (studio standard v1.0), with the Kinetic engine (`kinetic-1.4`).
Episode `build/kinetic/ex_20261218_goodwill.py`. Example only: not queued, not posted.

## 1. Pre-production

- **Viewer:** students preparing for IB / PE interviews. They know the three statements, not why this case is different.
- **What surprises them:** a $100 loss with no cash impact at all.
- **Why stop / stay / share:** the contradiction is on screen at frame 0; the answer arrives in stages; the last line
  is a sentence a candidate can repeat in a superday, so it is worth sending to a friend with one coming up.
- **Thesis:** *the cash was spent when the company overpaid for the deal; the write-down only admits it.*
- **Hooks considered:** (a) "Your interviewer says goodwill is impaired by $100. Most people get cash wrong."
  (b) "A $100 loss that costs nothing." (c) Picked: hero frame "NET INCOME -$100 / CHANGE IN CASH $0" with the narration
  giving the cause, "Goodwill gets written down by $100. So why doesn't cash move?" (visual and voice complement,
  no repetition; no "did you know").
- **Accuracy:** numbers are illustrative and checked in `check()`. The tax treatment is stated as an assumption on
  screen ("Assume the write-down isn't tax-deductible"), never as a fact.

## 2. Storyboard (40.3 s)

| Time | Beat | Visual | Sound | Intended response |
|---|---|---|---|---|
| 0.0 | Hook | Hero frame, complete at frame 0: -$100 / $0; teal underline on each value as it is spoken | boom, ticks | "That can't be right" |
| 4.8 | Context | Interviewer chat, typing dots, our reply | dings, sent | "I'd be asked this" |
| 9.5 | Income statement | Roll list: impairment, tax saving $0, net income -$100 | pen ticks | First reward: the loss is real |
| 16.7 | Held beat | 0.55 s of stillness before the turn | music alone | Anticipation |
| 17.2 | The turn | Cash bridge: -$100, add back +$100, lands on $0 | ticks, ding | "So that's why" |
| 23.3 | Balance sheet | Two circles, both -$100 | swell | Both sides move together |
| 29.4 | Payoff | Balance lock on "admits" | lock click | The line worth repeating |
| 33.5 | Close | Share ask, then follow ask; card tap lands on "Follow" | outro sequence | Share, follow |

## 3. Production notes

- **Engine upgrade (kept for daily use):** `hero` scene (one to three huge numbers with letter-spaced labels,
  80 ms stagger, finished at frame 0 when first), and `pause_before` on a beat (held silence up to 0.8 s before a turn).
  RENDER_VERSION `kinetic-1.4`.
- **Music:** "Suspense Cinematic" by Leberch (Pixabay; licensed for all our platforms), slow and curious, not used in
  the last 3 days. Credit: "Music: Suspense Cinematic by Leberch (Pixabay)".

## 4. QA report

Automated checks (all pass): 1080x1920, 30 fps, H.264 + AAC 48 kHz; -14.0 LUFS, true peak -1.4 dBTP; no gap over
1.2 s; 3,195 word boxes inside the safe zone; .srt 81 words = 81 spoken; recogniser WER 0.000; locked voice HEART;
closing line +0.4 dB against the rest; no clipped samples.

Review passes done: first frame (looked at: the proposition is readable with no motion), silent viewing (stills:
the story reads from the numbers alone), audio-only (full transcript of the final file matches the script word for
word; levels measured), mobile readability (contact sheet at phone size), editorial (numbers checked by script),
rights (Pixabay track, our fonts and drawings). Not possible here: listening by ear and watching in real time;
the judgement of the music's feel and the motion's smoothness is from stills and measurements only.

| Area | Max | Score | Evidence |
|---|---|---|---|
| Hook | 15 | 14 | Contradiction at frame 0, specific, fulfilled by the end |
| Storytelling | 15 | 13 | Clear question, staged rewards, a quotable payoff; the chat beat adds context but little information |
| Pacing | 15 | 12 | One deliberate held beat; otherwise every beat is a similar 5 to 7 s length |
| Art direction | 10 | 8 | Coherent palette and type; the dark field looks alike from Reel to Reel |
| Motion and transitions | 10 | 8 | Eased, staged, continuity; the lock ending is the same every day |
| Typography and composition | 10 | 9 | Hero frame strong; chat text raised from 36 to 42 px after review |
| Sound and narration | 10 | 7 | Clean mix, ducking, one sound per event; synthetic voice, cuts not placed on musical accents |
| Authenticity | 10 | 9 | Custom graphics, no AI imagery; AI voice disclosed in the caption |
| Technical | 5 | 5 | All specs; delivery encode raised to 12 Mbps (11.3 Mbps measured) after review |
| **Total** | **100** | **85** | Below the 90 target (first pass 83; two fixes made before delivery) |

Fixed before delivery: chat text 36 -> 42 px; delivery encode CRF 18 (~1.5 Mbps) -> 12 Mbps.
What still stands between this and 90: (1) vary beat length more (short 1 to 2 s hits between explanations);
(2) a different signature ending per topic family, not the lock every day; (3) cut scene changes on the track's
downbeats; (4) a less uniform dark field from Reel to Reel.

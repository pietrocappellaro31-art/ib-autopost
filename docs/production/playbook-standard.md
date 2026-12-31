# Playbook Reels: the trial format (29 Dec 2026)

Pietro sent two example Reels (Ex1, Ex2) for the trial Reels: "The trials reels will have this as example. For finance
and for our niche and content." We borrow the format, never the characters, drawings, wording, audio or handle.
From stills of the examples (their sound was not heard), and what we do with each trait:

| Trait of the examples | Ours |
|---|---|
| 44 to 51 s; opens mid-action on "If I wanted to ..." | about 40 s; first person, "If I wanted to <finance move>, I'd <the surprising way>" |
| A lit red figure confesses a tactic to "you" | the Dealmaker: brand red, suit and tie; "you" is the founder in an apron |
| Dark, near-monochrome world, one accent | ink and greys, brand red, teal only for the viewer's win |
| A new picture every 2 to 3 s, almost no hard cuts: the camera travels between sets | ten sets on one line, 0.34 s pans with motion blur |
| Captions light up word by word, key words red | same, at y 1476, up to 4 words |
| A meter that moves with the story | one number model drives the meter and every label |
| Ends by telling the viewer how to spot it, then one follow ask | the question to ask in an interview or a deal, then one follow ask |

**3D since 31 Dec (Pietro): the same functions now make solid clay figures and props, `docs/production/3d-standard.md`. Look at stills of
every set for things hidden behind a figure, and fix them with `with solid(c, z, depth):` or `person(..., z=)`. Reference: ep_leaseback.**

Rules: every trick is a real, legal finance mechanism, explained correctly, with its worked numbers in the episode
docstring and "Simplified example" on screen. The caption names the risk. The narrator never claims a real past.

Build: `python3 build/playbook/render.py ep_<name>` (`--stills 1,5,9` first, and look at them). Engine:
`build/playbook/engine.py`; reference episode: `build/playbook/ep_lbo.py`. It writes the MP4, the cover, and the
report `reel_queue.py` checks. Queue: `python3 build/reel_queue.py <slug> --slot D --trial --format playbook --cover ...`.

Posting: one Trial Reel a day, slot D, 15:30 ET (21:30 in Rome), beside the two main Reels and counted apart from them.
If Instagram refuses the trial settings, the Reel is held, never posted as a normal one.

Quality bar (Pietro, 30 Dec: "one daily will be built and posted. At this level."): playbook-lbo. Before queueing, put
the new episode's 2 fps contact sheet beside one of playbook-lbo (render it from ep_lbo.py). It must match it on: about
ten different drawn sets, characters acting in every one, props that carry the numbers, a signature moment, pans with no
dead time, clean text. If it looks simpler or emptier, improve it before it is queued.

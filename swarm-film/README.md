# The Noticeboard on the Wall

A narrated paper-collage film about how a crowd of AI agents should talk to one another. It retells Letta's
["Studying Swarm Architectures"](https://www.letta.com/blog/studying-swarm-architectures/) (29 December 2026) as a story.
Vertical, 1080 × 1920, captioned, over a quiet lo-fi instrumental made for the film.

| Cut | Length | |
|---|---|---|
| **The full lesson** | 14:12 | [Watch](the-noticeboard-on-the-wall-full-lesson.mp4) · [script](the-noticeboard-on-the-wall-full-lesson.srt) |
| The short story | 5:38 | [Watch](the-noticeboard-on-the-wall.mp4) · [script](the-noticeboard-on-the-wall.srt) |

The full lesson has seven parts: why bring a crowd, three ways to talk, the engine test, why talking helped, the memory test, what it costs, and what to do with it.

## The domain

| Concept | On the table | Meaning |
|---|---|---|
| **Worker** | A typewriter | One AI agent |
| **Lead** | A typewriter in a bowler hat | The agent that hands out the work |
| **Desk** | A kraft sheet that fills up | Context: how much an agent can hold in mind |
| **Find** | A green slip | Something one worker has learnt |
| **Route** | Pink rooms, a yellow recipe, a blue noticeboard | The way a find is allowed to travel. This is the only thing the story varies |

These live in [`film/world.js`](film/world.js), and the scenes are written in those words: the short story in [`film/scenes.js`](film/scenes.js), and the full lesson in [`film/long.js`](film/long.js), which borrows the short story's scenes and adds its own. Paper, scissors, camera, band and narrator come from
[`paper-studio`](../paper-studio). A scene takes its beats from the narrator's own recordings, so the picture cannot drift from the voice.

| In the film | Letta's name for it |
|---|---|
| Separate rooms | Metaharness |
| The recipe | Dynamic Workflows |
| The noticeboard | Message Board |

## Where the numbers come from

**No tool here could open the article's page.** It answers automated readers with a "verify you are human" screen, and we did not try to get round it. What was read instead:

- **Six screenshots of the page**, taken by hand: the title picture, the three designs with their diagrams, the harness table, and the engine test's cost-against-score chart. The film's versions of those diagrams follow them.
- **A search engine's excerpts of the page.** Every number taken from these was found twice, by different searches or in a separate transcription.
- **Letta's own manual**, the read-me of the memory benchmark, and the documentation of SwarmChat, the noticeboard Letta tested.

Not seen: the footnotes, the memory test's cost chart, the interactive "swarm execution traces", and how many workers each swarm had. All figures are in [`evidence/letta.json`](evidence/letta.json).

| On screen | Status |
|---|---|
| +12.6%, +32.8%, +42.3% engine speedup, same AI | Letta. "3.4 ×" compares the gains, not the speeds |
| 30, 26, 14 and 25 jobs passed out of 45 | Letta |
| Replies after 37 and 9 seconds, a fix after 36 | Letta's own examples, picked to illustrate |
| Small AI 6.8% → 11.3%, leading AI 13.7% → 33.6% | Letta's text. Its chart gives 35.0% for the last one. The one-agent-against-a-swarm scenes use the text. The nine-run chart and the average use 35.0%. The full lesson points out the difference on screen |
| Averages: 12, 29, 35% and 30, 53, 59% | Our arithmetic from Letta's results |
| "More than doubled", one agent against five | Letta's [earlier post](https://www.letta.com/blog/swarm-harness/), a different set-up |
| The nine engine speeds, and what each run cost | Letta's charts. The dollars were measured off the points of the cost chart, to about $10 |
| 19, 12, 9 · 27, 14, 30 · 28, 25, 26 memory jobs out of 45 | Letta |
| $32 and $65 for Gemini's memory runs | Letta |
| "$20 a point" and "$70 a point" | Our arithmetic from Letta's cost chart |
| The three-line recipe, and the pattern of small networks | Letta's page, redrawn. The networks in the film are decorative |
| "A pile of records splits cleanly" | Our guess, stamped as such |
| "First, try one good worker", and what a good note says | Our advice, not Letta's |
| "One good agent kept up, or won" | University of Cambridge and Google Cloud AI Research, [arXiv 2612.28759](https://arxiv.org/abs/2612.28759), on Claude Sonnet 5 and Gemini 3.8 Flash. The authors say it is not a broad case against teams |
| "Most of those jobs took minutes" | The same paper's table of run times: medians from about 2 to 95 minutes, most of them under 30 |
| The lead's queue, and 8 × 7 = 56 | Our own sums, stamped as such |
| The 4, 8 and 14 curves | Our own toy model (`evidence/toy.py`). That finds help later finds is an assumption in it, not a result |
| The timeline with pink threads | Our sketch. Letta's article has an interactive trace, which we could not see |
| "How work is organised often matters more" | Salesforce AI Research, [arXiv 2612.31265](https://arxiv.org/abs/2612.31265). Their swarms had no lead, so it does not test Letta's claim directly |
| "A few runs of each" | One second-hand source says three. The article's own wording was not found |

## Rebuild

Needs the same tools as the [Ising film](../ising-film/README.md#rebuild). `$W` is any working folder, with the fonts in `$W/fonts`.

```sh
export FILM=$PWD/film STUDIO=$PWD/../paper-studio
python props/render_props.py $W/props && python props/cut.py $W/props $W/cut          # create both folders first
python evidence/toy.py $W/toy.json && python evidence/evidence.py $W/takes $W/toy.json $W/evidence.json
node $STUDIO/shoot.js $W $W cues && python $STUDIO/narrate.py record $W/cues.json $W/cori.onnx $W/takes
python evidence/evidence.py $W/takes $W/toy.json $W/evidence.json && node $STUDIO/shoot.js $W $W cues      # again, now timed to the real voice
python $STUDIO/lofi.py $W/cues.json $W/lofi.wav 9 && python $STUDIO/narrate.py mix $W/cues.json $W/lofi.wav $W/takes $W/narrated.wav
for w in 0 1 2 3; do node $STUDIO/shoot.js $W $W/frames film $w 4 & done; wait
ffmpeg -framerate 12 -i $W/frames/f%05d.jpg -i $W/narrated.wav -r 24 -c:v libx264 -crf 24 -pix_fmt yuv420p -af loudnorm=I=-16:TP=-1.5 -c:a aac out.mp4
```

That makes the short story. For the full lesson, set `CUT=long` first, use a separate working folder, and encode at `-crf 27` to stay under GitHub's 100 MB limit. The two can share `takes`, since a line is recorded only once.

Collage style inspired by [Artful Being's film on Boolean logic](https://www.instagram.com/reel/Dhk6RnTjkUx/).

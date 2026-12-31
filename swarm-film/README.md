# The Noticeboard on the Wall

A narrated paper-collage film about how a crowd of AI agents should talk to one another. It retells Letta's
["Studying Swarm Architectures"](https://www.letta.com/blog/studying-swarm-architectures/) (29 December 2026) as a story.
5:38, vertical, 1080 × 1920, captioned, over a quiet lo-fi instrumental made for the film.

[**Watch**](the-noticeboard-on-the-wall.mp4) · [script](the-noticeboard-on-the-wall.srt)

## The domain

| Concept | On the table | Meaning |
|---|---|---|
| **Worker** | A typewriter | One AI agent |
| **Lead** | A typewriter in a bowler hat | The agent that hands out the work |
| **Desk** | A kraft sheet that fills up | Context: how much an agent can hold in mind |
| **Find** | A green slip | Something one worker has learnt |
| **Route** | Pink rooms, a yellow recipe, a blue noticeboard | The way a find is allowed to travel. This is the only thing the story varies |

These live in [`film/world.js`](film/world.js), and the scenes in [`film/scenes.js`](film/scenes.js) are written in those words. Paper, scissors, camera, band and narrator come from
[`paper-studio`](../paper-studio). A scene takes its beats from the narrator's own recordings, so the picture cannot drift from the voice.

| In the film | Letta's name for it |
|---|---|
| Separate rooms | Metaharness |
| The recipe | Dynamic Workflows |
| The noticeboard | Message Board |

## Where the numbers come from

**The article itself was not read directly.** The page answers automated readers with a "verify you are human" screen, and we did not try to get round it. Its contents were pieced
together from a search engine's excerpts of it. Every number on screen was found twice, by different searches or in a separate transcription. All are in [`evidence/letta.json`](evidence/letta.json).

| On screen | Status |
|---|---|
| +12.6%, +32.8%, +42.3% engine speedup, same AI | Letta. "3.4 ×" compares the gains, not the speeds |
| 30, 26, 14 and 25 jobs passed out of 45 | Letta |
| Replies after 37 and 9 seconds, a fix after 36 | Letta's own examples, picked to illustrate |
| Small AI 6.8% → 11.3%, leading AI 13.7% → 33.6% | Letta's text. Its chart gives 35.0% for the last one. The film shows only 33.6%, and the chart's figure is used only in the average |
| Averages: 12, 29, 35% and 30, 53, 59% | Our arithmetic from Letta's results |
| "More than doubled", one agent against five | Letta's [earlier post](https://www.letta.com/blog/swarm-harness/), a different set-up |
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

Collage style inspired by [Artful Being's film on Boolean logic](https://www.instagram.com/reel/Dhk6RnTjkUx/).

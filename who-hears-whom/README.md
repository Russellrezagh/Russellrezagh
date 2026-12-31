# Who Can Hear Whom?

A 16-minute narrated animation, in the manner of 3Blue1Brown, that teaches the ideas in Letta's article [Studying Swarm Architectures](https://www.letta.com/blog/studying-swarm-architectures/). 1920 × 1080, 60 frames a second, with chapters.

[**Watch**](who-can-hear-whom.mp4) · [captions](who-can-hear-whom.srt)

It covers the same ground as the paper film, [The Noticeboard on the Wall](../swarm-film), and takes in the short film [Two Kinds of Depends](../two-dependencies). The difference is that here the ideas are worked out on screen, by simulation or by formula.

## The one idea

Draw a grid. Each row is somebody speaking, and each column is somebody listening. A lit square means that this one can hear that one.

- Each way of running a team is a **pattern** in the grid.
- Each dark square is **time spent not knowing**.
- Each lit square is something that somebody has to read, so it is also a **cost**.

## The domain

| Concept | On screen | In the code |
|---|---|---|
| **Person**, **Crew** | A lead and workers, joined by wires | `Person`, `Crew`, `Traffic` |
| **Grid** | Rows speak, columns listen | `Grid`, `star`, `full` |
| **Desk** | A strip with an end: the context | `Strip`, `urn` |
| **Idea** | A place on a landscape. Height is how good it is | `Land`, `Climber` |
| **News** | A yellow dot. The road walked after somebody knew is red | `Roads` |
| **Time** | A line you can zoom into, from six hours to seconds | `Clockline` |
| **Step**, **Plan**, **Tree**, **Board** | From the short film | [`../two-dependencies/world.py`](../two-dependencies/world.py) |

[`crowd.py`](crowd.py) holds these words. [`one.py`](one.py), [`two.py`](two.py) and [`three.py`](three.py) are the acts, and [`order.txt`](order.txt) is their order.

## What is real, and what is ours

| On screen | Where it comes from |
|---|---|
| Engine speeds, passes out of 45, 170 requests, 800 records, six hours, eight chips | Letta. See [`letta.json`](../swarm-film/evidence/letta.json) and how it was read in the [paper film's README](../swarm-film/README.md) |
| 37, 9 and 36 seconds | Letta. The moments in the six hours are ours |
| Dollars for each engine run | Measured off Letta's chart, to about $10. "$20 a point" and "$70 a point" are our arithmetic |
| One good agent kept up, or won | University of Cambridge and Google Cloud AI Research, [arXiv 2612.28759](https://arxiv.org/abs/2612.28759) |
| The next idea copies what is on the desk | A Pólya urn: ours, to show the pull of old attempts |
| The landscape, the closed roads, the race, and the slow website | Ours, to show the mechanism. Not measurements |
| The queue | Ours. A report takes 1 minute to read, and each worker sends one every 8. The curve is the mean wait for random arrivals with a fixed reading time, `ρ / (2(1 − ρ))` minutes |
| About 4 finds, or about 15 | Ours. A worker makes a find with chance 2% + 2% for each find it already knows. The averages are `4(1.02³⁶ − 1) = 4.2` and `(1 + 4 × 0.02)³⁶ − 1 = 15.0`. 40,000 simulated runs gave 4.1 and 14.9. The paper film capped the chance at 50%, and so said fourteen |

How many workers each of Letta's swarms had was not found, so the four and eight workers drawn here are only a picture.

## Rebuild

Needs Manim Community, LaTeX, and the narrator and band from [`paper-studio`](../paper-studio). `$WORK` is any working folder.

1. Record the lines of `script.json`, and those of `../two-dependencies/script.json`, with `narrate.py record` into `$WORK/takes`.
2. Set `SCRIPT=$PWD/script.json` and `SHARED='#6FDC8C'`, then render each act in `order.txt` with `manim render -qh --fps 60 --media_dir $WORK/media FILE ACT`. `film` is `../two-dependencies/film.py`. The acts are independent, so they can run side by side.
3. `python join.py $WORK $WORK/media who-can-hear-whom.srt` writes the cue sheet, captions, and chapters.
4. Run `lofi.py` (seed 31) and `narrate.py mix`, then join the acts in `list.txt` with the sound.

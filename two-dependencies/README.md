# Two Kinds of Depends

A 2:48 narrated animation, in the manner of 3Blue1Brown, about when a plan can be written down in advance. 1920 × 1080, 60 frames a second.

[**Watch**](two-kinds-of-depends.mp4) · [captions](two-kinds-of-depends.srt)

"The next step depends on the one before" can mean two things:

| | In symbols | Can you write the plan first? | So use |
|---|---|---|---|
| The next step needs the last **result** | `r2 = f(r1)`, with `f` fixed | Yes | A recipe |
| The last result decides what the next step **is** | `f = g(r1)` | No | One good worker, or a noticeboard if several search at once and their finds affect each other |

It follows [The Noticeboard on the Wall](../swarm-film), which explains the recipe and the noticeboard.

## The domain

| Concept | On screen | Colour |
|---|---|---|
| **Step** | A machine: one thing in, one job, one thing out | Blue when it is fixed, red when a result chooses it |
| **Result** | A glowing dot | Yellow |
| **Plan** | Machines in a row | |
| **Tree** | Every plan that could happen. With three possible results a step, five steps have 3⁵ = 243 endings | |
| **Board** | A noticeboard at the centre of the tree | Teal |

These live in [`world.py`](world.py), and the eight acts in [`film.py`](film.py) are written in those words. An act takes its timing from the narrator's recordings of [`script.json`](script.json).
The flats, their prices and their scores are random numbers, there to show that the results change and the machines do not. The dead third of the tree is an illustration, not a measurement.

## Rebuild

Needs Manim Community, LaTeX, and the narrator and band from [`paper-studio`](../paper-studio). `$WORK` is any working folder.

1. Record the lines of `script.json` with `narrate.py record` into `$WORK/takes`.
2. `manim render -qh --fps 60 film.py A_Hook B_Step C_Flat D_Leak E_Tree F_Board G_Rule H_Book`. Each act also writes when its lines were spoken to `$WORK/acts`.
3. Join the acts, add up the times into one cue sheet, then run `lofi.py` (seed 23) and `narrate.py mix`.

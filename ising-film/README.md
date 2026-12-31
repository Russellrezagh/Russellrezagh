# 100 Years of Yes/No

A cut-paper film about the 3D Ising model, and a December 2026 preprint that claims to have solved it
([arXiv 2612.31314](https://arxiv.org/abs/2612.31314)). Vertical, 1080 × 1920, narrated and captioned, over a quiet lo-fi instrumental made for the film.
The collage style is inspired by Artful Being's film on Boolean logic for BBC Ideas and the Royal Society. Every image here is original.
The narrator is a synthetic voice: [Piper](https://huggingface.co/rhasspy/piper-voices) "Cori", British English, trained on public-domain LibriVox recordings.

| Cut | Length | What it does |
|---|---|---|
| [**Long**](100-years-of-yes-no-long.mp4) ([script](100-years-of-yes-no-long.srt)) | 6:14 | Works through the maths: the price of a quarrel, why shape matters, the circle proved with Pythagoras, and where the paper's whole numbers come from |
| [**Short**](100-years-of-yes-no.mp4) ([script](100-years-of-yes-no.srt)) | 2:37 | The story and the claim |

## The domain

Everything a film needs whatever its subject (paper, scissors, camera, band, narrator) lives in [`paper-studio`](../paper-studio). This folder holds only what is about the Ising model.

| Concept | Meaning | Lives in |
|---|---|---|
| **Evidence** | Computed numbers. A scene may show no simulation, zero or integer that isn't in here | `evidence/` |
| **Prop** | An object modelled, lit and photographed in black and white | `props/render_props.py` |
| **Material** | `Paper`, `Cutout`, `Clipping`, `Formula`, `Ink`, `Strip`, `StampMark`, `Caption` | `paper-studio/scissors.py`, `paper-studio/materials.js` |
| **Gesture** | `paste`, `slide`, `boil`: how a hand moves a material, at 12 frames a second | `paper-studio/materials.js` |
| **Scene** | Captions, plus what the hand does on each beat | `film/scenes.js`, `film/long.js` |
| **Cut** | A running order of scenes. The long cut borrows nine scenes from the short one | `SHORT`, `LONG` |
| **Take** | One reading of one line. Several are recorded, and a speech recogniser keeps the clearest. Filed by its text, so both cuts share a line's reading | `paper-studio/narrate.py` |
| **Hold** | A pause in the picture that lets the narrator finish a line without rushing | `holds` in `film/scenes.js` |
| **Cue** | A sound event emitted by a gesture, so picture and foley cannot drift apart | `paper-studio/shoot.js … cues` → `paper-studio/lofi.py` |
| **Hush** | A moment where the band holds its breath, asked for by a scene | `hush` in the scenes → `paper-studio/lofi.py` |

## What is checked, and what is only claimed

| On screen | Status |
|---|---|
| Tiles losing and regaining agreement | Real Monte Carlo run of a 48³ cube (110,592 spins), one slice shown |
| 27 zeros on the circle | Exact enumeration of all 2²⁷ states of a 3×3×3 cube |
| 1 1 1 / 3 6 9 8 7 / 10 30 60 85 105 84 64 | Recounted independently by `evidence/pal_check.py`; matches the paper's eq. A.21 |
| 4.51151873 against 4.51152326 | Quoted from the paper (order-34 extrapolation) and from Ferrenberg, Xu and Landau (2018). The gap is one part in a million, but still about 45 times the Monte Carlo error bar |
| Lean 4 verification | The authors' statement. Not audited here |
| "Solved" | The authors' claim. Not peer reviewed as of 30 December 2026 |

Only in the long cut:

| On screen | Status |
|---|---|
| Seven rows of whole numbers | Counted from scratch by `evidence/evidence_long.py`, from every connected cluster of up to seven magnets. Rows 1 to 3 match the paper. All seven together reproduce the textbook susceptibility series 1, 6, 30, 150, 726, 3510, 16710, 79494 and the zero-field loop counts 3 and 22 |
| Rows as averages of the zeros' shadows | The paper's eq. B.1. Rows 1 and 2 checked on our own 27 zeros to 60 digits (`evidence/shadows.py`). Row 3 needs a cube wider than ours, and duly fails there |
| "The answer" falling towards 0.778 | Partial sums of the paper's series at the critical temperature, against our own simulation of a 32³ cube |
| Error² ≤ 1/rows, "it always gets there" | The authors' theorem. Our seven rows obey it. The proof is not audited here |
| Two magnets on a circle | Exact: 1 + 2qt + t² = 0 gives t = −q ± i√(1 − q²) |
| Small crowd bends, big crowd snaps | 27 magnets, exact. 32,768 magnets, simulated. Both at T = 3.6. A finite crowd never truly snaps; the jump is only sharp in the endless limit |
| 24-step knot | Found by `evidence/knot.py`, which tightens a loose trefoil. That nothing shorter exists is Diao's theorem (1993) |
| Standing back from the crowd | A 192³ cube at the critical temperature, blocked by majority vote |
| Fading curve, power 0.326 | Dots are our 48³ simulation. The line is Talapov and Blöte's 1996 fit. The power is theirs: over the range we simulated, a straight-line fit to our dots gives 0.29, because the pure power only shows very close to the critical point |

## Rebuild

Needs Python 3.13 (`bpy numpy scipy numba mpmath sympy scikit-image pillow piper-tts faster-whisper`), the `en_GB-cori-high` voice and its `.json`, Node with Playwright, ffmpeg, and the `@fontsource`
packages named in `../paper-studio/stage.html` installed under `$W/fonts`. `$W` is any working folder.

```sh
python evidence/ising_dos.py $W/dos3.npy && python evidence/evidence.py $W/dos3.npy $W/evidence.json && python evidence/pal_check.py
# the long cut's evidence (all but merge can run side by side). For the long cut, also set CUT=long on every shoot.js call
for s in rows pressure fade pull zoom merge; do python evidence/evidence_long.py $s $W/dos3.npy $W/evidence.json; done
python evidence/shadows.py $W/dos3.npy $W/evidence.json && python evidence/knot.py $W/evidence.json
EVIDENCE=$W/evidence.json python props/render_props.py $W/props && python props/cut.py $W/props $W/cut          # create both folders first
export FILM=$PWD/film STUDIO=$PWD/../paper-studio
node $STUDIO/shoot.js $W $W cues && python $STUDIO/lofi.py $W/cues.json $W/score.wav
python $STUDIO/narrate.py record $W/cues.json $W/cori.onnx $W/takes && python $STUDIO/narrate.py mix $W/cues.json $W/score.wav $W/takes $W/narrated.wav
for w in 0 1 2 3; do node $STUDIO/shoot.js $W $W/frames film $w 4 & done; wait
ffmpeg -framerate 12 -i $W/frames/f%05d.jpg -i $W/narrated.wav -r 24 -c:v libx264 -crf 23 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.2 -c:a aac out.mp4
```

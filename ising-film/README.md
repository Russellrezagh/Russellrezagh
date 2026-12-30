# 100 Years of Yes/No

A two-and-a-half-minute cut-paper film about the 3D Ising model, and a December 2026 preprint that claims to have solved it
([arXiv 2612.31314](https://arxiv.org/abs/2612.31314)). Vertical, 1080 × 1920, narrated and captioned, with music and foley.
The collage style is inspired by Artful Being's film on Boolean logic for BBC Ideas and the Royal Society. Every image here is original.
The narrator is a synthetic voice: [Piper](https://huggingface.co/rhasspy/piper-voices) "Cori", British English, trained on public-domain LibriVox recordings.

**Watch:** [`100-years-of-yes-no.mp4`](100-years-of-yes-no.mp4) · **Script with timings:** [`100-years-of-yes-no.srt`](100-years-of-yes-no.srt)

## The domain

| Concept | Meaning | Lives in |
|---|---|---|
| **Evidence** | Computed numbers. A scene may show no simulation, zero or integer that isn't in here | `evidence/` |
| **Prop** | An object modelled, lit and photographed in black and white | `props/render_props.py` |
| **Material** | `Paper`, `Cutout`, `Clipping`, `Ink`, `Strip`, `StampMark`, `Caption` | `props/cut.py`, `film/materials.js` |
| **Gesture** | `paste`, `slide`, `boil`: how a hand moves a material, at 12 frames a second | `film/materials.js` |
| **Scene** | Captions, plus what the hand does on each beat | `film/scenes.js` |
| **Take** | One reading of one line. Several are recorded, and a speech recogniser keeps the clearest | `sound/narrate.py` |
| **Hold** | A pause in the picture that lets the narrator finish a line without rushing | `holds` in `film/scenes.js` |
| **Cue** | A sound event emitted by a gesture, so picture and foley cannot drift apart | `film/shoot.js … cues` → `sound/score.py` |

## What is checked, and what is only claimed

| On screen | Status |
|---|---|
| Tiles losing and regaining agreement | Real Monte Carlo run of a 48³ cube (110,592 spins), one slice shown |
| 27 zeros on the circle | Exact enumeration of all 2²⁷ states of a 3×3×3 cube |
| 1 1 1 / 3 6 9 8 7 / 10 30 60 85 105 84 64 | Recounted independently by `evidence/pal_check.py`; matches the paper's eq. A.21 |
| 4.51151873 against 4.51152326 | Quoted from the paper (order-34 extrapolation) and from Ferrenberg, Xu and Landau (2018). The gap is one part in a million, but still about 45 times the Monte Carlo error bar |
| Lean 4 verification | The authors' statement. Not audited here |
| "Solved" | The authors' claim. Not peer reviewed as of 30 December 2026 |

## Rebuild

Needs Python 3.13 (`bpy numpy scipy numba mpmath sympy scikit-image pillow piper-tts faster-whisper`), the `en_GB-cori-high` voice and its `.json`, Node with Playwright, ffmpeg, and the `@fontsource`
packages named in `film/index.html` installed under `$W/fonts`. `$W` is any working folder.

```sh
python evidence/ising_dos.py $W/dos3.npy && python evidence/evidence.py $W/dos3.npy $W/evidence.json && python evidence/pal_check.py
python props/render_props.py $W/props && python props/cut.py $W/props $W/cut          # create both folders first
node film/shoot.js $W $W cues && python sound/score.py $W/cues.json $W/evidence.json $W/score.wav
python sound/narrate.py record $W/cues.json $W/cori.onnx $W/takes && python sound/narrate.py mix $W/cues.json $W/score.wav $W/takes $W/narrated.wav
for w in 0 1 2 3; do node film/shoot.js $W $W/frames film $w 4 & done; wait
ffmpeg -framerate 12 -i $W/frames/f%05d.jpg -i $W/narrated.wav -r 24 -c:v libx264 -crf 23 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.2 -c:a aac out.mp4
```

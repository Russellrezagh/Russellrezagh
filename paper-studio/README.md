# Paper studio

The table, scissors, camera, band and narrator behind the paper-collage films in this repository. Nothing here knows what a film is about.

| Part | File | What it does |
|---|---|---|
| Photo studio | `photo.py` | Models a prop in Blender, lights it, shoots it in black and white |
| Scissors | `scissors.py` | Prints the photograph, snips it out with straight cuts, makes the paper stock |
| Materials and gestures | `materials.js` | Paper, cut-outs, clippings, ink, stamps, and the ways a hand puts them down |
| Projector | `projector.js` | Runs a list of scenes, and collects every sound they ask for |
| Camera | `shoot.js`, `stage.html` | Shoots stills, a whole film, or its cue sheet |
| Band | `lofi.py` | A quiet lo-fi instrumental, plus soft paper sounds. Another seed gives another tune |
| Narrator | `narrate.py` | Records each line several times, keeps the one a speech recogniser understands best, mixes it over the band |

A film is a folder with a `film.json` (scenes, props, papers, pronunciations) and its scenes. See [`swarm-film`](../swarm-film) for the smaller example and [`ising-film`](../ising-film) for one with two cuts.

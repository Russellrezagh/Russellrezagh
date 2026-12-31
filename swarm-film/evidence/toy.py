"""Toy models for the film. Ours, NOT Letta's data. Standard library only. Seeded."""
import json, random, sys
from pathlib import Path

def compound(share_every, workers=4, rounds=36, base=0.02, boost=0.02, cap=0.5, rng=None):
    """share_every=1: board (all finds known to all from next round).
    share_every=k: own finds at once, others' finds only at a meeting every k rounds.
    share_every=None: never shared. Returns the running total of finds after each round."""
    own = [0]*workers          # finds made by each worker since the last meeting
    known = [0]*workers        # finds each worker knows about
    total, path = 0, []
    for r in range(1, rounds+1):
        new = [1 if rng.random() < min(cap, base + boost*known[w]) else 0 for w in range(workers)]
        total += sum(new)
        for w in range(workers):
            known[w] += new[w]
        if share_every and r % share_every == 0:
            known = [total]*workers
        path.append(total)
    return path

def mean_path(share_every, n=40000, seed=7, **kw):
    rng = random.Random(seed)
    s = None
    for _ in range(n):
        p = compound(share_every, rng=rng, **kw)
        s = p if s is None else [a+b for a, b in zip(s, p)]
    return [round(x/n, 3) for x in s]

def queue(workers, minutes=60, every=8, read=1):
    """Deterministic, evenly staggered. One report per worker each `every` min; lead reads one per `read` min.
    Returns pile size at the end of each minute."""
    pile, path, carry = 0.0, [], 0.0
    for m in range(1, minutes+1):
        pile += workers/every
        pile = max(0.0, pile - 1/read)
        path.append(round(pile, 3))
    return path

out = {
 "label": "Our own toy models. Not Letta's data.",
 "compound": {
   "rules": "4 workers, 36 rounds of 10 minutes (6 hours). Each round each worker makes a find with chance 2% + 2% per find it already knows (cap 50%).",
   "board_shared_at_once": mean_path(1),
   "meeting_every_12_rounds": mean_path(12),
   "never_shared": mean_path(None)},
 "queue": {"rules": "Each worker sends one report every 8 min; the lead reads one a minute.",
   **{f"pile_{n}_workers": queue(n) for n in (4, 8, 12)}},
 "readings": {"rules": "n workers each pin one note and read everyone else's: n*(n-1) readings.",
   **{str(n): n*(n-1) for n in (2, 4, 8, 16)}},
}
if __name__ == "__main__":
    c = out["compound"]
    for r in (6, 12, 18, 24, 30, 36):
        print(r, [c[k][r-1] for k in ("board_shared_at_once", "meeting_every_12_rounds", "never_shared")])
    print("sensitivity (base, boost, meeting gap) -> board, meeting, never")
    for b, g, k in [(0.02,0.01,12),(0.02,0.03,12),(0.05,0.02,12),(0.02,0.02,6),(0.02,0.0,12),(0.05,0.01,6)]:
        print(b, g, k, [mean_path(s, n=8000, base=b, boost=g)[-1] for s in (1, k, None)])
    print("queue end", {n: queue(n)[-1] for n in (4, 8, 12)}, out["readings"])
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1))

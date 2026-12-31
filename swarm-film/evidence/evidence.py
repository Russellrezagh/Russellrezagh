"""Gathers everything a scene may show into one evidence.json: the script, how long the narrator takes over each line, Letta's published
numbers, and our own toy models. A scene takes its beats from the voice, so picture and narrator cannot drift apart.
usage: python evidence.py TAKES_DIR toy.json evidence.json"""
import sys, os, json, hashlib, wave
here = os.path.dirname(os.path.abspath(__file__)); load = lambda p: json.load(open(p)); script = load(f'{here}/../film/script.json')
def seconds(line):
    f = f'{sys.argv[1]}/{hashlib.md5(line.encode()).hexdigest()[:10]}.wav'
    if not os.path.exists(f): print('not recorded yet:', line.replace('\n', ' ')); return round(.5 + len(line) * .062, 2)
    with wave.open(f) as w: return round(w.getnframes() / w.getframerate(), 3)
voice = {l: seconds(l) for ls in script.values() for l in ls}
json.dump(dict(script=script, voice=voice, letta=load(f'{here}/letta.json'), toy=load(sys.argv[2])), open(sys.argv[3], 'w'), ensure_ascii=False)
print(len(voice), 'lines, %.0f s of voice' % sum(voice.values()))

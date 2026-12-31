"""Puts the acts in order. Moves each act's captions onto the film's own clock, and writes the cue sheet, the captions file, and the chapters.
usage: python join.py WORK RENDERS out.srt      WORK holds acts/*.json; RENDERS is manim's media folder"""
import sys, os, re, json, glob, subprocess
work, renders, srt = sys.argv[1:4]; here = os.path.dirname(os.path.abspath(__file__)); order = [x.split(':') for x in open(f'{here}/order.txt').read().split()]
CHAPTER = dict(Open='Who can hear whom?', Desk='One desk', Wiring='Three ways to wire a team', Demand='When does a recipe work?', Test='The engine test', Trace='Why early news wins', Memory='The memory test', Price='The bill', Careful='What to do with it', Recap='The whole idea')
source = {f: open(f'{here}/{f}.py' if f != 'film' else f'{here}/../two-dependencies/film.py').read() for f, _ in order}
def key(f, act): return re.search(rf"class {act}\(Act\):\s+key = '(\w+)'", source[f])[1]
def length(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.split()[0])
t, caps, files, marks = 0., [], [], []
for f, act in order:
    p = glob.glob(f'{renders}/videos/**/{act}.mp4', recursive=True)[0]; d = length(p); clock = json.load(open(f'{work}/acts/{key(f, act)}.json')); assert abs(d - clock['total']) < .1, (act, d, clock['total'])
    if act in CHAPTER: marks.append((t, CHAPTER[act]))
    caps += [[round(t + a, 3), b, line] for a, b, line in clock['captions']]; files.append(f"file '{os.path.abspath(p)}'"); t += d
stamp = lambda s: '%02d:%02d:%02d,%03d' % (s // 3600, s // 60 % 60, s % 60, min(999, round(s % 1 * 1000)))
json.dump(dict(total=t, captions=caps, cues=[], scenes=[], say={}, names=[]), open(f'{work}/cues.json', 'w')); open(f'{work}/list.txt', 'w').write('\n'.join(files))
open(srt, 'w').write(''.join(f'{i}\n{stamp(a)} --> {stamp(a + d)}\n{line}\n\n' for i, (a, d, line) in enumerate(caps, 1)))
ends = [a for a, _ in marks[1:]] + [t]; open(f'{work}/chapters.txt', 'w').write(';FFMETADATA1\ntitle=Who Can Hear Whom?\n' + ''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(a * 1000)}\nEND={int(e * 1000)}\ntitle={n}\n' for (a, n), e in zip(marks, ends)))
print('%d acts, %d lines, %d:%02d' % (len(order), len(caps), t // 60, t % 60)); [print('%2d:%02d  %s' % (a // 60, a % 60, n)) for a, n in marks]

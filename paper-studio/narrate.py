"""The narrator. Speaks each caption on its own cue, fits it to the picture, and ducks the band underneath.
A Take is one reading of one line. Several are recorded, a listener (Whisper) keeps the clearest, and the kept take is filed under
its text. A new mix never changes the performance, and a line that both cuts share is only ever recorded once.
usage: python narrate.py record cues.json voice.onnx TAKES_DIR [worker workers]
       python narrate.py mix    cues.json score.wav  TAKES_DIR out.wav"""
import sys, os, json, re, wave, io, hashlib, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly
SR = 48000; GAP = .22                                  # least silence between two lines

# Captions are written to be read; these are the few that must be written differently to be spoken.
SAY = {}                                               # filled from the film's own lexicon, by way of the cue sheet. Double brackets hold IPA
def spoken(c):
    c = c.replace('\n', ' ').replace('’', "'").replace('“', '').replace('”', '')
    for k, v in SAY.items(): c = re.sub(rf'\b{k}\b', v, c)
    c = re.sub(r"(?<!')\bt\b", 'tee', c); c = re.sub(r'\bq\b', 'queue', c)               # letters used as symbols
    c = re.sub(r'^(One|Two|Three): (.)', lambda m: f'{m[1]}. {m[2].upper()}', c)
    return c.replace('…and', 'and').replace('…', ',').strip()

def piper(path, speaker=None):
    from piper import PiperVoice, SynthesisConfig
    v = PiperVoice.load(path)
    def say(text, scale):
        b = io.BytesIO()
        with wave.open(b, 'wb') as w: v.synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=scale, speaker_id=speaker, noise_scale=.55, noise_w_scale=.6))
        b.seek(0); sr, x = wavfile.read(b); return sr, x.astype(float) / 32768
    return say

def tidy(sr, x):                                       # resample, trim the silence, keep a breath of tail
    g = np.gcd(SR, sr); x = resample_poly(x, SR // g, sr // g); e = np.convolve(np.abs(x), np.ones(480) / 480, 'same'); on = np.nonzero(e > e.max() * .006)[0]            # low enough to keep soft openings: th-, s-, f-
    x = x[max(0, on[0] - 2400):on[-1] + 4800]; n = 480; x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x

NUM = {'82': 'eighty two', '100': 'a hundred', '1925': 'nineteen twenty five', '1944': 'nineteen forty four', '1952': 'nineteen fifty two', '2026': 'twenty twenty six', '34': 'thirty four', '27': 'twenty seven', '24': 'twenty four', '22': 'twenty two', '1': 'one', '2': 'two', '3': 'three', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', 'naught': 'nought', 'tee': 't', 'tea': 't', 'queue': 'q', 'cue': 'q', 'neighbors': 'neighbours'}
NAMES = set()                                          # names a small recogniser cannot be expected to know
ONES, TENS = 'nought one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(), ' ten twenty thirty forty fifty sixty seventy eighty ninety'.split(' ')
def number(q): n = int(q) if q.isdigit() and len(q) < 3 else None; return q if n is None else ONES[n] if n < 20 else (TENS[n // 10] + (' ' + ONES[n % 10] if n % 10 else ''))
def plain(s): return [w for q in re.sub(r"[^a-z0-9' ]", ' ', s.lower().replace('’', "'").replace('%', ' per cent ').replace('\n', ' ')).split() for w in NUM.get(q, number(q)).split()]
def listener():
    from faster_whisper import WhisperModel
    m = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=2)
    def heard(x, want):                                # share of words understood, then how sure the listener was
        y = np.r_[np.zeros(4800), resample_poly(x, 1, 3), np.zeros(8000)].astype('float32'); seg = list(m.transcribe(y / (np.abs(y).max() + 1e-9) * .7, beam_size=5, without_timestamps=True)[0])
        H = plain(' '.join(s.text for s in seg)); T = [w for w in plain(want) if w not in NAMES]; return sum(w in H for w in T) / len(T), float(np.mean([s.avg_logprob for s in seg] or [-9])), ' '.join(H)
    return heard

def take(folder, txt): return f'{folder}/{hashlib.md5(txt.encode()).hexdigest()[:10]}.wav'
def record(caps, total, say, heard, out, me=0, of=1, takes=9, pace=1.05):
    for i, (t, d, txt) in [(i, c) for i, c in enumerate(caps) if not os.path.exists(take(out, c[2]))][me::of]:
        room = (caps[i+1][0] if i + 1 < len(caps) else total) - t - GAP; best = None
        for n in range(takes):
            k = pace if n < 6 else pace * 1.06; x = tidy(*say(spoken(txt), k))
            if len(x) / SR > room: k = max(.92, k * room / (len(x) / SR) * .985); x = tidy(*say(spoken(txt), k))
            s = heard(x, txt); key = (s[0], len(x) / SR <= room + .03, s[1])
            if best is None or key > best[0]: best = (key, x, s[2], n + 1, k)
            if best[0][0] == 1 and best[0][1] and best[0][2] > -.3 and n >= 1: break
        x = best[1] * .12 / (np.sqrt(np.mean(best[1][np.abs(best[1]) > .02] ** 2)) + 1e-9); wavfile.write(take(out, txt), SR, (np.clip(x, -1, 1) * 32767).astype('int16'))
        print(f"{i+1:2d} {t:6.1f}s {len(x)/SR:4.2f}/{room:4.2f}s pace {best[4]:.2f} take {best[3]}/{n+1} heard {best[0][0]:.0%} {best[0][2]:+.2f} {'OVERRUN ' if not best[0][1] else ''}{'' if best[0][0] == 1 else '<< ' + best[2]}", flush=True)

def booth(x):                                          # high-pass, a little presence, a gentle compressor
    x = sosfilt(butter(2, 85, 'high', fs=SR, output='sos'), x); x = x + .22 * sosfilt(butter(1, [2500, 6000], 'band', fs=SR, output='sos'), x)
    e = follow(np.abs(x), .004, .12); g = np.where(e > .12, (np.maximum(e, 1e-9) / .12) ** -.45, 1.); return x * g
def follow(e, att, rel, hop=48):                       # envelope follower at 1 kHz
    q = e[:len(e)//hop*hop].reshape(-1, hop).max(1); y = np.empty_like(q); s = 0.; A, B = np.exp(-hop/SR/att), np.exp(-hop/SR/rel)
    for i, v in enumerate(q): c = A if v > s else B; s = c * s + (1 - c) * v; y[i] = s
    return np.interp(np.arange(len(e)), np.arange(len(q)) * hop, y)

if __name__ == '__main__':
    C = json.load(open(sys.argv[2])); caps = C['captions']; SAY.update(C.get('say', {})); NAMES.update(C.get('names', []))
    if sys.argv[1] == 'record':
        os.makedirs(sys.argv[4], exist_ok=True); me, of = map(int, sys.argv[5:7]) if len(sys.argv) > 6 else (0, 1); record(caps, C['total'], piper(sys.argv[3]), listener(), sys.argv[4], me, of); sys.exit()
    band, foley = (wavfile.read(sys.argv[3].replace('.wav', f'.{s}.wav'))[1].astype(float) / 32768 for s in ('band', 'foley'))
    v = np.zeros(int((C['total'] + .5) * SR))
    for i, (t, d, txt) in enumerate(caps): x = wavfile.read(take(sys.argv[4], txt))[1].astype(float) / 32768; a = max(0, int((t - .04) * SR)); v[a:a+len(x)] += x[:len(v) - a]
    v = booth(v)[:len(band)]; v = np.pad(v, (0, len(band) - len(v)))
    talk = np.clip(follow((np.abs(v) > .006).astype(float), .05, .38), 0, 1); talk = np.maximum(talk, np.r_[talk[5760:], np.zeros(5760)])   # start stepping back 120 ms early
    calm = follow(talk, .25, 1.1); duck = dip = 10 ** (-5 * calm / 20)      # the bed sits still, well under the voice, and only leans in a little when nobody speaks
    voice = v[:, None] * 1.6; bed = band * duck[:, None] * .25 + foley * dip[:, None] * .5; mix = bed + voice; pk = np.abs(mix).max(); mix = np.tanh(mix / pk * 1.15) / np.tanh(1.15) * .9
    wavfile.write(sys.argv[5], SR, (mix * 32767).astype('int16'))
    m = talk > .8; rms = lambda a: np.sqrt(np.mean(a ** 2)); print('voice over bed while speaking: %.1f dB' % (20 * np.log10(rms(voice[m]) / rms(bed[m]))))

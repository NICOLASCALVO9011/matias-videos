"""Música del capítulo 9 con instrumentos reales (soundfont) + efectos + mezcla con las voces."""
import json
import sys
import wave

import numpy as np
from scipy.signal import fftconvolve, lfilter

sys.path.insert(0, "/home/claude/matias_tools")
from music_sf import render

TMP = "/home/claude/matias_promo/tmp"
SR = 44100
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
L = TL["lines"]
DUR = TL["total"]
rng = np.random.default_rng(9)
ev = []


def add(inst, t, ln, note, vel):
    ev.append((inst, round(t, 3), ln, note, vel))


def chord_tones(root, kind):
    return {"m": [0, 3, 7], "M": [0, 4, 7], "sus": [0, 5, 7]}[kind]


def bar_fingerpick(inst, t0, beat, bass, tones, vel=60, pat=(0, 2, 1, 2, 3, 2, 1, 2)):
    """Arpegio de 8 corcheas: bajo + tres notas del acorde."""
    pool = [bass] + tones
    for k, p in enumerate(pat):
        add(inst, t0 + k * beat / 2, beat * 1.3, pool[p], vel + (8 if k % 4 == 0 else 0))


def pad(inst, t0, ln, notes, vel=40):
    for n in notes:
        add(inst, t0, ln, n, vel)


# ---------------------------------------------------------------- música alegre de fondo (100 bpm)
beat = 60 / 100
prog = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [60, 64, 67]), (43, [55, 59, 62])]
d = SC[1]["dur"]
for bb in range(int(d / (4 * beat)) + 1):
    t = bb * 4 * beat
    root, tones = prog[bb % 4]
    for k in range(8):
        add("piano", t + k * beat / 2, beat * 0.9, ([root] + tones)[[0, 2, 1, 3, 2, 1, 3, 2][k]] + (12 if k else 0), 58 + 8 * (k == 0))
    pad("strings", t, 4 * beat, tones, vel=44)
    add("bass", t, beat * 1.8, root - 12, 80)
    add("bass", t + 2 * beat, beat * 1.8, root - 12, 74)
    for k in range(4):
        add("drums", t + k * beat, 0.1, 36 if k % 2 == 0 else 38, 78)
        add("drums", t + k * beat + beat / 2, 0.05, 42, 50)
for k, n in enumerate([69, 72, 76, 81]):
    add("harp", 0.1 + k * 0.15, 1.2, n, 74)

# ---------------------------------------------------------------- render
x = render(ev, DUR + 1.0)[: int(DUR * SR)]
# reverberación suave
n_ir = int(0.7 * SR)
ir = rng.standard_normal((n_ir, 2)) * np.exp(-np.arange(n_ir) / (0.18 * SR))[:, None]
ir[0] = 0
wet = np.stack([fftconvolve(x[:, c], ir[:, c])[: len(x)] for c in range(2)], axis=1)
wet *= 0.10 / max(1e-6, np.abs(wet).max()) * np.abs(x).max() * 1.2
x = x + wet
N = len(x)
fx = np.zeros(N)
# música normalizada por RMS
rms = np.sqrt((x ** 2).mean())
x = x / rms * 0.085
x[:, 0] += fx * 1.0
x[:, 1] += fx * 1.0

# ---------------------------------------------------------------- voces y mezcla (igual que cap 3)
voice = np.zeros(N)
for key, ln in L.items():
    with wave.open(f"{TMP}/v_{key}.wav") as w_:
        y = np.frombuffer(w_.readframes(w_.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    i0 = int((SC[ln["scene"]]["start"] + ln["t0"]) * SR)
    seg = y[: N - i0]
    voice[i0:i0 + len(seg)] += seg
m = np.convolve(np.abs(voice), np.ones(int(SR * 0.05)) / (SR * 0.05), mode="same") > 0.02
env = np.convolve(m.astype(float), np.hanning(int(SR * 0.3)) / np.hanning(int(SR * 0.3)).sum(), mode="same")
music = x * (1 - 0.5 * env)[:, None]
out = music + voice[:, None] * 1.0
fi = np.minimum(1, np.arange(N) / (SR * 0.4))
fo = np.minimum(1, (N - np.arange(N)) / (SR * 1.2))
out *= (fi * fo)[:, None]
peak = np.abs(out).max()
out = out / peak * 0.89
with wave.open(f"{TMP}/audio.wav", "wb") as w_:
    w_.setnchannels(2)
    w_.setsampwidth(2)
    w_.setframerate(SR)
    w_.writeframes((out * 32767).astype(np.int16).tobytes())
print("audio ok", round(float(peak), 2), "dur", DUR, "eventos", len(ev))

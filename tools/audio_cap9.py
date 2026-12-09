"""Música del capítulo 9 con instrumentos reales (soundfont) + efectos + mezcla con las voces."""
import json
import sys
import wave

import numpy as np
from scipy.signal import fftconvolve, lfilter

sys.path.insert(0, "/home/claude/matias_tools")
from music_sf import render

TMP = "/home/claude/matias_video9/tmp"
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


# ---------------------------------------------------------------- Escenas 1-2: tom en el fotograma 0, cuerdas tensas, latido
s1, d1 = SC[1]["start"], SC[1]["dur"]
s2, d2 = SC[2]["start"], SC[2]["dur"]
add("drums", s1 + 0.0, 0.5, 45, 118)
add("drums", s1 + 0.0, 0.3, 49, 100)
pad("strings", s1, d1 + d2, [45, 52, 57, 60], vel=58)
pad("cello", s1, d1 + d2, [33], vel=66)
for k in range(4):
    add("drums", s1 + 0.1 + k * 0.7, 0.25, 41, 66)
add("drums", s1 + 1.3, 0.4, 45, 96)                           # al aparecer "¿Quién lo está mirando?"
for k, n in enumerate([76, 72, 69, 72]):
    add("piano", s2 + 0.3 + k * 0.8, 1.4, n, 50 + 2 * k)
# ---------------------------------------------------------------- Escenas 3-4: partido (ritmo, 128 bpm, La menor)
b = 60 / 128
s3, d3 = SC[3]["start"], SC[3]["dur"]
s4, d4 = SC[4]["start"], SC[4]["dur"]
sa, da = s3, d3 + d4
for k in range(int(da / b) + 1):
    t = sa + k * b
    add("drums", t, 0.1, 36, 100 if k % 2 == 0 else 80)        # bombo
    add("drums", t + b / 2, 0.05, 42, 60)                      # hi-hat
    if k % 2 == 1:
        add("drums", t, 0.1, 38, 96)                           # caja
for k, n in enumerate([45, 45, 48, 52] * 4):
    add("bass", sa + k * b, b * 0.9, n - 12, 84)
pad("strings", sa, da, [57, 60, 64], vel=56)
for tg in (s3 + 1.0, s4 + 1.0):                                # gol: golpe + acorde luminoso
    add("drums", tg, 0.6, 49, 120)
    pad("strings", tg, 1.8, [60, 64, 67, 72], vel=78)
    add("piano", tg, 1.2, 76, 80)
# ---------------------------------------------------------------- Escenas 5-6: el ojeador (suspenso que sube)
s5, d5 = SC[5]["start"], SC[5]["dur"]
s6, d6 = SC[6]["start"], SC[6]["dur"]
pad("strings", s5, d5 + d6, [50, 57, 62, 65], vel=48)
pad("cello", s5, d5 + d6, [38], vel=62)
for k in range(int((d5 + d6) / 0.5)):
    add("drums", s5 + k * 0.5, 0.05, 77 if k % 2 == 0 else 76, 36 + min(26, k * 3))
add("drums", s6 + 0.2, 0.6, 45, 108)                           # al decir "Buenos Aires"
# ---------------------------------------------------------------- Escena 7: decisión corta
s, d = SC[7]["start"], SC[7]["dur"]
beat = 60 / 72
prog = [(45, [57, 60, 64]), (41, [53, 57, 60])]
for bb in range(int(d / (4 * beat)) + 1):
    t = s + bb * 4 * beat
    if t > s + d:
        break
    root, tones = prog[bb % 2]
    for k in range(8):
        add("piano", t + k * beat / 2, beat * 0.9, ([root] + tones)[[0, 2, 1, 3, 2, 1, 3, 2][k]] + (12 if k else 0), 54 + 8 * (k == 0))
    pad("strings", t, 4 * beat, tones, vel=40)
    for k in range(4):
        add("drums", t + k * beat, 0.2, 41, 44)
for k, n in enumerate([69, 72, 76]):
    add("harp", s + 0.3 + k * 0.18, 1.2, n, 70)

# ---------------------------------------------------------------- render
x = render(ev, DUR + 1.0)[: int(DUR * SR)]
# reverberación suave
n_ir = int(0.7 * SR)
ir = rng.standard_normal((n_ir, 2)) * np.exp(-np.arange(n_ir) / (0.18 * SR))[:, None]
ir[0] = 0
wet = np.stack([fftconvolve(x[:, c], ir[:, c])[: len(x)] for c in range(2)], axis=1)
wet *= 0.10 / max(1e-6, np.abs(wet).max()) * np.abs(x).max() * 1.2
x = x + wet
# efectos de sonido
N = len(x)
t_all = np.arange(N) / SR
noise = rng.standard_normal(N)
fx = np.zeros(N)
from scipy.signal import butter
bb_, aa_ = butter(2, [300 / (SR / 2), 2800 / (SR / 2)], btype="band")
crowd = lfilter(bb_, aa_, noise)
crowd /= np.abs(crowd).max()
c3, c4 = SC[3]["start"], SC[4]["start"]
env_c = np.zeros(N)
env_c[int(c3 * SR):int((c4 + SC[4]["dur"]) * SR)] = 0.05                                  # murmullo del estadio
for tg in (c3 + 1.0, c4 + 1.0):
    m = (t_all >= tg - 0.1)
    env_c += m * np.exp(-np.maximum(0, t_all - tg) / 0.9) * 0.32 * (t_all < tg + 2.5)       # rugido del gol
fx += crowd * env_c
tw = c3 + 0.05                                                                              # silbato
mw = (t_all >= tw) & (t_all < tw + 0.35)
fx += mw * np.sin(2 * np.pi * (3000 + 90 * np.sin(2 * np.pi * 26 * t_all)) * t_all) * 0.10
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
music = x * (1 - 0.45 * env)[:, None]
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

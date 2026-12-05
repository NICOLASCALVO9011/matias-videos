"""Música del capítulo 5 con instrumentos reales (soundfont) + efectos + mezcla con las voces."""
import json
import sys
import wave

import numpy as np
from scipy.signal import fftconvolve, lfilter

sys.path.insert(0, "/home/claude/matias_tools")
from music_sf import render

TMP = "/home/claude/matias_video5/tmp"
SR = 44100
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
L = TL["lines"]
DUR = TL["total"]
rng = np.random.default_rng(5)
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


# ---------------------------------------------------------------- Escena 1: el ultimátum (Re menor, 100 bpm, tenso)
s, d = SC[1]["start"], SC[1]["dur"]
beat = 60 / 100
add("drums", s + 0.05, 0.4, 45, 110)                        # golpe de tom: gancho
pad("strings", s + 0.05, 1.8, [50, 57, 62, 65], vel=70)
prog = [(50, [57, 62, 65]), (46, [58, 62, 65]), (43, [58, 62, 67]), (45, [61, 64, 69])]
t_c = s + L["s1_c"]["t0"] - 0.1
for b in range(4):
    t = s + 2.0 + b * 4 * beat
    if t > s + d:
        break
    root, tones = prog[b]
    for k in range(8):
        tk = t + k * beat / 2
        if tk < t_c:
            add("marimba", tk, beat * 0.3, tones[[0, 2, 1, 2, 0, 2, 1, 2][k]] + 12, 58)
    for k in range(4):
        tk = t + k * beat
        if tk < t_c:
            add("pizz", tk, beat * 0.8, root, 70)
            add("drums", tk, 0.1, 36, 74)
            if k % 2:
                add("drums", tk, 0.1, 38, 60)
add("cello", s + L["s1_b"]["t0"], 1.9, 38, 70)               # amenaza de Santi
pad("strings", t_c, 4.5, [53, 57, 60, 65], vel=52)             # la promesa de Matías: se abre el acorde (Fa)
add("guitar", t_c + 0.3, 1.5, 65, 60)
add("guitar", t_c + 0.8, 1.5, 69, 60)

# ---------------------------------------------------------------- Escena 2: la clínica, la abuela sola (La menor, 66 bpm)
s, d = SC[2]["start"], SC[2]["dur"]
pad("strings", s, d, [45, 52, 57, 60], vel=34)
for k, n in enumerate([69, 64, 67, 64, 72, 67, 69, 64]):
    add("piano", s + 0.3 + k * 1.0, 1.4, n, 44 + 2 * (k % 3))
tn = s + L["s2_c"]["t0"]
add("bell", tn, 2.4, 79, 66)                                   # "ding" del turno
add("drums", tn, 0.2, 41, 60)
pad("strings", tn, d - L["s2_c"]["t0"], [48, 55, 60, 64], vel=40)

# ---------------------------------------------------------------- Escena 3: frente a frente (tic-tac y pulso, 72 bpm)
s, d = SC[3]["start"], SC[3]["dur"]
pad("cello", s, d, [38], vel=60)
for k in range(int(d / 0.5)):
    add("drums", s + k * 0.5, 0.05, 77 if k % 2 == 0 else 76, 40 + min(26, k * 1.8))
for k in range(int(d / 0.8)):
    add("drums", s + k * 0.8, 0.2, 41, 52 + min(20, k * 2))    # latido que acelera
for k in range(8):
    pad("strings", s + 0.3 + k * 0.9, 1.2, [50, 57, 62][: 1 + k // 3], vel=26 + 3 * k)
add("piano", s + L["s3_b"]["t0"] + 1.4, 2.4, 52, 56)             # "su abuela entraba sola"
add("piano", s + L["s3_b"]["t0"] + 1.4, 2.4, 59, 50)

# ---------------------------------------------------------------- Escena 4: la decisión (La menor, 72 bpm, suspenso)
s, d = SC[4]["start"], SC[4]["dur"]
beat = 60 / 72
prog = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(int(d / (4 * beat)) + 1):
    t = s + b * 4 * beat
    if t > s + d:
        break
    root, tones = prog[b % 4]
    for k in range(8):
        add("piano", t + k * beat / 2, beat * 0.9, ([root] + tones)[[0, 2, 1, 3, 2, 1, 3, 2][k]] + (12 if k else 0), 54 + 8 * (k == 0))
    pad("strings", t, 4 * beat, tones, vel=40)
    for k in range(4):
        add("drums", t + k * beat, 0.2, 41, 44)                # latido
for k in range(int(d / 0.5)):
    add("drums", s + k * 0.5, 0.05, 77 if k % 2 == 0 else 76, 34)
tq = s + L["s4_q"]["t0"]
for k, n in enumerate([69, 72, 76]):
    add("harp", tq + k * 0.18, 1.2, n, 70)
pad("strings", s + d - 3.2, 3.0, [55, 60, 62], vel=44)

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
# música normalizada por RMS
rms = np.sqrt((x ** 2).mean())
x = x / rms * 0.085
x[:, 0] += fx * 0.5
x[:, 1] += fx * 0.5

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

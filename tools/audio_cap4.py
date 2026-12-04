"""Música del capítulo 4 (PRUEBA) con instrumentos reales (soundfont) + efectos + mezcla con las voces."""
import json
import sys
import wave

import numpy as np
from scipy.signal import fftconvolve, lfilter

sys.path.insert(0, "/home/claude/matias_tools")
from music_sf import render

TMP = "/home/claude/matias_video4/tmp"
SR = 44100
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
L = TL["lines"]
DUR = TL["total"]
rng = np.random.default_rng(4)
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

# ---------------------------------------------------------------- Escena 2: la noche en el cuartico (Do mayor, 104 bpm, cálido) y el mareo
s, d = SC[2]["start"], SC[2]["dur"]
beat = 60 / 104
td = s + L["s2_c"]["t0"]
prog = [(48, [64, 67, 72]), (43, [62, 67, 71]), (45, [64, 69, 72]), (41, [65, 69, 72])]
for b in range(4):
    t = s + b * 4 * beat
    if t >= td - 0.3:
        break
    root, tones = prog[b]
    for k in range(8):
        tk = t + k * beat / 2
        if tk < td - 0.2:
            add("marimba", tk, beat * 0.45, tones[[0, 1, 2, 1, 0, 1, 2, 1][k]], 66 + 8 * (k % 4 == 0))
    for k in (0, 2):
        add("pizz", t + k * beat, beat * 0.9, root, 78)
    for k in (1, 3):
        if t + k * beat < td - 0.2:
            pad("guitar", t + k * beat, beat * 0.5, tones[:3], vel=50)
pad("strings", s + L["s2_b"]["t0"], 2.4, [60, 64, 67, 72], vel=48)   # "la dejo orgullosa"
# el mareo: la música se corta y quedan un clavo disonante y el latido
add("drums", td - 0.05, 0.3, 56, 90)                                   # clanc de la cuchara
pad("strings", td, d - L["s2_c"]["t0"], [53, 59, 66], vel=44)
for k in range(24):
    add("violin", td + 0.1 + k * 0.08, 0.07, 84 if k % 2 == 0 else 85, 30)
add("bell", td + 0.2, 2.0, 59, 60)
for k in range(3):
    add("drums", td + 0.2 + k * 0.7, 0.3, 41, 70)                      # latido

# ---------------------------------------------------------------- Escena 3: amanece, el reloj corre (La menor, 60 bpm)
s, d = SC[3]["start"], SC[3]["dur"]
for k in range(int(d / 0.5)):
    add("drums", s + k * 0.5, 0.05, 77 if k % 2 == 0 else 76, 46 + min(30, k * 1.6))   # tic-tac del reloj, cada vez más fuerte
pad("cello", s, d, [45], vel=56)
for k, n in enumerate([69, 72, 71, 67, 69]):
    add("piano", s + 0.4 + k * 1.5, 1.6, n, 46 + 3 * k)
for k in range(8):
    pad("strings", s + 0.5 + k * 1.0, 1.4, [57, 60, 64][: 1 + k // 3], vel=28 + 3 * k)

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
# hervor de la olla (escena 2, hasta el mareo)
s2, d2 = SC[2]["start"], SC[2]["dur"]
hi = noise - lfilter([0.3], [1, -0.7], noise)
fx = np.zeros(N)
m2 = (t_all >= s2) & (t_all < s2 + L["s2_c"]["t0"] + 0.0)
fx[m2] += hi[m2] * 0.010 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.8 * t_all[m2]))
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

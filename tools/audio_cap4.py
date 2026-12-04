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


# ---------------------------------------------------------------- Escena 1: Medellín al amanecer (La menor, 76 bpm)
s, d = SC[1]["start"], SC[1]["dur"]
beat = 60 / 76
prog = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(4):
    t = s + b * 4 * beat
    if t > s + d:
        break
    bar_fingerpick("guitar", t, beat, prog[b][0], prog[b][1], vel=58)
    if b >= 1:
        pad("strings", t, 4 * beat, prog[b][1], vel=34)
# motivo de la abuela (flauta) cuando termina de hablar
tf = s + L["s1_b"]["t1"] + 0.1
for k, (n, ln) in enumerate([(69, 0.6), (72, 0.6), (74, 0.6), (72, 1.2)]):
    add("flute", tf + k * 0.62, ln, n, 62)

# ---------------------------------------------------------------- Escena 2: bus nocturno (62 bpm)
s, d = SC[2]["start"], SC[2]["dur"]
beat = 60 / 62
prog = [(45, [57, 60, 64]), (40, [55, 59, 64]), (41, [53, 57, 60]), (48, [55, 60, 64])]
for b in range(3):
    t = s + b * 4 * beat
    root, tones = prog[b]
    pad("cello", t, 4 * beat, [root], vel=60)
    pad("strings", t, 4 * beat, tones, vel=36)
    for k in range(4):
        add("piano", t + k * beat, beat * 1.5, tones[k % 3] + 12, 48 + 6 * (k == 0))
for k in range(5):
    add("celesta", s + 0.8 + k * 1.37, 1.2, 88 + [0, 2, -3, 4, -1][k], 46)

# ---------------------------------------------------------------- Escena 3: el cuartico (104 bpm, Do mayor, cálido)
s, d = SC[3]["start"], SC[3]["dur"]
beat = 60 / 104
prog = [(48, [64, 67, 72]), (43, [62, 67, 71]), (45, [64, 69, 72]), (41, [65, 69, 72])]
for b in range(4):
    t = s + b * 4 * beat
    if t > s + d:
        break
    root, tones = prog[b]
    for k in range(8):
        add("marimba", t + k * beat / 2, beat * 0.45, tones[[0, 1, 2, 1, 0, 1, 2, 1][k]], 68 + 8 * (k % 4 == 0))
    for k in (0, 2):
        add("pizz", t + k * beat, beat * 0.9, root, 80)
    for k in (1, 3):
        pad("guitar", t + k * beat, beat * 0.5, tones[:3], vel=52)
tsw = s + L["s3_b"]["t0"]
pad("strings", tsw, 2.2, [60, 64, 67, 72], vel=52)        # sube la emoción cuando Matías dice "usted lo vuelve grande"
for k in range(3):
    add("woodblock" if False else "marimba", s + 0.9 + k * 1.9, 0.12, 96, 40)

# ---------------------------------------------------------------- Escena 4: la cancha (92 bpm, Re menor, juguetón y tenso)
s, d = SC[4]["start"], SC[4]["dur"]
beat = 60 / 92
prog = [(50, [57, 62, 65]), (46, [58, 62, 65]), (43, [58, 62, 67]), (45, [61, 64, 69])]
t_drop = s + L["s4_b"]["t0"] - 0.1
for b in range(4):
    t = s + b * 4 * beat
    if t > s + d:
        break
    root, tones = prog[b]
    for k in range(8):
        tk = t + k * beat / 2
        if tk < t_drop:
            add("marimba", tk, beat * 0.3, tones[[0, 2, 1, 2, 0, 2, 1, 2][k]] + 12, 66)
    for k in (0, 1, 2, 3):
        tk = t + k * beat
        add("pizz", tk, beat * 0.8, root, 74 if tk < t_drop else 56)
        if tk < t_drop:
            add("drums", tk, 0.1, 36, 80)
            add("drums", tk + beat / 2, 0.05, 42, 52)
    for k in (1, 3):
        tk = t + k * beat
        if tk < t_drop:
            add("drums", tk, 0.1, 38, 66)
pad("cello", t_drop, 4.5, [38, 45], vel=58)               # baja la energía: Santi dice "no tengo hambre"
pad("strings", t_drop, 4.5, [57, 62, 65], vel=30)

# ---------------------------------------------------------------- Escena 5: decisión (72 bpm, suspenso suave)
s, d = SC[5]["start"], SC[5]["dur"]
beat = 60 / 72
prog = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
nb = int(d / (4 * beat)) + 1
for b in range(nb):
    t = s + b * 4 * beat
    if t > s + d:
        break
    root, tones = prog[b % 4]
    for k in range(8):
        add("piano", t + k * beat / 2, beat * 0.9, ([root] + tones)[[0, 2, 1, 3, 2, 1, 3, 2][k]] + (12 if k else 0), 54 + 8 * (k == 0))
    pad("strings", t, 4 * beat, tones, vel=38)
# temblor de cuerdas mientras la abuela se marea
for k in range(30):
    add("violin", s + 0.5 + k * 0.1, 0.09, 81 if k % 2 == 0 else 83, 34)
add("bell", s + 1.0, 2.0, 57, 60)
tq = s + L["s5_q"]["t0"]
for k, n in enumerate([69, 72, 76]):                      # arpegio ascendente al aparecer la pregunta
    add("harp", tq + k * 0.18, 1.2, n, 70)
# final suspendido
pad("strings", s + d - 3.2, 3.0, [55, 60, 62], vel=40)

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
# motor del bus (escena 2)
s2, d2 = SC[2]["start"], SC[2]["dur"]
low = lfilter([0.02], [1, -0.98], noise)
fx = np.zeros(N)
m2 = (t_all >= s2) & (t_all < s2 + d2)
fx[m2] = low[m2] * (0.9 + 0.1 * np.sin(2 * np.pi * 9 * t_all[m2])) * 0.9
# hervor de la olla (escena 3)
s3, d3 = SC[3]["start"], SC[3]["dur"]
hi = noise - lfilter([0.3], [1, -0.7], noise)
m3 = (t_all >= s3) & (t_all < s3 + d3)
fx[m3] += hi[m3] * 0.010 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.8 * t_all[m3]))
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

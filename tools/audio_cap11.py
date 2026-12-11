"""Música del capítulo 11 con instrumentos reales (soundfont) + efectos + mezcla con las voces."""
import json
import sys
import wave

import numpy as np
from scipy.signal import fftconvolve, lfilter

sys.path.insert(0, "/home/claude/matias_tools")
from music_sf import render

TMP = "/home/claude/matias_video11/tmp"
SR = 44100
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
L = TL["lines"]
DUR = TL["total"]
rng = np.random.default_rng(11)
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


<<<<<<< HEAD
# ---------------------------------------------------------------- Escenas 1-2: tom en el fotograma 0 y luego ternura (piano y cuerdas, Fa mayor)
=======
# ---------------------------------------------------------------- Escenas 1-2: tom en el fotograma 0, cuerdas tensas, latido (oferta)
>>>>>>> 89a41a3 (Cap 11: Matías menor de edad necesita adulto responsable para viajar a Argentina; métricas del cap. 10)
s1, d1 = SC[1]["start"], SC[1]["dur"]
s2, d2 = SC[2]["start"], SC[2]["dur"]
add("drums", s1 + 0.0, 0.5, 45, 118)
add("drums", s1 + 0.0, 0.3, 49, 100)
<<<<<<< HEAD
add("drums", s1 + 1.3, 0.4, 45, 96)                           # al aparecer "¿Quién cuida a su abuela?"
beat = 60 / 76
prog = [(41, [53, 57, 60]), (36, [52, 55, 60]), (38, [53, 57, 62]), (34, [50, 53, 58])]
t = s1
bb = 0
while t < s1 + d1 + d2:
=======
add("drums", s1 + 1.3, 0.4, 45, 96)                           # al aparecer "¿Y su abuela?"
pad("strings", s1, d1 + d2, [50, 57, 62, 65], vel=52)
pad("cello", s1, d1 + d2, [38], vel=62)
for k in range(int((d1 + d2) / 0.8)):
    add("drums", s1 + 0.1 + k * 0.8, 0.25, 41, 58 + min(20, k * 2))
add("drums", s2 + L["s2b_r"]["t0"], 0.6, 45, 104)             # "Solo vos"
# ---------------------------------------------------------------- Escenas 3-4: clínica, ternura (piano y cuerdas, Fa mayor)
s3, d3 = SC[3]["start"], SC[3]["dur"]
s4, d4 = SC[4]["start"], SC[4]["dur"]
beat = 60 / 76
prog = [(41, [53, 57, 60]), (36, [52, 55, 60]), (38, [53, 57, 62]), (34, [50, 53, 58])]
t = s3
bb = 0
while t < s3 + d3 + d4:
>>>>>>> 89a41a3 (Cap 11: Matías menor de edad necesita adulto responsable para viajar a Argentina; métricas del cap. 10)
    root, tones = prog[bb % 4]
    bar_fingerpick("piano", t, beat, root + 12, [x + 12 for x in tones], vel=46)
    pad("strings", t, 4 * beat, tones, vel=38)
    add("cello", t, 4 * beat, root, 50)
    t += 4 * beat
    bb += 1
<<<<<<< HEAD
for k, n in enumerate([72, 74, 77]):                           # "Y yo le contesto"
    add("harp", s2 + L["s2d_a"]["t0"] + k * 0.2, 1.4, n, 60)
# ---------------------------------------------------------------- Escena 3: Carolina, despedida (cuerdas en menor)
s3, d3 = SC[3]["start"], SC[3]["dur"]
pad("strings", s3, d3, [45, 52, 57, 60], vel=46)
pad("cello", s3, d3, [33], vel=56)
for k, n in enumerate([69, 67, 64]):
    add("piano", s3 + 0.3 + k * 0.9, 1.6, n, 50)
# ---------------------------------------------------------------- Escenas 4-5: Buenos Aires, la regla (suspenso que sube, latido)
s4, d4 = SC[4]["start"], SC[4]["dur"]
s5, d5 = SC[5]["start"], SC[5]["dur"]
add("drums", s4, 0.5, 45, 104)
pad("strings", s4, d4 + d5, [50, 57, 62, 65], vel=50)
pad("cello", s4, d4 + d5, [38], vel=62)
for k in range(int((d4 + d5) / 0.8)):
    add("drums", s4 + 0.1 + k * 0.8, 0.25, 41, 54 + min(24, k * 2))
add("drums", s4 + L["s4b_r"]["t0"], 0.6, 45, 104)             # "Nada de celular"
for k in range(int(d5 / 0.5)):
    add("drums", s5 + k * 0.5, 0.05, 77 if k % 2 == 0 else 76, 36 + min(26, k * 3))
add("drums", s5 + L["s5b_r"]["t0"], 0.6, 45, 110)             # "se vuelve a casa"
=======
for k, n in enumerate([72, 74, 77]):                           # "Juegue con alegría"
    add("harp", s4 + L["s4c_a"]["t0"] + k * 0.2, 1.4, n, 60)
# ---------------------------------------------------------------- Escena 5: Carolina, el costo (suspenso que sube)
s5, d5 = SC[5]["start"], SC[5]["dur"]
pad("strings", s5, d5, [45, 52, 57, 60], vel=50)
pad("cello", s5, d5, [33], vel=64)
for k in range(int(d5 / 0.5)):
    add("drums", s5 + k * 0.5, 0.05, 77 if k % 2 == 0 else 76, 36 + min(26, k * 3))
add("drums", s5 + L["s5b_c"]["t0"], 0.6, 45, 108)             # "sola a Medellín"
>>>>>>> 89a41a3 (Cap 11: Matías menor de edad necesita adulto responsable para viajar a Argentina; métricas del cap. 10)
# ---------------------------------------------------------------- Escena 6: decisión corta
s, d = SC[6]["start"], SC[6]["dur"]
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
env_c = np.zeros(N)
<<<<<<< HEAD
env_c[int(SC[4]["start"] * SR): int((SC[5]["start"] + SC[5]["dur"]) * SR)] = 0.03                # ciudad de noche
=======
env_c[: int((SC[2]["start"] + SC[2]["dur"]) * SR)] = 0.035                               # tribuna lejana
>>>>>>> 89a41a3 (Cap 11: Matías menor de edad necesita adulto responsable para viajar a Argentina; métricas del cap. 10)
fx += crowd * env_c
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

"""Música alegre (Do mayor, 112 bpm) para el capítulo 2: marimba, bajo, palmas, hi-hat y una melodía ligera."""
import json
import wave
import numpy as np

TMP = "/home/claude/matias_video2/tmp"
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
SR = 44100
DUR = TL["total"]
N = int(SR * DUR)
rng = np.random.default_rng(11)
mix = np.zeros((N, 2), dtype=np.float64)


def add(sig, t0, pan=0.0, gain=1.0):
    i0 = int(t0 * SR)
    if i0 >= N or i0 < 0:
        return
    sig = sig[: N - i0]
    l = gain * (1 - max(0, pan))
    r = gain * (1 + min(0, pan))
    mix[i0:i0 + len(sig), 0] += sig * l
    mix[i0:i0 + len(sig), 1] += sig * r


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def marimba(f, dur=0.9):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30) + 0.12 * np.sin(2 * np.pi * 2 * f * t)
    return s * np.exp(-t * 7.5) * np.minimum(1, t / 0.003)


def bell(f, dur=1.4):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 4) + 0.25 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 8)
    return s * np.exp(-t * 3.2) * np.minimum(1, t / 0.002)


def bass(f, dur=0.42):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    return s * np.exp(-t * 6) * np.minimum(1, t / 0.004)


def flute(f, dur=0.5):
    t = np.arange(int(SR * dur)) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)
    s = np.sin(2 * np.pi * f * t * vib) + 0.18 * np.sin(2 * np.pi * 2 * f * t * vib)
    env = np.minimum(1, t / 0.03) * np.exp(-t * 3.0) * np.minimum(1, (dur - t) / 0.08)
    return s * env


def kick():
    tn = np.arange(int(SR * 0.22)) / SR
    return np.sin(2 * np.pi * (110 * np.exp(-tn * 22) + 48) * tn) * np.exp(-tn * 11)


def clap():
    tn = np.arange(int(SR * 0.16)) / SR
    n = rng.standard_normal(len(tn))
    n = n - np.convolve(n, np.ones(6) / 6, mode="same")
    env = np.exp(-tn * 28) + 0.6 * np.exp(-np.maximum(tn - 0.012, 0) * 40) * (tn > 0.012)
    return n * env


def hat(open_=False):
    tn = np.arange(int(SR * (0.12 if open_ else 0.04))) / SR
    n = rng.standard_normal(len(tn))
    n = n - np.convolve(n, np.ones(4) / 4, mode="same")
    return n * np.exp(-tn * (22 if open_ else 90))


BPM = 112
beat = 60 / BPM
bar = 4 * beat
# C - G - Am - F (progresión luminosa)
prog = [
    dict(arp=[72, 76, 79, 84], root=36, motif=[79, 76, 79, 84], pad=[60, 64, 67]),
    dict(arp=[71, 74, 79, 83], root=43, motif=[79, 74, 78, 79], pad=[59, 62, 67]),
    dict(arp=[69, 72, 76, 81], root=45, motif=[76, 72, 76, 81], pad=[57, 60, 64]),
    dict(arp=[65, 69, 72, 77], root=41, motif=[77, 72, 74, 77], pad=[53, 57, 60]),
]
DRUMS_FROM = 2.0
t = 0.0
bar_i = 0
while t < DUR - 0.05:
    ch = prog[bar_i % 4]
    # intensidad por escena
    vol = 0.9
    for s_i in range(1, 6):
        if SC[s_i]["start"] <= t < SC[s_i]["start"] + SC[s_i]["dur"]:
            vol = {1: 0.85, 2: 0.78, 3: 0.92, 4: 1.0, 5: 1.05}[s_i]
    pat = [0, 1, 2, 3, 2, 1, 2, 3]
    for k, p in enumerate(pat):
        tt = t + k * beat / 2
        if tt < DUR:
            add(marimba(midi(ch["arp"][p])) * 0.20 * vol, tt, pan=-0.25 + 0.5 * (k % 2))
    # bajo: tiempos 1, 2.5 y 3
    for off, n in ((0, 0), (1.5, 12), (2, 0), (3.5, 7)):
        tt = t + off * beat
        if tt < DUR:
            add(bass(midi(ch["root"] + n)) * 0.30 * vol, tt)
    # melodía ligera (desde el 2.º compás)
    if bar_i >= 1:
        for k, n in enumerate(ch["motif"]):
            tt = t + k * beat
            if tt < DUR:
                add(flute(midi(n), 0.55) * 0.075 * vol, tt, pan=0.15)
    # batería suave
    if t >= DRUMS_FROM:
        for k in range(8):
            tt = t + k * beat / 2
            if tt >= DUR:
                break
            add(hat(k % 4 == 3) * 0.05 * vol, tt, pan=0.3)
        for off in (0, 2):
            if t + off * beat < DUR:
                add(kick() * 0.30 * vol, t + off * beat)
        for off in (1, 3):
            if t + off * beat < DUR:
                add(clap() * 0.11 * vol, t + off * beat, pan=-0.1)
    bar_i += 1
    t += bar

# campanitas al empezar cada escena (alegres, sin suspenso)
for i in (2, 3, 4, 5):
    s0 = SC[i]["start"] - 0.15
    for j, n in enumerate((84, 88, 91)):
        add(bell(midi(n)) * 0.07, s0 + j * 0.09, pan=0.2 - 0.2 * j)
# patada al balón en la escena 4 (el regate)
for tt in (SC[4]["start"] + 3.6, SC[4]["start"] + 4.4):
    tn = np.arange(int(SR * 0.25)) / SR
    thump = np.sin(2 * np.pi * (160 * np.exp(-tn * 25) + 55) * tn) * np.exp(-tn * 14)
    add((thump + rng.standard_normal(len(tn)) * np.exp(-tn * 70) * 0.4) * 0.6, tt)

# ---- voces
voice = np.zeros(N)
for key, ln in TL["lines"].items():
    with wave.open(f"{TMP}/v_{key}.wav") as w:
        y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    i0 = int((SC[ln["scene"]]["start"] + ln["t0"]) * SR)
    seg = y[: N - i0]
    voice[i0:i0 + len(seg)] += seg
m = np.convolve(np.abs(voice), np.ones(int(SR * 0.05)) / (SR * 0.05), mode="same") > 0.02
env = np.convolve(m.astype(float), np.hanning(int(SR * 0.3)) / np.hanning(int(SR * 0.3)).sum(), mode="same")
music = mix * (1 - 0.55 * env)[:, None]
out = music * 0.95 + voice[:, None] * 1.0
fi = np.minimum(1, np.arange(N) / (SR * 0.4))
fo = np.minimum(1, (N - np.arange(N)) / (SR * 1.2))
out *= (fi * fo)[:, None]
peak = np.abs(out).max()
out = out / peak * 0.89
with wave.open(f"{TMP}/audio.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
print("audio ok", round(peak, 2), "dur", DUR)

"""Música y efectos sintetizados para el capítulo 1 (55 s)."""
import json
import wave
import numpy as np

TMP = "/home/claude/matias_video/tmp"
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
SR = 44100
DUR = TL["total"]
N = int(SR * DUR)
rng = np.random.default_rng(7)
mix = np.zeros((N, 2), dtype=np.float64)


def add(sig, t0, pan=0.0, gain=1.0):
    i0 = int(t0 * SR)
    if i0 >= N:
        return
    sig = sig[: N - i0]
    l = gain * (1 - max(0, pan))
    r = gain * (1 + min(0, pan))
    mix[i0:i0 + len(sig), 0] += sig * l
    mix[i0:i0 + len(sig), 1] += sig * r


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def pluck(f, dur=1.6):
    t = np.arange(int(SR * dur)) / SR
    s = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2 * f * t) + 0.2 * np.sin(2 * np.pi * 3 * f * t)
         + 0.08 * np.sin(2 * np.pi * 4 * f * t))
    env = np.exp(-t * 4.2) * np.minimum(1, t / 0.004)
    return s * env


def pad(freqs, dur, fade=0.9):
    t = np.arange(int(SR * dur)) / SR
    s = sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t + 0.5) for f in freqs) / len(freqs)
    env = np.minimum(1, t / fade) * np.minimum(1, (dur - t) / fade)
    return s * env


def noise_swell(dur, lo=0.0, shape="up"):
    t = np.arange(int(SR * dur)) / SR
    n = rng.standard_normal(len(t))
    # filtro simple de promedio móvil para suavizar
    k = 40
    n = np.convolve(n, np.ones(k) / k, mode="same")
    env = (t / dur) ** 2 if shape == "up" else np.exp(-t * 6)
    return n * env


BPM = 84
beat = 60 / BPM
bar = 4 * beat
# Am - F - C - G (progresión emotiva)
chords = [
    ([57, 64, 69, 72], [45, 52, 57]),   # Am
    ([53, 60, 65, 69], [41, 48, 53]),   # F
    ([48, 55, 60, 64], [48, 55, 60]),   # C
    ([55, 62, 67, 71], [43, 50, 55]),   # G
]
pattern = [0, 1, 2, 3, 2, 1, 2, 3]
t = 0.0
bar_i = 0
while t < DUR:
    notes, padn = chords[bar_i % 4]
    # intensidad según la escena
    sec = t
    vol = 0.55 if sec < 3 else 0.5
    if SC[3]["start"] <= sec < SC[4]["start"]:
        vol = 0.42        # escena de la abuela: más íntima
    if sec >= SC[5]["start"]:
        vol = 0.62
    for k, p in enumerate(pattern):
        tt = t + k * beat / 2
        if tt >= DUR:
            break
        add(pluck(midi(notes[p] + (0 if sec < 47 else 0))) * 0.22 * vol, tt, pan=-0.2 + 0.4 * (k % 2))
    add(pad([midi(n) for n in padn], bar + 0.8) * 0.10 * vol, t)
    bar_i += 1
    t += bar

# pulso suave (bombo muy bajo) desde la escena 4 y tensión final
for k in range(int((SC[5]["start"] - SC[4]["start"]) / (beat * 2))):
    tt = SC[4]["start"] + k * beat * 2
    tn = np.arange(int(SR * 0.28)) / SR
    kick = np.sin(2 * np.pi * (90 * np.exp(-tn * 18) + 45) * tn) * np.exp(-tn * 9)
    add(kick * 0.20, tt)
for k in range(int((DUR - SC[5]["start"]) / (beat / 2))):
    tt = SC[5]["start"] + k * beat / 2
    tn = np.arange(int(SR * 0.2)) / SR
    kick = np.sin(2 * np.pi * (90 * np.exp(-tn * 18) + 45) * tn) * np.exp(-tn * 9)
    add(kick * (0.18 + 0.12 * (tt - SC[5]["start"]) / (DUR - SC[5]["start"])), tt)
add(noise_swell(DUR - SC[5]["start"] - 0.5) * 0.18, SC[5]["start"])

# efecto: patada al balón (0.4 s después de que la bola sale en 1.2 s)
tn = np.arange(int(SR * 0.25)) / SR
thump = np.sin(2 * np.pi * (160 * np.exp(-tn * 25) + 55) * tn) * np.exp(-tn * 14)
click = rng.standard_normal(len(tn)) * np.exp(-tn * 70) * 0.5
add((thump + click) * 0.9, 1.2)

# transiciones suaves entre escenas
for tt in [SC[i]["start"] - 0.25 for i in (2, 3, 4, 5)]:
    add(noise_swell(0.5, shape="up") * 0.12, tt)

# ---- voces
voice = np.zeros(N)
for key, ln in TL["lines"].items():
    with wave.open(f"{TMP}/v_{key}.wav") as w:
        y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    i0 = int((SC[ln["scene"]]["start"] + ln["t0"]) * SR)
    seg = y[: N - i0]
    voice[i0:i0 + len(seg)] += seg
# ducking: la música baja mientras alguien habla
m = np.convolve(np.abs(voice), np.ones(int(SR * 0.05)) / (SR * 0.05), mode="same") > 0.02
env = np.convolve(m.astype(float), np.hanning(int(SR * 0.35)) / np.hanning(int(SR * 0.35)).sum(), mode="same")
music = mix * (1 - 0.62 * env)[:, None]
out = music * 0.9 + voice[:, None] * 1.0
fi = np.minimum(1, np.arange(N) / (SR * 0.6))
fo = np.minimum(1, (N - np.arange(N)) / (SR * 1.2))
out *= (fi * fo)[:, None]
peak = np.abs(out).max()
out = out / peak * 0.89
pcm = (out * 32767).astype(np.int16)
with wave.open(f"{TMP}/audio.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("audio ok", round(peak, 2), "dur", DUR)

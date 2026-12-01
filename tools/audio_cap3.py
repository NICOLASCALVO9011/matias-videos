"""Música del capítulo 3: arranca enérgica (el disparo), se apaga con el silencio, y se vuelve íntima con la llamada."""
import json
import wave
import numpy as np

TMP = "/home/claude/matias_video3/tmp"
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
L = TL["lines"]
SR = 44100
DUR = TL["total"]
N = int(SR * DUR)
rng = np.random.default_rng(21)
mix = np.zeros((N, 2), dtype=np.float64)


def add(sig, t0, pan=0.0, gain=1.0):
    i0 = int(t0 * SR)
    if i0 >= N or i0 < 0:
        return
    sig = sig[: N - i0]
    mix[i0:i0 + len(sig), 0] += sig * gain * (1 - max(0, pan))
    mix[i0:i0 + len(sig), 1] += sig * gain * (1 + min(0, pan))


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def tone(f, dur, decay, harm=(1.0, 0.3, 0.1), att=0.004):
    t = np.arange(int(SR * dur)) / SR
    s = sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm))
    return s * np.exp(-t * decay) * np.minimum(1, t / att)


def marimba(f, dur=0.9):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30) + 0.12 * np.sin(2 * np.pi * 2 * f * t)
    return s * np.exp(-t * 7.5) * np.minimum(1, t / 0.003)


def bell(f, dur=1.4):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 4) + 0.25 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 8)
    return s * np.exp(-t * 3.2) * np.minimum(1, t / 0.002)


def bass(f, dur=0.5):
    return tone(f, dur, 5, (1.0, 0.3))


def flute(f, dur=0.8):
    t = np.arange(int(SR * dur)) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)
    s = np.sin(2 * np.pi * f * t * vib) + 0.15 * np.sin(2 * np.pi * 2 * f * t * vib)
    return s * np.minimum(1, t / 0.05) * np.exp(-t * 2.0) * np.minimum(1, (dur - t) / 0.1)


def pad(f, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.004 * t) + 0.2 * np.sin(2 * np.pi * 2 * f * t)
    return s * np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.6)


def kick():
    tn = np.arange(int(SR * 0.22)) / SR
    return np.sin(2 * np.pi * (110 * np.exp(-tn * 22) + 48) * tn) * np.exp(-tn * 11)


def clap():
    tn = np.arange(int(SR * 0.16)) / SR
    n = rng.standard_normal(len(tn))
    n = n - np.convolve(n, np.ones(6) / 6, mode="same")
    return n * (np.exp(-tn * 28) + 0.6 * np.exp(-np.maximum(tn - 0.012, 0) * 40) * (tn > 0.012))


def hat():
    tn = np.arange(int(SR * 0.04)) / SR
    n = rng.standard_normal(len(tn))
    return (n - np.convolve(n, np.ones(4) / 4, mode="same")) * np.exp(-tn * 90)


# acordes: (arpegio, raíz, motivo, pad)
C_ = dict(arp=[72, 76, 79, 84], root=36, motif=[79, 76, 79, 84], pad=[60, 64, 67])
G_ = dict(arp=[71, 74, 79, 83], root=43, motif=[79, 74, 78, 79], pad=[59, 62, 67])
Am = dict(arp=[69, 72, 76, 81], root=45, motif=[76, 72, 76, 81], pad=[57, 60, 64])
F_ = dict(arp=[65, 69, 72, 77], root=41, motif=[77, 72, 74, 77], pad=[53, 57, 60])
Dm = dict(arp=[62, 65, 69, 74], root=38, motif=[69, 65, 69, 74], pad=[50, 53, 57])
Em = dict(arp=[64, 67, 71, 76], root=40, motif=[71, 67, 71, 76], pad=[52, 55, 59])

# configuración por escena
CFG = {
    1: dict(bpm=112, prog=[C_, G_, Am, F_], drums=True, arp=0.20, mot=0.075, padg=0.0, vol=1.0, bassg=0.30),
    2: dict(bpm=112, prog=[Am, F_], drums=False, arp=0.14, mot=0.05, padg=0.05, vol=0.85, bassg=0.18),
    3: dict(bpm=84, prog=[Am, Dm], drums=False, arp=0.11, mot=0.06, padg=0.06, vol=0.8, bassg=0.16),
    4: dict(bpm=72, prog=[Am, F_, Dm, Em], drums=False, arp=0.09, mot=0.075, padg=0.07, vol=0.85, bassg=0.14),
    5: dict(bpm=96, prog=[Am, F_, C_, G_], drums="soft", arp=0.15, mot=0.07, padg=0.05, vol=0.95, bassg=0.24),
}
for sc, cfg in CFG.items():
    beat = 60 / cfg["bpm"]
    bar = 4 * beat
    s0, s1 = SC[sc]["start"], SC[sc]["start"] + SC[sc]["dur"]
    t, bi = s0, 0
    first_voice = min(v["t0"] for v in L.values() if v["scene"] == sc) + s0
    while t < s1 - 0.05:
        ch = cfg["prog"][bi % len(cfg["prog"])]
        pat = [0, 1, 2, 3, 2, 1, 2, 3]
        for k, p in enumerate(pat):
            tt = t + k * beat / 2
            if tt < s1:
                add(marimba(midi(ch["arp"][p])) * cfg["arp"] * cfg["vol"], tt, pan=-0.25 + 0.5 * (k % 2))
        for off, n in ((0, 0), (1.5, 12), (2, 0), (3.5, 7)):
            tt = t + off * beat
            if tt < s1:
                add(bass(midi(ch["root"] + n)) * cfg["bassg"] * cfg["vol"], tt)
        if cfg["padg"]:
            for n in ch["pad"]:
                add(pad(midi(n), min(bar, s1 - t)) * cfg["padg"] * 0.4 * cfg["vol"], t, pan=0.0)
        if bi >= 1 or sc != 1:
            for k, n in enumerate(ch["motif"]):
                tt = t + k * beat
                if tt < s1:
                    add(flute(midi(n), 0.9 if cfg["bpm"] < 100 else 0.55) * cfg["mot"] * cfg["vol"], tt, pan=0.15)
        if cfg["drums"] and t >= s0 + (2.0 if sc == 1 else 0.0):
            for k in range(8):
                tt = t + k * beat / 2
                if tt < s1:
                    add(hat() * 0.05 * cfg["vol"], tt, pan=0.3)
            for off in (0, 2):
                if t + off * beat < s1:
                    add(kick() * (0.30 if cfg["drums"] is True else 0.16) * cfg["vol"], t + off * beat)
            if cfg["drums"] is True:
                for off in (1, 3):
                    if t + off * beat < s1:
                        add(clap() * 0.11 * cfg["vol"], t + off * beat, pan=-0.1)
        bi += 1
        t += bar

# campanitas de cambio de escena solo en 3 y 5; en 2 y 4 el cambio es silencioso
for i, notes in ((3, (76, 72)), (5, (81, 84, 88))):
    s0 = SC[i]["start"] - 0.1
    for j, n in enumerate(notes):
        add(bell(midi(n)) * 0.06, s0 + j * 0.11, pan=0.2 - 0.2 * j)

# --- efectos
# disparo y gol (escena 1): patada, silbido del balón y red
ts = SC[1]["start"] + L["s1_c"]["t0"] + 1.5
tn = np.arange(int(SR * 0.25)) / SR
add((np.sin(2 * np.pi * (160 * np.exp(-tn * 25) + 55) * tn) * np.exp(-tn * 14) + rng.standard_normal(len(tn)) * np.exp(-tn * 70) * 0.4) * 0.7, ts)
tn = np.arange(int(SR * 0.7)) / SR
w = rng.standard_normal(len(tn))
w = np.convolve(w, np.ones(20) / 20, mode="same")
add(w * np.sin(np.pi * tn / 0.7) ** 2 * 0.5, ts + 0.05, gain=0.35)
tn = np.arange(int(SR * 0.45)) / SR
add(rng.standard_normal(len(tn)) * np.exp(-tn * 9) * 0.35 * (np.convolve(np.ones(len(tn)), np.ones(3) / 3, mode="same")), ts + 0.75, gain=0.5)
# la celebración se apaga (escena 2): dos campanas descendentes
tsw = SC[2]["start"] + L["s2_a"]["t0"] + 0.62 * (L["s2_a"]["t1"] - L["s2_a"]["t0"])
for j, n in enumerate((79, 72)):
    add(bell(midi(n), 1.8) * 0.09, tsw + 0.05 + j * 0.28, pan=0.1)
# teléfono sonando (escena 4)
s4 = SC[4]["start"]
for k in range(2):
    for j in range(4):
        tn = np.arange(int(SR * 0.09)) / SR
        f = 1046.5 if j % 2 == 0 else 880.0
        add(np.sin(2 * np.pi * f * tn) * np.minimum(1, (0.09 - tn) / 0.01) * 0.10, s4 + 0.25 + k * 0.85 + j * 0.1)

# --- voces y mezcla
voice = np.zeros(N)
for key, ln in L.items():
    with wave.open(f"{TMP}/v_{key}.wav") as w_:
        y = np.frombuffer(w_.readframes(w_.getnframes()), dtype=np.int16).astype(np.float64) / 32768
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
with wave.open(f"{TMP}/audio.wav", "wb") as w_:
    w_.setnchannels(2)
    w_.setsampwidth(2)
    w_.setframerate(SR)
    w_.writeframes((out * 32767).astype(np.int16).tobytes())
print("audio ok", round(peak, 2), "dur", DUR)

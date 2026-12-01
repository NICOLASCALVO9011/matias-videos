"""Intro de 5-6 s para cada capítulo: "Ayer tú decidiste. Ganó la opción X: ...".
Uso: python3 recap_intro.py SALIDA.mp4 LETRA "texto en pantalla" "texto hablado de la opción"
Ejemplo: python3 recap_intro.py intro2.mp4 A "Matías viaja a Bogotá con Don Hernán" "Matías viaja a Bogotá con Don Hernán"
"""
import math
import os
import subprocess
import sys
import wave

sys.path.insert(0, "/home/claude/matias_tools")
import numpy as np
import sherpa_onnx

import art2
import anim
import build as b
from anim import Spr, frames, render_video

OUT_MP4, LETTER, SCREEN, SPOKEN = sys.argv[1], sys.argv[2].upper(), sys.argv[3], sys.argv[4]
WORK = os.path.splitext(OUT_MP4)[0] + "_work"
os.makedirs(WORK, exist_ok=True)
b.TMP = WORK
art2.OUT = WORK
W, H = art2.W, art2.H
SR = 44100
TAU = 2 * math.pi

# ---------- voz (narrador) ----------
M = "/home/claude/tts_models"
d = f"{M}/kokoro-multi-lang-v1_0"
kok = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
    kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
        model=f"{d}/model.onnx", voices=f"{d}/voices.bin", tokens=f"{d}/tokens.txt",
        data_dir=f"{d}/espeak-ng-data", dict_dir=f"{d}/dict", lexicon=f"{d}/lexicon-us-en.txt", lang="es"),
    num_threads=2, provider="cpu")))


def trim(x, thr=0.012):
    idx = np.where(np.abs(x) > thr)[0]
    return x[idx[0]: idx[-1] + 1] if len(idx) else x


def say(text, speed=1.0):
    a = kok.generate(text, sid=53, speed=speed)
    x = trim(np.array(a.samples, dtype=np.float32))
    raw = f"{WORK}/raw.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(a.sample_rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    out = f"{WORK}/v.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", "aresample=44100", out], check=True)
    with wave.open(out) as w:
        y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    y = trim(y)
    return y / np.abs(y).max() * 0.9


p1 = say("Ayer, tú decidiste.", 0.98)
p2 = say(f"Ganó la opción {LETTER}. {SPOKEN}.", 1.1)
T1 = 0.3
T2 = T1 + len(p1) / SR + 0.2
END = T2 + len(p2) / SR
DUR = round(END + 0.5, 2)
print("voz1", round(len(p1) / SR, 2), "voz2", round(len(p2) / SR, 2), "total", DUR)
TP = T2 - 0.05  # el letrero "pop" cuando empieza "Ganó la opción"

# ---------- música ----------
N = int(SR * DUR)
mix = np.zeros((N, 2))


def add(sig, t0, pan=0.0, gain=1.0):
    i0 = int(t0 * SR)
    if i0 < 0 or i0 >= N:
        return
    sig = sig[: N - i0]
    mix[i0:i0 + len(sig), 0] += sig * gain * (1 - max(0, pan))
    mix[i0:i0 + len(sig), 1] += sig * gain * (1 + min(0, pan))


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def marimba(f, dur=0.8):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30) + 0.12 * np.sin(2 * np.pi * 2 * f * t)
    return s * np.exp(-t * 7.5) * np.minimum(1, t / 0.003)


def bell(f, dur=1.4):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 4) + 0.25 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 8)
    return s * np.exp(-t * 3.2) * np.minimum(1, t / 0.002)


beat = 60 / 100
prog = [[72, 76, 79, 76], [71, 74, 79, 74], [69, 72, 76, 72], [65, 69, 72, 69]]
t, k = 0.0, 0
while t < DUR - 0.2:
    ch = prog[(k // 4) % 4]
    add(marimba(midi(ch[k % 4])) * 0.16, t, pan=-0.2 + 0.4 * (k % 2))
    t += beat / 2
    k += 1
for j, n in enumerate((79, 84, 88)):  # campanitas al revelar la opción
    add(bell(midi(n)) * 0.09, TP + j * 0.09, pan=0.2 - 0.2 * j)
add(bell(midi(72)) * 0.07, 0.15)
voice = np.zeros(N)
for p, t0 in ((p1, T1), (p2, T2)):
    i0 = int(t0 * SR)
    voice[i0:i0 + len(p)] += p[: N - i0]
m = np.convolve(np.abs(voice), np.ones(int(SR * 0.05)) / (SR * 0.05), mode="same") > 0.02
env = np.convolve(m.astype(float), np.hanning(int(SR * 0.3)) / np.hanning(int(SR * 0.3)).sum(), mode="same")
out = mix * (1 - 0.55 * env)[:, None] * 0.95 + voice[:, None]
fi = np.minimum(1, np.arange(N) / (SR * 0.3))
fo = np.minimum(1, (N - np.arange(N)) / (SR * 0.5))
out *= (fi * fo)[:, None]
out = out / np.abs(out).max() * 0.89
with wave.open(f"{WORK}/audio.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes())

# ---------- imagen ----------
c = art2.C()
c.grad(0, 1920, (26, 30, 84), (22, 70, 104))
c.glow(540, 880, 1300, (250, 204, 60), 0.45)
for a in range(0, 360, 20):  # rayos suaves
    r0, r1 = 120, 1500
    a0, a1 = math.radians(a), math.radians(a + 7)
    c.poly([(540 + r0 * math.cos(a0), 880 + r0 * math.sin(a0)), (540 + r1 * math.cos(a0), 880 + r1 * math.sin(a0)),
            (540 + r1 * math.cos(a1), 880 + r1 * math.sin(a1))], (255, 236, 160, 22))
c.blur(3)
c.save("plate", shift=0, vignette=0.4)
# portada: el título ya está dibujado en el primer fotograma (nunca negro)
from PIL import Image, ImageDraw, ImageFont
_im = Image.open(f"{WORK}/plate.png").convert("RGB")
_d = ImageDraw.Draw(_im)
_d.text((540, 250), "MATÍAS", font=ImageFont.truetype(b.FB, 170), fill=(255, 255, 255), anchor="mm", stroke_width=11, stroke_fill=(40, 20, 50))
_d.text((540, 400), "TÚ DECIDES", font=ImageFont.truetype(b.FB, 96), fill=(250, 204, 21), anchor="mm", stroke_width=9, stroke_fill=(40, 20, 50))
_im.save(f"{WORK}/plate.png")


def badge(cc):
    cc.rr(540 - 190, 880 - 190, 540 + 190, 880 + 190, 70, (0, 0, 0, 60))
    cc.rr(540 - 180, 880 - 180, 540 + 180, 880 + 180, 64, (250, 204, 21))
    cc.rr(540 + 20, 880 - 176, 540 + 180, 880 + 180, 64, (214, 164, 10, 150))
    cc.text(540, 892, LETTER, 270, (30, 24, 10))


def star(cc):
    k = 0.28
    s = 40
    cc.poly([(100, 100 - s), (100 + s * k, 100 - s * k), (100 + s, 100), (100 + s * k, 100 + s * k), (100, 100 + s),
             (100 - s * k, 100 + s * k), (100 - s, 100), (100 - s * k, 100 - s * k)], (255, 244, 170, 255))


bd = Spr(badge, 0)
st = Spr(star, 0)


def pop(t):
    u = (t - TP) / 0.5
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0 + 0.02 * math.sin(TAU * (t - TP) / 1.6)
    c1 = 1.70158
    return 1 + (c1 + 1) * (u - 1) ** 3 + c1 * (u - 1) ** 2


def badge_l(fr, t, f):
    s = pop(t)
    if s > 0.02:
        bd.draw(fr, bd.c0[0], bd.c0[1], scale=s, alpha=min(1.0, s * 2))


def stars_l(fr, t, f):
    if t < TP:
        return
    for k in range(10):
        ph = ((t - TP) * 0.9 + k * 0.1) % 1.0
        ang = TAU * (k / 10) + (t - TP) * 0.4
        rad = 250 + 330 * ph
        st.draw(fr, 540 + rad * math.cos(ang), 880 + rad * math.sin(ang) * 0.9, scale=0.4 + 0.7 * math.sin(math.pi * ph),
                alpha=math.sin(math.pi * ph), angle=ph * 90)


# ---------- subtítulos ----------
yellow = dict(fg=(30, 24, 10), bg=(250, 204, 21, 250))
t_a, wa, ha = b.C("r_ayer", "AYER TÚ DECIDISTE", dict(fg=(255, 255, 255), bg=(0, 0, 0, 0)), size=84, maxw=1000, sw=8)
t_g, wg, hg = b.C("r_gano", f"GANÓ LA OPCIÓN {LETTER}", yellow, size=68, maxw=1000)
t_o, wo, ho = b.C("r_op", SCREEN, b.VO, size=54, maxw=900)
items = [(t_a, wa, ha, 540, 600, 0.15, DUR),
         (t_g, wg, hg, 540, 1230, TP, DUR),
         (t_o, wo, ho, 540, 1420, T2 + 1.0, DUR)]
vid = render_video(0, DUR, (1.0, 1.06), (0.5, 0.5), (0.5, 0.5), items, frames(f"{WORK}/plate.png", DUR, [badge_l, stars_l]), WORK, fade_in=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", f"{WORK}/audio.wav", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest",
                "-movflags", "+faststart", OUT_MP4], check=True)
print("intro", OUT_MP4, DUR)

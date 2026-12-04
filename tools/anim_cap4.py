"""Capítulo 4 (PRUEBA, rama B) animado. Uso: python3 anim_cap4.py 1 2 3 4 5
Novedades frente al cap 3: brazos articulados (ArmRig), luces del bus en movimiento, vapor, estrellitas de mareo."""
import json
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import anim
import art2
import art_cap2 as A2
import art_cap3 as A3
import art_cap4 as A
from anim import HeadActor, Spr, voice_env, frames, render_video, to_sprite, lit
from PIL import Image

TMP = "/home/claude/matias_video4/tmp"
PL = "/home/claude/matias_video4/plates"
os.makedirs(PL, exist_ok=True)
art2.OUT = PL
anim.install(A, A2)
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
L = TL["lines"]
TAU = 2 * math.pi


def env(i, v):
    return voice_env(TL, i, v, SC[i]["dur"], TMP)


class ArmRig:
    """Brazo con pivote en el hombro: se dibuja aparte y se gira para animarlo."""

    def __init__(self, drawfn, shift, pad=330):
        holder = {}

        def d(c):
            holder["sh"] = drawfn(c)
        d(art2.C())  # solo para conocer el hombro
        px, py = holder["sh"]
        box = (max(0, int(px - pad)), max(0, int(py - pad)), min(art2.W, int(px + pad)), min(art2.H, int(py + pad)))
        im, box, _ = to_sprite(d, box)
        self.im = lit(im, px, py)
        self.pivot = (px - box[0], py - box[1])
        self.pos = (box[0], box[1] - shift)

    def draw(self, frame, angle=0.0, dx=0.0, dy=0.0):
        im = self.im.rotate(angle, resample=Image.BICUBIC, center=self.pivot)
        frame.paste(im, (int(self.pos[0] + dx), int(self.pos[1] + dy)), im)


def mood_cap(cap, mood):
    cx, cy, sc, a, k = cap
    return (cx, cy, sc, tuple(a[:3]) + (mood,), k)


def swap(h1, h2, tsw):
    def layer(fr, t, f):
        (h1 if t < tsw else h2)(fr, t, f)
    return layer


def hand(frame, cx, cy, length, ang_deg, col=(200, 40, 50), w=6):
    from PIL import ImageDraw
    a = math.radians(ang_deg - 90)
    ImageDraw.Draw(frame).line([(cx, cy), (cx + length * math.cos(a), cy + length * math.sin(a))], fill=col, width=w)


def prepare(i):
    shift = 0 if i in (3, 4) else 150
    caps = anim.capturing(getattr(A, f"scene{i}"))
    plate = f"{PL}/s{i}.png"
    layers, vib = [], 0
    star = Spr(lambda c: A3.star(c, 300, 300, 26, (255, 236, 150, 240)), 0)
    if i == 1:
        layers = [HeadActor(caps[0], env(1, "C"), 1, shift), HeadActor(caps[1], env(1, "M"), 2, shift),
                  HeadActor(caps[2], env(1, "S"), 3, shift)]
    elif i == 2:
        stir = ArmRig(A.scene3_arm_stir, shift)
        puff = Spr(lambda c: c.glow(300, 300, 46, (255, 255, 255), 0.9), 0)
        td = L["s2_c"]["t0"]
        hab = HeadActor(caps[0], env(2, "A"), 5, shift)
        hm1 = HeadActor(caps[1], env(2, "M"), 6, shift)
        hm2 = HeadActor(mood_cap(caps[1], "worry"), None, 7, shift)

        def arms(fr, t, f):
            k = 1.0 if t < td else max(0.0, 1 - (t - td) / 0.5)
            stir.draw(fr, angle=6 * k * math.sin(TAU * t * 1.1), dx=7 * k * math.cos(TAU * t * 1.1), dy=3 * k * math.sin(TAU * t * 1.1))

        def steam(fr, t, f):
            for k in range(6):
                age = (t / 2.6 + k / 6.0) % 1.0
                x = 495 + 26 * math.sin(TAU * (age * 1.5 + k * 0.3))
                y = 1186 - shift - age * 300
                puff.draw(fr, x, y, scale=0.6 + age * 1.0, alpha=min(1.0, age * 5) * (1 - age) * 0.7)

        def dizzy(fr, t, f):
            if t < td - 0.1:
                return
            for k in range(3):
                a_ = TAU * ((t - td) / 1.5 + k / 3.0)
                star.draw(fr, 230 + 95 * math.cos(a_), 690 + 24 * math.sin(a_), scale=0.9 + 0.2 * math.sin(a_), angle=t * 120)
        layers = [arms, steam, hab, swap(hm1, hm2, td - 0.1), dizzy]
    elif i == 3:
        hm = HeadActor(caps[0], env(3, "M"), 8, shift)
        hab = HeadActor(caps[1], env(3, "A"), 9, shift)

        def tick(fr, t, f):
            hand(fr, 640, 330, 120, t * 12)
        layers = [hm, hab, tick]
        vib = 1
    elif i == 4:
        hs = [HeadActor(caps[k], None, 10 + k, shift) for k in range(4)]
        layers = hs
    return plate, layers, vib


_cache = {}


def my_scene(idx, dur, zoom, fx, fy, items, ball=False):
    if idx not in _cache:
        _cache[idx] = prepare(idx)
    plate, layers, vib = _cache[idx]
    return render_video(idx, dur, zoom, fx, fy, items, frames(plate, dur, layers, vib), TMP)


if __name__ == "__main__":
    import build_cap4
    build_cap4.scene = my_scene
    build_cap4.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4])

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


def prepare(i):
    shift = 0 if i in (2, 5) else 150
    caps = anim.capturing(getattr(A, f"scene{i}"))
    plate = f"{PL}/s{i}.png"
    layers, vib = [], 0
    if i == 1:
        layers = [HeadActor(caps[0], env(1, "M"), 1, shift), HeadActor(caps[1], env(1, "A"), 2, shift)]
    elif i == 2:
        dot = Spr(lambda c: c.glow(300, 300, 64, (255, 214, 140), 1.0), 0)
        far = [(k * 131 % 880, 380 + (k * 71) % 260, 0.5 + (k % 3) * 0.15) for k in range(9)]
        near = [(k * 197 % 880, 640 + (k * 53) % 300, 1.1 + (k % 3) * 0.3) for k in range(6)]

        def lights(fr, t, f):
            for spd, arr, al in ((90, far, 0.8), (260, near, 1.0)):
                for (x0, y, s) in arr:
                    x = 120 + ((x0 - spd * t) % 880)
                    fade = min(1.0, (x - 110) / 70, (980 - x) / 70)
                    if fade > 0.02:
                        dot.draw(fr, x, y, scale=s, alpha=al * max(0, fade))
        layers = [lights, HeadActor(caps[0], None, 3, shift), HeadActor(caps[1], env(2, "A"), 4, shift)]
        vib = 2
    elif i == 3:
        stir = ArmRig(A.scene3_arm_stir, shift)
        wave = ArmRig(A.scene3_arm_wave, shift)
        puff = Spr(lambda c: c.glow(300, 300, 46, (255, 255, 255), 0.9), 0)
        hab = HeadActor(caps[0], env(3, "A"), 5, shift)
        hmat = HeadActor(caps[1], env(3, "M"), 6, shift)

        def arms(fr, t, f):
            stir.draw(fr, angle=6 * math.sin(TAU * t * 1.1), dx=7 * math.cos(TAU * t * 1.1), dy=3 * math.sin(TAU * t * 1.1))
            wave.draw(fr, angle=15 * math.sin(TAU * t * 1.5))

        def steam(fr, t, f):
            for k in range(6):
                age = (t / 2.6 + k / 6.0) % 1.0
                x = 495 + 26 * math.sin(TAU * (age * 1.5 + k * 0.3))
                y = 1186 - shift - age * 300
                puff.draw(fr, x, y, scale=0.6 + age * 1.0, alpha=min(1.0, age * 5) * (1 - age) * 0.7)
        layers = [arms, steam, hab, hmat]
    elif i == 4:
        layers = [HeadActor(caps[0], env(4, "C"), 7, shift), HeadActor(caps[1], env(4, "S"), 8, shift),
                  HeadActor(caps[2], env(4, "M"), 9, shift)]
    elif i == 5:
        hs = [HeadActor(caps[k], None, 10 + k, shift) for k in range(4)]
        star = Spr(lambda c: A3.star(c, 300, 300, 26, (255, 236, 150, 240)), 0)

        def dizzy(fr, t, f):
            if t < 0.3 or t > SC[5]["dur"] - 0.2:
                return
            for k in range(3):
                a = TAU * (t / 1.6 + k / 3.0)
                star.draw(fr, 790 + 105 * math.cos(a), 1318 + 26 * math.sin(a), scale=0.9 + 0.2 * math.sin(a), angle=t * 120)
        layers = hs + [dizzy]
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
    build_cap4.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5])

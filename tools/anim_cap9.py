"""Capítulo 9 animado. Uso: python3 anim_cap4.py 1 2 3 4 5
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
import art_cap9 as A
from anim import HeadActor, Spr, voice_env, frames, render_video, to_sprite, lit
from PIL import Image

TMP = "/home/claude/matias_video9/tmp"
PL = "/home/claude/matias_video9/plates"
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
    plate = f"{PL}/s{i}.png"
    layers, vib = [], 0
    if i in (3, 4):
        shift = 150
        art2.OUT = PL
        A.scene3() if i == 3 else A.scene4()
        dur = SC[i]["dur"]

        def run_body(c):
            c.ell(400, 1522, 200, 30, (0, 0, 0, 60))
            art2.matias_run(c, 400, 1500, 1.1, mood="determined")
        body = Spr(run_body, shift)
        ball = Spr(lambda c: art2.ball(c, 620, 1486, 54), shift)
        ts = 0.45
        FL = 0.55
        gx, gy = (785, 790) if i == 3 else (700, 800)
        arc = 280 if i == 3 else 160
        x_start = -150 if i == 3 else -260

        def rig(t):
            u = min(1.0, t / ts)
            dx = x_start + (330 if i == 3 else 360) * u + (60 * (t - ts) if t > ts else 0)
            return dx, -12 * abs(math.sin(TAU * t * 2.6))
        head = HeadActor(body.caps[0], None, 2 + i, shift, off=rig)

        def pre(t):
            dx, dy = rig(t)
            return (ball.c0[0] + dx + 20 + 14 * math.sin(TAU * t * 1.05), ball.c0[1] - 34 * abs(math.sin(TAU * t * 2.1 + 1.0)))

        def body_l(fr, t, f):
            dx, dy = rig(t)
            body.draw(fr, body.c0[0] + dx, body.c0[1] + dy)

        def ball_l(fr, t, f):
            if t < ts:
                x, y = pre(t)
                ball.draw(fr, x, y, angle=-t * 260)
                return
            x0, y0 = pre(ts)
            u = min(1.0, (t - ts) / FL)
            x = x0 + (gx - x0) * u
            y = y0 + (gy - y0) * u - arc * math.sin(math.pi * u)
            ball.draw(fr, x, y, scale=1 - 0.58 * u, angle=-t * 520)
        white = Image.new("RGB", (art2.W, art2.H), (255, 255, 255))

        def flash(fr, t, f):
            d = t - (ts + FL)
            if 0 <= d < 0.3:
                fr.paste(Image.blend(fr, white, 0.42 * (1 - d / 0.3)))
        layers = [body_l, head, ball_l, flash]
        return plate, layers, vib
    shift = 0
    caps = anim.capturing(getattr(A, f"scene{i}"))
    if i == 1:
        layers = [HeadActor(caps[0], env(1, "M"), 1, shift), HeadActor(caps[1], None, 2, shift)]
    elif i == 2:
        layers = [HeadActor(caps[0], env(2, "M"), 3, shift), HeadActor(caps[1], env(2, "C"), 4, shift)]
    elif i in (5, 6):
        layers = [HeadActor(caps[0], env(i, "R"), 5, shift), HeadActor(caps[1], env(i, "C"), 6, shift)]
    elif i == 7:
        layers = [HeadActor(caps[k], None, 20 + k, shift) for k in range(len(caps))]
    return plate, layers, vib


_cache = {}


def my_scene(idx, dur, zoom, fx, fy, items, ball=False):
    if idx not in _cache:
        _cache[idx] = prepare(idx)
    plate, layers, vib = _cache[idx]
    return render_video(idx, dur, zoom, fx, fy, items, frames(plate, dur, layers, vib), TMP, fade_in=False, fade_out=(idx == 7))


if __name__ == "__main__":
    import build_cap9
    build_cap9.scene = my_scene
    build_cap9.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6, 7])

"""Capítulo 3 (rama B) animado. Uso: python3 anim_cap3.py 1 2 3 4 5"""
import json
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import anim
import art2
import art_cap2 as A2
import art_cap3 as A
from anim import HeadActor, Spr, voice_env, frames, render_video

TMP = "/home/claude/matias_video3/tmp"
PL = "/home/claude/matias_video3/plates"
os.makedirs(PL, exist_ok=True)
art2.OUT = PL
A.SPLIT = True
anim.install(A, A2)
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
L = TL["lines"]
TAU = 2 * math.pi


def env(i, v):
    return voice_env(TL, i, v, SC[i]["dur"], TMP)


def mood_cap(cap, mood):
    cx, cy, sc, a, k = cap
    return (cx, cy, sc, tuple(a[:3]) + (mood,), k)


def swap(h1, h2, tsw):
    """Dibuja h1 antes de tsw y h2 después (cambio de gesto)."""
    def layer(fr, t, f):
        (h1 if t < tsw else h2)(fr, t, f)
    return layer


def prepare(i):
    shift = 0 if i == 5 else 150
    caps = anim.capturing(getattr(A, f"scene{i}"))
    plate = f"{PL}/s{i}.png"
    dur = SC[i]["dur"]
    layers, vib = [], 0
    if i == 1:
        santi = HeadActor(caps[0], env(1, "S"), 1, shift)

        def run_body(c):
            c.ell(400, 1522, 200, 30, (0, 0, 0, 60))
            art2.matias_run(c, 400, 1500, 1.1, mood="determined")
        body = Spr(run_body, shift)
        ball = Spr(lambda c: art2.ball(c, 620, 1486, 38), shift)
        rig = lambda t: (30 * math.sin(TAU * t / 2.6) + 70 * (t / dur), -10 * abs(math.sin(TAU * t * 2.1)))
        head = HeadActor(body.caps[0], env(1, "M"), 2, shift, off=rig)
        ts = L["s1_c"]["t0"] + 1.5      # momento del disparo
        gx, gy = 785, 790               # centro del arco
        FL = 0.75

        def pre(t):
            dx, dy = rig(t)
            return (ball.c0[0] + dx + 20 + 14 * math.sin(TAU * t * 1.05),
                    ball.c0[1] - 34 * abs(math.sin(TAU * t * 2.1 + 1.0)))

        def body_l(fr, t, f):
            dx, dy = rig(t)
            body.draw(fr, body.c0[0] + dx, body.c0[1] + dy)

        def ball_l(fr, t, f):
            if t < ts:
                x, y = pre(t)
                ball.draw(fr, x, y, angle=-t * 200)
                return
            x0, y0 = pre(ts)
            u = min(1.0, (t - ts) / FL)
            x = x0 + (gx - x0) * u
            y = y0 + (gy - y0) * u - 280 * math.sin(math.pi * u)
            ball.draw(fr, x, y, scale=1 - 0.58 * u, angle=-t * 420)
        layers = [santi, body_l, head, ball_l]
    elif i == 2:
        def up(c):
            c.ell(380, 1522, 200, 30, (0, 0, 0, 60))
            A.matias_cheer(c, 380, 1500, 1.2, "open")

        def down(c):
            c.ell(380, 1522, 200, 30, (0, 0, 0, 60))
            art2.matias_stand(c, 380, 1500, 1.2, mood="worry")
        bu, bd = Spr(up, shift), Spr(down, shift)
        tsw = L["s2_a"]["t0"] + 0.62 * (L["s2_a"]["t1"] - L["s2_a"]["t0"])
        ev = env(2, "M")
        hu = HeadActor(bu.caps[0], ev, 3, shift)
        hd = HeadActor(bd.caps[0], ev, 4, shift)
        santi = HeadActor(caps[0], env(2, "S"), 5, shift)
        st = Spr(lambda c: A.star(c, 300, 300, 40), shift)

        def bodies(fr, t, f):
            b = bu if t < tsw else bd
            b.draw(fr, b.c0[0], b.c0[1] + (-6 * abs(math.sin(TAU * t * 2.2)) if t < tsw else 0))

        def stars(fr, t, f):
            if t > tsw + 0.2:
                return
            for k, (x, y, s) in enumerate(((170, 400, 1.0), (590, 400, 0.8), (380, 380, 1.2), (110, 700, 0.7), (650, 720, 0.7))):
                ph = (t * 1.6 + k * 0.37) % 1.0
                st.draw(fr, x, y - ph * 60, scale=s * (0.6 + 0.6 * math.sin(math.pi * ph)),
                        alpha=min(1.0, max(0.0, (tsw + 0.2 - t) * 2)) * math.sin(math.pi * ph), angle=ph * 60)
        layers = [santi, bodies, swap(hu, hd, tsw), stars]
    elif i == 3:
        car = HeadActor(caps[0], env(3, "C"), 6, shift)
        h_smile = HeadActor(caps[1], None, 7, shift)
        h_worry = HeadActor(mood_cap(caps[1], "worry"), None, 8, shift)
        layers = [car, swap(h_smile, h_worry, L["s3_b"]["t0"] - 0.1)]
    elif i == 4:
        her = HeadActor(caps[0], env(4, "H"), 9, shift)
        mat = HeadActor(caps[1], env(4, "M"), 10, shift)
        layers = [her, mat]
    elif i == 5:
        ha = HeadActor(caps[0], None, 11, shift)
        hb = HeadActor(caps[1], None, 12, shift)
        hc = HeadActor(caps[2], None, 13, shift)
        hd = HeadActor(caps[3], None, 14, shift)
        heart = Spr(lambda c: A2.heart(c, 300, 300, 22, (236, 90, 120, 255)), shift)
        specs = [(700, 0.0, 0.8), (790, 0.4, 1.0), (880, 0.7, 0.7)]

        def hearts(fr, t, f):
            for x0, off, sz in specs:
                age = (t / 3.2 + off) % 1.0
                al = min(1.0, age * 6, (1 - age) * 3)
                heart.draw(fr, x0 + 16 * math.sin(TAU * (age * 2 + off)), 1330 - age * 260, scale=sz, alpha=al)
        layers = [ha, hb, hc, hd, hearts]
    return plate, layers, vib


_cache = {}


def my_scene(idx, dur, zoom, fx, fy, items, ball=False):
    if idx not in _cache:
        _cache[idx] = prepare(idx)
    plate, layers, vib = _cache[idx]
    return render_video(idx, dur, zoom, fx, fy, items, frames(plate, dur, layers, vib), TMP)


if __name__ == "__main__":
    import build_cap3
    build_cap3.scene = my_scene
    build_cap3.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5])

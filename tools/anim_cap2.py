"""Capítulo 2 animado: boca sincronizada, parpadeo, movimiento de cabeza y escenas con acción.
Uso: python3 anim_cap2.py 1 2 3 4 5"""
import json
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import anim
import art2
import art_cap2 as A
from anim import HeadActor, Spr, voice_env, frames, render_video

TMP = "/home/claude/matias_video2/tmp"
PL = "/home/claude/matias_video2/plates"
os.makedirs(PL, exist_ok=True)
art2.OUT = PL
A.SPLIT = True
anim.install(A)
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}
TAU = 2 * math.pi


def env(i, v):
    return voice_env(TL, i, v, SC[i]["dur"], TMP)


def prepare(i):
    """Devuelve (plantilla.png, capas, vibración)."""
    shift = 0 if i == 5 else 150
    caps = anim.capturing(getattr(A, f"scene{i}"))  # guarda la plantilla sin cabezas
    plate = f"{PL}/s{i}.png"
    dur = SC[i]["dur"]
    layers, vib = [], 0
    if i == 1:
        layers = [HeadActor(caps[0], env(1, "M"), 1, shift), HeadActor(caps[1], env(1, "H"), 2, shift)]
        vib = 2  # vibración del bus
    elif i == 2:
        layers = [HeadActor(caps[0], env(2, "M"), 3, shift)]
        heart = Spr(lambda c: A.heart(c, 300, 300, 26, (236, 90, 120, 255)))
        specs = [(110, 0.00, 0.8), (260, 0.35, 1.1), (440, 0.62, 0.9), (640, 0.18, 1.3), (820, 0.8, 1.0), (980, 0.5, 0.8)]

        def hearts(fr, t, f):
            for x0, off, sz in specs:
                age = (t / 4.0 + off) % 1.0
                al = min(1.0, age * 6, (1 - age) * 3)
                heart.draw(fr, x0 + 28 * math.sin(TAU * (age * 2 + off)), 1480 - age * 720, scale=sz, alpha=al)
        layers.append(hearts)
    elif i == 3:
        layers = [HeadActor(caps[0], env(3, "M"), 4, shift), HeadActor(caps[1], env(3, "S"), 5, shift)]
    elif i == 4:
        carolina = HeadActor(caps[0], env(4, "C"), 6, shift)

        def run_body(c):
            c.ell(540, 1522, 200, 30, (0, 0, 0, 60))
            c.ell(480, 1480, 120, 34, (230, 210, 150, 130))
            A.matias_run(c, 560, 1500, 1.1, mood="smile")
        body = Spr(run_body, shift)
        hcap = body.caps[0]
        ball = Spr(lambda c: A.ball(c, 770, 1486, 38), shift)

        def rig(t):
            return (45 * math.sin(TAU * t / 2.6) + 40 * (t / dur), -10 * abs(math.sin(TAU * t * 2.1)))
        head = HeadActor(hcap, env(4, "M"), 7, shift, off=rig)

        def body_l(fr, t, f):
            dx, dy = rig(t)
            body.draw(fr, body.c0[0] + dx, body.c0[1] + dy)

        def ball_l(fr, t, f):
            dx, dy = rig(t)
            hop = -34 * abs(math.sin(TAU * t * 2.1 + 1.0))
            ball.draw(fr, ball.c0[0] + dx + 20 + 14 * math.sin(TAU * t * 1.05), ball.c0[1] + hop, angle=-t * 200)
        layers = [carolina, body_l, head, ball_l]
    elif i == 5:
        layers = [HeadActor(caps[0], None, 8, shift), HeadActor(caps[1], None, 9, shift)]
        ballA = Spr(lambda c: A.ball(c, 540, 664, 36), shift)

        def ballA_l(fr, t, f):
            u = (t % 1.8) / 1.8
            x = 420 + 240 * u
            y = 800 - 140 * math.sin(math.pi * u)
            al = min(1.0, u * 8, (1 - u) * 8)
            ballA.draw(fr, x, y, alpha=al, angle=-t * 260)
        def b_body(c):
            c.ell(540, 1830, 250, 34, (0, 0, 0, 60))
            A.matias_run(c, 400, 1810, 0.82, mood="determined")
        bodyB = Spr(b_body, shift)
        ballB = Spr(lambda c: A.ball(c, 650, 1700, 34), shift)

        def rigB(t):
            return (12 * math.sin(TAU * t / 2.4), -5 * abs(math.sin(TAU * t / 1.2)))
        headB = HeadActor(bodyB.caps[0], None, 10, shift, off=rigB)

        def bodyB_l(fr, t, f):
            dx, dy = rigB(t)
            bodyB.draw(fr, bodyB.c0[0] + dx, bodyB.c0[1] + dy)

        def ballB_l(fr, t, f):
            p = (t % 2.4) / 2.4
            if p < 0.2:
                x, y, s = 650, 1700, 1.0
            elif p < 0.65:
                u = (p - 0.2) / 0.45
                x, y, s = 650 + 210 * u, 1700 - 485 * u - 220 * math.sin(math.pi * u), 1 - 0.45 * u
            else:
                x, y, s = 860, 1215, 0.55
            ballB.draw(fr, ballB.c0[0] + x - 650, ballB.c0[1] + y - 1700, scale=s, angle=-t * 300)
        layers = [layers[0], layers[1], ballA_l, bodyB_l, headB, ballB_l]
    return plate, layers, vib


_cache = {}


def my_scene(idx, dur, zoom, fx, fy, items, ball=False):
    if idx not in _cache:
        _cache[idx] = prepare(idx)
    plate, layers, vib = _cache[idx]
    return render_video(idx, dur, zoom, fx, fy, items, frames(plate, dur, layers, vib), TMP)


if __name__ == "__main__":
    import build_cap2
    build_cap2.scene = my_scene
    build_cap2.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5])

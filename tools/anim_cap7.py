"""Capítulo 7 animado. Uso: python3 anim_cap7.py 1 2 3 4 5 6"""
import json
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import anim
import art2
import art_cap2 as A2
import art_cap3 as A3
import art_cap7 as A
from anim import HeadActor, Spr, voice_env, frames, render_video, to_sprite, lit
from PIL import Image

TMP = "/home/claude/matias_video7/tmp"
PL = "/home/claude/matias_video7/plates"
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
    shift = 150 if i == 3 else 0
    caps = anim.capturing(getattr(A, f"scene{i}"))
    plate = f"{PL}/s{i}.png"
    layers, vib = [], 0
    if i in (1, 2):   # Matías, abuela
        layers = [HeadActor(caps[0], env(i, "M"), 1 + i, shift), HeadActor(caps[1], env(i, "A"), 3 + i, shift)]
    elif i == 3:      # Carolina, Santi
        layers = [HeadActor(caps[0], env(3, "C"), 7, shift), HeadActor(caps[1], None, 8, shift)]
    elif i in (4, 5):  # abuela, Matías, Santi
        layers = [HeadActor(caps[0], env(i, "A"), 9 + i, shift), HeadActor(caps[1], None, 11 + i, shift),
                  HeadActor(caps[2], env(i, "S"), 13 + i, shift)]
    elif i == 6:
        layers = [HeadActor(caps[k], None, 20 + k, shift) for k in range(len(caps))]
    return plate, layers, vib


_cache = {}


def my_scene(idx, dur, zoom, fx, fy, items, ball=False):
    if idx not in _cache:
        _cache[idx] = prepare(idx)
    plate, layers, vib = _cache[idx]
    return render_video(idx, dur, zoom, fx, fy, items, frames(plate, dur, layers, vib), TMP, fade_in=False, fade_out=(idx == 6))


if __name__ == "__main__":
    import build_cap7
    build_cap7.scene = my_scene
    build_cap7.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6])

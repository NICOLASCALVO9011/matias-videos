"""Capítulo 10 animado. Uso: python3 anim_cap11.py [escenas]"""
import json
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import anim
import art2
import art_cap2 as A2
import art_cap10 as A10
import art_cap11 as A
from anim import HeadActor, voice_env, frames, render_video

TMP = "/home/claude/matias_video11/tmp"
PL = "/home/claude/matias_video11/plates"
os.makedirs(PL, exist_ok=True)
art2.OUT = PL
anim.install(A, A2, A.A6, A.A7, A.A9, A10)
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}


def env(i, v):
    return voice_env(TL, i, v, SC[i]["dur"], TMP)


def prepare(i):
    plate = f"{PL}/s{i}.png"
    shift, vib = 0, 0
    art2.OUT = PL
    A.A6.art2.OUT = PL
    A10.art2.OUT = PL
    caps = anim.capturing(getattr(A, f"scene{i}"))
    if i in (1, 2):
        layers = [HeadActor(caps[0], env(i, "M"), 3, shift), HeadActor(caps[1], env(i, "A"), 4, shift)]
    elif i == 3:
        layers = [HeadActor(caps[0], None, 5, shift), HeadActor(caps[1], env(3, "C"), 6, shift)]
    elif i in (4, 5):
        layers = [HeadActor(caps[0], env(i, "M"), 1, shift), HeadActor(caps[1], env(i, "R"), 2, shift)]
    else:
        layers = [HeadActor(caps[k], None, 20 + k, shift) for k in range(len(caps))]
    return plate, layers, vib


_cache = {}


def my_scene(idx, dur, zoom, fx, fy, items, ball=False):
    if idx not in _cache:
        _cache[idx] = prepare(idx)
    plate, layers, vib = _cache[idx]
    return render_video(idx, dur, zoom, fx, fy, items, frames(plate, dur, layers, vib), TMP, fade_in=False, fade_out=(idx == 6))


if __name__ == "__main__":
    import build_cap11
    build_cap11.scene = my_scene
    build_cap11.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6])

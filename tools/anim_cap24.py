"""Capítulo 21 animado. [escenas]"""
import json
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import anim
import art2
import art_cap2 as A2
import art_cap24 as A
from anim import HeadActor, voice_env, frames, render_video

TMP = "/home/claude/matias_video24/tmp"
PL = "/home/claude/matias_video24/plates"
os.makedirs(PL, exist_ok=True)
art2.OUT = PL
anim.install(A, A2, A.A6, A.A7, A.A16)
TL = json.load(open(f"{TMP}/timeline.json"))
SC = {int(k): v for k, v in TL["scenes"].items()}


def env(i, v):
    if v is None:
        return None
    return voice_env(TL, i, v, SC[i]["dur"], TMP)


def prepare(i):
    plate = f"{PL}/s{i}.png"
    shift, vib = 0, 0
    art2.OUT = PL
    A.A7.art2.OUT = PL
    caps = anim.capturing(getattr(A, f"scene{i}"))
    pair = {1: ("M", "H", None), 2: ("M", "A"), 3: ("M", "C"), 4: ("M", None)}
    if i == 1:
        layers = [HeadActor(caps[k], env(i, pair[1][k]), 2 * i + k, shift) for k in range(3)]
    elif i in pair:
        v0, v1 = pair[i]
        layers = [HeadActor(caps[0], env(i, v0) if v0 else None, 2 * i, shift)]
        if len(caps) > 1:
            layers.append(HeadActor(caps[1], env(i, v1) if v1 else None, 2 * i + 1, shift))
        layers += [HeadActor(caps[k], None, 20 + k, shift) for k in range(2, len(caps))]
    else:
        layers = [HeadActor(caps[k], None, 20 + k, shift) for k in range(len(caps))]
    return plate, layers, vib


_cache = {}


def my_scene(idx, dur, zoom, fx, fy, items, ball=False):
    if idx not in _cache:
        _cache[idx] = prepare(idx)
    plate, layers, vib = _cache[idx]
    return render_video(idx, dur, zoom, fx, fy, items, frames(plate, dur, layers, vib), TMP, fade_in=False, fade_out=(idx == 4))


if __name__ == "__main__":
    import build_cap24
    build_cap24.scene = my_scene
    build_cap24.build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4])

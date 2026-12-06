"""Motor de animación 2D: cabezas con boca sincronizada con la voz, parpadeo y movimiento; sprites sueltos."""
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image

sys.path.insert(0, "/home/claude/matias_tools")
import art2
from art2 import W, H

SR = 44100
FPS = 30
REAL_HEAD = art2.head
_cur = None


def _capture(c, cx, cy, sc, *a, **k):
    """Si hay una captura activa, anota la cabeza y NO la dibuja (se anima aparte)."""
    if _cur is not None:
        _cur.append((cx, cy, sc, a, k))
        return
    return REAL_HEAD(c, cx, cy, sc, *a, **k)


def install(*mods):
    art2.head = _capture
    for m in mods:
        m.head = _capture


def capturing(fn):
    global _cur
    prev, _cur = _cur, []
    try:
        fn()
        return _cur
    finally:
        _cur = prev


def _render(draw, bg):
    c = art2.C()
    if bg:
        c.rect(0, 0, W, H, (255, 255, 255, 255))
    draw(c)
    return np.asarray(c.im.resize((W, H), Image.LANCZOS), dtype=np.float32)


def to_sprite(draw, box=None):
    """Dibuja sobre negro y sobre blanco para recuperar el canal alfa. Devuelve (RGBA recortado, caja, cabezas capturadas)."""
    global _cur
    prev = _cur
    _cur = []
    b = _render(draw, 0)
    caps = _cur
    _cur = []
    w = _render(draw, 255)
    _cur = prev
    a = np.clip(1 - (w - b).mean(axis=2) / 255.0, 0, 1)
    col = b / np.maximum(a[..., None], 1e-3)
    rgba = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    if box is None:
        box = im.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()
    return im.crop(box), box, caps


def vig(x, y):
    d = math.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2)) / 1.4
    return 1 - 0.45 * min(max(d, 0), 1) ** 2.2


def lit(im, x, y):
    f = vig(x, y)
    arr = np.asarray(im).astype(np.float32)
    arr[..., :3] *= f
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def voice_env(tl, scene, voice, dur, tmp):
    """Nivel de voz (0-1) por fotograma, para sincronizar la boca."""
    n = int(dur * FPS) + 2
    env = np.zeros(n, dtype=np.float32)
    win = SR // FPS
    for key, ln in tl["lines"].items():
        if ln["scene"] != scene or ln["voice"] != voice:
            continue
        with wave.open(f"{tmp}/v_{key}.wav") as w:
            y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        r = np.zeros(n, dtype=np.float32)
        for f in range(n):
            s = int((f / FPS - ln["t0"]) * SR)
            if 0 <= s < len(y) - win // 2:
                seg = y[s:s + win]
                r[f] = math.sqrt(float((seg ** 2).mean()))
        pk = float(r.max()) or 1.0
        env = np.maximum(env, r / pk)
    return env


class HeadActor:
    def __init__(self, cap, env=None, seed=0, shift=0, off=None, n=2400):
        cx, cy, sc, a, k = cap
        r = 90 * sc
        box = (max(0, int(cx - 1.65 * r)), max(0, int(cy - 1.75 * r)), min(W, int(cx + 1.65 * r)), min(H, int(cy + 2.4 * r)))
        self.sp = {}
        for m in ("closed", "small", "wide"):
            for bl in (False, True):
                im, _, _ = to_sprite(lambda c, m=m, bl=bl: REAL_HEAD(c, cx, cy, sc, *a, mouth=m, blink=bl, **k), box)
                self.sp[(m, bl)] = lit(im, cx, cy)
        self.pos = (box[0], box[1] - shift)
        self.pivot = (cx - box[0], cy + 1.2 * r - box[1])
        self.env = env
        self.off = off
        rng = np.random.default_rng(seed)
        self.ph = float(rng.uniform(0, 6.28))
        t, self.blinks = float(rng.uniform(0.6, 2.0)), []
        while t < 30:
            self.blinks.append(t)
            t += float(rng.uniform(2.4, 4.0))
        if env is not None:
            m = np.zeros(len(env))
            for i in range(len(env)):
                m[i] = env[max(0, i - 8):i + 8].max()
            self.talk = (m > 0.15).astype(float)
            sm = np.convolve(self.talk, np.ones(7) / 7, mode="same")
            self.talk = sm
        else:
            self.talk = None

    def __call__(self, frame, t, f):
        lvl = float(self.env[f]) if self.env is not None and f < len(self.env) else 0.0
        talk = float(self.talk[f]) if self.talk is not None and f < len(self.talk) else 0.0
        mouth = "wide" if lvl > 0.5 else "small" if lvl > 0.16 else "closed"
        blink = any(tb <= t < tb + 0.14 for tb in self.blinks)
        ph = self.ph
        dy = 3.0 * math.sin(2 * math.pi * t / 2.3 + ph) + talk * 5.0 * abs(math.sin(2 * math.pi * 2.4 * t + ph))
        dx = talk * 2.0 * math.sin(2 * math.pi * 1.7 * t + ph)
        ang = 1.6 * math.sin(2 * math.pi * t / 3.1 + ph) + talk * 3.0 * math.sin(2 * math.pi * 1.3 * t + ph)
        if self.off:
            ox, oy = self.off(t)
            dx += ox
            dy += oy
        im = self.sp[(mouth, blink)].rotate(ang, resample=Image.BICUBIC, center=self.pivot)
        frame.paste(im, (int(self.pos[0] + dx), int(self.pos[1] + dy)), im)


class Spr:
    """Sprite suelto anclado por su centro."""

    def __init__(self, draw, shift=0, box=None):
        im, box, self.caps = to_sprite(draw, box)
        self.c0 = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2 - shift)
        self.im = lit(im, *self.c0)

    def draw(self, frame, cx, cy, scale=1.0, alpha=1.0, angle=0.0):
        im = self.im
        if scale != 1.0:
            im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
        if angle:
            im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
        if alpha < 1.0:
            al = im.getchannel("A").point(lambda v: int(v * alpha))
            im = im.copy()
            im.putalpha(al)
        frame.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)


def frames(plate_path, dur, layers, vib=0):
    plate = Image.open(plate_path).convert("RGB")
    n = int(dur * FPS)
    rng = np.random.default_rng(3)
    for f in range(n):
        t = f / FPS
        fr = plate.copy()
        for L in layers:
            L(fr, t, f)
        if vib:
            arr = np.roll(np.asarray(fr), int(rng.integers(-vib, vib + 1)), axis=0)
            yield arr.tobytes()
        else:
            yield fr.tobytes()


def render_video(idx, dur, zoom, fx, fy, items, gen, tmp, fade_in=True, fade_out=True):
    """Recibe los fotogramas por una tubería, aplica zoom suave y subtítulos, y escribe sceneN.mp4."""
    n = int(dur * FPS)
    inputs = ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    for it in items:
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", it[0]]
    z0, z1 = zoom
    fx0, fx1 = fx
    fy0, fy1 = fy
    f = (f"[0:v]scale=2160:3840:flags=bicubic,zoompan=z='{z0}+({z1}-{z0})*on/{n}':"
         f"x='(iw-iw/zoom)*({fx0}+({fx1}-{fx0})*on/{n})':y='(ih-ih/zoom)*({fy0}+({fy1}-{fy0})*on/{n})':"
         f"d=1:s={W}x{H}:fps={FPS},format=yuv420p[bg0]")
    last, nxt = "bg0", 1
    for j, it in enumerate(items):
        png, w, h, cx, cy, t0, t1 = it
        fi_ = f",fade=t=in:st={t0}:d=0.35:alpha=1" if t0 > 0.01 else ""
        fo_ = f",fade=t=out:st={t1 - 0.3}:d=0.3:alpha=1" if t1 < dur - 0.05 else ""
        f += (f";[{nxt}:v]format=rgba{fi_}{fo_}[c{j}]"
              f";[{last}][c{j}]overlay=x={int(cx - w / 2)}:y={int(cy - h / 2)}:format=auto[o{j}]")
        last = f"o{j}"
        nxt += 1
    fin = "fade=t=in:st=0:d=0.3," if fade_in else ""
    fout = f"fade=t=out:st={dur - 0.3}:d=0.3" if fade_out else "null"
    f += f";[{last}]{fin}{fout}[v]"
    out_tmp = f"{tmp}/scene{idx}.part.mp4"
    out = f"{tmp}/scene{idx}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", f, "-map", "[v]", "-frames:v", str(n),
           "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out_tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for b in gen:
            p.stdin.write(b)
        p.stdin.close()
    except BrokenPipeError:
        pass
    err = p.stderr.read().decode()
    rc = p.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg escena {idx}: {err[-600:]}")
    os.rename(out_tmp, out)
    return out

"""Arma cada escena en un MP4 con zoom suave, subtítulos animados y la bola animada."""
import os
from functools import partial
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FR = "/home/claude/matias_video/frames"
TMP = "/home/claude/matias_video/tmp"
OUT = "/home/claude/matias_video"
FPS = 30


def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def caption(name, text, size=54, fg=(255, 255, 255), bg=(0, 0, 0, 170), maxw=860, padx=40, pady=26, align="center", sw=0):
    f = ImageFont.truetype(FB, size)
    lines = wrap(text, f, maxw)
    lh = int(size * 1.32)
    tw = max(int(f.getlength(l)) for l in lines)
    w, h = tw + padx * 2, lh * len(lines) + pady * 2 - int(size * 0.2)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=36, fill=bg)
    y = pady - int(size * 0.05)
    for l in lines:
        d.text((w / 2, y), l, font=f, fill=fg, anchor="ma", stroke_width=sw, stroke_fill=(40, 20, 50))
        y += lh
    p = f"{TMP}/cap_{name}.png"
    im.save(p)
    return p, w, h


VO = dict(fg=(255, 255, 255), bg=(0, 0, 0, 170))
DLG = dict(fg=(30, 24, 10), bg=(250, 204, 21, 245))
PILL = dict(fg=(255, 255, 255), bg=(30, 64, 175, 235))

Y_VO = 1530   # centro vertical de los subtítulos


def scene(idx, dur, zoom, fx, fy, items, ball=False):
    """items: (png, w, h, cx, cy, t0, t1)"""
    n = int(dur * FPS)
    inputs = ["-i", f"{FR}/s{idx}.png"]
    k = 1
    if ball:
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", f"{FR}/ball.png"]
        k += 1
    for it in items:
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", it[0]]
    z0, z1 = zoom
    fx0, fx1 = fx
    fy0, fy1 = fy
    f = (f"[0:v]scale=2160:3840:flags=bicubic,zoompan=z='{z0}+({z1}-{z0})*on/{n}':"
         f"x='(iw-iw/zoom)*({fx0}+({fx1}-{fx0})*on/{n})':y='(ih-ih/zoom)*({fy0}+({fy1}-{fy0})*on/{n})':"
         f"d={n}:s={W}x{H}:fps={FPS},format=yuv420p[bg0]")
    last = "bg0"
    nxt = 1
    if ball:
        # bola: sale en 1.2 s en parábola hacia el arco
        px = "155+665*clip((t-1.2)/2.2,0,1)"
        py = "1235-535*clip((t-1.2)/2.2,0,1)-500*clip((t-1.2)/2.2,0,1)*(1-clip((t-1.2)/2.2,0,1))"
        f += f";[{nxt}:v]format=rgba[ball]"
        f += f";[{last}][ball]overlay=x='{px}':y='{py}':format=auto[bg1]"
        last = "bg1"
        nxt += 1
    for j, it in enumerate(items):
        png, w, h, cx, cy, t0, t1 = it
        f += (f";[{nxt}:v]format=rgba,fade=t=in:st={t0}:d=0.35:alpha=1,fade=t=out:st={t1 - 0.3}:d=0.3:alpha=1[c{j}]"
              f";[{last}][c{j}]overlay=x={int(cx - w / 2)}:y={int(cy - h / 2)}:format=auto[o{j}]")
        last = f"o{j}"
        nxt += 1
    f += f";[{last}]fade=t=in:st=0:d=0.3,fade=t=out:st={dur - 0.3}:d=0.3[v]"
    out_tmp = f"{TMP}/scene{idx}.part.mp4"
    out = f"{TMP}/scene{idx}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", f, "-map", "[v]", "-t", str(dur),
           "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out_tmp]
    subprocess.run(cmd, check=True)
    os.rename(out_tmp, out)
    return out


def C(name, text, style, size=54, maxw=860, sw=0):
    return caption(name, text, size=size, maxw=maxw, sw=sw, **style)


def build(which):
    import json
    TL = json.load(open(f"{TMP}/timeline.json"))
    L, SC = TL["lines"], TL["scenes"]

    def win(k, extra=0.35):
        return round(L[k]["t0"] - 0.1, 2), round(L[k]["t1"] + extra, 2)

    def cap(k, style, size=54, cy=Y_VO, maxw=860, end=None):
        t0, t1 = win(k)
        if end is not None:
            t1 = end
        t, w, h = C(k, L[k]["screen"], style, size=size, maxw=maxw)
        return (t, w, h, 540, cy, t0, t1)

    S = {}
    D = {i: SC[str(i)]["dur"] for i in range(1, 6)}
    # ---------- Escena 1
    t, w, h = C("s1_title1", "MATÍAS", dict(fg=(255, 255, 255), bg=(0, 0, 0, 0)), size=150, maxw=1000, sw=10)
    p1 = (t, w, h, 540, 250, 0.2, 3.3)
    t, w, h = C("s1_title2", "TÚ DECIDES", dict(fg=(250, 204, 21), bg=(0, 0, 0, 0)), size=84, maxw=1000, sw=8)
    p2 = (t, w, h, 540, 385, 0.2, 3.3)
    t, w, h = C("s1_loc", "Medellín, Antioquia", PILL, size=48)
    p3 = (t, w, h, 540, 300, 3.4, D[1])
    S[1] = partial(scene, 1, D[1], (1.0, 1.0), (0.5, 0.5), (0.5, 0.5),
                   [p1, p2, p3, cap("s1_a", VO), cap("s1_b", VO, end=D[1])], ball=False)
    # ---------- Escena 2
    t, w, h = C("s2_pill", "Carolina Mejía · Real Andino FC", PILL, size=44)
    pill = (t, w, h, 540, 300, L["s2_c"]["t0"] - 0.1, D[2])
    S[2] = partial(scene, 2, D[2], (1.0, 1.10), (0.5, 0.35), (0.5, 0.5),
                   [cap("s2_a", VO), pill, cap("s2_c", DLG, size=50), cap("s2_d", DLG, end=D[2])])
    # ---------- Escena 3
    t, w, h = C("s3_pill", "Abuela Eulalia", PILL, size=44)
    pill = (t, w, h, 540, 300, L["s3_c"]["t0"] - 0.1, L["s3_c"]["t1"] + 0.35)
    S[3] = partial(scene, 3, D[3], (1.0, 1.10), (0.5, 0.75), (0.45, 0.45),
                   [cap("s3_a", VO), cap("s3_b", VO), pill, cap("s3_c", DLG), cap("s3_d", VO, end=D[3])])
    # ---------- Escena 4
    S[4] = partial(scene, 4, D[4], (1.0, 1.08), (0.5, 0.5), (0.3, 0.3),
                   [cap("s4_a", VO), cap("s4_b", VO), cap("s4_c", VO, end=D[4])])
    # ---------- Escena 5
    a = cap("s5_a", VO, cy=1500)
    t, w, h = C("s5_q", "¿QUÉ HACE MATÍAS?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=76, maxw=1000)
    q = (t, w, h, 540, 890, L["s5_q"]["t0"] - 0.1, D[5])
    t, w, h = C("s5_A", L["s5_A"]["screen"], VO, size=48, maxw=780)
    A = (t, w, h, 610, 300, L["s5_A"]["t0"] - 0.1, D[5])
    t, w, h = C("s5_B", L["s5_B"]["screen"], VO, size=44, maxw=780)
    B = (t, w, h, 610, 1045, L["s5_B"]["t0"] - 0.1, D[5])
    t, w, h = C("s5_v", L["s5_v"]["screen"], PILL, size=46)
    v = (t, w, h, 540, 1560, L["s5_v"]["t0"] - 0.1, D[5])
    S[5] = partial(scene, 5, D[5], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [a, q, A, B, v])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5])

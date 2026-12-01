"""Escenas del capítulo 2: rumbo a Bogotá. Colores más cálidos y alegres."""
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import numpy as np
import art2
from art2 import *  # noqa

OUT2 = "/home/claude/matias_video2/frames"
os.makedirs(OUT2, exist_ok=True)
art2.OUT = OUT2

SPLIT = False  # True: la plantilla no dibuja lo que se anima aparte
RED = (206, 44, 54)
SKIN_S = (232, 184, 148)
SKIN_C = (200, 146, 110)
SKIN_H = (190, 138, 104)


def mountains(c, y, col_back, col_front, seed=2):
    rng = np.random.default_rng(seed)
    pts = [(-20, y + 160)]
    for x in range(-20, 1140, 120):
        pts.append((x, y - int(rng.integers(40, 150))))
    pts += [(1100, y + 160)]
    c.poly(pts, col_back)
    pts = [(-20, y + 200)]
    for x in range(-20, 1140, 90):
        pts.append((x, y + 40 - int(rng.integers(0, 90))))
    pts += [(1100, y + 200)]
    c.poly(pts, col_front)


def santi_stand(c, cx, gy, sc=1.2, mood="smile"):
    ty = gy - 640 * sc
    hip_y = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 40 * sc, hip_y + 40 * sc), (cx + sgn * 46 * sc, gy - 70 * sc)], SKIN_S, 58 * sc)
        c.line([(cx + sgn * 46 * sc, gy - 170 * sc), (cx + sgn * 46 * sc, gy - 36 * sc)], (240, 240, 244), 54 * sc)
        c.ell(cx + sgn * 62 * sc, gy - 18 * sc, 54 * sc, 26 * sc, (30, 30, 36))
    kit(c, cx, ty, sc, mood_shirt=RED, number=False)
    c.d.text((cx * S, (ty + 150 * sc) * S), "9", font=font(60 * sc), fill=(255, 255, 255, 235), anchor="mm")
    # brazos cruzados
    limb(c, [(cx - 86 * sc, ty + 52 * sc), (cx - 100 * sc, ty + 150 * sc), (cx + 60 * sc, ty + 150 * sc)], SKIN_S, 44 * sc)
    limb(c, [(cx + 86 * sc, ty + 52 * sc), (cx + 100 * sc, ty + 150 * sc), (cx - 60 * sc, ty + 130 * sc)], SKIN_S, 44 * sc)
    head(c, cx, ty - 92 * sc, 1.02 * sc, SKIN_S, (60, 40, 30), "cap", mood)


def carolina(c, cx, gy, sc=1.4, cheer=True):
    c.ell(cx, gy + 4, 150, 26, (0, 0, 0, 60))
    ty = gy - 640 * sc
    hip = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 30 * sc, hip + 30 * sc), (cx + sgn * 34 * sc, gy - 34 * sc)], (52, 74, 140), 50 * sc)
        c.ell(cx + sgn * 40 * sc, gy - 16 * sc, 46 * sc, 24 * sc, (242, 242, 246))
    c.rr(cx - 88 * sc, ty, cx + 88 * sc, ty + 250 * sc, 38 * sc, (28, 44, 100))
    c.rr(cx + 20 * sc, ty + 10 * sc, cx + 88 * sc, ty + 250 * sc, 38 * sc, (20, 32, 78, 160))
    c.ell(cx + 46 * sc, ty + 70 * sc, 17 * sc, 17 * sc, (250, 204, 21))
    if cheer:
        limb(c, [(cx + 80 * sc, ty + 50 * sc), (cx + 150 * sc, ty - 40 * sc), (cx + 130 * sc, ty - 150 * sc)], SKIN_C, 36 * sc)
        c.ell(cx + 130 * sc, ty - 160 * sc, 22 * sc, 22 * sc, SKIN_C)
    limb(c, [(cx - 80 * sc, ty + 50 * sc), (cx - 138 * sc, ty + 150 * sc), (cx - 66 * sc, ty + 210 * sc)], SKIN_C, 36 * sc)
    c.rr(cx - 160 * sc, ty + 130 * sc, cx - 30 * sc, ty + 260 * sc, 8, (240, 232, 200))
    c.rr(cx - 160 * sc, ty + 130 * sc, cx - 30 * sc, ty + 148 * sc, 6, (120, 90, 50))
    for i in range(3):
        c.line([(cx - 144 * sc, ty + 180 * sc + i * 22 * sc), (cx - 46 * sc, ty + 180 * sc + i * 22 * sc)], (130, 130, 130), 4)
    head(c, cx, ty - 92 * sc, 1.0 * sc, SKIN_C, (30, 22, 24), "long", "smile")


def cone(c, x, y, s=1.0):
    c.ell(x, y + 6 * s, 46 * s, 12 * s, (0, 0, 0, 60))
    c.poly([(x - 40 * s, y), (x - 10 * s, y - 90 * s), (x + 10 * s, y - 90 * s), (x + 40 * s, y)], (250, 120, 30))
    c.poly([(x - 26 * s, y - 36 * s), (x - 18 * s, y - 60 * s), (x + 18 * s, y - 60 * s), (x + 26 * s, y - 36 * s)], (255, 246, 240))
    c.ell(x, y, 42 * s, 10 * s, (230, 100, 20))


def heart(c, x, y, s, col):
    c.ell(x - s * 0.5, y - s * 0.3, s * 0.6, s * 0.6, col)
    c.ell(x + s * 0.5, y - s * 0.3, s * 0.6, s * 0.6, col)
    c.poly([(x - s * 1.05, y - s * 0.05), (x + s * 1.05, y - s * 0.05), (x, y + s * 1.1)], col)


def pitch_bg(c, horizon=1000, hills=True):
    c.grad(0, horizon - 200, (120, 190, 250), (214, 238, 255))
    c.ell(200, 200, 190, 56, (255, 255, 255, 220))
    c.ell(840, 320, 230, 60, (255, 255, 255, 200))
    if hills:
        mountains(c, horizon - 180, (140, 170, 200), (96, 150, 110), seed=5)
    c.rect(0, horizon, W, 1920, (88, 170, 70))
    c.grad(horizon, 1500, (120, 190, 80), (70, 150, 60))
    c.grad(1500, 1920, (70, 150, 60), (50, 124, 50))
    for k in range(0, 1920, 160):  # franjas de césped
        c.rect(0, 1000 + k, W, 1000 + k + 80, (255, 255, 255, 14))


def scene1():
    c = C()
    c.grad(0, 600, (255, 170, 120), (255, 214, 160))
    c.grad(600, 1100, (255, 214, 160), (170, 214, 246))
    c.ell(780, 560, 120, 120, (255, 244, 200))
    mountains(c, 700, (200, 150, 170), (90, 140, 110), seed=3)
    for x in range(40, 1080, 130):  # casitas lejanas
        c.rect(x, 820, x + 40, 860, (240, 190, 130))
        c.poly([(x - 4, 820), (x + 20, 800), (x + 44, 820)], (180, 80, 60))
    c.rect(0, 860, W, 1100, (110, 170, 90))
    c.blur(5)
    c.glow(780, 560, 640, (255, 214, 150), 0.4)
    # marco de ventana
    c.rect(0, 0, 50, 1100, (44, 40, 66))
    c.rect(1030, 0, W, 1100, (44, 40, 66))
    c.rect(0, 0, W, 60, (44, 40, 66))
    c.rect(0, 1040, W, 1100, (70, 60, 92))
    c.rect(0, 1100, W, 1920, (66, 54, 96))
    # asientos
    c.rr(40, 1260, 520, 1920, 60, (86, 70, 122))
    c.rr(560, 1260, 1040, 1920, 60, (86, 70, 122))
    # Matías (izq) y Don Hernán (der)
    c.rr(130, 1000, 480, 1500, 70, YEL)
    c.rr(300, 1010, 480, 1500, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 840, 1.45, SKIN, HAIR, "messy", "open", look=1)
    c.rr(600, 1000, 980, 1500, 70, (70, 100, 150))
    c.rr(800, 1010, 980, 1500, 70, (50, 76, 120, 150))
    head(c, 790, 860, 1.35, SKIN_H, (170, 170, 176), "cap", "smile", tone="mustache", old=True)
    for i, (x, y, s) in enumerate(((930, 640, 54), (990, 570, 44), (1034, 510, 34))):
        c.text(x, y, "z", s, (255, 255, 255, 230))
    c.rr(210, 1260, 420, 1420, 26, (180, 60, 60))
    c.rr(260, 1240, 370, 1272, 12, (120, 30, 30))
    c.save("s1")


def scene2():
    c = C()
    c.grad(0, 1920, (255, 222, 168), (244, 170, 108))
    rng = np.random.default_rng(4)
    for i in range(22):
        x, y, r = int(rng.integers(0, W)), int(rng.integers(60, 1500)), int(rng.integers(30, 90))
        c.ell(x, y, r, r, [(255, 240, 190), (255, 200, 130), (255, 255, 230)][i % 3] + (80,))
    c.blur(12)
    c.glow(540, 700, 640, (255, 245, 200), 0.5)
    # nota
    c.rr(150, 300, 930, 900, 22, (0, 0, 0, 50))
    c.rr(140, 280, 920, 880, 22, (255, 250, 226))
    c.rect(140, 280, 920, 312, (240, 214, 170))
    for y in range(400, 860, 72):
        c.rect(180, y, 880, y + 3, (150, 190, 230, 150))
    c.text(530, 470, "Juegue con", 100, (196, 52, 70))
    c.text(530, 600, "alegría, mijo", 100, (196, 52, 70))
    heart(c, 530, 770, 44, (230, 70, 96))
    heart(c, 90, 360, 26, (255, 120, 140, 200))
    heart(c, 990, 520, 34, (255, 120, 140, 200))
    heart(c, 70, 840, 20, (255, 150, 160, 200))
    # empanadas en papel
    c.rr(560, 1130, 1030, 1380, 40, (250, 244, 220))
    for x, y in ((650, 1210), (800, 1240), (930, 1200)):
        c.poly([(x - 80, y + 60), (x - 70, y - 30), (x + 70, y - 30), (x + 80, y + 60)], (224, 150, 60))
        c.ell(x, y - 28, 74, 24, (244, 186, 100))
        c.ell(x - 22, y + 4, 36, 14, (250, 214, 150, 140))
    # Matías
    mx, my = 300, 1040
    c.rr(mx - 150, my + 120, mx + 150, 1500, 60, YEL)
    c.rr(mx + 30, my + 130, mx + 150, 1500, 60, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    c.poly([(mx - 30, my + 118), (mx, my + 176), (mx + 30, my + 118)], SKIN_SH)
    c.line([(mx - 36, my + 120), (mx, my + 182), (mx + 36, my + 120)], (30, 64, 175), 9)
    head(c, mx, my, 1.4, SKIN, HAIR, "messy", "smile", look=1)
    c.save("s2")


def scene3():
    c = C()
    pitch_bg(c, 1000)
    # Monserrate lejano
    c.poly([(560, 840), (700, 700), (860, 700), (1000, 840)], (110, 150, 120))
    c.rect(766, 668, 790, 700, (255, 255, 255))
    c.poly([(756, 668), (778, 640), (800, 668)], (255, 255, 255))
    # niños lejanos (aspirantes)
    rng = np.random.default_rng(8)
    for i in range(16):
        x = 40 + i * 64
        y = 1060 + int(rng.integers(0, 70))
        col = [(240, 120, 60), (80, 140, 230), (240, 240, 240), (150, 80, 200)][i % 4]
        c.ell(x, y - 70, 20, 22, (200, 150, 120))
        c.rr(x - 24, y - 50, x + 24, y + 20, 12, col)
        c.rr(x - 20, y + 16, x + 20, y + 50, 8, (40, 44, 80))
    # carro de papá de Santi
    c.rr(800, 930, 1060, 1010, 20, (190, 190, 200))
    c.rr(840, 880, 1010, 940, 18, (210, 220, 236))
    c.ell(870, 1010, 24, 24, (30, 30, 34))
    c.ell(1000, 1010, 24, 24, (30, 30, 34))
    c.blur(5)
    # personajes
    c.ell(300, 1512, 170, 26, (0, 0, 0, 60))
    c.ell(790, 1512, 170, 26, (0, 0, 0, 60))
    matias_stand(c, 300, 1500, 1.15, mood="smile")
    santi_stand(c, 790, 1500, 1.15, mood="smile")
    c.save("s3")


def scene4():
    c = C()
    pitch_bg(c, 900)
    c.blur(5)
    c.glow(300, 300, 600, (255, 240, 190), 0.3)
    for (x, y, s) in ((820, 1010, 0.7), (690, 1090, 0.8), (800, 1190, 0.9), (680, 1300, 1.0)):
        cone(c, x, y, s)
    carolina(c, 230, 1430, 1.15)
    if not SPLIT:
        c.ell(540, 1522, 200, 30, (0, 0, 0, 60))
        c.ell(480, 1480, 120, 34, (230, 210, 150, 130))
        matias_run(c, 560, 1500, 1.1, mood="smile")
        ball(c, 770, 1486, 38)
    cone(c, 930, 1500, 1.1)
    c.save("s4")


def scene5():
    c = C()
    # ---- Panel A: pase en equipo
    c.grad(0, 560, (130, 200, 252), (224, 242, 255))
    mountains(c, 520, (150, 180, 210), (100, 156, 114), seed=6)
    c.rect(0, 600, W, 940, (88, 170, 70))
    c.grad(600, 940, (120, 190, 80), (70, 150, 60))
    # ---- Panel B: disparo en solitario
    c.grad(940, 1200, (130, 200, 250), (210, 236, 255))
    c.rect(0, 1180, W, 1920, (88, 170, 70))
    c.grad(1180, 1920, (110, 184, 80), (60, 140, 56))
    # portería
    c.rect(700, 1040, 714, 1330, (250, 250, 250))
    c.rect(1010, 1040, 1024, 1330, (250, 250, 250))
    c.rect(700, 1040, 1024, 1054, (250, 250, 250))
    for x in range(716, 1010, 36):
        c.line([(x, 1056), (x, 1328)], (255, 255, 255, 110), 3)
    for y in range(1070, 1330, 36):
        c.line([(716, y), (1008, y)], (255, 255, 255, 110), 3)
    c.blur(5)
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "smile", look=1)
    c.rr(600, 620, 950, 940, 70, RED)
    c.rr(780, 630, 950, 940, 70, (150, 30, 40, 150))
    head(c, 780, 500, 1.05, SKIN_S, (60, 40, 30), "cap", "smile", look=-1)
    c.arc(540, 800, 190, 130, 195, 345, (255, 255, 255, 230), 12)
    c.poly([(715, 740), (760, 760), (722, 790)], (255, 255, 255, 235))
    if not SPLIT:
        ball(c, 540, 664, 36)
    for (x, y, s) in ((470, 560, 26), (620, 540, 22), (540, 470, 30)):
        c.poly([(x, y - s), (x + s * 0.28, y - s * 0.28), (x + s, y), (x + s * 0.28, y + s * 0.28), (x, y + s), (x - s * 0.28, y + s * 0.28), (x - s, y), (x - s * 0.28, y - s * 0.28)], (255, 244, 170, 240))
    if not SPLIT:
        c.ell(540, 1830, 250, 34, (0, 0, 0, 60))
        matias_run(c, 400, 1810, 0.82, mood="determined")
        ball(c, 650, 1700, 34)
        for dy in (-18, 0, 18):
            c.line([(500, 1690 + dy), (610, 1696 + dy)], (255, 255, 255, 170), 6)
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s5", shift=0)


if __name__ == "__main__":
    scene1(); scene2(); scene3(); scene4(); scene5()
    from PIL import Image
    ims = [Image.open(f"{OUT2}/s{i}.png").resize((324, 576)) for i in range(1, 6)]
    sheet = Image.new("RGB", (324 * 5 + 40, 576), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 334, 0))
    sheet.save("/home/claude/matias_video2/tmp/contact.png")
    print("ok")

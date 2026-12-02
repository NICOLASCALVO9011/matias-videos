"""Escenas del capítulo 3 (rama B: Matías se la juega solo). Tarde dorada; la alegría se enfría; la llamada desde Medellín."""
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import numpy as np
import art2
import art_cap2 as A2
from art2 import *  # noqa
from art_cap2 import (mountains, santi_stand, carolina, cone, heart, pitch_bg, RED, SKIN_S, SKIN_C, SKIN_H)  # noqa

OUT3 = "/home/claude/matias_video3/frames"
os.makedirs(OUT3, exist_ok=True)
art2.OUT = OUT3

SPLIT = False  # True: la plantilla no dibuja lo que se anima aparte
JACKET = (70, 100, 150)
PAPER = (255, 250, 226)


def gold_pitch(c, horizon=880):
    pitch_bg(c, horizon)
    c.rect(0, 0, W, 1920, (255, 170, 80, 46))  # luz de tarde


def goal(c, x0, y0, x1, y1):
    c.rect(x0, y0, x0 + 12, y1, (250, 250, 250))
    c.rect(x1 - 12, y0, x1, y1, (250, 250, 250))
    c.rect(x0, y0, x1, y0 + 12, (250, 250, 250))
    for x in range(x0 + 12, x1 - 12, 28):
        c.line([(x, y0 + 12), (x, y1)], (255, 255, 255, 110), 3)
    for y in range(y0 + 12, y1, 28):
        c.line([(x0 + 12, y), (x1 - 12, y)], (255, 255, 255, 110), 3)


def star(c, x, y, s, col=(255, 244, 170, 240)):
    k = 0.28
    c.poly([(x, y - s), (x + s * k, y - s * k), (x + s, y), (x + s * k, y + s * k), (x, y + s), (x - s * k, y + s * k),
            (x - s, y), (x - s * k, y - s * k)], col)


def note(c, x, y, s=1.0, ang=0):
    """La notica de la abuela (objeto simbólico)."""
    w, h = 70 * s, 92 * s
    c.rr(x - w / 2 + 4, y - h / 2 + 6, x + w / 2 + 4, y + h / 2 + 6, 6 * s, (0, 0, 0, 50))
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6 * s, PAPER)
    c.rect(x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 10 * s, (240, 214, 170))
    for k in range(3):
        c.rect(x - w / 2 + 10 * s, y - 10 * s + k * 16 * s, x + w / 2 - 10 * s, y - 8 * s + k * 16 * s, (196, 52, 70, 200))
    heart(c, x, y + h / 2 - 20 * s, 9 * s, (230, 70, 96))


def matias_cheer(c, cx, gy, sc=1.3, mood="open"):
    ty = gy - 640 * sc
    hip_y = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 40 * sc, hip_y + 40 * sc), (cx + sgn * 46 * sc, gy - 70 * sc)], SKIN, 58 * sc)
        c.line([(cx + sgn * 46 * sc, gy - 170 * sc), (cx + sgn * 46 * sc, gy - 36 * sc)], (22, 22, 26), 54 * sc)
        c.ell(cx + sgn * 62 * sc, gy - 18 * sc, 54 * sc, 26 * sc, (18, 18, 22))
    for sgn in (-1, 1):  # brazos arriba
        limb(c, [(cx + sgn * 86 * sc, ty + 52 * sc), (cx + sgn * 150 * sc, ty - 40 * sc), (cx + sgn * 170 * sc, ty - 170 * sc)], SKIN, 46 * sc)
        c.ell(cx + sgn * 172 * sc, ty - 184 * sc, 24 * sc, 24 * sc, SKIN)
    kit(c, cx, ty, sc)
    c.rr(cx - 104 * sc, ty + 18 * sc, cx - 62 * sc, ty + 90 * sc, 18 * sc, YEL)
    c.rr(cx + 62 * sc, ty + 18 * sc, cx + 104 * sc, ty + 90 * sc, 18 * sc, YEL_SH)
    head(c, cx, ty - 92 * sc, 1.02 * sc, SKIN, HAIR, "messy", mood)


def santi_wave(c, cx, gy, sc=1.0, mood="open"):
    """Santi pidiendo el balón con el brazo levantado."""
    ty = gy - 640 * sc
    hip_y = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 40 * sc, hip_y + 40 * sc), (cx + sgn * 46 * sc, gy - 70 * sc)], SKIN_S, 58 * sc)
        c.line([(cx + sgn * 46 * sc, gy - 170 * sc), (cx + sgn * 46 * sc, gy - 36 * sc)], (240, 240, 244), 54 * sc)
        c.ell(cx + sgn * 62 * sc, gy - 18 * sc, 54 * sc, 26 * sc, (30, 30, 36))
    limb(c, [(cx + 86 * sc, ty + 52 * sc), (cx + 140 * sc, ty + 150 * sc), (cx + 120 * sc, ty + 230 * sc)], SKIN_S, 44 * sc)
    kit(c, cx, ty, sc, mood_shirt=RED, number=False)
    c.d.text((cx * S, (ty + 150 * sc) * S), "9", font=font(60 * sc), fill=(255, 255, 255, 235), anchor="mm")
    limb(c, [(cx - 86 * sc, ty + 52 * sc), (cx - 150 * sc, ty - 40 * sc), (cx - 130 * sc, ty - 170 * sc)], SKIN_S, 44 * sc)
    c.ell(cx - 130 * sc, ty - 184 * sc, 24 * sc, 24 * sc, SKIN_S)
    head(c, cx, ty - 92 * sc, 1.02 * sc, SKIN_S, (60, 40, 30), "cap", mood)


def hernan_stand(c, cx, gy, sc=1.2, reach_to=None):
    """Don Hernán al teléfono, con la otra mano sobre el hombro de Matías."""
    ty = gy - 640 * sc
    hip_y = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 40 * sc, hip_y + 40 * sc), (cx + sgn * 46 * sc, gy - 70 * sc)], (60, 64, 92), 60 * sc)
        c.ell(cx + sgn * 60 * sc, gy - 18 * sc, 56 * sc, 26 * sc, (36, 30, 30))
    c.rr(cx - 94 * sc, ty, cx + 94 * sc, ty + 300 * sc, 40 * sc, JACKET)
    c.rr(cx + 24 * sc, ty + 10 * sc, cx + 94 * sc, ty + 300 * sc, 40 * sc, (50, 76, 120, 150))
    c.line([(cx, ty + 20 * sc), (cx, ty + 300 * sc)], (40, 60, 96), 5 * sc)
    c.poly([(cx - 34 * sc, ty), (cx, ty + 52 * sc), (cx + 34 * sc, ty)], SKIN_H)
    # brazo hacia el hombro de Matías
    rx, ry = reach_to
    limb(c, [(cx - 88 * sc, ty + 56 * sc), ((cx + rx) / 2, ty + 120 * sc), (rx, ry)], JACKET, 46 * sc)
    c.ell(rx, ry, 25 * sc, 25 * sc, SKIN_H)
    # brazo con el teléfono
    limb(c, [(cx + 88 * sc, ty + 56 * sc), (cx + 168 * sc, ty + 130 * sc), (cx + 124 * sc, ty - 36 * sc)], JACKET, 46 * sc)
    c.rr(cx + 112 * sc, ty - 150 * sc, cx + 152 * sc, ty - 38 * sc, 9 * sc, (30, 30, 40))
    c.ell(cx + 124 * sc, ty - 34 * sc, 25 * sc, 25 * sc, SKIN_H)
    head(c, cx, ty - 92 * sc, 1.0 * sc, SKIN_H, (170, 170, 176), "cap", "worry", tone="mustache", old=True)


def scene1():
    c = C()
    gold_pitch(c, 880)
    goal(c, 560, 640, 1010, 880)
    c.blur(5)
    c.glow(900, 300, 700, (255, 200, 120), 0.35)
    for (x, y, s) in ((130, 1010, 0.7), (250, 1090, 0.8)):
        cone(c, x, y, s)
    santi_wave(c, 940, 1480, 1.0, "open")
    if not SPLIT:
        c.ell(400, 1522, 200, 30, (0, 0, 0, 60))
        matias_run(c, 400, 1500, 1.1, mood="determined")
        ball(c, 620, 1486, 38)
    c.save("s1")


def scene2():
    c = C()
    gold_pitch(c, 880)
    goal(c, 560, 640, 1010, 880)
    c.blur(5)
    c.glow(300, 260, 650, (255, 210, 130), 0.3)
    ball(c, 790, 800, 22)  # el balón dentro de la red
    c.ell(840, 1522, 200, 30, (0, 0, 0, 60))
    santi_stand(c, 840, 1500, 1.05, mood="worry")
    if not SPLIT:
        c.ell(380, 1522, 200, 30, (0, 0, 0, 60))
        matias_cheer(c, 380, 1500, 1.2, "open")
    c.save("s2")


def scene3():
    c = C()
    gold_pitch(c, 900)
    c.blur(5)
    for (x, y, s) in ((120, 1020, 0.7), (230, 1100, 0.8), (150, 1210, 0.9)):
        cone(c, x, y, s)
    c.ell(790, 1522, 190, 28, (0, 0, 0, 60))
    carolina(c, 790, 1500, 1.3, cheer=False)
    c.ell(260, 1522, 190, 28, (0, 0, 0, 60))
    matias_stand(c, 260, 1500, 1.15, mood="smile")
    c.save("s3")


def scene4():
    c = C()
    c.grad(0, 700, (52, 44, 104), (232, 128, 104))
    c.grad(700, 1000, (232, 128, 104), (250, 186, 120))
    c.ell(220, 760, 80, 80, (255, 226, 170, 200))
    mountains(c, 880, (70, 56, 110), (44, 40, 84), seed=7)
    for x in range(20, 1080, 150):  # ciudad lejana con ventanas encendidas
        h = 90 + (x * 37) % 130
        c.rect(x, 960 - h, x + 100, 1000, (40, 34, 74))
        for yy in range(960 - h + 14, 990, 34):
            c.rect(x + 14, yy, x + 30, yy + 16, (255, 220, 140, 210))
            c.rect(x + 60, yy, x + 76, yy + 16, (255, 220, 140, 150))
    c.rect(0, 1000, W, 1920, (62, 58, 92))
    c.grad(1000, 1920, (74, 70, 108), (40, 38, 68))
    c.blur(6)
    # farola
    c.rect(930, 560, 944, 1130, (30, 28, 44))
    c.ell(937, 556, 34, 20, (255, 240, 190))
    c.glow(937, 560, 560, (255, 214, 140), 0.55)
    c.ell(500, 1522, 330, 34, (0, 0, 0, 80))
    sh = 1.2
    mx, hx = 300, 740
    tyM = 1500 - 640 * sh
    hernan_stand(c, hx, 1500, sh, reach_to=(mx + 118 * sh + 6, tyM + 70 * sh))
    matias_stand(c, mx, 1500, sh, mood="worry")
    note_s4(c)
    c.save("s4")


def note_s4(c):
    sh = 1.2
    tyM = 1500 - 640 * sh
    note(c, 300 + 126 * sh, tyM + 238 * sh + 30, 1.0)
    c.ell(300 + 126 * sh - 6, tyM + 238 * sh + 62, 21, 21, SKIN)


def scene5():
    c = C()
    # ---- Panel A: Bogotá al atardecer (cerro con iglesia, edificios con ventanas)
    c.grad(0, 600, (64, 58, 122), (244, 156, 120))
    c.ell(860, 600, 380, 230, (46, 70, 76))          # cerro tipo Monserrate
    c.rect(826, 372, 858, 402, (245, 245, 240))      # iglesia en la cima
    c.rect(839, 356, 845, 376, (245, 245, 240))
    for x in range(-20, 1080, 112):
        h = 150 + (x * 53) % 250
        c.rect(x, 600 - h, x + 98, 940, (46, 42, 82))
        for yy in range(600 - h + 18, 600, 36):
            c.rect(x + 14, yy, x + 32, yy + 18, (255, 220, 140, 200))
            c.rect(x + 56, yy, x + 74, yy + 18, (255, 220, 140, 130))
    c.rect(0, 840, W, 940, (60, 56, 84))
    c.blur(4)
    # ---- Panel B: cuarto cálido en Bogotá, Matías con su abuela
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.rect(0, 1760, W, 1920, (58, 40, 50))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.5)
    c.rr(430, 1010, 650, 1250, 24, (92, 56, 40))      # ventana con luces de la ciudad
    c.rr(446, 1026, 634, 1234, 16, (60, 56, 108))
    for (xx, yy) in ((470, 1160), (520, 1120), (570, 1170), (600, 1100), (490, 1070)):
        c.rect(xx, yy, xx + 14, yy + 16, (255, 220, 140))
    c.rr(640, 1560, 940, 1900, 70, (120, 70, 100))  # chal
    head(c, 790, 1470, 1.12, (196, 140, 106), HAIR, "bun", "smile", old=True)
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    note(c, 470, 1810, 0.9)
    # panel A: Matías y Carolina
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(600, 620, 950, 940, 70, (28, 44, 100))
    c.rr(780, 630, 950, 940, 70, (20, 32, 78, 150))
    head(c, 780, 500, 1.0, SKIN_C, (30, 22, 24), "long", "smile")
    for (x, y, s) in ((470, 560, 26), (620, 540, 22), (540, 470, 30)):
        star(c, x, y, s)
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s5", shift=0)


if __name__ == "__main__":
    scene1(); scene2(); scene3(); scene4(); scene5()
    from PIL import Image
    ims = [Image.open(f"{OUT3}/s{i}.png").resize((324, 576)) for i in range(1, 6)]
    sheet = Image.new("RGB", (324 * 5 + 40, 576), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 334, 0))
    sheet.save("/home/claude/matias_video3/tmp/contact.png")
    print("ok")

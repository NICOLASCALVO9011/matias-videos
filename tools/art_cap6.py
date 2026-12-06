"""Escenas del capítulo 6 (ganó A del cap 5: Matías le cuenta la verdad a Carolina).
1 cancha: la verdad · 2 clínica: la abuela lo sabe · 3 noche: "yo extraño mi casa" · 4 decisión: ¿Bogotá o Medellín?"""
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap3 as A3
import art_cap4 as A4
import art_cap5 as A5
from art2 import *  # noqa
from art_cap2 import (mountains, santi_stand, carolina, cone, pitch_bg, RED, SKIN_S, SKIN_C)  # noqa
from art_cap3 import note, goal, gold_pitch  # noqa
from art_cap4 import clock  # noqa

OUT6 = "/home/claude/matias_video6/frames"
os.makedirs(OUT6, exist_ok=True)
art2.OUT = OUT6
SKIN_AB = (216, 176, 152)


def n1():
    """La verdad: Matías habla, Carolina sostiene la carpeta sin firmar; Santi atrás."""
    c = C()
    gold_pitch(c, 900)
    c.rect(0, 0, W, 1920, (40, 60, 120, 30))           # tarde nublada bogotana
    goal(c, 640, 640, 1010, 880)
    for (x, y, s) in ((110, 1040, 0.7), (990, 1090, 0.7)):
        cone(c, x, y, s)
    c.blur(5)
    c.ell(540, 1522, 190, 28, (0, 0, 0, 60))
    carolina(c, 540, 1500, 1.1, cheer=False)
    c.ell(215, 1522, 200, 30, (0, 0, 0, 60))
    matias_stand(c, 215, 1500, 1.15, mood="worry")
    c.ell(865, 1522, 200, 30, (0, 0, 0, 60))
    santi_stand(c, 865, 1500, 1.15, mood="worry")
    c.save("s1")


n2 = A5.n2   # sala de espera de la clínica (Matías y la abuela con la notica)


def n3():
    """Noche en el cuartico: la abuela con la notica; por la ventana, las luces de Bogotá."""
    c = C()
    c.grad(0, 1920, (58, 52, 86), (34, 28, 50))
    c.rect(0, 1560, W, 1920, (60, 46, 52))
    c.rr(600, 160, 1000, 620, 16, (80, 54, 44))         # ventana
    c.rr(620, 180, 980, 600, 10, (24, 30, 70))
    for k, (xx, yy) in enumerate(((650, 520), (700, 480), (760, 540), (820, 470), (880, 520), (930, 490), (720, 420), (860, 410), (680, 380))):
        c.rect(xx, yy, xx + 14, yy + 18, (255, 220, 140))
    c.rect(796, 180, 804, 600, (80, 54, 44))
    c.ell(700, 260, 34, 34, (250, 246, 220))            # luna
    clock(c, 240, 330, 130, 9, 40)
    c.rr(540, 1520, 1020, 1700, 24, (150, 70, 82))      # cobija
    c.blur(4)
    c.glow(300, 1500, 600, (255, 190, 120), 0.35)
    c.rr(130, 1480, 480, 1920, 70, YEL)
    c.rr(300, 1490, 480, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1350, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(610, 1540, 960, 1920, 70, (170, 130, 190))
    head(c, 790, 1400, 1.12, SKIN_AB, HAIR, "bun", "worry", old=True)
    note(c, 790, 1690, 1.1)
    c.ell(720, 1690, 26, 26, SKIN_AB)
    c.ell(860, 1690, 26, 26, SKIN_AB)
    c.save("s3", shift=0)


def n4():
    """Decisión: A) Bogotá (cancha y ciudad, con Carolina)  B) Medellín (el barrio en la ladera, con la abuela)."""
    c = C()
    c.grad(0, 940, (150, 170, 200), (220, 214, 210))     # A: cielo gris de Bogotá
    mountains(c, 560, (110, 126, 150), (80, 110, 96), seed=4)
    for k in range(9):                                     # edificios
        x0 = 40 + k * 115
        h = 120 + (k * 53) % 140
        c.rect(x0, 600 - h, x0 + 90, 640, (96, 104, 124))
        for yy in range(600 - h + 20, 630, 36):
            c.rect(x0 + 18, yy, x0 + 34, yy + 14, (230, 220, 170))
            c.rect(x0 + 56, yy, x0 + 72, yy + 14, (230, 220, 170))
    c.rect(0, 640, W, 940, (88, 170, 70))
    c.grad(640, 940, (110, 186, 80), (70, 150, 60))
    c.grad(940, 1920, (255, 190, 130), (240, 150, 110))   # B: atardecer en Medellín
    hill_houses(c, 1700, 1080, seed=6, warm=1.0)
    c.rect(0, 1760, W, 1920, (120, 80, 60))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.4)
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(600, 620, 950, 940, 70, (28, 44, 100))
    c.rr(780, 630, 950, 940, 70, (20, 32, 78, 150))
    head(c, 780, 500, 1.0, SKIN_C, (30, 22, 24), "long", "smile")
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "smile", look=1)
    c.rr(640, 1560, 940, 1900, 70, (170, 130, 190))
    head(c, 790, 1470, 1.12, SKIN_AB, HAIR, "bun", "smile", old=True)
    note(c, 470, 1810, 0.9)
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s4", shift=0)


scene1, scene2, scene3, scene4 = n1, n2, n3, n4

if __name__ == "__main__":
    art2.OUT = OUT6
    scene1(); scene2(); scene3(); scene4()
    from PIL import Image
    os.makedirs("/home/claude/matias_video6/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT6}/s{i}.png").resize((324, 576)) for i in range(1, 5)]
    sheet = Image.new("RGB", (324 * 4 + 30, 576), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 334, 0))
    sheet.save("/home/claude/matias_video6/tmp/contact.png")
    print("ok")

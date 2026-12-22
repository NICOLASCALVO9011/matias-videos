"""Escenas del cap 22 (ganó B del cap 21: sorpresa). 1 puerta · 2 abrazo · 3 padres · 4 decisión."""
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap6 as A6
import art_cap7b as A7
import art_cap9 as A9
import art_cap16 as A16
from art2 import *  # noqa
from art_cap2 import pitch_bg, SKIN_C, SKIN_H, SKIN_S, RED  # noqa
from art_cap9 import CELESTE, CELESTE_SH, SCOUT_HAIR, field, crowd  # noqa
from art_cap16 import guayos, person, BODY_H, body  # noqa

OUT = "/home/claude/matias_video22/frames"
os.makedirs(OUT, exist_ok=True)
art2.OUT = OUT
A7.art2.OUT = OUT
A16.art2.OUT = OUT
A9.art2.OUT = OUT


def mauro_bust(c, cx=780, mood="smile", y=1050):
    c.rr(cx - 200, y + 130, cx + 200, 1920, 70, CELESTE)
    c.rr(cx, y + 140, cx + 200, 1920, 70, (CELESTE_SH[0], CELESTE_SH[1], CELESTE_SH[2], 150))
    c.rect(cx - 4, y + 140, cx + 4, 1920, (240, 244, 250))
    head(c, cx, y, 1.12, SKIN_H, SCOUT_HAIR, "messy", mood, look=-1)


def mati_bust(c, cx=300, mood="open", y=1050, look=1):
    c.rr(cx - 180, y + 130, cx + 180, 1920, 70, YEL)
    c.rr(cx, y + 140, cx + 180, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, cx, y, 1.1, SKIN, HAIR, "messy", mood, look=look)


def cancha(c, seed=11):
    field(c, 780)
    crowd(c, 560, 700, seed)
    c.blur(5)


def amanecer(c):
    c.glow(900, 700, 700, (255, 190, 130), 0.35)


def santi_bust(c, cx=780, mood="smile", y=1050):
    c.rr(cx - 200, y + 130, cx + 200, 1920, 70, RED)
    c.rr(cx, y + 140, cx + 200, 1920, 70, (140, 28, 36, 150))
    head(c, cx, y, 1.1, SKIN_S, A7.SANTI_HAIR, "cap", mood, look=-1)


def lluvia(c, n=170, seed=5):
    import random
    r = random.Random(seed)
    for _ in range(n):
        x = r.randint(0, W); y = r.randint(0, 1900); l = r.randint(50, 110)
        c.rect(x, y, x + 3, y + l, (200, 215, 235, 120))


def noche(c):
    c.grad(0, 1920, (22, 28, 58), (10, 12, 30))
    c.rect(0, 1560, W, 1920, (44, 36, 52))
    for k in range(9):                                            # casitas de ladera con luces
        x = 40 + k * 120
        c.rect(x, 380 + (k % 3) * 70, x + 100, 700, (52, 46, 70))
        c.rect(x + 30, 450 + (k % 3) * 70, x + 60, 490 + (k % 3) * 70, (255, 214, 130))
    c.blur(4)


def silla(c, x=150, y=1500):
    c.rr(x, y - 260, x + 30, y + 120, 6, (120, 78, 44))
    c.rr(x, y - 20, x + 220, y + 20, 8, (140, 92, 52))
    c.rr(x + 190, y - 20, x + 220, y + 120, 6, (120, 78, 44))
    c.rr(x, y - 260, x + 220, y - 230, 8, (140, 92, 52))


def scene1():
    c = C(); noche(c)
    c.rr(700, 700, 1040, 1760, 14, (255, 226, 170))               # puerta abierta con luz
    c.glow(870, 1200, 700, (255, 200, 120), 0.35)
    person(c, 300, "M", "open", look=1)
    person(c, 800, "A", "open", look=-1)
    guayos(c, 300, 1800, 0.38)
    c.save("s1", shift=0)


def scene2():
    c = C()
    c.grad(0, 1920, (96, 62, 40), (50, 30, 24))
    c.glow(540, 700, 1000, (255, 190, 110), 0.40)
    silla(c, 70, 1560)
    person(c, 430, "M", "smile", sc=1.15, look=1)
    person(c, 650, "A", "smile", sc=1.15, look=-1)
    c.save("s2", shift=0)


def scene3():
    c = C()
    c.grad(0, 1920, (96, 62, 40), (50, 30, 24))
    c.glow(540, 700, 1000, (255, 190, 110), 0.35)
    person(c, 190, "M", "worry", sc=0.95, look=1)
    person(c, 540, "P", "open", sc=0.95)
    person(c, 890, "L", "open", sc=0.95, look=-1)
    c.save("s3", shift=0)


def scene4():
    c = C()
    c.grad(0, 1920, (14, 18, 40), (8, 10, 24))
    c.rect(0, 1560, W, 1920, (34, 28, 46))
    c.glow(540, 1300, 700, (255, 220, 150), 0.26)
    person(c, 540, "M", "open", look=0)
    c.rr(120, 1700, 220, 1800, 10, (250, 244, 224))                 # la notica
    guayos(c, 840, 1790, 0.42)
    c.save("s4", shift=0)


if __name__ == "__main__":
    for i in range(1, 5):
        art2.OUT = OUT
        globals()[f"scene{i}"]()
    from PIL import Image
    os.makedirs("/home/claude/matias_video22/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT}/s{i}.png").resize((270, 480)) for i in range(1, 5)]
    sheet = Image.new("RGB", (280 * 4, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video22/tmp/contact.png")
    print("ok")

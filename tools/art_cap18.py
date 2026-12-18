"""Escenas del cap 18 (ganó B del cap 15: antes, la prueba). 1 Mauro y Matías · 2 Don Hernán le amarra los guayos · 3 gol y celular · 4 decisión."""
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

OUT = "/home/claude/matias_video18/frames"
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


def scene1():
    c = C(); cancha(c, 11); amanecer(c)
    mati_bust(c, 300, "determined"); mauro_bust(c, 780, "smile")
    c.rr(120, 1690, 200, 1770, 10, (250, 244, 224))   # la notica en el bolsillo
    guayos(c, 300, 1790, 0.42)
    c.save("s1", shift=0)


def scene2():
    c = C(); cancha(c, 7); amanecer(c)
    mati_bust(c, 300, "worry"); mauro_bust(c, 780, "worry")
    c.save("s2", shift=0)


def scene3():
    c = C()
    c.grad(0, 1920, (14, 18, 40), (8, 10, 24))
    c.rr(0, 1500, W, 1920, 0, (34, 28, 46))                         # cama
    c.rect(0, 1490, W, 1506, (22, 18, 32))
    c.glow(560, 1560, 520, (150, 200, 255), 0.30)                  # luz del celular
    mati_bust(c, 380, "worry", y=1000, look=1)
    c.rr(600, 1380, 860, 1760, 26, (20, 20, 24)); c.rr(614, 1396, 846, 1744, 18, (120, 200, 140))
    c.text(730, 1500, "ABUELA", 40, (20, 40, 20))
    c.rr(650, 1640, 810, 1700, 20, (255, 255, 255)); c.text(730, 1670, "contestó", 30, (20, 40, 20))
    c.save("s3", shift=0)


def scene4():
    c = C()
    c.grad(0, 1920, (14, 18, 40), (8, 10, 24))
    c.rect(0, 1560, W, 1920, (34, 28, 46))
    c.rr(840, 300, 1040, 1060, 8, (255, 230, 170))                 # la puerta con luz del pasillo
    c.glow(940, 700, 560, (255, 220, 150), 0.30)
    mati_bust(c, 300, "worry", y=1050, look=1)
    c.rr(580, 1180, 980, 1920, 70, RED)
    c.rr(780, 1190, 980, 1920, 70, (140, 28, 36, 150))
    head(c, 780, 1050, 1.1, SKIN_S, A7.SANTI_HAIR, "cap", "smile", look=-1)
    c.save("s4", shift=0)


if __name__ == "__main__":
    for i in range(1, 5):
        art2.OUT = OUT
        globals()[f"scene{i}"]()
    from PIL import Image
    os.makedirs("/home/claude/matias_video18/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT}/s{i}.png").resize((270, 480)) for i in range(1, 5)]
    sheet = Image.new("RGB", (280 * 4, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video18/tmp/contact.png")
    print("ok")

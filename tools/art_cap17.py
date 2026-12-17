"""Escenas del cap 17 (ganó B del cap 15: antes, la prueba). 1 Mauro y Matías · 2 Don Hernán le amarra los guayos · 3 gol y celular · 4 decisión."""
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
from art_cap2 import pitch_bg, SKIN_C, SKIN_H  # noqa
from art_cap9 import CELESTE, CELESTE_SH, SCOUT_HAIR, field, crowd  # noqa
from art_cap16 import guayos, person, BODY_H, body  # noqa

OUT = "/home/claude/matias_video17/frames"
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


def scene1():
    c = C(); cancha(c, 11)
    mati_bust(c, 300, "determined"); mauro_bust(c, 780, "smile")
    c.rr(560, 1500, 860, 1760, 10, (250, 244, 224))
    for k in range(5):
        c.rect(590, 1540 + k * 36, 590 + (230 if k % 2 == 0 else 180), 1546 + k * 36, (130, 120, 110))
    c.rect(600, 1730, 760, 1736, (40, 40, 40))
    c.rr(800, 1560, 818, 1720, 6, (30, 60, 140))
    guayos(c, 300, 1790, 0.42)
    c.save("s1", shift=0)


def scene2():
    c = C()
    c.grad(0, 1920, (120, 160, 120), (70, 100, 80))
    c.rect(0, 1560, W, 1920, (96, 80, 70)); c.rect(0, 1550, W, 1566, (70, 56, 50))
    c.rr(40, 380, 1040, 520, 18, (150, 110, 70))      # banca
    c.blur(4)
    mati_bust(c, 300, "worry", look=1)
    person(c, 780, "H", "worry", y=1050, sc=1.1, look=-1)
    c.rr(190, 1420, 330, 1700, 26, (20, 20, 24)); c.rr(202, 1436, 318, 1684, 18, (120, 200, 140))
    c.text(260, 1540, "ABUELA", 24, (20, 40, 20))
    c.save("s2", shift=0)


def scene3():
    c = C()
    c.grad(0, 1920, (120, 160, 120), (70, 100, 80))
    c.rect(0, 1560, W, 1920, (96, 80, 70)); c.rect(0, 1550, W, 1566, (70, 56, 50))
    c.rr(40, 380, 1040, 520, 18, (150, 110, 70))
    c.blur(4)
    mati_bust(c, 300, "open", look=1)
    person(c, 780, "H", "smile", y=1050, sc=1.1, look=-1)
    guayos(c, 300, 1760, 0.45)
    c.save("s3", shift=0)


def scene4():
    c = C()
    pitch_bg(c, 560)
    c.rect(0, 940, W, 1920, (88, 150, 76)); c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    # A: Matías + Mauro con el contrato
    c.rr(130, 620, 480, 940, 70, YEL); c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(600, 620, 950, 940, 70, CELESTE); c.rr(780, 630, 950, 940, 70, (CELESTE_SH[0], CELESTE_SH[1], CELESTE_SH[2], 150))
    head(c, 780, 500, 1.05, SKIN_H, SCOUT_HAIR, "messy", "smile")
    c.rr(380, 760, 700, 960, 10, (250, 244, 224))
    for k in range(4):
        c.rect(410, 790 + k * 34, 410 + (230 if k % 2 == 0 else 180), 796 + k * 34, (130, 120, 110))
    # B: Matías con el celular y la abuela llamando
    c.rr(130, 1560, 480, 1900, 70, YEL); c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(570, 1560, 900, 1780, 16, (245, 245, 250)); c.rect(570, 1560, 900, 1620, (30, 60, 140))
    c.text(735, 1600, "MEDELLÍN", 34, (255, 255, 255)); c.text(735, 1710, "MDE", 80, (30, 30, 40))
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21)); c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21)); c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s4", shift=0)


if __name__ == "__main__":
    for i in range(1, 5):
        art2.OUT = OUT
        globals()[f"scene{i}"]()
    from PIL import Image
    os.makedirs("/home/claude/matias_video17/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT}/s{i}.png").resize((270, 480)) for i in range(1, 5)]
    sheet = Image.new("RGB", (280 * 4, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video17/tmp/contact.png")
    print("ok")

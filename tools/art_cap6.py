"""Escenas del capítulo 6 (ganó A: le cuenta la verdad). Seis planos cortos:
1 Matías (primer plano) · 2 Carolina (primer plano) · 3 los dos · 4-5 cancha (Carolina / Santi) · 6 decisión."""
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

OUT6 = "/home/claude/matias_video6/frames"
os.makedirs(OUT6, exist_ok=True)
art2.OUT = OUT6
SKIN_AB = (216, 176, 152)


def busts(name, mood_c):
    def f():
        c = C()
        gold_pitch(c, 780)
        c.rect(0, 0, W, 1920, (255, 255, 255, 12))
        goal(c, 300, 430, 780, 700)
        c.blur(5)
        c.rr(120, 1180, 480, 1920, 70, YEL)
        c.rr(300, 1190, 480, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
        head(c, 300, 1050, 1.1, SKIN, HAIR, "messy", "worry", look=1)
        c.rr(600, 1180, 960, 1920, 70, (28, 44, 100))
        c.rr(780, 1190, 960, 1920, 70, (20, 32, 78, 150))
        head(c, 780, 1050, 1.08, SKIN_C, (30, 22, 24), "long", mood_c)
        c.save(name, shift=0)
    return f


def cancha(name, mood_s):
    def f():
        c = C()
        gold_pitch(c, 900)
        c.rect(0, 0, W, 1920, (255, 255, 255, 18))
        goal(c, 640, 640, 1010, 880)
        for (x, y, s) in ((110, 1040, 0.7), (990, 1090, 0.7)):
            cone(c, x, y, s)
        c.blur(5)
        c.ell(540, 1522, 190, 28, (0, 0, 0, 60))
        carolina(c, 540, 1500, 1.1, cheer=False)
        c.ell(215, 1522, 200, 30, (0, 0, 0, 60))
        matias_stand(c, 215, 1500, 1.15, mood="worry")
        c.ell(865, 1522, 200, 30, (0, 0, 0, 60))
        santi_stand(c, 865, 1500, 1.15, mood=mood_s)
        c.save(name)
    return f


def decision():
    """A) acepta el permiso: cuida a su abuela  B) lo rechaza: entrena por su cupo."""
    c = C()
    pitch_bg(c, 560)                                   # panel A (arriba)
    c.rect(0, 940, W, 1920, (88, 150, 76))             # panel B (abajo)
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    # A: Matías y su abuela
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "smile", look=1)
    c.rr(600, 620, 950, 940, 70, (170, 130, 190))
    head(c, 780, 510, 1.1, SKIN_AB, HAIR, "bun", "smile", old=True)
    # B: Matías y Carolina (entrenando por el cupo)
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(600, 1560, 950, 1900, 70, (28, 44, 100))
    c.rr(780, 1570, 950, 1900, 70, (20, 32, 78, 150))
    head(c, 780, 1420, 1.0, SKIN_C, (30, 22, 24), "long", "smile")
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s6", shift=0)


scene1 = busts("s1", "determined")
scene2 = busts("s2", "determined")
scene3 = busts("s3", "smile")
scene4 = cancha("s4", "determined")
scene5 = cancha("s5", "determined")
scene6 = decision

if __name__ == "__main__":
    for i in range(1, 7):
        globals()[f"scene{i}"]()
    from PIL import Image
    ims = [Image.open(f"{OUT6}/s{i}.png").resize((270, 480)) for i in range(1, 7)]
    sheet = Image.new("RGB", (280 * 6, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video6/tmp/contact.png")
    print("ok")

"""Escenas del capítulo 5 (ganó A: va al partido; la abuela va al médico).
1 penal (gancho) · 2 clínica, la abuela sola · 3 Matías y Santi · 4 decisión: ¿quién patea?"""
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap3 as A3
import art_cap4 as A4
from art2 import *  # noqa
from art_cap2 import (mountains, santi_stand, carolina, cone, pitch_bg, RED, SKIN_S, SKIN_C)  # noqa
from art_cap3 import note, goal, gold_pitch  # noqa
from art_cap4 import clock  # noqa

OUT5 = "/home/claude/matias_video5/frames"
os.makedirs(OUT5, exist_ok=True)
art2.OUT = OUT5
SKIN_AB = (216, 176, 152)


def spot(c, x, y):
    c.ell(x, y, 34, 10, (255, 255, 255, 230))


def n1():
    """Gancho: Matías gana el cupo. Carolina lo felicita; Santi, atrás, agacha la cabeza."""
    c = C()
    gold_pitch(c, 900)
    c.rect(0, 0, W, 1920, (255, 255, 255, 18))
    goal(c, 640, 640, 1010, 880)
    for (x, y, s) in ((110, 1040, 0.7), (990, 1090, 0.7)):
        cone(c, x, y, s)
    c.blur(5)
    c.ell(540, 1522, 190, 28, (0, 0, 0, 60))
    carolina(c, 540, 1500, 1.1, cheer=True)
    c.ell(215, 1522, 200, 30, (0, 0, 0, 60))
    matias_stand(c, 215, 1500, 1.15, mood="smile")
    c.ell(865, 1522, 200, 30, (0, 0, 0, 60))
    santi_stand(c, 865, 1500, 1.15, mood="worry")
    c.save("s1")


def chair(c, x0, y0, x1, y1, col=(52, 120, 150)):
    c.rr(x0, y0, x1, y0 + 250, 30, col)                              # respaldo
    c.rr(x0 - 10, y0 + 260, x1 + 10, y0 + 340, 24, tuple(int(v * 0.8) for v in col))  # asiento
    c.rect(x0 + 30, y0 + 340, x0 + 50, y1, (60, 62, 70))
    c.rect(x1 - 50, y0 + 340, x1 - 30, y1, (60, 62, 70))


def n2():
    """Sala de espera: la abuela sola, con la notica en las manos; sillas vacías, turno en la pantalla."""
    c = C()
    c.grad(0, 1920, (206, 230, 222), (160, 192, 190))
    c.rect(0, 1580, W, 1920, (132, 146, 150))
    c.rect(0, 1570, W, 1590, (96, 108, 112))
    c.rr(60, 170, 420, 480, 22, (70, 96, 104))                       # cartelera
    c.text(240, 260, "TURNO", 50, (255, 255, 255))
    c.text(240, 370, "47", 150, (255, 80, 70))
    clock(c, 760, 330, 140, 9, 40)
    c.rr(840, 560, 1030, 1130, 18, (214, 190, 150))                  # puerta del consultorio
    c.rr(856, 580, 1014, 1110, 10, (236, 216, 180))
    c.rr(780, 470, 1050, 540, 12, (30, 64, 175))
    c.text(915, 505, "CONSULTORIO 2", 28, (255, 255, 255))
    c.blur(3)
    c.rr(330, 1180, 1040, 1920, 60, (52, 120, 150))
    # Matías (busto, a la izquierda) y la abuela (a la derecha) con la orden médica
    c.rr(70, 1500, 430, 1920, 70, YEL)
    c.rr(250, 1510, 430, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 250, 1370, 1.08, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(560, 1500, 960, 1920, 70, (170, 130, 190))
    c.rr(760, 1510, 960, 1920, 70, (130, 96, 150, 150))
    head(c, 760, 1360, 1.12, SKIN_AB, HAIR, "bun", "worry", old=True)
    note(c, 760, 1650, 1.1)
    c.ell(690, 1650, 26, 26, SKIN_AB)
    c.ell(830, 1650, 26, 26, SKIN_AB)
    c.save("s2", shift=0)


def n3():
    """Carolina pregunta: ¿hay algo que deba saber? Bustos de Matías y Carolina."""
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
    head(c, 780, 1050, 1.08, SKIN_C, (30, 22, 24), "long", "smile")
    c.save("s3", shift=0)


def n4():
    """Decisión única. A) le cuenta la verdad a Carolina  B) se calla y firma (secreto con la abuela)."""
    c = C()
    pitch_bg(c, 560)                                   # panel A
    c.rect(0, 940, W, 1920, (88, 150, 76))             # panel B
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(600, 620, 950, 940, 70, (28, 44, 100))
    c.rr(780, 630, 950, 940, 70, (20, 32, 78, 150))
    head(c, 780, 500, 1.0, SKIN_C, (30, 22, 24), "long", "smile")
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(640, 1560, 940, 1900, 70, (170, 130, 190))
    head(c, 790, 1470, 1.12, SKIN_AB, HAIR, "bun", "worry", old=True)
    note(c, 470, 1810, 0.9)
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s4", shift=0)


scene1, scene2, scene3, scene4 = n1, n2, n3, n4

if __name__ == "__main__":
    scene1(); scene2(); scene3(); scene4()
    from PIL import Image
    ims = [Image.open(f"{OUT5}/s{i}.png").resize((324, 576)) for i in range(1, 5)]
    sheet = Image.new("RGB", (324 * 4 + 30, 576), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 334, 0))
    sheet.save("/home/claude/matias_video5/tmp/contact.png")
    print("ok")

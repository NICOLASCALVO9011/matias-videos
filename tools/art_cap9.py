"""Escenas del capítulo 9 (ganó A del cap 8: acepta la ayuda del club). Partido, dos goles y un ojeador argentino.
1-2 Matías/Carolina (bustos) · 3-4 goles (plano general) · 5-6 ojeador/Carolina · 7 decisión."""
import os
import sys
import random

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap3 as A3
from art2 import *  # noqa
from art_cap2 import (carolina, cone, pitch_bg, SKIN_C, SKIN_H)  # noqa
from art_cap3 import goal, gold_pitch  # noqa

OUT9 = "/home/claude/matias_video9/frames"
os.makedirs(OUT9, exist_ok=True)
art2.OUT = OUT9
CELESTE = (118, 182, 230)
CELESTE_SH = (84, 140, 190)
SCOUT_HAIR = (46, 38, 36)


def crowd(c, y0, y1, seed=1):
    """Gradas lejanas: puntitos de colores."""
    rnd = random.Random(seed)
    c.rect(0, y0, W, y1, (60, 66, 96, 220))
    cols = [(240, 200, 60), (230, 90, 90), (240, 240, 245), (90, 150, 230), (250, 150, 60)]
    for _ in range(420):
        x, y = rnd.randint(0, W), rnd.randint(y0 + 6, y1 - 6)
        c.ell(x, y, 9, 9, rnd.choice(cols))


def field(c, horizon=900):
    gold_pitch(c, horizon)
    c.rect(0, 0, W, 1920, (255, 255, 255, 14))


def busts_m(name, mood_m, mood_c):
    """Matías (izquierda) y Carolina (derecha), cancha de fondo."""
    def f():
        c = C()
        field(c, 780)
        crowd(c, 560, 700, 3)
        goal(c, 300, 430, 780, 700)
        c.blur(5)
        c.rr(120, 1180, 480, 1920, 70, YEL)
        c.rr(300, 1190, 480, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
        head(c, 300, 1050, 1.1, SKIN, HAIR, "messy", mood_m, look=1)
        c.rr(600, 1180, 960, 1920, 70, (28, 44, 100))
        c.rr(780, 1190, 960, 1920, 70, (20, 32, 78, 150))
        head(c, 780, 1050, 1.08, SKIN_C, (30, 22, 24), "long", mood_c)
        c.save(name, shift=0)
    return f


def busts_scout(name, mood_s, mood_c):
    """El ojeador argentino (izquierda, campera celeste y libreta) y Carolina (derecha)."""
    def f():
        c = C()
        field(c, 780)
        crowd(c, 560, 700, 5)
        c.blur(5)
        c.rr(100, 1180, 500, 1920, 70, CELESTE)
        c.rr(300, 1190, 500, 1920, 70, (CELESTE_SH[0], CELESTE_SH[1], CELESTE_SH[2], 150))
        c.rect(296, 1190, 304, 1920, (240, 244, 250))
        c.rr(330, 1560, 470, 1700, 8, (240, 232, 200))
        c.rect(330, 1560, 470, 1576, (120, 90, 50))
        head(c, 300, 1050, 1.12, SKIN_H, SCOUT_HAIR, "messy", mood_s, look=-1)
        c.rr(600, 1180, 960, 1920, 70, (28, 44, 100))
        c.rr(780, 1190, 960, 1920, 70, (20, 32, 78, 150))
        head(c, 780, 1050, 1.08, SKIN_C, (30, 22, 24), "long", mood_c)
        c.save(name, shift=0)
    return f


def gol(name, flip_cones=False):
    """Plano general: arco a la derecha; Matías entra corriendo con el balón (sprites aparte)."""
    def f():
        c = C()
        field(c, 880)
        crowd(c, 560, 690, 7)
        goal(c, 560, 640, 1010, 880)
        for (x, y, s) in (((130, 1010, 0.7), (250, 1090, 0.8)) if not flip_cones else ((180, 1060, 0.8), (90, 1180, 0.9))):
            cone(c, x, y, s)
        c.blur(5)
        c.glow(900, 300, 700, (255, 200, 120), 0.35)
        c.save(name)
    return f


def decision():
    """A) escucha a Argentina (Matías y el ojeador)  B) se queda con el club (Matías y Carolina)."""
    c = C()
    pitch_bg(c, 560)
    c.rect(0, 940, W, 1920, (88, 150, 76))
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "open", look=1)
    c.rr(600, 620, 950, 940, 70, CELESTE)
    c.rr(780, 630, 950, 940, 70, (CELESTE_SH[0], CELESTE_SH[1], CELESTE_SH[2], 150))
    head(c, 780, 500, 1.05, SKIN_H, SCOUT_HAIR, "messy", "smile")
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
    c.save("s7", shift=0)


scene1 = busts_m("s1", "worry", "determined")
scene2 = busts_m("s2", "worry", "smile")
scene3 = gol("s3")
scene4 = gol("s4", flip_cones=True)
scene5 = busts_scout("s5", "open", "worry")
scene6 = busts_scout("s6", "smile", "worry")
scene7 = decision

if __name__ == "__main__":
    for i in range(1, 8):
        globals()[f"scene{i}"]()
    from PIL import Image
    ims = [Image.open(f"{OUT9}/s{i}.png").resize((270, 480)) for i in range(1, 8)]
    sheet = Image.new("RGB", (280 * 7, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video9/tmp/contact.png")
    print("ok")

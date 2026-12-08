"""Escenas del capítulo 8 (Matías acepta el trato).
1 cuartico: trato · 2 clínica: la notica · 3 cancha: renuncia · 4 clínica: operación bien · 5 cancha: Santi confiesa · 6 decisión."""
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap3 as A3
import art_cap4 as A4
import art_cap5 as A5
from art2 import *  # noqa
from art2 import matias_stand  # noqa
from art_cap2 import (santi_stand, carolina, cone, pitch_bg, RED, SKIN_S, SKIN_C)  # noqa
from art_cap3 import note, goal, gold_pitch  # noqa
from art_cap4 import clock  # noqa

OUT7 = "/home/claude/matias_video8/frames"
os.makedirs(OUT7, exist_ok=True)
art2.OUT = OUT7
SKIN_AB = (216, 176, 152)
SANTI_HAIR = (60, 40, 30)


def clinica(name, mood_m, mood_a):
    """Sala de espera: Matías (izquierda) y la abuela con la notica (derecha)."""
    def f():
        c = C()
        c.grad(0, 1920, (206, 230, 222), (160, 192, 190))
        c.rect(0, 1580, W, 1920, (132, 146, 150))
        c.rect(0, 1570, W, 1590, (96, 108, 112))
        c.rr(60, 170, 420, 480, 22, (70, 96, 104))
        c.text(240, 260, "TURNO", 50, (255, 255, 255))
        c.text(240, 370, "52", 150, (255, 80, 70))
        clock(c, 760, 330, 140, 7, 10)
        c.rr(840, 560, 1030, 1130, 18, (214, 190, 150))
        c.rr(856, 580, 1014, 1110, 10, (236, 216, 180))
        c.rr(780, 470, 1050, 540, 12, (30, 64, 175))
        c.text(915, 505, "ESPECIALISTA", 30, (255, 255, 255))
        c.blur(3)
        c.rr(330, 1180, 1040, 1920, 60, (52, 120, 150))
        c.rr(70, 1500, 430, 1920, 70, YEL)
        c.rr(250, 1510, 430, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
        head(c, 250, 1370, 1.08, SKIN, HAIR, "messy", mood_m, look=1)
        c.rr(560, 1500, 960, 1920, 70, (170, 130, 190))
        c.rr(760, 1510, 960, 1920, 70, (130, 96, 150, 150))
        head(c, 760, 1360, 1.12, SKIN_AB, HAIR, "bun", mood_a, old=True)
        note(c, 760, 1650, 1.1)
        c.ell(690, 1650, 26, 26, SKIN_AB)
        c.ell(830, 1650, 26, 26, SKIN_AB)
        c.save(name, shift=0)
    return f


def cancha(name, mood_m, mood_s):
    """Cancha: Carolina (izquierda), Santi (derecha) y Matías al frente; un cono vacío."""
    def f():
        c = C()
        gold_pitch(c, 900)
        c.rect(0, 0, W, 1920, (255, 255, 255, 18))
        goal(c, 640, 640, 1010, 880)
        for (x, y, s) in ((990, 1090, 0.7), (120, 1100, 0.6)):
            cone(c, x, y, s)
        c.blur(5)
        carolina(c, 250, 1380, 0.95, cheer=False)
        c.ell(840, 1402, 170, 26, (0, 0, 0, 60))
        santi_stand(c, 840, 1380, 0.95, mood=mood_s)
        c.ell(540, 1782, 200, 30, (0, 0, 0, 70))
        matias_stand(c, 540, 1760, 1.05, mood=mood_m)
        c.save(name, shift=0)
    return f


def cuartico(name, mood_m, mood_s, mood_a):
    """Noche en el cuartico: la abuela al fondo con la olla de empanadas; Matías y Santi en primer plano."""
    def f():
        c = C()
        c.grad(0, 1920, (238, 196, 140), (150, 98, 70))
        c.rr(90, 180, 470, 620, 16, (40, 52, 96))                    # ventana de noche
        c.rr(110, 200, 450, 600, 10, (24, 32, 70))
        for (x, y) in ((170, 260), (300, 330), (400, 240), (230, 460), (380, 520)):
            c.ell(x, y, 5, 5, (255, 240, 200))
        c.rect(275, 200, 285, 600, (40, 52, 96))
        c.rr(720, 260, 1000, 1180, 14, (120, 70, 44))                # puerta abierta
        c.rr(740, 280, 980, 1160, 10, (40, 30, 34))
        c.rect(0, 1240, W, 1920, (110, 74, 56))
        c.rr(370, 1040, 720, 1260, 20, (90, 90, 96))                 # estufa
        c.ell(545, 1030, 120, 30, (60, 60, 66))
        c.rr(450, 960, 640, 1040, 20, (150, 150, 158))               # olla
        c.glow(545, 940, 160, (255, 230, 200), 0.35)
        c.blur(4)
        # abuela al fondo (busto)
        c.rr(400, 900, 690, 1300, 60, (170, 130, 190))
        head(c, 545, 790, 0.85, SKIN_AB, HAIR, "bun", mood_a, old=True)
        # Matías (izquierda) y Santi (derecha)
        c.rr(90, 1230, 450, 1920, 70, YEL)
        c.rr(270, 1240, 450, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
        head(c, 270, 1100, 1.1, SKIN, HAIR, "messy", mood_m, look=1)
        c.rr(630, 1230, 990, 1920, 70, RED)
        c.rr(810, 1240, 990, 1920, 70, (150, 30, 40, 150))
        c.text(810, 1440, "9", 120, (255, 255, 255))
        head(c, 810, 1100, 1.1, SKIN_S, SANTI_HAIR, "cap", mood_s)
        c.save(name, shift=0)
    return f


def decision():
    """A) recupera su cupo (Matías solo con el balón)  B) le deja el puesto a Santi (Matías y Santi juntos)."""
    c = C()
    pitch_bg(c, 560)
    c.rect(0, 940, W, 1920, (88, 150, 76))
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    # A: Matías solo con el balón, decidido
    c.rr(250, 620, 620, 940, 70, YEL)
    c.rr(430, 630, 620, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 430, 500, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    ball(c, 790, 820, 90)
    # B: Matías y Santi juntos
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "smile", look=1)
    c.rr(600, 1560, 950, 1900, 70, RED)
    c.rr(780, 1570, 950, 1900, 70, (150, 30, 40, 150))
    head(c, 780, 1420, 1.05, SKIN_S, SANTI_HAIR, "cap", "smile")
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s6", shift=0)


scene1 = cuartico("s1", "worry", "worry", "worry")
scene2 = clinica("s2", "worry", "smile")
scene3 = cancha("s3", "worry", "worry")
scene4 = clinica("s4", "smile", "smile")
scene5 = cancha("s5", "open", "open")
scene6 = decision

if __name__ == "__main__":
    for i in range(1, 7):
        globals()[f"scene{i}"]()
    from PIL import Image
    ims = [Image.open(f"{OUT7}/s{i}.png").resize((270, 480)) for i in range(1, 7)]
    sheet = Image.new("RGB", (280 * 6, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video8/tmp/contact.png")
    print("ok")

"""Escenas del capítulo 10 (ganó A del cap 9: Matías escucha la oferta de Argentina).
1-2 Matías y Mauro (el ojeador) · 3-4 clínica (la abuela salió bien de la operación) · 5 Carolina · 6 decisión."""
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap6 as A6
import art_cap7b as A7
import art_cap9 as A9
from art2 import *  # noqa
from art_cap2 import pitch_bg, SKIN_C, SKIN_H  # noqa
from art_cap6 import SKIN_AB  # noqa
from art_cap9 import CELESTE, CELESTE_SH, SCOUT_HAIR, field, crowd  # noqa

OUT10 = "/home/claude/matias_video10/frames"
os.makedirs(OUT10, exist_ok=True)
art2.OUT = OUT10
A7.art2.OUT = OUT10


def busts_mauro(name, mood_m, mood_r):
    """Matías (izquierda) y Mauro, el ojeador argentino (derecha), al borde de la cancha."""
    def f():
        c = C()
        field(c, 780)
        crowd(c, 560, 700, 11)
        c.blur(5)
        c.rr(120, 1180, 480, 1920, 70, YEL)
        c.rr(300, 1190, 480, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
        head(c, 300, 1050, 1.1, SKIN, HAIR, "messy", mood_m, look=1)
        c.rr(580, 1180, 980, 1920, 70, CELESTE)
        c.rr(780, 1190, 980, 1920, 70, (CELESTE_SH[0], CELESTE_SH[1], CELESTE_SH[2], 150))
        c.rect(776, 1190, 784, 1920, (240, 244, 250))
        # libreta con el nombre de Matías
        c.rr(610, 1560, 770, 1720, 8, (240, 232, 200))
        c.rect(610, 1560, 770, 1578, (120, 90, 50))
        c.text(690, 1640, "MATÍAS 14", 26, (60, 40, 30))
        head(c, 780, 1050, 1.12, SKIN_H, SCOUT_HAIR, "messy", mood_r, look=-1)
        c.save(name, shift=0)
    return f


def decision():
    """A) se va solo a Buenos Aires (Matías y Mauro)  B) se queda en Bogotá con su abuela."""
    c = C()
    pitch_bg(c, 560)
    c.rect(0, 940, W, 1920, (88, 150, 76))
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(600, 620, 950, 940, 70, CELESTE)
    c.rr(780, 630, 950, 940, 70, (CELESTE_SH[0], CELESTE_SH[1], CELESTE_SH[2], 150))
    head(c, 780, 500, 1.05, SKIN_H, SCOUT_HAIR, "messy", "smile")
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "smile", look=1)
    c.rr(600, 1560, 950, 1900, 70, (170, 130, 190))
    c.rr(780, 1570, 950, 1900, 70, (130, 96, 150, 150))
    head(c, 780, 1420, 1.05, SKIN_AB, HAIR, "bun", "smile", old=True)
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s6", shift=0)


scene1 = busts_mauro("s1", "open", "smile")
scene2 = busts_mauro("s2", "worry", "determined")
scene3 = A7.clinica("s3", "smile", "smile")
scene4 = A7.clinica("s4", "worry", "worry")
scene5 = A6.busts("s5", "worry")
scene6 = decision

if __name__ == "__main__":
    A6.art2.OUT = OUT10
    for i in range(1, 7):
        art2.OUT = OUT10
        globals()[f"scene{i}"]()
    from PIL import Image
    os.makedirs("/home/claude/matias_video10/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT10}/s{i}.png").resize((270, 480)) for i in range(1, 7)]
    sheet = Image.new("RGB", (280 * 6, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video10/tmp/contact.png")
    print("ok")

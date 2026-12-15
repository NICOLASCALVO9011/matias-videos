"""Escenas del capítulo 15 (ganó A del cap 13B: lee el papel en el avión).
1 aeropuerto: papá y los guayos remendados · 2 aeropuerto: mamá le acomoda la camiseta · 3 videollamada con la abuela
4 avión: el papel escondido en el guayo (Matías + Don Hernán) · 5 decisión."""
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap6 as A6
import art_cap7b as A7
from art2 import *  # noqa
from art_cap2 import SKIN_C, SKIN_H  # noqa
from art_cap7 import SKIN_AB  # noqa
from art_cap7b import clock  # noqa

OUT15 = "/home/claude/matias_video15/frames"
os.makedirs(OUT15, exist_ok=True)
art2.OUT = OUT15
A7.art2.OUT = OUT15

SKIN_P = (206, 150, 114)      # papá Jorge
SKIN_L = (214, 160, 124)      # mamá Luz Marina
HAIR_P = (34, 24, 20)
HAIR_L = (92, 54, 36)
BODY_H = ((70, 100, 150), (50, 76, 120, 150))
BODY_P = ((98, 112, 70), (72, 84, 50, 150))      # chaqueta verde oliva
BODY_L = ((196, 98, 70), (150, 70, 52, 150))     # blusa terracota
BODY_M = (YEL, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
BODY_A = ((170, 130, 190), (130, 96, 150, 150))  # abuela


def body(c, x0, x1, y0, col):
    c.rr(x0, y0, x1, 1920, 70, col[0])
    mid = (x0 + x1) // 2
    c.rr(mid, y0 + 10, x1, 1920, 70, col[1])


def person(c, cx, kind, mood, y=1050, sc=1.1, look=0):
    """Busto: kind = M, H, P, L, A."""
    x0, x1 = cx - 180, cx + 180
    if kind == "M":
        body(c, x0, x1, y + 130, BODY_M)
        head(c, cx, y, sc, SKIN, HAIR, "messy", mood, look=look)
    elif kind == "H":
        body(c, x0, x1, y + 130, BODY_H)
        head(c, cx, y, sc, SKIN_H, (170, 170, 176), "cap", mood, tone="mustache", old=True, look=look)
    elif kind == "P":
        body(c, x0, x1, y + 130, BODY_P)
        head(c, cx, y, sc, SKIN_P, HAIR_P, "messy", mood, look=look)
    elif kind == "L":
        body(c, x0, x1, y + 130, BODY_L)
        head(c, cx, y, sc, SKIN_L, HAIR_L, "long", mood, look=look)
    elif kind == "A":
        body(c, x0, x1, y + 130, BODY_A)
        head(c, cx, y, sc, SKIN_AB, HAIR, "bun", mood, old=True, look=look)


def guayos(c, cx, cy, s=1.0):
    """Par de guayos viejos, remendados (parches de otro color, cordones blancos)."""
    for dx, rot in ((-120, -1), (120, 1)):
        x = cx + dx * s
        c.rr(x - 100 * s, cy + 40 * s, x + 100 * s, cy + 90 * s, 18 * s, (30, 30, 34))      # suela
        c.rr(x - 100 * s, cy - 30 * s, x + 100 * s, cy + 56 * s, 36 * s, (92, 60, 40))      # cuero
        c.rr(x - 20 * s, cy - 70 * s, x + 90 * s, cy - 10 * s, 20 * s, (92, 60, 40))        # caña
        c.rr(x - 70 * s, cy - 6 * s, x - 20 * s, cy + 26 * s, 8 * s, (160, 120, 70))        # parche
        for k in range(3):
            c.rect(x + (10 + k * 22) * s, cy - 60 * s, x + (22 + k * 22) * s, cy - 22 * s, (240, 240, 240))
        for k in range(3):
            c.rect(x - 90 * s + k * 14 * s, cy + 90 * s, x - 82 * s + k * 14 * s, cy + 104 * s, (30, 30, 34))


def bg_aeropuerto(c, hora=(5, 40)):
    c.grad(0, 1920, (214, 226, 240), (176, 190, 212))
    c.rect(0, 1560, W, 1920, (126, 130, 144))
    c.rect(0, 1550, W, 1570, (90, 94, 108))
    c.rr(80, 170, 1000, 330, 24, (24, 52, 120))
    c.text(540, 250, "SALIDAS · BUENOS AIRES", 46, (255, 255, 255))
    # ventanal con avión
    c.rr(60, 400, 1020, 860, 20, (150, 190, 230))
    c.rect(60, 700, 1020, 860, (120, 150, 120))
    c.rr(300, 560, 760, 640, 40, (245, 245, 250))
    c.rect(560, 520, 600, 580, (245, 245, 250))
    c.rr(690, 580, 780, 620, 14, (36, 80, 150))
    clock(c, 880, 330, 80, hora[0], hora[1])
    c.blur(3)


def bg_gate(c):
    c.grad(0, 1920, (226, 220, 232), (190, 182, 204))
    c.rect(0, 1560, W, 1920, (120, 116, 132))
    c.rect(0, 1550, W, 1570, (84, 80, 96))
    c.rr(120, 190, 960, 330, 20, (30, 64, 175))
    c.text(540, 260, "PUERTA 12 · ABORDANDO", 50, (255, 255, 255))
    c.rr(700, 420, 1010, 640, 18, (24, 30, 44))
    c.text(855, 480, "VIDEOLLAMADA", 28, (160, 220, 160))
    c.blur(3)


def bg_avion(c):
    c.grad(0, 1920, (38, 44, 78), (20, 22, 44))
    c.glow(540, 520, 520, (110, 140, 210), 0.3)
    for k in range(2):
        x = 120 + k * 560
        c.rr(x, 260, x + 340, 620, 90, (26, 30, 58))
        c.rr(x + 22, 282, x + 318, 598, 76, (70, 100, 170))
        c.ell(x + 120, 420, 14, 14, (255, 255, 255, 200))
        c.ell(x + 230, 340, 9, 9, (255, 255, 255, 160))
    c.rect(0, 1560, W, 1920, (30, 34, 60))
    c.blur(4)


def duo(name, bg, left, right, moods, y=1050, sc=1.1, looks=(1, -1), extra=None):
    def f():
        c = C()
        bg(c)
        person(c, 300, left, moods[0], y=y, sc=sc, look=looks[0])
        person(c, 780, right, moods[1], y=y, sc=sc, look=looks[1])
        if extra:
            extra(c)
        c.save(name, shift=0)
    return f


def _guayos_extra(c):
    guayos(c, 540, 1620, 1.0)


def _papel_extra(c):
    guayos(c, 300, 1740, 0.5)
    c.rr(380, 1500, 700, 1810, 10, (0, 0, 0, 50))
    c.rr(370, 1490, 690, 1800, 10, (250, 244, 224))
    for k in range(6):
        c.rect(400, 1540 + k * 36, 400 + (240 if k % 2 == 0 else 190), 1546 + k * 36, (130, 120, 110))


def _papel2_extra(c):
    guayos(c, 300, 1740, 0.5)
    c.rr(260, 1450, 820, 1860, 14, (0, 0, 0, 50))
    c.rr(250, 1440, 810, 1850, 14, (250, 244, 224))
    c.text(530, 1500, "...y la abuela ya firmó.", 38, (60, 50, 44))
    c.text(530, 1556, "Que Matías no sepa", 38, (60, 50, 44))
    c.text(530, 1612, "que fue por la plata.", 38, (60, 50, 44))
    c.text(530, 1700, "— L.", 34, (110, 90, 80))


def _cobija_extra(c):
    c.rr(60, 1500, 1020, 1920, 60, (60, 70, 120))
    c.rr(60, 1500, 1020, 1560, 30, (80, 92, 150))


def _celu_extra(c):
    c.rr(190, 1420, 330, 1700, 26, (20, 20, 24))
    c.rr(202, 1436, 318, 1684, 18, (120, 200, 140))
    c.text(260, 1560, "MAMÁ", 26, (20, 40, 20))


def decision():
    """A) llama a su abuela ya  B) espera a la prueba y la llama después."""
    c = C()
    bg_avion(c)
    c.rect(0, 0, W, 960, (24, 26, 52))
    c.glow(540, 480, 640, (255, 220, 150), 0.3)
    c.blur(4)
    body(c, 130, 480, 640, BODY_M)
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(570, 560, 770, 900, 30, (20, 20, 24))
    c.rr(584, 580, 756, 880, 20, (120, 200, 140))
    c.text(670, 730, "ABUELA", 34, (20, 40, 20))
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rect(0, 950, W, 1920, (30, 34, 60))
    c.glow(540, 1400, 700, (255, 180, 120), 0.3)
    body(c, 130, 480, 1460, BODY_M)
    head(c, 300, 1330, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    guayos(c, 740, 1560, 0.8)
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s5", shift=0)


def _bogota_extra(c):
    c.rr(250, 1440, 830, 1560, 30, (0, 0, 0, 120))
    c.text(540, 1500, "EN LA LLAMADA · BOGOTÁ", 40, (255, 255, 255))


scene1 = duo("s1", bg_avion, "M", "L", ("worry", "worry"), looks=(1, -1), extra=_celu_extra)
scene2 = duo("s2", bg_avion, "M", "L", ("worry", "worry"), looks=(1, -1), extra=_celu_extra)
scene3 = duo("s3", bg_avion, "P", "L", ("worry", "worry"), looks=(1, -1), extra=_bogota_extra)
scene4 = duo("s4", bg_avion, "M", "H", ("determined", "worry"), looks=(0, -1), extra=_cobija_extra)
scene5 = decision

if __name__ == "__main__":
    for i in range(1, 6):
        art2.OUT = OUT15
        globals()[f"scene{i}"]()
    from PIL import Image
    os.makedirs("/home/claude/matias_video15/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT15}/s{i}.png").resize((270, 480)) for i in range(1, 6)]
    sheet = Image.new("RGB", (280 * 5, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video15/tmp/contact.png")
    print("ok")

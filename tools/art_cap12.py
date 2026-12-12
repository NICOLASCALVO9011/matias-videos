"""Escenas del capítulo 12 (ganó A del cap 11: busca primero a su papá; reencuentro con los dos padres).
1 llamada (Matías + Don Hernán) · 2 terminal (Matías + papá Jorge) · 3 clínica (Matías + mamá Luz Marina)
4 notaría (mamá + Don Hernán, las firmas) · 5 papá y mamá, fríos · 6 decisión."""
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap6 as A6
import art_cap7b as A7
from art2 import *  # noqa
from art_cap2 import SKIN_C, SKIN_H  # noqa
from art_cap7b import clock  # noqa

OUT12 = "/home/claude/matias_video12/frames"
os.makedirs(OUT12, exist_ok=True)
art2.OUT = OUT12
A7.art2.OUT = OUT12

SKIN_P = (206, 150, 114)      # papá Jorge
SKIN_L = (214, 160, 124)      # mamá Luz Marina
HAIR_P = (34, 24, 20)
HAIR_L = (92, 54, 36)
BODY_H = ((70, 100, 150), (50, 76, 120, 150))
BODY_P = ((98, 112, 70), (72, 84, 50, 150))      # chaqueta verde oliva
BODY_L = ((196, 98, 70), (150, 70, 52, 150))     # blusa terracota
BODY_M = (YEL, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))


def body(c, x0, x1, y0, col):
    c.rr(x0, y0, x1, 1920, 70, col[0])
    mid = (x0 + x1) // 2
    c.rr(mid, y0 + 10, x1, 1920, 70, col[1])


def person(c, cx, kind, mood, y=1050, sc=1.1, look=0):
    """Busto: kind = M, H, P, L."""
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


def bg_pasillo(c):
    c.grad(0, 1920, (206, 230, 222), (160, 192, 190))
    c.rect(0, 1580, W, 1920, (132, 146, 150))
    c.rect(0, 1570, W, 1590, (96, 108, 112))
    c.rr(60, 190, 420, 500, 22, (70, 96, 104))
    c.text(240, 280, "TURNO", 50, (255, 255, 255))
    c.text(240, 390, "52", 150, (255, 80, 70))
    clock(c, 760, 350, 140, 9, 40)
    c.rr(780, 560, 1050, 640, 12, (30, 64, 175))
    c.text(915, 600, "ESPERA", 34, (255, 255, 255))
    c.blur(3)


def bg_terminal(c):
    c.grad(0, 1920, (236, 224, 200), (190, 176, 160))
    c.rect(0, 1560, W, 1920, (120, 112, 106))
    c.rect(0, 1550, W, 1570, (86, 80, 76))
    c.rr(80, 170, 1000, 330, 24, (24, 52, 120))
    c.text(540, 250, "TERMINAL DE TRANSPORTES", 48, (255, 255, 255))
    c.rr(120, 390, 420, 470, 14, (40, 40, 52))
    c.text(270, 430, "LLEGADAS", 38, (250, 204, 21))
    # bus al fondo
    c.rr(560, 420, 1040, 780, 40, (206, 60, 56))
    for k in range(4):
        c.rr(590 + k * 112, 460, 680 + k * 112, 560, 12, (190, 220, 240))
    c.ell(680, 790, 56, 56, (30, 30, 34))
    c.ell(930, 790, 56, 56, (30, 30, 34))
    c.rect(560, 640, 1040, 664, (255, 255, 255, 200))
    c.blur(4)


def bg_notaria(c):
    c.grad(0, 1920, (236, 228, 212), (206, 192, 170))
    c.rect(0, 1500, W, 1920, (110, 78, 56))
    c.rect(0, 1490, W, 1510, (80, 56, 40))
    c.rr(120, 190, 960, 330, 20, (60, 44, 36))
    c.text(540, 260, "NOTARÍA", 70, (240, 216, 150))
    # papel con firmas
    c.rr(250, 420, 830, 880, 16, (0, 0, 0, 50))
    c.rr(240, 405, 820, 865, 16, (252, 250, 240))
    c.text(530, 470, "PERMISO DE VIAJE", 46, (50, 50, 60))
    for k, (lab, y) in enumerate((("Papá", 600), ("Mamá", 710), ("Acompañante", 820))):
        c.rect(300, y + 28, 760, y + 32, (90, 90, 100))
        c.text(380, y - 4, lab, 30, (90, 90, 100))
    c.blur(3)


def bg_calle(c):
    """Fondo cálido neutro, para papá y mamá en la misma sala."""
    c.grad(0, 1920, (96, 80, 110), (60, 48, 76))
    c.glow(540, 700, 720, (255, 190, 130), 0.25)
    c.rect(0, 1560, W, 1920, (58, 44, 62))
    c.blur(4)


def duo(name, bg, left, right, moods, y=1050, sc=1.1, looks=(1, -1)):
    def f():
        c = C()
        bg(c)
        person(c, 300, left, moods[0], y=y, sc=sc, look=looks[0])
        person(c, 780, right, moods[1], y=y, sc=sc, look=looks[1])
        c.save(name, shift=0)
    return f


def decision():
    """A) pide la verdad ya  B) viaja tranquilo, la verdad al volver."""
    c = C()
    bg_calle(c)
    c.rect(0, 0, W, 960, (48, 36, 64))
    c.glow(540, 480, 640, (255, 200, 140), 0.35)
    c.blur(4)
    body(c, 130, 480, 640, BODY_M)
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    body(c, 600, 950, 640, BODY_P)
    head(c, 780, 500, 1.05, SKIN_P, HAIR_P, "messy", "worry")
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rect(0, 950, W, 1920, (58, 44, 62))
    c.glow(540, 1400, 700, (255, 180, 120), 0.3)
    body(c, 130, 480, 1460, BODY_M)
    head(c, 300, 1330, 1.05, SKIN, HAIR, "messy", "smile", look=1)
    body(c, 600, 950, 1460, BODY_L)
    head(c, 780, 1330, 1.05, SKIN_L, HAIR_L, "long", "worry")
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s6", shift=0)


scene1 = duo("s1", bg_pasillo, "M", "H", ("worry", "worry"))
scene2 = duo("s2", bg_terminal, "M", "P", ("open", "worry"))
scene3 = duo("s3", bg_pasillo, "M", "L", ("smile", "smile"))
scene4 = duo("s4", bg_notaria, "L", "H", ("smile", "smile"), y=1180, sc=1.05, looks=(1, -1))
scene5 = duo("s5", bg_calle, "P", "L", ("worry", "worry"), looks=(1, -1))
scene6 = decision

if __name__ == "__main__":
    for i in range(1, 7):
        art2.OUT = OUT12
        globals()[f"scene{i}"]()
    from PIL import Image
    os.makedirs("/home/claude/matias_video12/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT12}/s{i}.png").resize((270, 480)) for i in range(1, 7)]
    sheet = Image.new("RGB", (280 * 6, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video12/tmp/contact.png")
    print("ok")

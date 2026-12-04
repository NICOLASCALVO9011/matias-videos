"""Escenas del capítulo 4 (PRUEBA, rama B: Matías trae a su abuela a Bogotá).
Medellín al amanecer; bus de noche; el cuartico en Bogotá (brazos animados); la cancha; decisión A/B."""
import math
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import numpy as np
import art2
import art_cap2 as A2
import art_cap3 as A3
from art2 import *  # noqa
from art_cap2 import (mountains, santi_stand, carolina, cone, pitch_bg, RED, SKIN_S, SKIN_C, SKIN_H)  # noqa
from art_cap3 import note, star, goal, gold_pitch  # noqa

OUT4 = "/home/claude/matias_video4/frames"
os.makedirs(OUT4, exist_ok=True)
art2.OUT = OUT4

SKIN_A = (196, 140, 106)
RUANA = (120, 70, 100)
BLOUSE = (204, 90, 112)
GRAY = (200, 200, 206)


def abuela_stand(c, cx, gy, sc=1.2, mood="smile", bundle=False, arms=True):
    """Abuela Eulalia de pie: ruana, blusa, delantal y falda larga."""
    ty = gy - 560 * sc
    c.ell(cx, gy + 4, 170 * sc, 26, (0, 0, 0, 60))
    c.poly([(cx - 92 * sc, ty + 170 * sc), (cx + 92 * sc, ty + 170 * sc), (cx + 128 * sc, gy - 22 * sc), (cx - 128 * sc, gy - 22 * sc)], (150, 60, 84))
    c.poly([(cx + 20 * sc, ty + 170 * sc), (cx + 92 * sc, ty + 170 * sc), (cx + 128 * sc, gy - 22 * sc), (cx + 40 * sc, gy - 22 * sc)], (120, 44, 66, 150))
    for sgn in (-1, 1):
        c.ell(cx + sgn * 56 * sc, gy - 8 * sc, 46 * sc, 22 * sc, (40, 30, 30))
    c.rr(cx - 62 * sc, ty + 120 * sc, cx + 62 * sc, gy - 90 * sc, 26 * sc, (244, 238, 224))
    c.rr(cx - 88 * sc, ty, cx + 88 * sc, ty + 210 * sc, 38 * sc, BLOUSE)
    c.rr(cx - 104 * sc, ty - 8 * sc, cx + 104 * sc, ty + 120 * sc, 44 * sc, RUANA)
    c.rr(cx + 30 * sc, ty, cx + 104 * sc, ty + 120 * sc, 44 * sc, (92, 48, 78, 150))
    c.poly([(cx - 30 * sc, ty), (cx, ty + 46 * sc), (cx + 30 * sc, ty)], shade(SKIN_A, 0.82))
    if arms:
        limb(c, [(cx - 88 * sc, ty + 56 * sc), (cx - 118 * sc, ty + 150 * sc), (cx - 100 * sc, ty + 236 * sc)], SKIN_A, 40 * sc)
        c.ell(cx - 100 * sc, ty + 244 * sc, 21 * sc, 21 * sc, SKIN_A)
        if not bundle:
            limb(c, [(cx + 88 * sc, ty + 56 * sc), (cx + 118 * sc, ty + 150 * sc), (cx + 100 * sc, ty + 236 * sc)], SKIN_A, 40 * sc)
            c.ell(cx + 100 * sc, ty + 244 * sc, 21 * sc, 21 * sc, SKIN_A)
    if bundle:  # atado con la olla y la ruana
        limb(c, [(cx + 88 * sc, ty + 56 * sc), (cx + 124 * sc, ty + 160 * sc), (cx + 120 * sc, ty + 250 * sc)], SKIN_A, 40 * sc)
        c.ell(cx + 128 * sc, ty + 318 * sc, 78 * sc, 74 * sc, (196, 160, 110))
        c.ell(cx + 112 * sc, ty + 300 * sc, 40 * sc, 30 * sc, (226, 196, 140, 160))
        c.rr(cx + 96 * sc, ty + 240 * sc, cx + 150 * sc, ty + 272 * sc, 10 * sc, (110, 70, 44))
        c.ell(cx + 122 * sc, ty + 252 * sc, 21 * sc, 21 * sc, SKIN_A)
    head(c, cx, ty - 86 * sc, 1.0 * sc, SKIN_A, HAIR, "bun", mood, old=True)


def matias_body(c, cx, gy, sc=1.3, right_arm=True, left_arm=True):
    """Matías sin cabeza, con brazos opcionales (para animarlos aparte)."""
    ty = gy - 640 * sc
    hip_y = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 40 * sc, hip_y + 40 * sc), (cx + sgn * 46 * sc, gy - 70 * sc)], SKIN, 58 * sc)
        c.line([(cx + sgn * 46 * sc, gy - 170 * sc), (cx + sgn * 46 * sc, gy - 36 * sc)], (22, 22, 26), 54 * sc)
        c.line([(cx + sgn * 46 * sc - 8 * sc, gy - 164 * sc), (cx + sgn * 46 * sc - 8 * sc, gy - 46 * sc)], (62, 62, 74), 10 * sc)
        c.ell(cx + sgn * 62 * sc, gy - 18 * sc, 54 * sc, 26 * sc, (18, 18, 22))
    for sgn, on in ((-1, left_arm), (1, right_arm)):
        if on:
            limb(c, [(cx + sgn * 86 * sc, ty + 52 * sc), (cx + sgn * 128 * sc, ty + 150 * sc), (cx + sgn * 120 * sc, ty + 230 * sc)], SKIN, 46 * sc)
            c.ell(cx + sgn * 120 * sc, ty + 238 * sc, 23 * sc, 23 * sc, SKIN)
    kit(c, cx, ty, sc)
    c.rr(cx - 104 * sc, ty + 18 * sc, cx - 62 * sc, ty + 90 * sc, 18 * sc, YEL)
    c.rr(cx + 62 * sc, ty + 18 * sc, cx + 104 * sc, ty + 90 * sc, 18 * sc, YEL_SH)


def bag(c, x, y, s=1.0):
    """Bolsa de papel con empanadas."""
    c.rr(x - 50 * s, y - 70 * s, x + 50 * s, y + 60 * s, 8 * s, (186, 140, 90))
    c.rr(x + 10 * s, y - 62 * s, x + 50 * s, y + 60 * s, 8 * s, (150, 108, 64, 160))
    for k in range(2):
        c.poly([(x - 36 * s + k * 40 * s, y - 70 * s), (x - 20 * s + k * 40 * s, y - 104 * s), (x + 4 * s + k * 40 * s, y - 70 * s)], (218, 150, 62))
    c.rect(x - 50 * s, y - 70 * s, x + 50 * s, y - 56 * s, (160, 118, 72))


# ---------------------------------------------------------------- escenas
def scene1():
    """Medellín al amanecer: Matías y su abuela en la puerta de la casa."""
    c = C()
    c.grad(0, 700, (255, 170, 128), (255, 226, 176))
    c.ell(250, 640, 90, 90, (255, 246, 214, 220))
    art2.hill_houses(c, 1020, 560, seed=11, warm=0.95)
    c.grad(1020, 1920, (112, 104, 120), (70, 66, 84))
    # casa de la abuela (ladrillo) con puerta
    c.rr(520, 420, 1100, 1560, 12, (200, 110, 72))
    c.rect(520, 420, 1100, 470, (150, 72, 52))
    c.poly([(500, 440), (810, 330), (1120, 440)], (140, 66, 48))
    c.rr(690, 700, 940, 1560, 14, (70, 44, 36))
    c.rr(708, 718, 922, 1560, 10, (255, 206, 128))        # puerta abierta con luz
    c.rr(570, 560, 660, 680, 10, (92, 60, 44))
    c.rr(580, 570, 650, 670, 6, (255, 220, 150))
    c.rr(960, 560, 1050, 680, 10, (92, 60, 44))
    c.rr(970, 570, 1040, 670, 6, (255, 220, 150))
    c.blur(4)
    c.glow(810, 1100, 520, (255, 200, 120), 0.4)
    c.ell(330, 1572, 200, 28, (0, 0, 0, 60))
    matias_stand(c, 330, 1560, 1.15, mood="open")
    abuela_stand(c, 810, 1560, 1.2, mood="worry", bundle=True)
    c.save("s1")


def scene2():
    """El bus de noche: la abuela mira por la ventana; Matías a su lado."""
    c = C()
    c.grad(0, 1920, (46, 40, 78), (30, 28, 54))
    c.rr(60, 300, 1020, 1010, 70, (92, 70, 90))
    c.rr(90, 330, 990, 980, 50, (18, 22, 58))            # ventana (las luces se animan aparte)
    c.rect(535, 330, 545, 980, (92, 70, 90))
    c.rr(0, 1010, W, 1100, 0, (70, 56, 80))
    c.rr(-40, 1100, 1120, 1920, 0, (60, 40, 70))
    c.blur(4)
    c.glow(540, 140, 520, (255, 220, 150), 0.35)
    c.ell(540, 150, 90, 24, (255, 238, 190))
    # Matías y la abuela (bustos, asiento de bus)
    c.rr(130, 1480, 480, 1920, 70, YEL)
    c.rr(300, 1490, 480, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1360, 1.05, SKIN, HAIR, "messy", "smile", look=1)
    c.rr(610, 1500, 960, 1920, 70, RUANA)
    c.rr(790, 1510, 960, 1920, 70, (92, 48, 78, 150))
    head(c, 790, 1380, 1.1, SKIN_A, HAIR, "bun", "worry", old=True)
    note(c, 470, 1760, 0.9)
    c.save("s2", shift=0)


def scene3():
    """El cuartico en Bogotá. La plantilla no dibuja lo que se anima: el brazo que revuelve y el que saluda."""
    c = C()
    c.grad(0, 1920, (118, 82, 74), (74, 48, 52))
    c.rect(0, 1500, W, 1920, (92, 64, 54))
    c.rect(0, 1490, W, 1510, (60, 40, 36))
    # ventana pequeña con la ciudad de noche
    c.rr(640, 380, 960, 760, 18, (80, 54, 44))
    c.rr(660, 400, 940, 740, 10, (46, 50, 104))
    for (xx, yy) in ((690, 660), (730, 620), (790, 670), (850, 610), (900, 650), (760, 560)):
        c.rect(xx, yy, xx + 14, yy + 18, (255, 220, 140))
    c.rect(796, 400, 804, 740, (80, 54, 44))
    # cama a la derecha
    c.rr(720, 1250, 1100, 1500, 16, (150, 70, 82))
    c.rr(720, 1210, 1100, 1290, 16, (236, 226, 206))
    # estufa con olla (la abuela queda a la izquierda de la olla)
    c.rr(300, 1280, 700, 1500, 14, (88, 66, 56))
    c.rect(300, 1280, 700, 1316, (176, 176, 184))
    c.rr(360, 1170, 630, 1290, 26, (84, 88, 98))          # olla
    c.rr(372, 1180, 618, 1206, 12, (120, 126, 140))
    c.ell(495, 1186, 118, 16, (226, 150, 62))             # lo que hierve
    c.rect(330, 1316, 670, 1330, (255, 140, 60, 180))
    c.blur(4)
    c.glow(495, 1230, 480, (255, 180, 100), 0.5)
    abuela_stand(c, 230, 1500, 1.0, mood="smile", arms=False)
    # brazo izquierdo de la abuela (quieto, en la cadera)
    ty = 1500 - 560
    limb(c, [(230 - 88, ty + 56), (230 - 130, ty + 150), (230 - 80, ty + 230)], SKIN_A, 40)
    c.ell(230 - 78, ty + 236, 21, 21, SKIN_A)
    matias_body(c, 810, 1500, 1.0, right_arm=False, left_arm=True)
    head(c, 810, 1500 - 640 + 0 - 92, 1.02, SKIN, HAIR, "messy", "smile")
    c.save("s3")


def scene3_arm_stir(c):
    """Brazo de la abuela que revuelve (pivote en el hombro). Coordenadas de la plantilla (antes del corrimiento)."""
    ty = 1500 - 560
    sh = (230 + 88, ty + 56)
    limb(c, [sh, (230 + 150, ty + 150), (230 + 170, ty + 252)], SKIN_A, 40)
    c.line([(230 + 170, ty + 252), (230 + 262, ty + 238)], (176, 122, 70), 9)   # cuchara dentro de la olla
    c.ell(230 + 170, ty + 254, 21, 21, SKIN_A)
    return sh


def scene3_arm_wave(c):
    """Brazo de Matías que saluda."""
    sc = 1.0
    cx, gy = 810, 1500
    ty = gy - 640 * sc
    sh = (cx + 86 * sc, ty + 52 * sc)
    limb(c, [sh, (cx + 160 * sc, ty - 10 * sc), (cx + 150 * sc, ty - 130 * sc)], SKIN, 46 * sc)
    c.ell(cx + 150 * sc, ty - 142 * sc, 26 * sc, 26 * sc, SKIN)
    return sh


def scene4():
    """La cancha por la mañana: Matías con las empanadas, Santi dolido, Carolina observa."""
    c = C()
    gold_pitch(c, 900)
    c.rect(0, 0, W, 1920, (255, 255, 255, 18))
    for (x, y, s) in ((110, 1040, 0.7), (230, 1120, 0.8), (980, 1060, 0.7)):
        cone(c, x, y, s)
    c.blur(5)
    c.ell(560, 1262, 120, 22, (0, 0, 0, 60))
    carolina(c, 560, 1250, 0.95, cheer=False)
    c.ell(800, 1522, 200, 30, (0, 0, 0, 60))
    santi_stand(c, 800, 1500, 1.15, mood="worry")
    c.ell(290, 1522, 200, 30, (0, 0, 0, 60))
    matias_stand(c, 290, 1500, 1.15, mood="smile")
    ty = 1500 - 640 * 1.15
    bag(c, 290 - 120 * 1.15 - 4, ty + 238 * 1.15 - 6, 1.0)
    c.save("s4")


def scene5():
    """Decisión: A) cancha, Matías y Santi. B) cuartico, Matías corre con la abuela mareada."""
    c = C()
    # ---- Panel A: la cancha
    c.grad(0, 560, (255, 196, 140), (255, 230, 180))
    mountains(c, 520, (200, 150, 170), (110, 156, 110), seed=9)
    c.rect(0, 600, W, 940, (88, 170, 70))
    c.grad(600, 940, (120, 190, 80), (70, 150, 60))
    goal(c, 640, 400, 1000, 600)
    for (x, y, s) in ((120, 760, 0.55), (220, 840, 0.6), (900, 800, 0.6)):
        cone(c, x, y, s)
    # ---- Panel B: el cuartico, de noche
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.rect(0, 1760, W, 1920, (58, 40, 50))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    c.rr(430, 1010, 650, 1250, 24, (92, 56, 40))
    c.rr(446, 1026, 634, 1234, 16, (60, 56, 108))
    for (xx, yy) in ((470, 1160), (520, 1120), (570, 1170), (600, 1100), (490, 1070)):
        c.rect(xx, yy, xx + 14, yy + 16, (255, 220, 140))
    # Panel A: cuerpos y cabezas
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(600, 620, 950, 940, 70, RED)
    c.rr(780, 630, 950, 940, 70, (160, 40, 40, 150))
    head(c, 780, 500, 1.0, SKIN_S, (60, 40, 30), "cap", "worry")
    # Panel B: cuerpos y cabezas
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(640, 1560, 940, 1900, 70, RUANA)
    head(c, 790, 1470, 1.12, SKIN_A, HAIR, "bun", "worry", old=True)
    note(c, 470, 1810, 0.9)
    # separador y letras
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s5", shift=0)


# ======================= Versión 2: una sola decisión (equipo o familia) =======================
def banner(c, x, y, w, text, size=46):
    c.rr(x - w / 2, y - 50, x + w / 2, y + 50, 16, (30, 40, 90))
    c.rr(x - w / 2 + 8, y - 42, x + w / 2 - 8, y + 42, 10, (250, 204, 21))
    c.text(x, y, text, size, (30, 30, 30))


def clock(c, x, y, r, hh=7, mm=20):
    c.ell(x, y, r + 14, r + 14, (90, 60, 44))
    c.ell(x, y, r, r, (250, 246, 236))
    for k in range(12):
        a = math.radians(k * 30 - 90)
        c.line([(x + (r - 26) * math.cos(a), y + (r - 26) * math.sin(a)), (x + (r - 8) * math.cos(a), y + (r - 8) * math.sin(a))], (40, 34, 34), 6)
    ah = math.radians((hh % 12 + mm / 60) * 30 - 90)
    am = math.radians(mm * 6 - 90)
    c.line([(x, y), (x + r * 0.5 * math.cos(ah), y + r * 0.5 * math.sin(ah))], (30, 26, 26), 11)
    c.line([(x, y), (x + r * 0.78 * math.cos(am), y + r * 0.78 * math.sin(am))], (30, 26, 26), 7)
    c.ell(x, y, 10, 10, (200, 40, 50))


def n1():
    """Gancho: el ultimátum. Carolina, Matías y Santi en la cancha."""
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
    matias_stand(c, 215, 1500, 1.15, mood="determined")
    c.ell(865, 1522, 200, 30, (0, 0, 0, 60))
    santi_stand(c, 865, 1500, 1.15, mood="smile")
    c.save("s1")


def n2():
    """Noche en el cuartico: la abuela revuelve la olla y se marea."""
    c = C()
    c.grad(0, 1920, (118, 82, 74), (74, 48, 52))
    c.rect(0, 1500, W, 1920, (92, 64, 54))
    c.rect(0, 1490, W, 1510, (60, 40, 36))
    c.rr(640, 380, 960, 760, 18, (80, 54, 44))
    c.rr(660, 400, 940, 740, 10, (46, 50, 104))
    for (xx, yy) in ((690, 660), (730, 620), (790, 670), (850, 610), (900, 650), (760, 560)):
        c.rect(xx, yy, xx + 14, yy + 18, (255, 220, 140))
    c.rect(796, 400, 804, 740, (80, 54, 44))
    c.rr(720, 1250, 1100, 1500, 16, (150, 70, 82))
    c.rr(720, 1210, 1100, 1290, 16, (236, 226, 206))
    c.rr(300, 1280, 700, 1500, 14, (88, 66, 56))
    c.rect(300, 1280, 700, 1316, (176, 176, 184))
    c.rr(360, 1170, 630, 1290, 26, (84, 88, 98))
    c.rr(372, 1180, 618, 1206, 12, (120, 126, 140))
    c.ell(495, 1186, 118, 16, (226, 150, 62))
    c.rect(330, 1316, 670, 1330, (255, 140, 60, 180))
    c.blur(4)
    c.glow(495, 1230, 480, (255, 180, 100), 0.5)
    abuela_stand(c, 230, 1500, 1.0, mood="smile", arms=False)
    ty = 1500 - 560
    limb(c, [(230 - 88, ty + 56), (230 - 130, ty + 150), (230 - 80, ty + 230)], SKIN_A, 40)
    c.ell(230 - 78, ty + 236, 21, 21, SKIN_A)
    matias_body(c, 810, 1500, 1.0, right_arm=True, left_arm=True)
    head(c, 810, 1500 - 640 + 0 - 92, 1.02, SKIN, HAIR, "messy", "smile")
    c.save("s2")


n2_arm_stir = scene3_arm_stir


def n3():
    """Amanece: la abuela pálida en la cama, el reloj marca las 7:20."""
    c = C()
    c.grad(0, 1920, (150, 112, 96), (84, 58, 62))
    c.rect(0, 1560, W, 1920, (96, 68, 60))
    c.blur(4)
    c.glow(130, 300, 700, (255, 190, 120), 0.5)
    c.rr(40, 160, 260, 560, 14, (80, 54, 44))                # ventana con luz de amanecer
    c.rr(56, 176, 244, 544, 8, (255, 204, 150))
    clock(c, 640, 330, 150, 7, 20)
    c.rr(540, 1520, 1000, 1700, 24, (150, 70, 82))           # cobija de la abuela
    c.blur(3)
    # maleta del partido
    c.rr(60, 1630, 300, 1790, 30, (30, 44, 100))
    c.rr(60, 1630, 300, 1680, 30, (250, 204, 21))
    # Matías (busto) y la abuela pálida
    c.rr(130, 1480, 480, 1920, 70, YEL)
    c.rr(300, 1490, 480, 1920, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1350, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(610, 1540, 960, 1920, 70, (170, 130, 190))
    head(c, 790, 1400, 1.12, (216, 176, 152), HAIR, "bun", "worry", old=True)
    note(c, 470, 1760, 0.9)
    c.save("s3", shift=0)


def n4():
    """Decisión única: A) el partido (equipo)  B) la abuela (familia)."""
    c = C()
    c.grad(0, 560, (255, 196, 140), (255, 230, 180))
    mountains(c, 520, (200, 150, 170), (110, 156, 110), seed=9)
    c.rect(0, 600, W, 940, (88, 170, 70))
    c.grad(600, 940, (120, 190, 80), (70, 150, 60))
    goal(c, 640, 400, 1000, 600)
    for (x, y, s) in ((120, 760, 0.55), (220, 840, 0.6), (900, 800, 0.6)):
        cone(c, x, y, s)
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.rect(0, 1760, W, 1920, (58, 40, 50))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(600, 620, 950, 940, 70, (28, 44, 100))
    c.rr(780, 630, 950, 940, 70, (20, 32, 78, 150))
    head(c, 780, 500, 1.0, SKIN_C, (30, 22, 24), "long", "smile")
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(640, 1560, 940, 1900, 70, (170, 130, 190))
    head(c, 790, 1470, 1.12, (216, 176, 152), HAIR, "bun", "worry", old=True)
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
    ims = [Image.open(f"{OUT4}/s{i}.png").resize((324, 576)) for i in range(1, 5)]
    sheet = Image.new("RGB", (324 * 4 + 30, 576), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 334, 0))
    sheet.save("/home/claude/matias_video4/tmp/contact.png")
    print("ok")

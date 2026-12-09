"""Arma cada escena del capítulo 9 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video9/frames"
b.TMP = "/home/claude/matias_video9/tmp"
b.OUT = "/home/claude/matias_video9"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO


def build(which):
    TL = json.load(open(f"{TMP}/timeline.json"))
    L, SC = TL["lines"], TL["scenes"]
    D = {i: SC[str(i)]["dur"] for i in range(1, 8)}

    def win(k, extra=0.35):
        return round(L[k]["t0"] - 0.1, 2), round(L[k]["t1"] + extra, 2)

    def cap(k, style, size=54, cy=Y_VO, maxw=860, end=None, start=None):
        t0, t1 = win(k)
        if end is not None:
            t1 = end
        if start is not None:
            t0 = start
        t, w, h = C(k, L[k]["screen"], style, size=size, maxw=maxw)
        return (t, w, h, 540, cy, t0, t1)

    def pill(name, text, t0, t1, cy=300, size=44, cx=540):
        t, w, h = C(name, text, PILL, size=size)
        return (t, w, h, cx, cy, t0, t1)

    def foc(p, z):
        return min(1.0, max(0.0, (p - 1 / (2 * z)) / (1 - 1 / z)))

    HOOK = dict(fg=(20, 20, 20), bg=(255, 205, 0, 255))
    RED = dict(fg=(255, 255, 255), bg=(200, 30, 40, 255))
    BLUE = dict(fg=(255, 255, 255), bg=(30, 64, 175, 255))
    S = {}
    # ---- 1: gancho desde el fotograma 0 + pregunta de curiosidad en el s 1,3
    t, w, h = C("c9_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c9_hook", "SU ABUELA SE OPERA. ÉL TIENE PARTIDO", HOOK, size=60, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c9_q1", "¿QUIÉN LO ESTÁ MIRANDO?", RED, size=60, maxw=900)
    q1 = (t, w, h, 540, 520, 1.3, D[1])
    S[1] = partial(scene, 1, D[1], (2.0, 1.85), (foc(0.28, 2.0),) * 2, (0.58, 0.58), [
        brand, hook, q1, cap("s1_n", VO, start=0.0), cap("s1b_m", DLG, end=D[1])])
    # ---- 2: Carolina promete avisar
    S[2] = partial(scene, 2, D[2], (2.0, 1.85), (foc(0.72, 2.0), foc(0.28, 1.85)), (0.58, 0.58), [
        cap("s2_c", DLG, start=0.0), cap("s2b_m", DLG, end=D[2])])

    def score(name, text, t0, t1):
        t, w, h = C(name, text, dict(fg=(255, 255, 255), bg=(20, 20, 30, 235)), size=64)
        return (t, w, h, 540, 150, t0, t1)

    def goalpill(name, text, t0, t1):
        t, w, h = C(name, text, RED, size=96, maxw=900)
        return (t, w, h, 540, 1210, t0, t1)
    # ---- 3: primer gol (impacto en el s 1,0)
    S[3] = partial(scene, 3, D[3], (1.0, 1.18), (0.55, 0.62), (0.3, 0.38), [
        score("c9_sc1", "REAL ANDINO  1 - 0", 0.0, D[3]),
        goalpill("c9_g1", "¡GOOOL!", 0.95, D[3]),
        cap("s3_n", VO, start=0.8, end=D[3], cy=1500)])
    # ---- 4: segundo gol, plano más cerrado
    S[4] = partial(scene, 4, D[4], (1.15, 1.3), (0.6, 0.65), (0.3, 0.34), [
        score("c9_sc2", "REAL ANDINO  2 - 0", 0.0, D[4]),
        goalpill("c9_g2", "¡OTRO GOL!", 0.95, D[4]),
        cap("s4_n", VO, start=0.8, end=D[4], cy=1500)])
    # ---- 5: el ojeador
    S[5] = partial(scene, 5, D[5], (1.9, 1.75), (foc(0.28, 1.9),) * 2, (0.58, 0.58), [
        pill("c9_scout", "Ojeador de Argentina", 0.0, D[5], cy=330, cx=540),
        cap("s5_r", DLG, start=0.0), cap("s5b_r", DLG, end=D[5])])
    # ---- 6: la oferta
    S[6] = partial(scene, 6, D[6], (1.75, 2.0), (foc(0.28, 1.75), foc(0.72, 2.0)), (0.58, 0.58), [
        cap("s6_r", DLG, start=0.0), cap("s6b_c", DLG, end=D[6])])
    # ---- 7: decisión corta: texto en pantalla, voz solo en la pregunta
    t, w, h = C("c9_q", "¿ESCUCHA A ARGENTINA?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=58, maxw=1000)
    q = (t, w, h, 540, 978, 0.15, D[7])
    t, w, h = C("c9_A", "Sí: escucha la oferta", VO, size=46, maxw=1000)
    A = (t, w, h, 610, 250, 0.5, D[7])
    t, w, h = C("c9_B", "No: se queda con el club", VO, size=46, maxw=1000)
    B = (t, w, h, 610, 1092, 0.8, D[7])
    t, w, h = C("c9_v", "Comenta A o B · mañana, cap. 10", PILL, size=40, maxw=1000)
    v = (t, w, h, 540, 1188, 1.6, D[7])
    S[7] = partial(scene, 7, D[7], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [q, A, B, v])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6])

"""Arma cada escena del capítulo 8 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video8b/frames"
b.TMP = "/home/claude/matias_video8b/tmp"
b.OUT = "/home/claude/matias_video8b"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO


def build(which):
    TL = json.load(open(f"{TMP}/timeline.json"))
    L, SC = TL["lines"], TL["scenes"]
    D = {i: SC[str(i)]["dur"] for i in range(1, 7)}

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
    S = {}
    # ---- 1: gancho desde el fotograma 0 + pregunta en el segundo 1,3 + "ayer ganó la B" en una línea
    t, w, h = C("c8_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c8_hook", "DIJO NO A 8 MILLONES. Y SU ABUELA SIGUE ENFERMA", HOOK, size=58, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c8_q1", "¿QUIÉN LA SALVARÁ AHORA?", RED, size=62, maxw=900)
    q1 = (t, w, h, 540, 560, 1.3, D[1])
    t, w, h = C("c8_ayer", "Ayer ganó la B", dict(fg=(20, 20, 20), bg=(255, 255, 255, 235)), size=34)
    ayer = (t, w, h, 540, 440, 0.2, D[1])
    S[1] = partial(scene, 1, D[1], (1.7, 1.85), (foc(0.25, 1.7),) * 2, (foc(0.55, 1.7),) * 2, [
        brand, hook, ayer, q1, cap("s1_m", DLG, start=0.0, end=D[1])])
    # ---- 2: Santi; el gancho sigue visible
    t, w, h = C("c8_hook2", "DIJO NO A 8 MILLONES. Y SU ABUELA SIGUE ENFERMA", HOOK, size=58, maxw=900)
    S[2] = partial(scene, 2, D[2], (1.7, 1.85), (foc(0.75, 1.7),) * 2, (foc(0.55, 1.7),) * 2, [
        (t, w, h, 540, 300, 0.0, D[2]),
        cap("s2_s", DLG, start=0.0, end=D[2])])
    # ---- 3: la abuela
    S[3] = partial(scene, 3, D[3], (2.0, 1.85), (foc(0.70, 2.0),) * 2, (foc(0.66, 2.0),) * 2, [
        cap("s3_a", DLG, start=0.0, end=D[3])])
    # ---- 4: Matías responde
    t, w, h = C("c8_price", "OPERACIÓN: $8 MILLONES", RED, size=64, maxw=900)
    price = (t, w, h, 540, 300, 0.0, D[4])
    S[4] = partial(scene, 4, D[4], (2.0, 1.85), (foc(0.30, 2.0),) * 2, (foc(0.66, 2.0),) * 2, [
        price, cap("s4_m", DLG, start=0.0, end=D[4])])
    # ---- 5: Carolina ofrece el adelanto
    t, w, h = C("c8_club", "Real Andino FC · Fondo de ayuda", dict(fg=(255, 255, 255), bg=(28, 44, 100, 230)), size=40)
    club = (t, w, h, 540, 330, 0.0, D[5])
    S[5] = partial(scene, 5, D[5], (1.7, 1.85), (foc(0.72, 1.7),) * 2, (foc(0.55, 1.7),) * 2, [
        club, cap("s5_c", DLG, start=0.0, end=D[5])])
    # ---- 6: decisión única
    cap5 = cap("s6_a", VO, size=44, cy=225, maxw=1000, start=0.0)
    t, w, h = C("s6_q", "¿ACEPTA LA AYUDA DEL CLUB?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=60, maxw=1000)
    q = (t, w, h, 540, 978, L["s6_q"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_A", L["s6_A"]["screen"], VO, size=42, maxw=1000)
    A = (t, w, h, 610, 250, L["s6_A"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_B", L["s6_B"]["screen"], VO, size=42, maxw=1000)
    B = (t, w, h, 610, 1092, L["s6_B"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_v", L["s6_v"]["screen"], PILL, size=46)
    v = (t, w, h, 540, 1188, L["s6_v"]["t0"] - 0.1, D[6])
    t, w, h = C("c8_cta", "Compártelo · mañana, cap. 9", dict(fg=(20, 20, 20), bg=(255, 255, 255, 240)), size=38)
    cta = (t, w, h, 630, 120, max(0.0, D[6] - 4.6), D[6])
    S[6] = partial(scene, 6, D[6], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [cap5, q, A, B, v, cta])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6])

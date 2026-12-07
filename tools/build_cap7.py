"""Arma cada escena del capítulo 7 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video7/frames"
b.TMP = "/home/claude/matias_video7/tmp"
b.OUT = "/home/claude/matias_video7"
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
    S = {}
    # ---- 1: Matías en la clínica; gancho desde el fotograma 0
    t, w, h = C("c7_brand", "Matías · Tú decides · Ayer ganó la A", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c7_hook", "DEJÓ SU PUESTO POR SU ABUELA", HOOK, size=62, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c7_ctx", "Matías, 9 años, sueña con ser futbolista", dict(fg=(255, 255, 255), bg=(0, 0, 0, 150)), size=36, maxw=900)
    ctx = (t, w, h, 540, 470, 0.0, 2.2)
    t, w, h = C("c7_q1", "¿Quién se queda con su puesto?", PILL, size=44, maxw=900)
    q1 = (t, w, h, 540, 470, 2.2, D[1])
    S[1] = partial(scene, 1, D[1], (1.55, 1.7), (foc(0.25, 1.55), foc(0.25, 1.7)), (foc(0.75, 1.55), foc(0.75, 1.7)), [
        brand, hook, ctx, q1, cap("s1_a", DLG, start=0.0, end=D[1])])
    # ---- 2: la abuela, primer plano
    S[2] = partial(scene, 2, D[2], (1.7, 1.85), (foc(0.68, 1.7), foc(0.68, 1.85)), (foc(0.74, 1.7), foc(0.74, 1.85)), [
        cap("s2_a", DLG, start=0.0), cap("s2_m", DLG, end=D[2])])
    # ---- 3: cancha: Santi titular
    S[3] = partial(scene, 3, D[3], (1.0, 1.08), (0.5, 0.6), (0.5, 0.5), [
        pill("c7_santi", "Santi Ferro · titular", 0.0, D[3], cy=300, cx=540),
        cap("s3_n", VO, start=0.0), cap("s3_c", DLG, end=D[3])])
    # ---- 4: el cuartico: llega Santi
    S[4] = partial(scene, 4, D[4], (1.0, 1.06), (0.5, 0.5), (0.4, 0.5), [
        cap("s4_n", VO, start=0.0), cap("s4_a", DLG, end=D[4])])
    # ---- 5: Santi, primer plano: la confesión
    S[5] = partial(scene, 5, D[5], (1.8, 1.95), (foc(0.74, 1.8), foc(0.74, 1.95)), (foc(0.6, 1.8), foc(0.6, 1.95)), [
        cap("s5_s", DLG, start=0.0), cap("s5_s2", DLG, end=D[5])])
    # ---- 6: decisión única
    cap6 = cap("s6_a", VO, size=44, cy=225, maxw=1000, start=0.0)
    t, w, h = C("s6_q", "¿LE ENSEÑA A SANTI?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=60, maxw=1000)
    q = (t, w, h, 540, 978, L["s6_q"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_A", L["s6_A"]["screen"], VO, size=44, maxw=960)
    A = (t, w, h, 610, 250, L["s6_A"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_B", L["s6_B"]["screen"], VO, size=44, maxw=960)
    B = (t, w, h, 610, 1092, L["s6_B"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_v", L["s6_v"]["screen"], PILL, size=46)
    v = (t, w, h, 540, 1188, L["s6_v"]["t0"] - 0.1, D[6])
    t, w, h = C("c7_cta", "Compártelo · mañana, cap. 8", dict(fg=(20, 20, 20), bg=(255, 255, 255, 240)), size=38)
    cta = (t, w, h, 630, 120, max(0.0, D[6] - 4.6), D[6])
    S[6] = partial(scene, 6, D[6], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [cap6, q, A, B, v, cta])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6])

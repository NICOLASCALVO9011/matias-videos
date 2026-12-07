"""Arma cada escena del capítulo 6 en un MP4 con zoom suave y subtítulos animados."""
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
    # ---- 1: Matías, primer plano; el gancho desde el fotograma 0
    t, w, h = C("c7_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c7_hook", "LA ABUELA ESCONDE ALGO", HOOK, size=60, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    S[1] = partial(scene, 1, D[1], (2.0, 1.85), (foc(0.28, 2.0),) * 2, (0.58, 0.58), [
        brand, hook, cap("s1_a", DLG, start=0.0, end=D[1])])
    # ---- 2: Carolina, primer plano: pregunta que abre curiosidad
    t, w, h = C("c7_q1", "¿POR QUÉ NO SE TOMA LA MEDICINA?", HOOK, size=68, maxw=900)
    q1 = (t, w, h, 540, 300, 0.0, D[2])
    S[2] = partial(scene, 2, D[2], (2.0, 1.85), (foc(0.72, 2.0),) * 2, (0.58, 0.58), [q1])
    # ---- 3: los dos; reglamento
    S[3] = partial(scene, 3, D[3], (1.0, 1.07), (0.5, 0.5), (0.5, 0.5), [
        pill("c7_abu", "Abuela Eulalia", 0.0, 2.2, cy=900, cx=780),
        cap("s3_a", DLG, start=0.0, end=D[3])])
    # ---- 4: la oferta
    S[4] = partial(scene, 4, D[4], (1.6, 1.75), (0.5, 0.5), (0.15, 0.15), [
        cap("s4_a", DLG, start=0.0, end=D[4])])
    # ---- 5: Santi sería el titular
    S[5] = partial(scene, 5, D[5], (1.7, 1.85), (0.98, 0.98), (0.0, 0.0), [
        pill("c7_santi", "Santi Ferro", 0.0, D[5], cy=1290, cx=540),
        cap("s5_a", VO, start=0.0, end=D[5])])
    # ---- 6: decisión única
    cap5 = cap("s6_a", VO, size=44, cy=225, maxw=1000, start=0.0)
    t, w, h = C("s6_q", "¿QUÉ HACE MATÍAS?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=60, maxw=1000)
    q = (t, w, h, 540, 978, L["s6_q"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_A", L["s6_A"]["screen"], VO, size=46, maxw=1000)
    A = (t, w, h, 610, 250, L["s6_A"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_B", L["s6_B"]["screen"], VO, size=44, maxw=1000)
    B = (t, w, h, 610, 1092, L["s6_B"]["t0"] - 0.1, D[6])
    t, w, h = C("s6_v", L["s6_v"]["screen"], PILL, size=46)
    v = (t, w, h, 540, 1188, L["s6_v"]["t0"] - 0.1, D[6])
    t, w, h = C("c7_cta", "Compártelo · mañana, cap. 8", dict(fg=(20, 20, 20), bg=(255, 255, 255, 240)), size=38)
    cta = (t, w, h, 630, 120, max(0.0, D[6] - 4.6), D[6])
    S[6] = partial(scene, 6, D[6], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [cap5, q, A, B, v, cta])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5, 6])

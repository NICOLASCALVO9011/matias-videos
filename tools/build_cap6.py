"""Arma cada escena del capítulo 6 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video6/frames"
b.TMP = "/home/claude/matias_video6/tmp"
b.OUT = "/home/claude/matias_video6"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO


def build(which):
    TL = json.load(open(f"{TMP}/timeline.json"))
    L, SC = TL["lines"], TL["scenes"]
    D = {i: SC[str(i)]["dur"] for i in range(1, 5)}

    def win(k, extra=0.35):
        return round(L[k]["t0"] - 0.1, 2), round(L[k]["t1"] + extra, 2)

    def cap(k, style, size=54, cy=Y_VO, maxw=860, end=None):
        t0, t1 = win(k)
        if end is not None:
            t1 = end
        t, w, h = C(k, L[k]["screen"], style, size=size, maxw=maxw)
        return (t, w, h, 540, cy, t0, t1)

    def pill(name, text, t0, t1, cy=300, size=44, cx=540):
        t, w, h = C(name, text, PILL, size=size)
        return (t, w, h, cx, cy, t0, t1)

    S = {}
    NAR = dict(VO)
    # ---- Escena 1 (la verdad, en la cancha)
    S[1] = partial(scene, 1, D[1], (1.0, 1.06), (0.5, 0.5), (0.5, 0.45), [
        pill("c6_cap", "Capítulo 6", 0.0, L["s1_a"]["t0"] + 1.5, cy=200, cx=540),
        cap("s1_a", DLG), cap("s1_b", VO, cy=300),
        pill("c6_car", "Carolina Mejía", L["s1_c"]["t0"] - 0.1, L["s1_c"]["t1"] + 0.35, cy=430, cx=540),
        cap("s1_c", DLG, end=D[1])])
    # ---- Escena 2 (la clínica: la abuela lo sabe)
    S[2] = partial(scene, 2, D[2], (1.0, 1.06), (0.5, 0.5), (0.5, 0.6), [
        pill("c6_clin", "En la clínica", 0.2, L["s2_a"]["t0"] + 2.6, cy=700, cx=380),
        cap("s2_a", DLG, cy=1000), cap("s2_b", DLG, cy=1000), cap("s2_c", VO, cy=1000, end=D[2])])
    # ---- Escena 3 (noche: yo extraño mi casa)
    S[3] = partial(scene, 3, D[3], (1.0, 1.08), (0.5, 0.5), (0.5, 0.6), [
        pill("c6_noche", "Esa noche", 0.2, L["s3_a"]["t0"] + 2.6, cy=760, cx=540),
        cap("s3_a", VO, cy=1000), cap("s3_b", VO, cy=1000), cap("s3_c", DLG, cy=1000, size=64, end=D[3])])
    # ---- Escena 4 (decisión única)
    c4 = cap("s4_a", VO, size=42, cy=225, maxw=1000)
    t, w, h = C("s4_q", "¿BOGOTÁ O MEDELLÍN?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=60, maxw=1000)
    q = (t, w, h, 540, 978, L["s4_q"]["t0"] - 0.1, D[4])
    t, w, h = C("s4_A", L["s4_A"]["screen"], VO, size=42, maxw=820)
    A = (t, w, h, 610, 250, L["s4_A"]["t0"] - 0.1, D[4])
    t, w, h = C("s4_B", L["s4_B"]["screen"], VO, size=42, maxw=820)
    B = (t, w, h, 610, 1092, L["s4_B"]["t0"] - 0.1, D[4])
    t, w, h = C("s4_v", L["s4_v"]["screen"], PILL, size=46)
    v = (t, w, h, 540, 1200, L["s4_v"]["t0"] - 0.1, D[4])
    t, w, h = C("c6_cta", "Compártelo · mañana, cap. 7", dict(fg=(20, 20, 20), bg=(255, 255, 255, 240)), size=38)
    cta = (t, w, h, 630, 120, max(0.0, D[4] - 4.6), D[4])
    S[4] = partial(scene, 4, D[4], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [c4, q, A, B, v, cta])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4])

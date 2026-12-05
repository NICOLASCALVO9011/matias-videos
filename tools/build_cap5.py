"""Arma cada escena del capítulo 5 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video5/frames"
b.TMP = "/home/claude/matias_video5/tmp"
b.OUT = "/home/claude/matias_video5"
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
    # ---- Escena 1 (gancho: abuela y penal)
    t, w, h = C("c5_t1", "MATÍAS", dict(fg=(255, 255, 255), bg=(0, 0, 0, 0)), size=150, maxw=1000, sw=10)
    p1 = (t, w, h, 540, 120, 0.0, 3.6)
    t, w, h = C("c5_t2", "TÚ DECIDES", dict(fg=(250, 204, 21), bg=(0, 0, 0, 0)), size=84, maxw=1000, sw=8)
    p2 = (t, w, h, 540, 250, 0.0, 3.6)
    t, w, h = C("c5_hook", "SU ABUELA, EN EL MÉDICO. ÉL, EN EL PENAL.", dict(fg=(20, 20, 20), bg=(255, 205, 0, 255)), size=56, maxw=860)
    hook = (t, w, h, 540, 1215, 0.0, 3.6)
    t, w, h = C("c5_recap", "Matías, 9 años, sueña con ser futbolista", VO, size=36, maxw=980)
    recap = (t, w, h, 540, 1385, 0.0, 3.6)
    S[1] = partial(scene, 1, D[1], (1.0, 1.06), (0.5, 0.5), (0.5, 0.45), [
        p1, p2, hook, recap,
        pill("c5_santi", "Santi Ferro", L["s1_b"]["t0"] - 0.1, L["s1_b"]["t1"] + 0.35, cy=430, cx=865),
        cap("s1_a", VO, end=L["s1_a"]["t1"] + 0.35), cap("s1_b", DLG), cap("s1_c", DLG, end=D[1])])
    # ---- Escena 2 (la abuela sola)
    S[2] = partial(scene, 2, D[2], (1.0, 1.06), (0.5, 0.5), (0.5, 0.6), [
        pill("c5_clin", "En la clínica", 0.2, L["s2_a"]["t0"] + 2.6, cy=700, cx=380),
        cap("s2_a", VO, cy=1000), cap("s2_b", DLG, cy=1000), cap("s2_c", VO, cy=1000, end=D[2])])
    # ---- Escena 3 (Matías y Santi)
    S[3] = partial(scene, 3, D[3], (1.0, 1.08), (0.5, 0.5), (0.5, 0.6), [
        pill("c5_santi2", "Santi Ferro", L["s3_a"]["t0"] - 0.1, L["s3_a"]["t1"] + 0.35, cy=900, cx=780),
        cap("s3_a", DLG), cap("s3_b", VO, end=D[3])])
    # ---- Escena 4 (decisión única)
    cap5 = cap("s4_a", VO, size=44, cy=225, maxw=1000)
    t, w, h = C("s4_q", "¿QUIÉN PATEA EL PENAL?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=60, maxw=1000)
    q = (t, w, h, 540, 978, L["s4_q"]["t0"] - 0.1, D[4])
    t, w, h = C("s4_A", L["s4_A"]["screen"], VO, size=46, maxw=1000)
    A = (t, w, h, 610, 250, L["s4_A"]["t0"] - 0.1, D[4])
    t, w, h = C("s4_B", L["s4_B"]["screen"], VO, size=44, maxw=1000)
    B = (t, w, h, 610, 1092, L["s4_B"]["t0"] - 0.1, D[4])
    t, w, h = C("s4_v", L["s4_v"]["screen"], PILL, size=46)
    v = (t, w, h, 540, 1188, L["s4_v"]["t0"] - 0.1, D[4])
    t, w, h = C("c5_cta", "Compártelo · mañana, cap. 6", dict(fg=(20, 20, 20), bg=(255, 255, 255, 240)), size=38)
    cta = (t, w, h, 630, 120, max(0.0, D[4] - 4.6), D[4])
    S[4] = partial(scene, 4, D[4], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [cap5, q, A, B, v, cta])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4])

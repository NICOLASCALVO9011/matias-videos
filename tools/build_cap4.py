"""Arma cada escena del capítulo 3 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video4/frames"
b.TMP = "/home/claude/matias_video4/tmp"
b.OUT = "/home/claude/matias_video4"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO


def build(which):
    TL = json.load(open(f"{TMP}/timeline.json"))
    L, SC = TL["lines"], TL["scenes"]
    D = {i: SC[str(i)]["dur"] for i in range(1, 6)}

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
    # ---- Escena 1
    t, w, h = C("c4_t1", "MATÍAS", dict(fg=(255, 255, 255), bg=(0, 0, 0, 0)), size=150, maxw=1000, sw=10)
    p1 = (t, w, h, 540, 120, 0.2, 2.1)
    t, w, h = C("c4_t2", "TÚ DECIDES", dict(fg=(250, 204, 21), bg=(0, 0, 0, 0)), size=84, maxw=1000, sw=8)
    p2 = (t, w, h, 540, 250, 0.2, 2.1)
    S[1] = partial(scene, 1, D[1], (1.0, 1.06), (0.5, 0.5), (0.5, 0.45), [
        p1, p2, pill("c4_cap", "Capítulo 4 · Una abuela en Bogotá", 2.2, L["s1_b"]["t0"] - 0.1, cy=300),
        pill("c4_ab", "Abuela Eulalia", L["s1_b"]["t0"] - 0.1, L["s1_b"]["t1"] + 0.35, cy=330, cx=800),
        cap("s1_a", DLG), cap("s1_b", DLG), cap("s1_c", DLG, end=D[1])])
    # ---- Escena 2
    S[2] = partial(scene, 2, D[2], (1.0, 1.06), (0.5, 0.5), (0.5, 0.5), [
        pill("c4_bus", "Bus nocturno a Bogotá", 0.2, L["s2_a"]["t0"] - 0.1, cy=200),
        cap("s2_a", DLG, cy=1120), cap("s2_b", VO, cy=1120, end=D[2])])
    # ---- Escena 3
    S[3] = partial(scene, 3, D[3], (1.0, 1.06), (0.5, 0.5), (0.5, 0.5), [
        pill("c4_room", "Su nuevo cuartico en Bogotá", 0.2, D[3], cy=215),
        cap("s3_a", DLG), cap("s3_b", DLG), cap("s3_c", DLG, end=D[3])])
    # ---- Escena 4
    S[4] = partial(scene, 4, D[4], (1.0, 1.06), (0.5, 0.5), (0.5, 0.5), [
        pill("c4_cancha", "Entrenamiento · Real Andino FC", 0.2, L["s4_a"]["t0"] - 0.1, cy=215, cx=600),
        pill("c4_santi", "Santi Ferro", L["s4_b"]["t0"] - 0.1, L["s4_b"]["t1"] + 0.35, cy=300, cx=820),
        pill("c4_car", "Carolina Mejía", L["s4_c"]["t0"] - 0.1, D[4], cy=215, cx=560),
        cap("s4_a", DLG), cap("s4_b", DLG), cap("s4_c", DLG, end=D[4])])
    # ---- Escena 5
    cap5 = cap("s5_a", VO, size=44, cy=225, maxw=1000)
    t, w, h = C("s5_q", "¿QUÉ HACE MATÍAS?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=76, maxw=1000)
    q = (t, w, h, 540, 978, L["s5_q"]["t0"] - 0.1, D[5])
    t, w, h = C("s5_A", L["s5_A"]["screen"], VO, size=46, maxw=1000)
    A = (t, w, h, 610, 250, L["s5_A"]["t0"] - 0.1, D[5])
    t, w, h = C("s5_B", L["s5_B"]["screen"], VO, size=46, maxw=1000)
    B = (t, w, h, 610, 1092, L["s5_B"]["t0"] - 0.1, D[5])
    t, w, h = C("s5_v", L["s5_v"]["screen"], PILL, size=46)
    v = (t, w, h, 540, 1188, L["s5_v"]["t0"] - 0.1, D[5])
    S[5] = partial(scene, 5, D[5], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [cap5, q, A, B, v])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5])

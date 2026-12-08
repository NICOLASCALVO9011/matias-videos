"""Arma cada escena del capítulo 8 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video8/frames"
b.TMP = "/home/claude/matias_video8/tmp"
b.OUT = "/home/claude/matias_video8"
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
    GREEN = dict(fg=(255, 255, 255), bg=(22, 140, 70, 255))
    # ---- 1: gancho desde el fotograma 0, pregunta de curiosidad en el segundo 1,3
    t, w, h = C("c8_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c8_hook", "ACEPTÓ EL TRATO DE SANTI", HOOK, size=62, maxw=900)
    hook = (t, w, h, 540, 290, 0.0, D[1])
    t, w, h = C("c8_q1", "¿QUÉ LE VA A COSTAR?", RED, size=60, maxw=900)
    q1 = (t, w, h, 540, 470, 1.3, D[1])
    t, w, h = C("c8_ctx", "Matías, 9 años, sueña con ser futbolista", dict(fg=(255, 255, 255), bg=(0, 0, 0, 150)), size=34, maxw=900)
    ctx = (t, w, h, 540, 610, 0.0, 3.6)
    S[1] = partial(scene, 1, D[1], (1.25, 1.45), (foc(0.5, 1.25), foc(0.5, 1.45)), (foc(0.5, 1.25), foc(0.5, 1.45)), [
        brand, hook, q1, ctx, cap("s1_n", VO, start=0.0), cap("s1_m", DLG), cap("s1_s", DLG, end=D[1])])
    # ---- 2: clínica; la abuela le da la notica
    t, w, h = C("c8_dia", "EL DÍA DE LA OPERACIÓN", RED, size=56, maxw=900)
    dia = (t, w, h, 540, 300, 0.0, D[2])
    S[2] = partial(scene, 2, D[2], (1.6, 1.8), (foc(0.45, 1.6), foc(0.68, 1.8)), (foc(0.68, 1.6),) * 2, [
        dia, cap("s2_a", DLG, start=0.0), cap("s2_m", DLG), cap("s2_b", DLG, end=D[2])])
    # ---- 3: cancha; renuncia frente a Carolina, Santi no lo mira
    S[3] = partial(scene, 3, D[3], (1.3, 1.5), (foc(0.5, 1.3),) * 2, (foc(0.62, 1.3), foc(0.62, 1.5)), [
        pill("c8_santi", "Santi se queda callado", 1.8, D[3], cy=330, cx=540),
        cap("s3_m", DLG, start=0.0), cap("s3_c", DLG, end=D[3])])
    # ---- 4: la operación salió bien
    t, w, h = C("c8_ok", "LA OPERACIÓN SALIÓ BIEN", GREEN, size=58, maxw=900)
    ok = (t, w, h, 540, 300, 0.0, D[4])
    S[4] = partial(scene, 4, D[4], (1.8, 1.95), (foc(0.70, 1.8),) * 2, (foc(0.68, 1.8),) * 2, [
        ok, cap("s4_a", DLG, end=D[4])])
    # ---- 5: Carolina y Santi; la vuelta
    t, w, h = C("c8_dias", "TRES DÍAS DESPUÉS", dict(fg=(255, 255, 255), bg=(0, 0, 0, 160)), size=40)
    dias = (t, w, h, 540, 300, 0.0, 2.2)
    S[5] = partial(scene, 5, D[5], (1.25, 1.5), (foc(0.4, 1.25), foc(0.55, 1.5)), (foc(0.55, 1.25), foc(0.6, 1.5)), [
        dias, cap("s5_c", DLG, start=0.0), cap("s5_s", DLG), cap("s5_d", DLG, end=D[5])])
    # ---- 6: decisión única
    cap5 = cap("s6_a", VO, size=44, cy=225, maxw=1000, start=0.0)
    t, w, h = C("s6_q", "¿RECUPERA SU CUPO?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=60, maxw=1000)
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

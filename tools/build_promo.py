"""Arma cada escena del capítulo 9 en un MP4 con zoom suave y subtítulos animados."""
import json
import os
import subprocess
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_promo/frames"
b.TMP = "/home/claude/matias_promo/tmp"
b.OUT = "/home/claude/matias_promo"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO


def build(which):
    TL = json.load(open(f"{TMP}/timeline.json"))
    L, SC = TL["lines"], TL["scenes"]
    D = {1: SC["1"]["dur"]}

    def win(k, extra=0.35):
        return round(L[k]["t0"] - 0.1, 2), round(L[k]["t1"] + extra, 2)

    def cap(k, style, size=54, cy=Y_VO, maxw=860):
        t0, t1 = win(k)
        t, w, h = C(k, L[k]["screen"], style, size=size, maxw=maxw)
        return (t, w, h, 540, cy, t0, t1)

    HOOK = dict(fg=(20, 20, 20), bg=(255, 205, 0, 255))
    RED = dict(fg=(255, 255, 255), bg=(200, 30, 40, 255))
    t, w, h = C("pr_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("pr_hook", "NO TE PIERDAS EL CAPÍTULO DE MAÑANA", HOOK, size=64, maxw=900)
    hook = (t, w, h, 540, 280, 0.0, D[1])
    t, w, h = C("pr_f", "SÍGUEME", RED, size=84, maxw=900)
    f = (t, w, h, 540, 470, 0.0, D[1])
    t1 = L["p3_m"]["t0"] - 0.1
    t, w, h = C("pr_c", "COMENTA A o B", HOOK, size=84, maxw=900)
    cm = (t, w, h, 540, 640, t1, D[1])
    S = {1: partial(scene, 1, D[1], (1.0, 1.1), (0.5, 0.5), (0.5, 0.5), [
        brand, hook, f, cm, cap("p1_m", DLG), cap("p2_m", DLG), cap("p3_m", DLG)])}
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([1])

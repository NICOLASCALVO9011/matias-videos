"""Cap 16 (continuación corta): ganó A del cap 15 — llama a la abuela."""
import json
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b

b.FR = "/home/claude/matias_video16/frames"
b.TMP = "/home/claude/matias_video16/tmp"
b.OUT = "/home/claude/matias_video16"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO
N_SC = 3


def build(which):
    TL = json.load(open(f"{TMP}/timeline.json"))
    L, SC = TL["lines"], TL["scenes"]
    D = {i: SC[str(i)]["dur"] for i in range(1, N_SC + 1)}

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

    HOOK = dict(fg=(20, 20, 20), bg=(255, 205, 0, 255))
    RED = dict(fg=(255, 255, 255), bg=(200, 30, 40, 255))
    S = {}
    t, w, h = C("c16_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c16_hook", "LE LLAMÓ A SU ABUELA", HOOK, size=64, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c16_q1", "¿PERDERÁN LA CASA?", RED, size=60, maxw=900)
    q1 = (t, w, h, 540, 470, 1.3, D[1])
    t1 = L["s1_n"]["t1"] + 0.3
    S[1] = partial(scene, 1, D[1], (1.0, 1.25), (0.5, 0.5), (0.55, 0.6), [
        brand, hook, q1, cap("s1_n", VO, start=0.0, end=t1), cap("s1b_m", DLG), cap("s1c_a", DLG, end=D[1])])
    S[2] = partial(scene, 2, D[2], (1.0, 1.3), (0.5, 0.5), (0.7, 0.75), [
        pill("c16_p2", "LA ABUELA FIRMÓ POR SU HIJO", 0.0, D[2], cy=300),
        cap("s2_a", DLG, start=0.0), cap("s2b_m", DLG), cap("s2c_a", DLG), cap("s2d_m", DLG, end=D[2])])
    t, w, h = C("c16_q", "¿CÓMO PAGA LA DEUDA?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=52, maxw=1000)
    q = (t, w, h, 540, 978, 0.15, D[3])
    t, w, h = C("c16_A", "Acepta el adelanto de Argentina", VO, size=42, maxw=1000)
    A = (t, w, h, 600, 250, 0.5, D[3])
    t, w, h = C("c16_B", "Le pide ayuda al club", VO, size=44, maxw=1000)
    B = (t, w, h, 600, 1092, 0.8, D[3])
    t, w, h = C("c16_v", "Comenta A o B · mañana, cap. 17", PILL, size=40, maxw=1000)
    v = (t, w, h, 540, 1188, 1.6, D[3])
    S[3] = partial(scene, 3, D[3], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [q, A, B, v])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or list(range(1, N_SC + 1)))

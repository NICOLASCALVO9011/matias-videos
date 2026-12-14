"""Arma cada escena del capítulo 12 en un MP4 con zoom suave y subtítulos animados."""
import json
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video14/frames"
b.TMP = "/home/claude/matias_video14/tmp"
b.OUT = "/home/claude/matias_video14"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO
N_SC = 5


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

    def foc(p, z):
        return min(1.0, max(0.0, (p - 1 / (2 * z)) / (1 - 1 / z)))

    HOOK = dict(fg=(20, 20, 20), bg=(255, 205, 0, 255))
    RED = dict(fg=(255, 255, 255), bg=(200, 30, 40, 255))
    S = {}
    # ---- 1: gancho desde el fotograma 0 + pregunta de curiosidad en el s 1,3
    t, w, h = C("c14_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c14_hook", "LEYÓ EL PAPEL EN EL AVIÓN", HOOK, size=64, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c14_q1", "¿QUÉ HICIERON SUS PAPÁS?", RED, size=60, maxw=900)
    q1 = (t, w, h, 540, 470, 1.3, D[1])
    t1 = L["s1_n"]["t1"] + 0.3
    S[1] = partial(scene, 1, D[1], (1.0, 1.25), (0.5, 0.5), (0.55, 0.6), [
        brand, hook, q1, cap("s1_n", VO, start=0.0, end=t1), cap("s1b_m", DLG), cap("s1c_m", DLG, end=D[1])])
    # ---- 2: el otro lado del papel
    S[2] = partial(scene, 2, D[2], (1.0, 1.3), (0.5, 0.5), (0.7, 0.75), [
        pill("c14_p2", "EL OTRO LADO DEL PAPEL", 0.0, D[2], cy=300),
        cap("s2_m", DLG, start=0.0), cap("s2b_m", DLG), cap("s2c_h", DLG, end=D[2])])
    # ---- 3: llamada de madrugada (+ invitación a mitad del video, regla 5b)
    S[3] = partial(scene, 3, D[3], (1.8, 1.9), (foc(0.28, 1.8), foc(0.72, 1.9)), (0.62, 0.62), [
        pill("c14_ma", "Luz Marina · su mamá · 4:12 a. m.", 0.0, D[3], cy=330),
        pill("c14_mid", "Al final: comenta A o B", 0.8, 5.0, cy=420, size=40),
        cap("s3_l", DLG, start=0.0), cap("s3b_m", DLG), cap("s3c_l", DLG), cap("s3d_p", DLG, end=D[3])])
    # ---- 4: Don Hernán le acomoda la cobija
    S[4] = partial(scene, 4, D[4], (1.0, 1.3), (0.5, 0.5), (0.7, 0.75), [
        cap("s4_h", DLG, start=0.0), cap("s4b_m", DLG, end=D[4])])
    # ---- 5: decisión corta
    t, w, h = C("c14_q", "¿LE PIDE QUE LE CUENTE TODO AHORA?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=52, maxw=1000)
    q = (t, w, h, 540, 978, 0.15, D[5])
    t, w, h = C("c14_A", "Le exige toda la verdad por teléfono", VO, size=42, maxw=1000)
    A = (t, w, h, 600, 250, 0.5, D[5])
    t, w, h = C("c14_B", "\"Cuénteme cuando aterrice\"", VO, size=44, maxw=1000)
    B = (t, w, h, 600, 1092, 0.8, D[5])
    t, w, h = C("c14_v", "Comenta A o B · mañana, cap. 15", PILL, size=40, maxw=1000)
    v = (t, w, h, 540, 1188, 1.6, D[5])
    S[5] = partial(scene, 5, D[5], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [q, A, B, v])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or list(range(1, N_SC + 1)))

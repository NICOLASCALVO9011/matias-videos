"""Arma cada escena del capítulo 13 en un MP4 con zoom suave y subtítulos animados."""
import json
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video13/frames"
b.TMP = "/home/claude/matias_video13/tmp"
b.OUT = "/home/claude/matias_video13"
TMP = b.TMP
VO, DLG, PILL = b.VO, b.DLG, b.PILL
C, scene, Y_VO = b.C, b.scene, b.Y_VO
N_SC = 6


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
    t, w, h = C("c13_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
    t, w, h = C("c13_hook", "PIDIÓ LA VERDAD ANTES DE VOLAR", HOOK, size=62, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c13_q1", "¿QUIÉN LE MINTIÓ?", RED, size=64, maxw=900)
    q1 = (t, w, h, 540, 470, 1.3, D[1])
    t1 = L["s1_n"]["t1"] + 0.3
    t, w, h = C("c13_pa1", "Jorge · su papá", PILL, size=40)
    pa1 = (t, w, h, 540, 640, L["s1c_p"]["t0"] - 0.1, D[1])
    S[1] = partial(scene, 1, D[1], (1.0, 1.25), (0.5, 0.5), (0.55, 0.6), [
        brand, hook, q1, cap("s1_n", VO, start=0.0, end=t1), cap("s1b_m", DLG), pa1, cap("s1c_p", DLG, end=D[1])])
    # ---- 2: la mamá cuenta por qué se fue
    S[2] = partial(scene, 2, D[2], (1.8, 1.9), (foc(0.72, 1.8), foc(0.28, 1.9)), (0.62, 0.62), [
        pill("c13_ma", "Luz Marina · su mamá", 0.0, D[2], cy=330),
        cap("s2_l", DLG, start=0.0), cap("s2b_m", DLG), cap("s2c_l", DLG, end=D[2])])
    # ---- 3: el papá confiesa (+ invitación a mitad del video, regla 5b)
    S[3] = partial(scene, 3, D[3], (1.8, 1.9), (foc(0.28, 1.8), foc(0.72, 1.9)), (0.62, 0.62), [
        pill("c13_pa", "Jorge · su papá", 0.0, D[3], cy=330),
        pill("c13_mid", "Al final: comenta A o B", 0.8, 5.5, cy=420, size=40),
        cap("s3_m", DLG, start=0.0), cap("s3b_p", DLG), cap("s3c_p", DLG, end=D[3])])
    # ---- 4: la abuela y la caja de cartas
    t, w, h = C("c13_caja", "24 CARTAS SIN ABRIR", dict(fg=(20, 20, 20), bg=(255, 205, 0, 255)), size=48, maxw=960)
    caja = (t, w, h, 540, 330, 0.2, D[4])
    S[4] = partial(scene, 4, D[4], (1.0, 1.3), (0.5, 0.5), (0.55, 0.65), [
        caja, cap("s4_a", DLG, start=0.0), cap("s4b_m", DLG), cap("s4c_a", DLG, end=D[4])])
    # ---- 5: aeropuerto, el reloj corre
    S[5] = partial(scene, 5, D[5], (1.1, 1.35), (0.5, 0.5), (0.4, 0.55), [
        pill("c13_vuelo", "Aeropuerto · faltan 3 horas", 0.0, D[5], cy=640),
        cap("s5_h", DLG, start=0.0), cap("s5b_m", DLG, end=D[5])])
    # ---- 6: decisión corta: texto en pantalla, voz solo en la pregunta
    t, w, h = C("c13_q", "¿LAS CARTAS O EL AVIÓN?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=58, maxw=1000)
    q = (t, w, h, 540, 978, 0.15, D[6])
    t, w, h = C("c13_A", "Lee las cartas y pierde el vuelo", VO, size=44, maxw=1000)
    A = (t, w, h, 600, 250, 0.5, D[6])
    t, w, h = C("c13_B", "Vuela con las cartas sin abrir", VO, size=44, maxw=1000)
    B = (t, w, h, 600, 1092, 0.8, D[6])
    t, w, h = C("c13_v", "Comenta A o B · mañana, cap. 14", PILL, size=40, maxw=1000)
    v = (t, w, h, 540, 1188, 1.6, D[6])
    S[6] = partial(scene, 6, D[6], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [q, A, B, v])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or list(range(1, N_SC + 1)))

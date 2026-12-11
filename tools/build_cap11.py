"""Arma cada escena del capítulo 11 en un MP4 con zoom suave y subtítulos animados."""
import json
import sys
from functools import partial

sys.path.insert(0, "/home/claude/matias_tools")
import build as b  # reutiliza caption(), scene(), estilos

b.FR = "/home/claude/matias_video11/frames"
b.TMP = "/home/claude/matias_video11/tmp"
b.OUT = "/home/claude/matias_video11"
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
    t, w, h = C("c11_brand", "Matías · Tú decides", dict(fg=(255, 255, 255), bg=(0, 0, 0, 140)), size=30)
    brand = (t, w, h, 540, 105, 0.0, D[1])
<<<<<<< HEAD
    t, w, h = C("c11_hook", "SE VA SOLO A ARGENTINA", HOOK, size=64, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c11_q1", "¿QUIÉN CUIDA A SU ABUELA?", RED, size=60, maxw=900)
    q1 = (t, w, h, 540, 470, 1.3, D[1])
    t1 = L["s1_n"]["t1"] + 0.3
    S[1] = partial(scene, 1, D[1], (1.0, 1.25), (0.5, 0.5), (0.85, 0.85), [
        brand, hook, q1, cap("s1_n", VO, start=0.0, end=t1), cap("s1b_a", DLG, end=D[1])])
    # ---- 2: la promesa
    S[2] = partial(scene, 2, D[2], (1.2, 1.35), (0.5, 0.5), (0.85, 0.85), [
        cap("s2_m", DLG, start=0.0), cap("s2b_a", DLG), cap("s2c_m", DLG), cap("s2d_a", DLG, end=D[2])])
    # ---- 3: Carolina se despide
    S[3] = partial(scene, 3, D[3], (1.75, 2.0), (foc(0.72, 1.75), foc(0.28, 2.0)), (0.58, 0.58), [
        pill("c11_club", "Real Andino FC · último día", 0.0, D[3], cy=330),
        cap("s3_c", DLG, start=0.0, end=D[3])])
    # ---- 4: Buenos Aires, la regla
    S[4] = partial(scene, 4, D[4], (1.0, 1.3), (0.5, 0.5), (0.55, 0.6), [
        pill("c11_ba", "Buenos Aires · primera noche", 0.0, D[4], cy=330),
        cap("s4_r", DLG, start=0.0), cap("s4b_r", DLG, end=D[4])])
    # ---- 5: la promesa choca con la regla
    t, w, h = C("c11_clock", "8:00 p. m. · su abuela espera la llamada", RED, size=40, maxw=1000)
    clock = (t, w, h, 540, 330, L["s5b_r"]["t1"] + 0.1, D[5])
    S[5] = partial(scene, 5, D[5], (2.0, 1.85), (foc(0.28, 2.0), foc(0.72, 1.85)), (0.58, 0.58), [
        clock, cap("s5_m", DLG, start=0.0), cap("s5b_r", DLG, end=D[5])])
    # ---- 6: decisión corta: texto en pantalla, voz solo en la pregunta
    t, w, h = C("c11_q", "¿LE ENTREGA EL CELULAR?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=58, maxw=1000)
    q = (t, w, h, 540, 978, 0.15, D[6])
    t, w, h = C("c11_A", "Sí: cumple la regla de Mauro", VO, size=44, maxw=1000)
    A = (t, w, h, 600, 250, 0.5, D[6])
    t, w, h = C("c11_B", "No: lo esconde y llama a su abuela", VO, size=42, maxw=1000)
=======
    t, w, h = C("c11_hook", "NO PUEDE IR SOLO: ES MENOR", HOOK, size=64, maxw=900)
    hook = (t, w, h, 540, 300, 0.0, D[1])
    t, w, h = C("c11_q1", "¿QUIÉN LO ACOMPAÑA?", RED, size=64, maxw=900)
    q1 = (t, w, h, 540, 470, 1.3, D[1])
    t1 = L["s1_n"]["t1"] + 0.3
    S[1] = partial(scene, 1, D[1], (1.0, 1.25), (0.5, 0.5), (0.55, 0.6), [
        brand, hook, q1, cap("s1_n", VO, start=0.0, end=t1), cap("s1b_r", DLG, end=D[1])])
    # ---- 2: solo él
    S[2] = partial(scene, 2, D[2], (2.0, 1.85), (foc(0.28, 2.0), foc(0.72, 1.85)), (0.58, 0.58), [
        pill("c11_scout", "Mauro · ojeador de Argentina", 0.0, D[2], cy=330),
        cap("s2_r", DLG, start=0.0), cap("s2b_r", DLG), cap("s2c_m", DLG, end=D[2])])
    # ---- 3: la abuela salió bien
    S[3] = partial(scene, 3, D[3], (1.1, 1.35), (0.5, 0.5), (0.85, 0.85), [
        pill("c11_op", "Recién operada: reposo", 0.0, D[3], cy=640),
        cap("s3_m", DLG, start=0.0), cap("s3b_a", DLG, end=D[3])])
    # ---- 4: el estorbo y la notica
    S[4] = partial(scene, 4, D[4], (1.2, 1.3), (0.5, 0.5), (0.85, 0.85), [
        cap("s4_a", DLG, start=0.0), cap("s4b_m", DLG), cap("s4c_a", DLG, end=D[4])])
    # ---- 5: Carolina pone el costo
    S[5] = partial(scene, 5, D[5], (1.75, 2.0), (foc(0.72, 1.75), foc(0.28, 2.0)), (0.58, 0.58), [
        cap("s5_c", DLG, start=0.0), cap("s5b_c", DLG, end=D[5])])
    # ---- 6: decisión corta: texto en pantalla, voz solo en la pregunta
    t, w, h = C("c11_q", "¿QUIÉN VIAJA CON ÉL?", dict(fg=(30, 24, 10), bg=(250, 204, 21, 250)), size=58, maxw=1000)
    q = (t, w, h, 540, 978, 0.15, D[6])
    t, w, h = C("c11_A", "Su abuela, aunque no esté recuperada", VO, size=44, maxw=1000)
    A = (t, w, h, 600, 250, 0.5, D[6])
    t, w, h = C("c11_B", "Don Hernán; la abuela queda sola", VO, size=44, maxw=1000)
>>>>>>> 89a41a3 (Cap 11: Matías menor de edad necesita adulto responsable para viajar a Argentina; métricas del cap. 10)
    B = (t, w, h, 600, 1092, 0.8, D[6])
    t, w, h = C("c11_v", "Comenta A o B · mañana, cap. 12", PILL, size=40, maxw=1000)
    v = (t, w, h, 540, 1188, 1.6, D[6])
    S[6] = partial(scene, 6, D[6], (1.0, 1.04), (0.5, 0.5), (0.5, 0.5), [q, A, B, v])
    for i in which:
        print("escena", i, S[i]())


if __name__ == "__main__":
    build([int(x) for x in sys.argv[1:]] or list(range(1, N_SC + 1)))

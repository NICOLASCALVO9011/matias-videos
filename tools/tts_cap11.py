<<<<<<< HEAD
"""Voces y línea de tiempo del capítulo 11 (la despedida de la abuela, Carolina, la regla del celular en Buenos Aires). Cortes rápidos."""
=======
"""Voces y línea de tiempo del capítulo 11 (la oferta de Argentina, la abuela operada, Carolina). Cortes rápidos."""
>>>>>>> 89a41a3 (Cap 11: Matías menor de edad necesita adulto responsable para viajar a Argentina; métricas del cap. 10)
import json
import os
import subprocess
import wave
import numpy as np
import sherpa_onnx
import pyworld as pw

M = "/home/claude/tts_models"
OUT = "/home/claude/matias_video11/tmp"
os.makedirs(OUT, exist_ok=True)


def make_kokoro():
    d = f"{M}/kokoro-multi-lang-v1_0"
    cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
            model=f"{d}/model.onnx", voices=f"{d}/voices.bin", tokens=f"{d}/tokens.txt",
            data_dir=f"{d}/espeak-ng-data", dict_dir=f"{d}/dict", lexicon=f"{d}/lexicon-us-en.txt", lang="es"),
        num_threads=2, provider="cpu"))
    return sherpa_onnx.OfflineTts(cfg)


kok = make_kokoro()

# voz -> (id de voz, velocidad, factor de tono)
VOICES = {
    "M": (29, 0.99, 1.0),   # Matías (niño, conversión pyworld)
    "S": (53, 1.05, 1.0),   # Santi (niño, base más grave -> otro timbre)
    "H": (53, 0.92, 0.96),  # Don Hernán
    "N": (53, 1.0, 1.0),    # narrador
    "C": (28, 1.02, 1.0),   # Carolina
    "A": (28, 0.85, 0.95),  # abuela Eulalia
    "R": (53, 0.97, 1.08),  # ojeador argentino
}
CHILD = {"M": (1.75, 1.22), "S": (1.5, 1.14)}

LINES = [
<<<<<<< HEAD
    ("s1_n", 1, "Ayer tú decidiste: ganó la A. Matías se va solo a Buenos Aires.", "Ayer tú decidiste: ganó la A. Matías se va solo a Buenos Aires.", "N"),
    ("s1b_a", 1, "Le empaqué arepas con quesito pa'l avión.", "Le empaqué arepas con quesito pa'l avión.", "A"),
    ("s2_m", 2, "Abuela... ¿y quién la va a cuidar?", "Abuela... ¿y quién la va a cuidar?", "M"),
    ("s2b_a", 2, "Don Hernán y el barrio, mijo. Hicieron una rifa.", "Don Hernán y el barrio, mijo. Hicieron una rifa.", "A"),
    ("s2c_m", 2, "La llamo todos los días. Se lo prometo.", "La llamo todos los días. Se lo prometo.", "M"),
    ("s2d_a", 2, "Y yo le contesto. Todos los días.", "Y yo le contesto. Todos los días.", "A"),
    ("s3_c", 3, "La puerta del club no se cierra, Matías. Pero tu cupo no te lo puedo guardar.", "La puerta del club no se cierra, Matías. Pero tu cupo no te lo puedo guardar.", "C"),
    ("s4_r", 4, "Bienvenido a Buenos Aires, pibe. Regla de la casa:", "Bienvenido a Buenos Aires, pibe. Regla de la casa:", "R"),
    ("s4b_r", 4, "Nada de celular en la concentración. Me lo das hasta el domingo.", "Nada de celular en la concentración. Me lo das hasta el domingo.", "R"),
    ("s5_m", 5, "Pero le prometí a mi abuela llamarla hoy.", "Pero le prometí a mi abuela llamarla hoy.", "M"),
    ("s5b_r", 5, "El que no cumple las reglas, se vuelve a casa.", "El que no cumple las reglas, se vuelve a casa.", "R"),
    ("s6_q", 6, "¿LE ENTREGA EL CELULAR?", "¿Le entrega el celular?", "N"),
]
START = {1: 0.1, 2: 0.2, 3: 0.3, 4: 0.3, 5: 0.3, 6: 0.3}
TAIL = {1: 1.0, 2: 1.6, 3: 1.6, 4: 1.2, 5: 1.8, 6: 5.0}
=======
    ("s1_n", 1, "Ayer tú decidiste: ganó la A. Matías dijo sí a Argentina.", "Ayer tú decidiste: ganó la A. Matías dijo sí a Argentina.", "N"),
    ("s1b_r", 1, "Perfecto, pibe. Pero falta un detalle.", "Perfecto, pibe. Pero falta un detalle.", "R"),
    ("s2_r", 2, "Sos menor de edad. No podés viajar solo.", "Sos menor de edad. No podés viajar solo.", "R"),
    ("s2b_r", 2, "Tiene que ir tu mamá, tu papá o tu tutor legal.", "Tiene que ir tu mamá, tu papá o tu tutor legal.", "R"),
    ("s2c_m", 2, "Mi tutora es mi abuela.", "Mi tutora es mi abuela.", "M"),
    ("s3_m", 3, "Abuela, para viajar a Argentina usted tiene que ir conmigo.", "Abuela, para viajar a Argentina usted tiene que ir conmigo.", "M"),
    ("s3b_a", 3, "¿Yo, mijo? Si apenas me están quitando los puntos.", "¿Yo, mijo? Si apenas me están quitando los puntos.", "A"),
    ("s4_a", 4, "El médico dijo reposo. No puedo montarme en un avión.", "El médico dijo reposo. No puedo montarme en un avión.", "A"),
    ("s4b_m", 4, "Entonces no voy, abuela.", "Entonces no voy, abuela.", "M"),
    ("s4c_a", 4, "Ni se le ocurra, mijo. Juegue con alegría.", "Ni se le ocurra, mijo. Juegue con alegría.", "A"),
    ("s5_c", 5, "Hay otra salida. Don Hernán puede viajar contigo, con permiso firmado.", "Hay otra salida. Don Hernán puede viajar contigo, con permiso firmado.", "C"),
    ("s5b_c", 5, "Pero tu abuela se quedaría sola.", "Pero tu abuela se quedaría sola.", "C"),
    ("s6_q", 6, "¿QUIÉN VIAJA CON ÉL?", "¿Quién viaja con él?", "N"),
]
START = {1: 0.1, 2: 0.2, 3: 0.3, 4: 0.3, 5: 0.3, 6: 0.3}
TAIL = {1: 0.7, 2: 1.2, 3: 1.0, 4: 1.6, 5: 1.6, 6: 5.0}
>>>>>>> 89a41a3 (Cap 11: Matías menor de edad necesita adulto responsable para viajar a Argentina; métricas del cap. 10)
MINDUR = {}


def trim(x, thr=0.012):
    idx = np.where(np.abs(x) > thr)[0]
    return x[idx[0]: idx[-1] + 1] if len(idx) else x


def write_wav(path, x, sr):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def child(x, sr, pitch, formant):
    x = x.astype(np.float64)
    f0, t = pw.harvest(x, sr, f0_floor=70, f0_ceil=400, frame_period=5.0)
    sp = pw.cheaptrick(x, f0, t, sr)
    ap = pw.d4c(x, f0, t, sr)
    nb = sp.shape[1]
    src = np.arange(nb) / formant
    sp2 = np.empty_like(sp)
    for i in range(sp.shape[0]):
        sp2[i] = np.interp(src, np.arange(nb), sp[i])
    y = pw.synthesize(f0 * pitch, sp2, ap, sr, frame_period=5.0)
    return (y / max(1e-6, np.abs(y).max()) * 0.9).astype(np.float32)


def synth(key, text, voice):
    sid, speed, pitch = VOICES[voice]
    a = kok.generate(text, sid=sid, speed=speed)
    x = trim(np.array(a.samples, dtype=np.float32))
    if voice in CHILD:
        x = trim(child(x, a.sample_rate, *CHILD[voice]))
    raw = f"{OUT}/v_{key}_raw.wav"
    write_wav(raw, x, a.sample_rate)
    out = f"{OUT}/v_{key}.wav"
    if abs(pitch - 1.0) > 1e-3:
        af = f"asetrate={int(a.sample_rate * pitch)},aresample=44100,atempo={1 / pitch:.5f}"
    else:
        af = "aresample=44100"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, out], check=True)
    with wave.open(out) as w:
        y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    y = trim(y)
    y = y / np.abs(y).max() * 0.9
    write_wav(out, y, 44100)
    return len(y) / 44100


GAP = 0.45
timeline = {"scenes": {}, "lines": {}}
scene_t = {}
for key, sc, screen, spoken, voice in LINES:
    d = synth(key, spoken, voice)
    first = sc not in scene_t
    start = START.get(sc, 0.5) if first else scene_t[sc] + GAP
    scene_t[sc] = start + d
    timeline["lines"][key] = dict(scene=sc, screen=screen, spoken=spoken, voice=voice, t0=round(start, 2), t1=round(start + d, 2))
    print(f"{key:6s} {voice} {d:5.2f}s  {start:5.2f}-{start + d:5.2f}  {spoken[:50]}")

t0 = 0.0
for sc in range(1, 7):
    dur = round(max(MINDUR.get(sc, 0), scene_t.get(sc, 0) + TAIL[sc]), 2)
    timeline["scenes"][str(sc)] = dict(start=round(t0, 2), dur=dur)
    t0 += dur
timeline["total"] = round(t0, 2)
json.dump(timeline, open(f"{OUT}/timeline.json", "w"), ensure_ascii=False, indent=1)
print("scenes", timeline["scenes"], "total", timeline["total"])

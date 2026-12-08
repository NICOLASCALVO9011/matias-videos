"""Voces y línea de tiempo del capítulo 8 (Matías acepta el trato). Cortes rápidos."""
import json
import os
import subprocess
import wave
import numpy as np
import sherpa_onnx
import pyworld as pw

M = "/home/claude/tts_models"
OUT = "/home/claude/matias_video8/tmp"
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
}
CHILD = {"M": (1.75, 1.22), "S": (1.5, 1.14)}

LINES = [
    ("s1_n", 1, "Ayer tú decidiste. Ganó la opción A.", "Ayer tú decidiste. Ganó la opción A.", "N"),
    ("s1_m", 1, "Trato. Mañana operan a mi abuela.", "Trato. Mañana operan a mi abuela.", "M"),
    ("s1_s", 1, "No le digas a nadie.", "No le digas a nadie.", "S"),
    ("s2_a", 2, "Mijo... ¿y su cupo?", "Mijo... ¿y su cupo?", "A"),
    ("s2_m", 2, "Después hay más pruebas, abuela.", "Después hay más pruebas, abuela.", "M"),
    ("s2_b", 2, "Juegue con alegría. Aunque sea en la calle.", "Juegue con alegría. Aunque sea en la calle.", "A"),
    ("s3_m", 3, "Carolina... renuncio al cupo.", "Carolina... renuncio al cupo.", "M"),
    ("s3_c", 3, "¿Por qué, Matías? Era tuyo.", "¿Por qué, Matías? Era tuyo.", "C"),
    ("s4_a", 4, "Aquí estoy, mijo. Echada pa'lante.", "Aquí estoy, mijo. Echada pa' lante.", "A"),
    ("s5_c", 5, "Santi vino y me contó todo.", "Santi vino y me contó todo.", "C"),
    ("s5_s", 5, "No quiero un puesto comprado.", "No quiero un puesto comprado.", "S"),
    ("s5_d", 5, "El cupo es tuyo otra vez. Pero Santi queda por fuera.", "El cupo es tuyo otra vez. Pero Santi queda por fuera.", "C"),
    ("s6_a", 6, "Su sueño. O el de su amigo.", "Su sueño. O el de su amigo.", "N"),
    ("s6_q", 6, "¿RECUPERA SU CUPO?", "¿Recupera su cupo?", "N"),
    ("s6_A", 6, "Sí: vuelve al equipo y Santi queda por fuera", "Opción A: sí, vuelve al equipo, y Santi queda por fuera.", "N"),
    ("s6_B", 6, "No: le deja el puesto a Santi y vuelve a Medellín", "Opción B: no, le deja el puesto a Santi y vuelve a Medellín con su abuela.", "N"),
    ("s6_v", 6, "Comenta A o B", "Tú decides. Comenta A o B.", "N"),
]
START = {1: 0.3, 2: 0.2, 3: 0.2, 4: 0.6, 5: 0.2, 6: 0.5}
TAIL = {1: 0.5, 2: 0.6, 3: 0.9, 4: 0.9, 5: 0.8, 6: 1.2}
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

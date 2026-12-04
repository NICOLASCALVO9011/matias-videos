"""Voces y línea de tiempo del capítulo 4 (rama B: trae a su abuela a Bogotá). PRUEBA."""
import json
import os
import subprocess
import wave
import numpy as np
import sherpa_onnx
import pyworld as pw

M = "/home/claude/tts_models"
OUT = "/home/claude/matias_video4/tmp"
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
    ("s1_a", 1, "Abuela, véngase conmigo a Bogotá.", "Abuela, véngase conmigo a Bogotá.", "M"),
    ("s1_b", 1, "¿Y mis empanadas, mijo? ¿Y mi casita?", "¿Y mis empanadas, mijo? ¿Y mi casita?", "A"),
    ("s1_c", 1, "Mi casa es donde esté usted.", "Mi casa es donde esté usted.", "M"),
    ("s2_a", 2, "Nunca había salido de mi barrio, mijo.", "Nunca había salido de mi barrio, mijo.", "A"),
    ("s2_b", 2, "Se trajo la olla y la ruana. Todo lo demás se quedó atrás.", "Se trajo la olla y la ruana. Todo lo demás se quedó atrás.", "N"),
    ("s3_a", 3, "Qué cuartico tan chiquito.", "Qué cuartico tan chiquito.", "A"),
    ("s3_b", 3, "Usted lo vuelve grande, abuela.", "Usted lo vuelve grande, abuela.", "M"),
    ("s3_c", 3, "Mañana, empanadas para todo el equipo.", "Mañana, empanadas para todo el equipo.", "A"),
    ("s4_a", 4, "Santi, traje empanadas. Son de mi abuela.", "Santi, traje empanadas. Son de mi abuela.", "M"),
    ("s4_b", 4, "No tengo hambre.", "No tengo hambre.", "S"),
    ("s4_c", 4, "Hoy se entrena en equipo, Matías.", "Hoy se entrena en equipo, Matías.", "C"),
    ("s5_a", 5, "Santi sigue dolido. Y en el cuartico, la abuela se marea por la altura.", "Santi sigue dolido. Y en el cuartico, la abuela se marea por la altura.", "N"),
    ("s5_q", 5, "¿QUÉ HACE MATÍAS?", "¿Qué hace Matías?", "N"),
    ("s5_A", 5, "Se queda y le pide perdón a Santi", "Opción A: se queda, y le pide perdón a Santi.", "N"),
    ("s5_B", 5, "Corre a cuidar a su abuela", "Opción B: corre a cuidar a su abuela.", "N"),
    ("s5_v", 5, "Comenta A o B", "Tú decides. Comenta A o B.", "N"),
]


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
    start = ({1: 2.2}.get(sc, 0.5)) if first else scene_t[sc] + GAP
    scene_t[sc] = start + d
    timeline["lines"][key] = dict(scene=sc, screen=screen, spoken=spoken, voice=voice, t0=round(start, 2), t1=round(start + d, 2))
    print(f"{key:6s} {voice} {d:5.2f}s  {start:5.2f}-{start + d:5.2f}  {spoken[:50]}")

t0 = 0.0
for sc in range(1, 6):
    dur = round(scene_t[sc] + 1.0, 2)
    timeline["scenes"][str(sc)] = dict(start=round(t0, 2), dur=dur)
    t0 += dur
timeline["total"] = round(t0, 2)
json.dump(timeline, open(f"{OUT}/timeline.json", "w"), ensure_ascii=False, indent=1)
print("scenes", timeline["scenes"], "total", timeline["total"])

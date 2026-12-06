"""Voces y línea de tiempo del capítulo 6 (ganó A del cap 5: le cuenta la verdad a Carolina)."""
import json
import os
import subprocess
import wave
import numpy as np
import sherpa_onnx
import pyworld as pw

M = "/home/claude/tts_models"
OUT = "/home/claude/matias_video6/tmp"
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
    ("s1_a", 1, "Mi abuela está enferma. Necesita que alguien la cuide todos los días.", "Mi abuela está enferma. Necesita que alguien la cuide todos los días.", "M"),
    ("s1_b", 1, "Carolina cerró la carpeta. Sin firmar.", "Carolina cerró la carpeta. Sin firmar.", "N"),
    ("s1_c", 1, "Gracias por decirme la verdad, Matías. Déjame hablar con el club.", "Gracias por decirme la verdad, Matías. Déjame hablar con el club.", "C"),
    ("s2_a", 2, "¿Le contó, mijo? Yo no quería ser un estorbo.", "¿Le contó, mijo? Yo no quería ser un estorbo.", "A"),
    ("s2_b", 2, "Usted nunca es un estorbo, abuela.", "Usted nunca es un estorbo, abuela.", "M"),
    ("s2_c", 2, "Ella le acomodó la camiseta. Y no dijo nada más.", "Ella le acomodó la camiseta. Y no dijo nada más.", "N"),
    ("s3_a", 3, "Esa noche llamó Carolina: el club les presta un apartamentico, con enfermera. Pero es por tres años, en Bogotá.", "Esa noche llamó Carolina: el club les presta un apartamentico, con enfermera. Pero es por tres años, en Bogotá.", "N"),
    ("s3_b", 3, "La abuela miró la notica un largo rato.", "La abuela miró la notica un largo rato.", "N"),
    ("s3_c", 3, "Mijo... yo extraño mi casa.", "Mijo... yo extraño mi casa.", "A"),
    ("s4_a", 4, "El cupo está en Bogotá. El corazón de la abuela, en Medellín.", "El cupo está en Bogotá. El corazón de la abuela, en Medellín.", "N"),
    ("s4_q", 4, "¿BOGOTÁ O MEDELLÍN?", "¿Bogotá o Medellín?", "N"),
    ("s4_A", 4, "Se quedan en Bogotá con la ayuda del club", "Opción A: se quedan en Bogotá, con la ayuda del club.", "N"),
    ("s4_B", 4, "Vuelven a Medellín y el cupo es para Santi", "Opción B: vuelven a Medellín, y el cupo es para Santi.", "N"),
    ("s4_v", 4, "Comenta A o B", "Tú decides. Comenta A o B.", "N"),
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
    start = ({1: 0.45}.get(sc, 0.5)) if first else scene_t[sc] + GAP
    scene_t[sc] = start + d
    timeline["lines"][key] = dict(scene=sc, screen=screen, spoken=spoken, voice=voice, t0=round(start, 2), t1=round(start + d, 2))
    print(f"{key:6s} {voice} {d:5.2f}s  {start:5.2f}-{start + d:5.2f}  {spoken[:50]}")

t0 = 0.0
for sc in range(1, 5):
    dur = round(scene_t[sc] + 1.0, 2)
    timeline["scenes"][str(sc)] = dict(start=round(t0, 2), dur=dur)
    t0 += dur
timeline["total"] = round(t0, 2)
json.dump(timeline, open(f"{OUT}/timeline.json", "w"), ensure_ascii=False, indent=1)
print("scenes", timeline["scenes"], "total", timeline["total"])

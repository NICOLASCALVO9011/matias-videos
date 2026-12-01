"""Genera las voces (TTS en español) y la línea de tiempo del capítulo 1."""
import json
import subprocess
import wave
import numpy as np
import sherpa_onnx

M = "/home/claude/tts_models"
OUT = "/home/claude/matias_video/tmp"


def make_kokoro():
    d = f"{M}/kokoro-multi-lang-v1_0"
    cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
            model=f"{d}/model.onnx", voices=f"{d}/voices.bin", tokens=f"{d}/tokens.txt",
            data_dir=f"{d}/espeak-ng-data", dict_dir=f"{d}/dict", lexicon=f"{d}/lexicon-us-en.txt", lang="es"),
        num_threads=2, provider="cpu"))
    return sherpa_onnx.OfflineTts(cfg)


kok = make_kokoro()

# voz -> (motor, id de voz, velocidad, factor de tono)
VOICES = {
    "M": (kok, 29, 0.97, 1.0),    # Matías: em_alex (más agudo, suena más joven)
    "N": (kok, 53, 1.0, 1.0),     # narrador: em_santa (más grave)
    "C": (kok, 28, 1.0, 1.0),     # Carolina: ef_dora
    "A": (kok, 28, 0.85, 0.95),   # abuela Eulalia: ef_dora, más lenta y algo más grave
}

# clave: (escena, texto en pantalla, texto hablado, voz)
LINES = [
    ("s1_a", 1, "Tengo 9 años y aprendí a jugar en este potrero.", "Tengo nueve años, y aprendí a jugar en este potrero.", "M"),
    ("s1_b", 1, "Con un balón gastado... y mi pie derecho.", "Con un balón gastado... y mi pie derecho.", "M"),
    ("s2_a", 2, "Ese día vino una señora que nunca había visto. Anotaba todo.", "Ese día vino una señora que nunca había visto. Anotaba todo.", "M"),
    ("s2_c", 2, "Matías, el sábado hacemos una prueba infantil en Bogotá. Hay cinco cupos y cuarenta niños.", "Matías, el sábado hacemos una prueba infantil en Bogotá. Hay cinco cupos y cuarenta niños.", "C"),
    ("s2_d", 2, "Quiero verte ahí.", "Quiero verte ahí.", "C"),
    ("s3_a", 3, "Se lo conté a mi abuela esa noche. Se puso feliz...", "Se lo conté a mi abuela esa noche. Se puso feliz...", "M"),
    ("s3_b", 3, "...pero la vi agarrarse el pecho cuando creyó que no la miraba.", "Pero la vi agarrarse el pecho, cuando creyó que no la miraba.", "M"),
    ("s3_c", 3, "Vaya tranquilo, mijo. Yo estoy bien.", "Vaya tranquilo, mijo. Yo estoy bien.", "A"),
    ("s3_d", 3, "Mentira. Yo sé cuándo miente.", "Mentira. Yo sé cuándo miente.", "M"),
    ("s4_a", 4, "Todo el barrio hizo una vaca para mi pasaje.", "Todo el barrio hizo una vaca para mi pasaje.", "M"),
    ("s4_b", 4, "Don Hernán me acompaña. El bus sale el viernes en la noche.", "Don Hernán me acompaña. El bus sale el viernes en la noche.", "M"),
    ("s4_c", 4, "Pero mi abuela no se ve bien.", "Pero mi abuela no se ve bien.", "M"),
    ("s5_a", 5, "¿Me voy... o me quedo?", "¿Me voy... o me quedo?", "M"),
    ("s5_q", 5, "¿QUÉ HACE MATÍAS?", "¿Qué hace Matías?", "N"),
    ("s5_A", 5, "Viaja a Bogotá con Don Hernán", "Opción A: viaja a Bogotá con Don Hernán.", "N"),
    ("s5_B", 5, "Se queda con su abuela y pide otra fecha", "Opción B: se queda con su abuela y pide otra fecha.", "N"),
    ("s5_v", 5, "Vota en Historias o comenta A o B", "Tú decides. Vota en Historias, o comenta A o B.", "N"),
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


import pyworld as pw


def child(x, sr, pitch=1.75, formant=1.22):
    """Voz de niño: sube el tono (f0) y desplaza los formantes con el vocoder WORLD."""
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
    eng, sid, speed, pitch = VOICES[voice]
    a = eng.generate(text, sid=sid, speed=speed)
    x = trim(np.array(a.samples, dtype=np.float32))
    if voice == "M":
        x = trim(child(x, a.sample_rate))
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


GAP = 0.5
timeline = {"scenes": {}, "lines": {}}
scene_t = {}
for key, sc, screen, spoken, voice in LINES:
    d = synth(key, spoken, voice)
    first = sc not in scene_t
    start = (3.5 if sc == 1 else 0.5) if first else scene_t[sc] + GAP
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

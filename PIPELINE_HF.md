# Producción de un capítulo con HyperFrames (receta probada, caps 15–21)

Plantilla: copiar los scripts del último capítulo (N-1) a *_capN: tools/tts_cap{N-1}.py, art_cap{N-1}.py, anim_cap{N-1}.py, build_cap{N-1}.py, audio_cap{N-1}.py y tools/hyperframes_cap{N-1}/gen.py. Ver tools/*_cap21.py (el más reciente).
Entorno (si /home/claude/matias_tools no existe): copiar tools/*.py del repo a /home/claude/matias_tools; los modelos TTS están en /home/claude/tts_models (kokoro-multi-lang-v1_0); soundfont TimGM6mb (ver notas del repo).
1. Guion: líneas en tts_capN.py (LINES, START, TAIL). 4 escenas, la última es la decisión con TAIL 5.0. Una sola decisión causal; no alargar hilos; cada capítulo avanza o cierra uno.
2. python3 tts_capN.py && python3 art_capN.py && python3 anim_capN.py (renderiza escenas LIMPIAS, sin texto: build_capN usa items=[]) && python3 audio_capN.py
3. concat: ffmpeg -f concat -safe 0 -i lista -c copy capN_clean.mp4 ; audio: ffmpeg -i tmp/audio.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a aac -b:a 192k -ar 44100 capN_audio.m4a
4. HyperFrames: proyecto /home/claude/hfN con los 5 archivos de tools/hyperframes_skeleton/ + assets/capN.mp4 + assets/audio.m4a; adaptar tools/hyperframes_cap{N-1}/gen.py (textos, ganchos, etiquetas, tarjetas A/B; ruta de index.html y de timeline.json). El CLI se instala con `cd /home/claude/hf_try && npx skills add heygen-com/hyperframes` y se usa: node /home/claude/hf_try/.agents/skills/hyperframes/scripts/plugin-cli.mjs check --json | render --output ARCHIVO.mp4 (ejecutar dentro de /home/claude/hfN). Si el CLI no está, instalarlo así en /home/claude/hf_try.
5. Verificar: ffprobe 1080x1920 con audio; brillo parejo (sin velo claro; los destellos deben ser elementos .clip propios, ya resuelto en gen.py); mirar 6 fotogramas.
6. Subir a cap{N}/cap{N}_hf.mp4 y cap{N}_v1.mp4 (misma copia), actualizar STORY.md, commit y push. Programar en Buffer a la MISMA hora en los tres canales.

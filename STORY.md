# Matías: Tú decides — canon y estado

## Canon
- Matías Palacios, 9 años, pie DERECHO, de un barrio de ladera en Medellín (Antioquia). Camiseta amarilla, short azul con el 14.
- Abuela Eulalia (vende empanadas, salud frágil), Don Hernán (entrenador del barrio, lo acompaña), Carolina Mejía (ojeadora, Real Andino FC), Santi Ferro (rival, camiseta roja, llegó en carro).
- Todo inventado: sin equipos, jugadores ni marcas reales.

## Capítulos
- Cap 1 (cap1/cap1.mp4): oportunidad en Bogotá; abuela mal. A) viaja con Don Hernán  B) se queda. -> ganó A (usada en cap 2).
- Cap 2 (cap2/cap2.mp4): bus nocturno, nota de la abuela "Juegue con alegría", prueba en Bogotá, conos. Decisión: A) pasa a Santi y juegan en equipo  B) se la juega solo y dispara. Música alegre (Do mayor, 112 bpm). Programado jue 3-dic-2026.

- Cap 3 (cap3/cap3_anim.mp4, 61 s, con intro "Ganó la opción B"; ganó B del cap 2 el 2-dic): Matías dispara solo y mete el gol, nadie celebra; Santi: "Lindo gol. Para ti solito."; Carolina: "Hay un cupo para ti en el equipo. Pero tendrías que vivir en Bogotá."; llamada de Don Hernán: la abuela tuvo un mareo, ya está bien, pregunta por él. Objeto: la notica. Decisión: A) se va solo a vivir a Bogotá  B) trae a su abuela a vivir con él.
- Cap 3, rama B (PRUEBA anterior, descartada; cap3b/cap3b_anim.mp4): Matías dispara solo y mete el gol, pero nadie celebra; Santi: "Lindo gol. Para ti solito."; Carolina: "no solo miro goles"; llamada: la abuela tuvo un mareo, ya está bien, pregunta por él. Objeto: la notica. Decisión: A) se queda a la prueba final  B) regresa a Medellín con su abuela.

- Cap 4, rama B (PRUEBA, no programado; cap4b/cap4b_prueba.mp4, 57,5 s): Matías va a Medellín por su abuela ("Mi casa es donde esté usted"); bus nocturno; cuartico en Bogotá (la abuela revuelve la olla: "Mañana, empanadas para todo el equipo"); en la cancha Santi rechaza las empanadas ("No tengo hambre"), Carolina: "Hoy se entrena en equipo"; la abuela se marea por la altura. Decisión: A) se queda y le pide perdón a Santi  B) corre a cuidar a su abuela. Novedades técnicas: música con instrumentos reales (tools/music_sf.py + GeneralUser GS), brazos articulados (ArmRig en anim_cap4.py), luces del bus y vapor animados.

## Intro de resumen (desde el cap 2)
Cada capítulo (menos el 1) empieza con 5-6 s: "Ayer tú decidiste. Ganó la opción X: <qué pasó>" (tools/recap_intro.py). Se genera y se antepone con concat -c copy antes de subir. Cap 2 final: cap2/cap2_anim_v3.mp4 (con intro).

## Portada (regla)
El primer fotograma nunca debe ser negro: la intro ya no hace fundido desde negro y trae el título dibujado desde el fotograma 0. En Buffer, para Instagram y TikTok se fija thumbnailOffset (ms) en un fotograma con personajes y título (cap 2: 6700 ms); YouTube toma el primer fotograma. Versión actual publicada del cap 2: cap2/cap2_anim_v4.mp4.

## Hilos abiertos (la opción NO elegida sigue viva)
Regla: cada decisión deja una consecuencia pendiente de la rama descartada. Antes de escribir un capítulo, revisar esta lista y hacer que al menos un hilo avance, se mencione o pese en la escena. Cerrar un hilo solo con una resolución explícita.
- Cap 1, rama B descartada (se quedaba con la abuela): como Matías viajó, la abuela queda enferma y sola en Medellín. Pendiente: quién la cuida, cómo está, la notica y las llamadas. Debe pesar en la conciencia de Matías y reaparecer pronto.
- Cap 3B (prueba): la abuela tuvo un mareo y está sola; Santi quedó dolido por el tiro solitario; Carolina vigila el trabajo en equipo.
- Cap 3 (final): Matías entra al equipo y debe vivir en Bogotá. Pendientes: abuela con mareo y sola en Medellín; Santi dolido por el tiro solitario; Carolina vigila el trabajo en equipo. Rama A (se va solo): queda pendiente la soledad de la abuela y su mareo. Rama B (trae a la abuela): queda pendiente lo que ella deja atrás (barrio, fritos, casa) y si se adapta a Bogotá.
- Cap 2, ramas por decidir: la que no gane (pasar a Santi / disparar solo) deja pendiente su costo (por ejemplo, la relación con Santi o la mirada de Carolina).

## Pipeline (tools/)
1. tts_capN.py -> voces Kokoro (sherpa-onnx 1.12.40, modelo kokoro-multi-lang v1.0; niños con pyworld) + timeline.json
2. art_capN.py -> 5 escenas PNG 1080x1920 (usa art2.py)
3. build_capN.py -> MP4 por escena (usa build.py)
4. audio_capN.py -> música + mezcla; luego ffmpeg concat -c copy + mux audio + loudnorm
5. Subir a cap<N>/cap<N>.mp4 y programar en Buffer (IG reel, YouTube short, TikTok) con la URL raw de GitHub.
Rutas de trabajo: /home/claude/matias_video2/{frames,tmp}; modelos TTS en /home/claude/tts_models (GitHub releases de sherpa-onnx).

## Animación (desde el cap 2)
- Los capítulos se renderizan con tools/anim.py: cabezas como sprites con boca sincronizada con la voz (3 estados), parpadeo, cabeceo y vaivén; sprites sueltos (balón, Matías corriendo, corazones). Plantilla sin cabezas: art_cap2.py con SPLIT=True.
- Cap 2 animado: cap2/cap2_anim.mp4 (programado jue 3-dic). Adelanto: teaser2/teaser2_anim.mp4 (programado mié 2-dic).
- Para cap N: copiar tts_cap2/art_cap2/build_cap2/audio_cap2/anim_cap2 a *_capN, cambiar guion y escenas, correr: tts -> audio -> anim_capN.py -> concat -> mux.

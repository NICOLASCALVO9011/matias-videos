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

- Cap 4, rama B (PRUEBA v2, no programado; cap4b/cap4b_prueba2.mp4, 51 s): UNA sola decisión, equipo vs familia. Carolina: mañana 8:00 a. m. el partido que decide el cupo; Santi: "si no llegas, el cupo es mío"; Matías promete llegar. Noche en el cuartico: la abuela prepara el desayuno de campeón y se marea. Amanece 7:20, la abuela pálida: "Vaya a su partido, mijo"; el reloj corre. Decisión: A) va al partido (equipo)  B) se queda con su abuela (familia). Pendiente si gana A: la abuela enferma y sola; si gana B: pierde el cupo y Santi lo toma. Técnica: música con instrumentos reales (tools/music_sf.py + GeneralUser GS), brazos articulados (ArmRig), reloj con segundero animado, estrellitas de mareo.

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


## Cap 5 (rama A ganó: Matías va al partido; la abuela va al médico) — 5 dic 2026
Matías gana el cupo en el partido. El médico dice que la abuela necesita cuidado todos los días; ella le pide que no le diga nada a Carolina. Carolina: "Antes de firmar... ¿hay algo que yo deba saber?"
Una sola decisión: A) le cuenta la verdad a Carolina B) se calla y firma.
Gancho en el fotograma 0: "Ganó el cupo. Pero su abuela está enferma." Sin recap inicial; 38,5 s.
Votación del cap 4: no se pudo contar (faltan YOUTUBE_API_KEY e INSTAGRAM_TOKEN; TikTok no es legible); el piloto automático eligió A (más costo emocional: el cupo ganado choca con la abuela enferma, y mantiene vivo el hilo de su cuidado). Publicado cap5/cap5_a.mp4, programado sáb 5-dic (IG 12:15, YT 12:25, TikTok 12:35).
Hilos abiertos: rama B descartada del cap 4 (quedarse con la abuela): Matías no estuvo a su lado en la mañana del mareo, culpa que pesa; Santi pierde el cupo (dolido); diagnóstico/cuidado diario de la abuela; si A: reacción de Carolina (¿retira el cupo o ayuda?); si B: el secreto pesa y la abuela lo sabe.

## Cap 6 (ganó A del cap 5: Matías le cuenta la verdad a Carolina) — 6 dic 2026
Intro "Ayer tú decidiste. Ganó la opción A" (5,9 s) + 54,5 s = 60,4 s. Archivo: cap6/cap6_anim.mp4 (scripts tools/*_cap6.py).
Matías le dice a Carolina que su abuela necesita cuidado diario; Carolina cierra la carpeta sin firmar: "Gracias por decirme la verdad. Déjame hablar con el club." En la clínica la abuela se entera ("Yo no quería ser un estorbo") y le acomoda la camiseta sin decir más. Esa noche Carolina llama: el club les presta un apartamentico con enfermera, pero por tres años en Bogotá. La abuela mira la notica: "Mijo... yo extraño mi casa."
Una sola decisión: A) se quedan en Bogotá con la ayuda del club  B) vuelven a Medellín y el cupo es para Santi.
Votación del cap 5: no se pudo contar (faltan YOUTUBE_API_KEY e INSTAGRAM_TOKEN en el entorno; TikTok no es legible). El piloto automático eligió A: la verdad abre la reacción de Carolina y hace pesar el hilo de la rama B (la abuela pidió silencio, ahora se siente un estorbo). Programado dom 6-dic (IG 12:15, YT 12:25, TikTok 12:35), thumbnailOffset 6500 ms.
Hilos abiertos tras el cap 6:
- Rama B descartada del cap 5 (callar y firmar): Matías rompió el pedido de la abuela; ella se siente un estorbo. Avanzado (escena de la camiseta); sigue abierto hasta que ella lo diga en voz alta o lo perdone.
- Lo que la abuela dejó atrás (cap 3B): su casa, su barrio, los fritos. Avanzado: "yo extraño mi casa". Abierto.
- Cuidado diario de la abuela: el club ofrece enfermera (solo si se quedan). Abierto.
- Santi perdió el cupo y está dolido. Abierto (si gana B, el cupo vuelve a él).
- Si gana A: la abuela lejos de su barrio, tristeza de ella; si gana B: Matías sin club, ¿Don Hernán y una segunda oportunidad desde Medellín?

Hilos abiertos: Santi pierde el cupo (dolido); diagnóstico/cuidado diario de la abuela; si A: reacción de Carolina (¿retira el cupo o ayuda?); si B: el secreto pesa y la abuela lo sabe.


## Cap 6, versión final (ganó A; planos cortos) — 6 dic 2026
(La versión anterior de este capítulo, generada por el piloto automático, queda como borrador descartado.)
Carolina agradece la verdad, pero el reglamento dice que quien falta a un entrenamiento pierde el cupo. Su oferta: una semana de permiso para llevar a la abuela al especialista; esa semana el titular sería Santi.
Una sola decisión: A) acepta el permiso y cuida a su abuela B) lo rechaza y entrena por su cupo.
Formato nuevo (retención): planos cortos de 2–6 s con zoom a la cara, gancho de texto en el fotograma 0, pregunta de curiosidad en el segundo 2, sin título grande ni recap. 33 s.
Hilos abiertos: diagnóstico y cuidado de la abuela; Santi como titular o rival; el cupo condicionado a los entrenamientos.


## Cap 7 (ganó A del cap 6: Matías acepta el permiso y cuida a su abuela) — 7 dic 2026
Archivo: cap7/cap7_anim.mp4 (35 s; scripts tools/*_cap7.py). Formato de planos cortos, gancho en el fotograma 0 ("LA ABUELA ESCONDE ALGO"), sin recap.
Matías ve que las pastillas de la abuela siguen sin abrir. Ella: "Son caras, mijo. Mejor las guardo. Usted vaya a entrenar. Yo estoy bien." Carolina: mañana se acaba el permiso y Santi ha jugado muy bien. Santi: "El puesto ya casi es mío. No pienso regalártelo."
Una sola decisión: A) va a entrenar y le cree a su abuela  B) se queda con ella y arriesga el cupo.
Votación del cap 6: el reel del 6 dic no tuvo votos en comentarios (0 comentarios); Nicolás confirmó ganó A (7 dic).
Programado lun 7-dic (IG 12:15, YT 12:25, TikTok 12:35), thumbnailOffset 300 ms. Video alojado en la rama cap7 del repo (URL raw de esa rama).
Hilos abiertos tras el cap 7:
- Abuela se siente un estorbo y esconde su estado (pastillas caras, sin abrir). Avanzado; abierto hasta que alguien lo diga en voz alta.
- Lo que la abuela dejó atrás (casa, barrio). Abierto.
- Cupo condicionado al entrenamiento; Santi titular y rival. Avanzado.
- Diagnóstico del especialista: aún no revelado. Abierto.
- Si gana A: ¿qué pasa con la abuela sola con las pastillas? Si gana B: Santi se queda con el puesto.

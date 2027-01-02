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

## Cap 7 (ganó A del cap 6: acepta el permiso y cuida a su abuela) — 7 dic 2026
Archivo: cap7/cap7_anim.mp4, 44 s (scripts tools/*_cap7.py). Formato del experimento de MARKETING.md: gancho en el fotograma 0 ("DEJÓ SU PUESTO POR SU ABUELA" + "Matías, 9 años, sueña con ser futbolista"), "Ayer ganó la A" en una línea corta, seis planos cortos, sin recap aparte.
Matías acompaña a la abuela al especialista. Ella: "Mijo... usted dejó su puesto por mí." Él: "No, abuela. Se lo estoy guardando." En la cancha Santi es el titular; Carolina: "Sigue así, Santi, y el puesto es tuyo." Esa noche Santi toca la puerta del cuartico; la abuela, otra vez frente a la olla: "¡Siga, mijo, que hay empanadas!" Santi confiesa: "Mi papá dice que si no quedo, me saca del fútbol. Tú gambeteas como nadie... ¿me enseñas?"
Una sola decisión: A) le enseña a Santi, aunque pierda el puesto  B) guarda sus trucos y pelea su cupo.
Votación del cap 6: no se pudo contar (faltan YOUTUBE_API_KEY e INSTAGRAM_TOKEN en el entorno; TikTok no es legible). El piloto automático eligió A: es la opción de más costo (Matías cede la cancha a Santi) y hace avanzar dos hilos a la vez (la culpa de la abuela y la herida de Santi).
Programado lun 7-dic (IG 12:15, YT 12:25, TikTok 12:35).

Hilos abiertos tras el cap 7:
- Rama B descartada del cap 6 (rechazar el permiso y entrenar): Matías lleva una semana sin entrenar y Santi se afianza como titular; el cupo condicionado sigue en riesgo. Abierto.
- La abuela se siente un estorbo (cap 5B): avanzado ("usted dejó su puesto por mí" / "se lo estoy guardando"); falta que ella lo suelte del todo. Abierto.
- Diagnóstico del especialista: la cita ocurrió, el resultado aún no se dice. Abierto.
- Lo que la abuela dejó atrás (casa, barrio, fritos): avanzado, vuelve a cocinar empanadas en el cuartico. Abierto.
- Santi: ya no solo dolido; su papá lo saca del fútbol si no queda. Pide ayuda a Matías. Abierto.
- Si gana A: Matías entrena a su rival y puede perder el puesto (pendiente: ¿Carolina lo ve?). Si gana B: Santi queda solo con la presión de su papá (pendiente: la amistad rota).


## Cap 7, versión final (v2; ganó A del cap 6: acepta el permiso y cuida a su abuela) — 7 dic 2026
(La versión del piloto automático, cap7/cap7_anim.mp4, queda descartada: gancho de resumen, tres escenas de diálogo y una petición de Santi de poco costo.)
Archivo: cap7/cap7_v2.mp4, 32 s (scripts tools/*_cap7b.py). Gancho en el fotograma 0: "SANTI QUIERE PAGAR LA OPERACIÓN DE SU ABUELA" y en el segundo 1,3 "¿A CAMBIO DE QUÉ?".
El especialista dice que la abuela debe operarse esta semana; cuesta 8 millones y ella: "No se afane por mí." Esa noche Santi llega al cuartico: "Mi papá paga la operación. Pero tú renuncias al cupo. Ese puesto es mío."
Una sola decisión: A) acepta el trato (la abuela se opera, él deja el cupo)  B) lo rechaza (conserva el cupo, sin plata para la operación).
Hilos abiertos tras el cap 7:
- Diagnóstico de la abuela: ya sabemos que necesita operación y cuesta 8 millones. Abierto hasta que se pague o se consiga otra vía.
- Santi: usa el dinero de su papá para quedarse con el puesto. Abierto (si gana A, ¿lo sabe Carolina?; si gana B, ¿retira la oferta?).
- Rama B descartada del cap 6 (rechazar el permiso y entrenar): Matías pasó la semana cuidando a su abuela, Santi se afianzó como titular.
- El cupo condicionado a los entrenamientos (cap 6): Matías falta una semana. Abierto.
- Si gana A: Matías sin cupo pero con la abuela operada, ¿Don Hernán o Carolina ofrecen otra salida? Si gana B: Matías con cupo pero sin plata, ¿quién la paga?

## Cap 8 (ganó A del cap 7: Matías acepta el trato de Santi) — 8 dic 2026
Archivo: cap8/cap8_anim.mp4, 50 s (scripts tools/*_cap8.py). Gancho en el fotograma 0: "ACEPTÓ EL TRATO DE SANTI" + "Matías, 9 años, sueña con ser futbolista"; en el segundo 1,3 "¿QUÉ LE VA A COSTAR?"; voz "Ayer tú decidiste. Ganó la opción A."
Matías le da la mano a Santi: "Trato. Mañana operan a mi abuela." Santi: "No le digas a nadie." En la clínica la abuela pregunta "¿y su cupo?"; Matías miente ("Después hay más pruebas") y ella, con la notica en la mano: "Juegue con alegría. Aunque sea en la calle." En la cancha Matías le dice a Carolina "renuncio al cupo"; ella: "¿Por qué? Era tuyo." Santi se queda callado. La operación sale bien: "Aquí estoy, mijo. Echada pa'lante." Tres días después, Carolina: "Santi vino y me contó todo." Santi: "No quiero un puesto comprado." Carolina: "El cupo es tuyo otra vez. Pero Santi queda por fuera."
Una sola decisión: A) recupera su cupo (Santi queda por fuera)  B) le deja el puesto a Santi y vuelve a Medellín con su abuela.
Votación del cap 7: no se pudo contar (faltan YOUTUBE_API_KEY e INSTAGRAM_TOKEN en el entorno; TikTok no es legible). El piloto automático eligió A: es la de mayor costo (renunciar al sueño) y resuelve el hilo central (la operación de la abuela) mientras abre otro (la culpa de Santi).
Programado mar 8-dic: YT 12:25 y TikTok 12:35 (thumbnailOffset 2500 ms). Instagram 12:15 quedó sin programar: el permiso automático bloqueó la creación del post.

Hilos abiertos tras el cap 8:
- Operación de la abuela: CERRADO (salió bien, la pagó el papá de Santi).
- Rama B descartada del cap 7 (rechazar el trato): Matías no conservó el cupo por sus medios; queda la deuda con el papá de Santi y la pregunta de si él se entera de la confesión. Abierto.
- La mentira a la abuela ("hay más pruebas"): ella aún no sabe que él renunció. Abierto.
- Santi confesó; su lugar en el equipo depende de la decisión. Abierto.
- Lo que la abuela dejó atrás (casa, barrio, fritos): pesa si gana B (vuelven a Medellín). Abierto.
- La notica "Juegue con alegría": reaparece ("aunque sea en la calle").
- Si gana A: Santi fuera y el papá que pagó la operación, ¿cobra? Si gana B: Matías sin club en Medellín, ¿Don Hernán y una nueva prueba?


## Cap 8, versión B (ganó B del cap 7 según Nicolás: Matías rechaza el trato de Santi) — 8 dic 2026
(Corrige al piloto automático: la versión cap8/cap8_anim.mp4 usó la rama A, pero Nicolás respondió que ganó la B. Esa versión queda descartada; la rama A solo se retoma si se decide lo contrario.)
Archivo: cap8/cap8_b2.mp4, 38 s (v2: corregida, un niño de 9 años no firma contrato; la v1 cap8_b.mp4 queda descartada) (scripts tools/*_cap8b.py). Gancho en el fotograma 0: "DIJO NO A 8 MILLONES. Y SU ABUELA SIGUE ENFERMA"; en el segundo 1,3 "¿QUIÉN LA SALVARÁ AHORA?"; "Ayer ganó la B" en una línea.
Matías a Santi: "No, Santi. Mi puesto no se vende." Santi: "Piénsalo bien. Tu abuela no tiene tiempo." En la clínica la abuela: "Mijo... ¿por qué dijo que no?" Matías: "Porque usted me enseñó a ganarme las cosas, abuela. La plata la consigo yo." Carolina: "el club tiene un fondo de ayuda para familias. Cubre los ocho millones. Pero se quedan en Bogotá."
Una sola decisión: A) acepta la ayuda del club y se quedan en Bogotá (la abuela se opera, lejos de su casa)  B) lo rechaza y pide ayuda al barrio con una rifa (quizá no alcance a tiempo).
Hilos abiertos tras este cap 8: operación de la abuela (8 millones, esta semana) abierta; Santi con su oferta rechazada y la presión de su papá; la abuela extraña su casa (cap 6); cupo condicionado al club. Rama A perdedora: la abuela sin operarse a tiempo; rama B perdedora: la deuda de gratitud con el club y la abuela lejos de casa.

Cap 8 B v3 (más intensidad al inicio; la v2 cap8_b2.mp4 queda reemplazada): cap8/cap8_b3.mp4, 37,6 s. Gancho más corto y grande ("DIJO NO A 8 MILLONES" + "¿Y SU ABUELA?" en el s 0,9), voz de narrador en el s 0,1 ("¡Dijo no a ocho millones!"), zoom fuerte a la cara en los primeros 7 s, golpes de tambor en s 0, 0,9 y 2, diálogos recortados (Santi: "Tu abuela no tiene tiempo."). Motivo: en el cap. 7 solo el 31 % seguía al s 12 y la omisión era del 44 %.


## Cap 9 (ganó A del cap 8: acepta la ayuda del fondo del club y se quedan en Bogotá) — 9 dic 2026
Archivo: cap9/cap9.mp4, 37 s (alargado a pedido: más drama antes del partido y en la escena del ojeador) (scripts tools/*_cap9.py). Primer capítulo con el cierre corto: la decisión ocupa 5,6 s (antes ~16 s), solo se narra la pregunta y las opciones van escritas en pantalla.
Gancho en el fotograma 0: "SU ABUELA SE OPERA. ÉL TIENE PARTIDO"; en el segundo 1,3 "¿QUIÉN LO ESTÁ MIRANDO?".
Hoy operan a la abuela y hoy hay partido. Carolina: "Juega tranquilo. Yo te aviso cuando salga de la operación." Matías marca dos goles para Real Andino (2-0). El ojeador argentino (Mauro, de un club ficticio de Buenos Aires; no se nombra el club): "Che, ¿quién es ese pibe? Dos goles, ¡y ni se despeinó!" ... "Quiero llevármelo a Buenos Aires."
Una sola decisión: A) escucha la oferta de Argentina  B) se queda con el club (que pagó la operación).
Hilos abiertos tras el cap 9:
- Operación de la abuela: en curso; Carolina promete avisar. Abierto (el resultado se dice en el cap 10).
- Deuda de gratitud con el club (fondo que pagó los 8 millones): choca con la oferta argentina. Abierto.
- Rama B descartada del cap 8 (pedir ayuda al barrio con una rifa): el barrio no llegó a ayudar; Don Hernán / Doña Rosa pueden aparecer con lo que juntaron. Abierto.
- Santi: rechazado su trato (cap 7B); no aparece en este cap. Abierto.
- La abuela extraña su casa; la notica "Juegue con alegría". Abierto.

## Cap 10 (ganó A del cap 9: Matías escucha la oferta de Argentina) — 10 dic 2026
Archivo: cap10/cap10_anim.mp4, 47,8 s (scripts tools/*_cap10.py). Gancho en el fotograma 0: "LO QUIEREN EN ARGENTINA"; en el segundo 1,3 "¿Y SU ABUELA?"; voz "Ayer tú decidiste: ganó la A. Matías escuchó a Argentina." Cierre corto (pregunta narrada, opciones escritas).
Mauro: "Buenos Aires, pibe. Beca, casa y colegio." Matías: "¿Y mi abuela puede venir?" Mauro: "No, pibe. Solo vos. Viajás el domingo." En la clínica la operación salió bien (abuela: "Salí bien, mijo. Echada pa'lante."). Matías: "Abuela... me quieren en Argentina." Ella: "Entonces vaya, mijo. Yo no quiero ser su estorbo." Él: "Usted nunca ha sido un estorbo, abuela." Ella, con la notica: "Juegue con alegría, mijo. Donde sea." Carolina: "Si te vas, el apartamento y la enfermera se acaban. Tu abuela tendría que volver sola a Medellín."
Una sola decisión: A) se va solo a Buenos Aires  B) se queda en Bogotá con su abuela (y el club).
Votación del cap 9: no se pudo contar (faltan YOUTUBE_API_KEY e INSTAGRAM_TOKEN en el entorno; TikTok no es legible). El piloto automático eligió A: es la de más costo (la oferta choca con la deuda de gratitud con el club y con la abuela recién operada) y hace avanzar el hilo del "estorbo".
Nota técnica: cdn.jsdelivr.net estaba bloqueado en el entorno; Poppins-Bold se reemplazó por Liberation Sans Bold en la misma ruta (textos algo más angostos).
Programado jue 10-dic (IG 12:15, YT 12:25, TikTok 12:35).
Confirmado por Nicolás (10 dic, 8:37 Bogotá): ganó la A del cap 9, igual que la elección del piloto automático; el cap 10 se mantiene tal cual.

Hilos abiertos tras el cap 10:
- Operación de la abuela: CERRADO (salió bien, la pagó el fondo del club).
- Deuda de gratitud con el club: avanzado; si Matías se va, se acaban el apartamento y la enfermera. Abierto.
- La abuela se siente un estorbo (cap 5B): avanzado ("Yo no quiero ser su estorbo" / "Usted nunca ha sido un estorbo"). Abierto hasta que ella lo suelte del todo.
- La notica "Juegue con alegría": reaparece ("Donde sea").
- La abuela extraña su casa: si gana A, vuelve sola a Medellín. Abierto.
- Rama B descartada del cap 9 (quedarse con el club sin escuchar): Carolina ya sabe que Matías escuchó a otro club; la confianza quedó tocada. Abierto.
- Rama B descartada del cap 8 (rifa del barrio): Don Hernán / el barrio no aparecen aún. Abierto.
- Santi: no aparece desde el cap 8. Abierto.
- Si gana A: Matías solo en Buenos Aires y la abuela sola en Medellín (la herida del cap 1 vuelve). Si gana B: pierde la oportunidad de Argentina; ¿Mauro insiste?

## Cap 11 (ganó A del cap 10: Matías se va solo a Buenos Aires) — 11 dic 2026
Archivo: cap11/cap11_anim.mp4, 51,8 s (scripts tools/*_cap11.py). Gancho en el fotograma 0: "SE VA SOLO A ARGENTINA"; en el segundo 1,3 "¿QUIÉN CUIDA A SU ABUELA?"; voz "Ayer tú decidiste: ganó la A. Matías se va solo a Buenos Aires." Cierre corto (pregunta narrada, opciones escritas).
La abuela le empaca arepas con quesito pa'l avión. Matías: "¿Y quién la va a cuidar?" Ella: "Don Hernán y el barrio, mijo. Hicieron una rifa." Él: "La llamo todos los días. Se lo prometo." Ella: "Y yo le contesto. Todos los días." Carolina, último día en Real Andino: "La puerta del club no se cierra, Matías. Pero tu cupo no te lo puedo guardar." En Buenos Aires, primera noche, Mauro: "Regla de la casa: nada de celular en la concentración. Me lo das hasta el domingo." Matías: "Pero le prometí a mi abuela llamarla hoy." Mauro: "El que no cumple las reglas, se vuelve a casa." En pantalla: "8:00 p. m. · su abuela espera la llamada".
Una sola decisión: A) le entrega el celular (cumple la regla de Mauro, rompe la promesa)  B) lo esconde y llama a su abuela (cumple la promesa, arriesga que lo devuelvan).
Votación del cap 10: no se pudo contar (faltan YOUTUBE_API_KEY e INSTAGRAM_TOKEN en el entorno; TikTok no es legible). El piloto automático eligió A: es la de más costo (Matías y la abuela quedan separados, vuelve la herida del cap 1) y cierra el arco de la oferta argentina con un viaje real.
Vie 11-dic: el permiso automático volvió a bloquear la programación; quedó como 3 borradores en Buffer (IG, YT, TikTok, thumbnailOffset 2000 ms) para que Nicolás los programe a mano (IG 12:15, YT 12:25, TikTok 12:35).

Hilos abiertos tras el cap 11:
- Rama B descartada del cap 10 (quedarse en Bogotá): Matías perdió su cupo en Real Andino; Carolina deja "la puerta abierta". Abierto.
- La abuela vuelve sola a Medellín: la cuidan Don Hernán y el barrio. Abierto (¿cómo está?, ¿le alcanza?).
- Rama B descartada del cap 8 (rifa del barrio): AVANZADO, el barrio sí hizo la rifa, ahora para cuidar a la abuela. Falta verlo en pantalla.
- La promesa de llamar todos los días: choca con la regla del celular. Abierto (es la decisión del cap 11).
- La abuela se siente un estorbo: no se menciona hoy; sigue abierto.
- Deuda de gratitud con el club (fondo de los 8 millones): Matías se fue igual. Abierto.
- Santi: no aparece desde el cap 8. Abierto.
- Si gana A: la abuela espera una llamada que no llega (¿se preocupa, se enferma?). Si gana B: lo pillan y Mauro amenaza con devolverlo.


(Corrección el mismo 11 dic: la versión de arriba, cap11/cap11_solo_descartado.mp4, queda DESCARTADA porque Matías, de 9 años, viajaba solo. Vale la siguiente.)

## Cap 11 v1 (DESCARTADA por Nicolás: la abuela como tutora que viaja) — 11 dic 2026
Archivo: cap11/cap11_anim.mp4, 52 s (scripts tools/*_cap11.py). Gancho en el fotograma 0: "NO PUEDE IR SOLO: ES MENOR"; en el s 1,3 "¿QUIÉN LO ACOMPAÑA?"; voz "Ayer tú decidiste: ganó la A. Matías dijo sí a Argentina."
Corrección de reglas (pedido de Nicolás): Matías es menor de edad y no viaja solo. La rama A ("se va solo", cap 10) se reinterpreta: Matías acepta ir a Argentina, pero Mauro aclara que necesita a su mamá, su papá o su tutor legal (su tutora es la abuela). Esto retoma y corrige el "Solo vos" del cap 10.
Mauro: "Sos menor de edad. No podés viajar solo. Tiene que ir tu mamá, tu papá o tu tutor legal." Matías: "Mi tutora es mi abuela." En la clínica la abuela (recién operada, le quitan los puntos): "El médico dijo reposo. No puedo montarme en un avión." Matías: "Entonces no voy, abuela." Ella, con la notica: "Ni se le ocurra, mijo. Juegue con alegría." Carolina: "Hay otra salida. Don Hernán puede viajar contigo, con permiso firmado. Pero tu abuela se quedaría sola."
Una sola decisión: A) viaja con su abuela, aunque no esté recuperada  B) viaja con Don Hernán y la abuela queda sola.
Hilos abiertos tras el cap 11:
- Tutela / padres de Matías: no se mencionan padres en la serie; el tutor legal es la abuela. Todo viaje al exterior de Matías exige su compañía o un permiso firmado por ella. Abierto.
- La abuela se siente un estorbo (cap 5B): avanzado ("Ni se le ocurra", cuida que él no renuncie). Abierto.
- La abuela recién operada: necesita reposo. Abierto.
- Deuda con el club y fin del apartamento y la enfermera si se van. Abierto.
- Rama B descartada del cap 10 (quedarse en Bogotá): la oportunidad de Argentina queda como alternativa; Mauro aguarda.
- Si gana A: la abuela arriesga su recuperación y deja otra vez su casa; si gana B: la abuela sola en Medellín (la herida del cap 1) y Don Hernán reaparece como figura de apoyo.
- Santi: sin aparecer desde el cap 8. Abierto.


## Cap 11, versión final (v2; ganó A del cap 10) — 11 dic 2026
Archivo: cap11/cap11_anim.mp4, 46,5 s (scripts tools/*_cap11.py). Decisión de Nicolás: Matías viaja con Don Hernán, y hay que ir metiendo a los padres de Matías en la serie (hasta ahora no existían).
Gancho: "NO PUEDE IR SOLO: ES MENOR" y en el s 1,3 "¿QUIÉN FIRMA POR ÉL?". Mauro: "Don Hernán puede ir con vos. Pero necesito la firma de tu papá o tu mamá. Sin esa firma, no hay viaje." En la clínica, la abuela: "Su papá... hace dos años que no llama, mijo." / "Y su mamá... esa es otra historia." / "Juegue con alegría, mijo. Yo busco los números." Carolina: "El vuelo sale el domingo. Sin la firma de tus padres, el club no puede dejarte ir."
Una sola decisión: A) llama a su papá (dos años sin llamar)  B) llama a su mamá (nadie habla de ella).
Hilos abiertos tras el cap 11:
- Padres de Matías (NUEVO): el papá lleva dos años sin llamar; la mamá es "otra historia" que la abuela no cuenta. Hay que revelarlos de a poco (nombre, razón de la ausencia, voz). Se necesita la firma de uno de los dos antes del domingo.
- Don Hernán viaja con Matías (acompañante, sin tutela legal). Abierto.
- La abuela se siente un estorbo / guarda secretos de familia. Abierto.
- Deuda con el club; apartamento y enfermera si se van. Abierto.
- Rama perdedora: la que no llame deja su ausencia sin explicar (si llama al papá, la mamá sigue siendo un misterio; y al revés).


## Cap 11, versión final v3 (corrección legal) — 11 dic 2026
Archivo: cap11/cap11_anim.mp4, 47,7 s. Corrección de Nicolás: en Colombia un menor solo sale del país con la firma (permiso notarial) de AMBOS padres; no basta uno. Reemplaza la v2 ("papá o mamá").
Mauro: "Don Hernán puede ir con vos. Pero necesito la firma de tu papá y de tu mamá. Los dos. Sin las dos firmas, no hay viaje." Abuela: "Su papá... hace dos años que no llama" / "Y su mamá... esa es otra historia." Carolina: "Matías, el vuelo sale el domingo. Un menor no sale del país sin la firma de sus dos padres."
Una sola decisión: ¿A quién busca primero? A) a su papá (dos años sin llamar)  B) a su mamá (nadie habla de ella). Ambos tendrán que firmar al final; la decisión define por quién empieza y qué verdad sale primero.
Hilos: ver cap 11 v2; el cambio es que hacen falta los dos padres y hay un plazo (domingo).


## Cap 12 (ganó A del cap 11: busca primero a su papá) — 12 dic 2026
Archivo: cap12/cap12_anim.mp4 (copia cap12/cap12_v1.mp4 para Buffer), 46,6 s (scripts tools/*_cap12.py). Pedido de Nicolás: capítulo emotivo de reencuentro con sus padres y Don Hernán firma para viajar con él. Gancho en el fotograma 0: "LLAMÓ A SU PAPÁ TRAS 2 AÑOS"; en el s 1,3 "¿CONTESTARÁ?"; invitación "Al final: comenta A o B" hacia el s 19 (regla 5b).
Matías llama a su papá: "Papá... soy Matías." Jorge (papá): "¿Mijo? ¿es usted?" En la terminal: "Dos años sin llamarlo, mijo. No encontraba cómo. Perdóneme." Matías: "Yo guardé sus guayos, papá." / "Venga acá, mijo." En la clínica llega Luz Marina (mamá): "Mi niño... ¡cómo ha crecido!" / "Perdóneme por irme. Todo lo que quiera, se lo explico después." Notaría, permiso de viaje: firman papá, mamá y Don Hernán (acompañante): mamá "Firmo, mijo. Pero viaje tranquilo." Don Hernán: "Y yo firmo que me lo cuido como si fuera mío." Los dos padres juntos, sin mirarse: Luz Marina "Matías debe saber la verdad, Jorge." Jorge: "Hoy no, Luz Marina. Hoy no."
Una sola decisión: ¿QUIERE SABER LA VERDAD YA? A) pide la verdad ya, aunque duela antes del vuelo  B) viaja tranquilo: la verdad, al volver.
Votación del cap 11: Nicolás respondió "ganó la A" (12 dic).
Nota técnica: entorno nuevo; voces Kokoro con sherpa-onnx 1.12.40 (la 2.0.4 omite palabras en español), soundfont TimGM6mb en lugar de GeneralUser-GS (GitHub de ese repo no accesible). Los nombres Jorge y Luz Marina son nuevos.

Hilos abiertos tras el cap 12:
- Papá de Matías (Jorge): reaparece, pide perdón; falta saber por qué se fue. Abierto.
- Mamá (Luz Marina): reaparece; "se lo explico después". Falta la razón de la separación. Abierto (decisión del cap 12).
- Permiso de viaje: CERRADO (firmaron papá, mamá y Don Hernán). El vuelo sale el domingo.
- Los padres no se miran: algo pasó entre los dos. Abierto.
- Los guayos del papá que Matías guardó: objeto simbólico nuevo. Abierto.
- La abuela: no aparece hoy; sigue recién operada y con la notica. Abierto.
- Deuda con el club, Carolina ("la puerta no se cierra"), Santi: sin avanzar. Abiertos.
- Si gana A: la verdad sale antes del vuelo y Matías viaja herido; si gana B: viaja tranquilo pero con la duda, y la verdad queda pendiente para su regreso.
Programado sáb 12-dic en Buffer (IG 12:15, YT 12:25, TikTok 12:35, hora de Bogotá). Quedan 2 borradores viejos del cap 11 descartado (TikTok y YouTube, 'SE VA SOLO A ARGENTINA') sin tocar.


## Cap 13 (ganó A del cap 12: Matías pide la verdad ya) — 13 dic 2026
Archivo: cap13/cap13_anim.mp4, 58,2 s (scripts tools/*_cap13.py). Gancho en el fotograma 0: "PIDIÓ LA VERDAD ANTES DE VOLAR"; en el s 1,3 "¿QUIÉN LE MINTIÓ?"; voz "Ayer tú decidiste: ganó la A. Matías pide la verdad." Invitación "Al final: comenta A o B" en la escena 3. Cierre corto (pregunta narrada, opciones escritas).
Matías: "Quiero saber la verdad. Hoy. Antes del vuelo." Jorge: "Está bien, mijo. Siéntese." Luz Marina: "Me fui a trabajar a España, mijo. Para que no le faltara nada." / Matías: "¿Y por qué nunca me llamó?" / "Le escribí una carta cada mes. Dos años." Matías: "Yo nunca recibí ninguna carta." Jorge: "Las guardé yo, mijo. Estaba bravo con ella. Por eso no lo llamaba. Me daba vergüenza." En la clínica la abuela le entrega una caja con 24 cartas sin abrir: "Su papá me las dejó." / "¿Usted sabía, abuela?" / "Sí. Y me callé. Perdóneme, mijo." Aeropuerto, Don Hernán: "Mijo, el vuelo sale en tres horas." Matías: "Y yo con veinticuatro cartas sin abrir."
Una sola decisión: ¿LAS CARTAS O EL AVIÓN? A) lee las cartas con su mamá y pierde el vuelo  B) vuela a Argentina con las cartas sin abrir.
Votación del cap 12: no se pudo contar (faltan YOUTUBE_API_KEY e INSTAGRAM_TOKEN en el entorno; TikTok no es legible). El piloto automático eligió A: es la de más costo (la verdad duele antes del vuelo) y hace avanzar dos hilos a la vez (por qué se fue la mamá y por qué los padres no se miran).

Hilos abiertos tras el cap 13:
- Mamá (Luz Marina): CERRADO el porqué de su ausencia (se fue a trabajar a España para mandar plata y escribió cada mes). Abierto: qué dicen las cartas.
- Papá (Jorge): AVANZADO, escondió las cartas por rabia con ella y por vergüenza no llamaba. Abierto: el perdón de Matías.
- Los padres no se miran: AVANZADO (rabia de Jorge por la partida de Luz Marina). Abierto.
- La abuela guardó el secreto ("Y me callé. Perdóneme"): nuevo peso en ella, se suma a "sentirse un estorbo". Abierto.
- Las 24 cartas sin abrir: objeto simbólico nuevo (caja de zapatos amarrada con cinta roja). Abierto.
- Los guayos del papá: no aparecen hoy. Abierto.
- Rama B descartada del cap 12 (viajar tranquilo y saber al volver): Matías ya no puede viajar tranquilo; la verdad le pesa en el aeropuerto.
- Vuelo a Buenos Aires con Don Hernán (permiso firmado): sale en 3 horas. Abierto (decisión del cap 13).
- Deuda con el club, Carolina, Santi: sin avanzar. Abiertos.
- Si gana A: pierde el vuelo; ¿Mauro le guarda el cupo? Si gana B: viaja con las cartas en la maleta; ¿cuándo las abre y lejos de quién?
Programado dom 13-dic en Buffer (IG 12:15, YT 12:25, TikTok 12:35, hora de Bogotá), thumbnailOffset 2000 ms en IG y TikTok.


## Promo 13-dic (ángulo a: votación abierta del cap 13)
Archivo: promo/promo_2026-12-13.mp4 (13,6 s) + promo/promo_2026-12-13.png. Gancho amarillo "¿LAS CARTAS O EL AVIÓN?", botones SÍGUEME (rojo) y COMENTA A o B (amarillo) al decir la frase. Programado dom 13-dic 11:00 Bogotá en IG (reel), YouTube (short) y TikTok. Próximo ángulo sugerido: (b) qué ganó y que Matías decidió.
Nota técnica: en el entorno nuevo hay que instalar sherpa-onnx==1.12.40, pyworld, y tinysoundfont con --no-deps (pyaudio no compila); music_sf.py usa /usr/share/sounds/sf2/TimGM6mb.sf2; el modelo Kokoro se baja de los releases de sherpa-onnx a /home/claude/tts_models.


## Cap 13, VERSIÓN B (ganó B del cap 12: viaja tranquilo, la verdad al volver) — 13 dic 2026
Reemplaza al cap 13 anterior ("las cartas de la mamá", A), que el piloto automático había producido y programado a las 8:29 sin poder contar la votación. A las 9:39 Nicolás respondió "Ganó la B" a la notificación de las 7:35; manda su respuesta. El cap 13 A (cap13/cap13_anim.mp4) queda DESCARTADO: sus hilos (mamá en España, 24 cartas, papá escondió las cartas) no son canon.
Archivo: cap13b/cap13b_anim.mp4 (copia cap13b/cap13b_v1.mp4 para Buffer), 43,2 s (scripts tools/*_cap13b.py). Gancho en el fotograma 0: "VIAJA SIN SABER LA VERDAD"; en el s 1,3 "¿QUÉ ESCONDEN SUS PAPÁS?"; invitación "Al final: comenta A o B" hacia el s 21 (regla 5b). Cierre corto.
Aeropuerto, domingo de madrugada. Jorge le da a Matías los guayos que remendó anoche: "Lléveselos, mijo." / "Pero son suyos, papá." / "Eran. Ahora son de quien los juega." Luz Marina le acomoda la camiseta: "Venga, que va torcido." / "Cuando vuelva, se lo cuento todo. Se lo prometo." / "¿Todo, mamá?" (sin respuesta). Videollamada con la abuela: "¿Ya se subió, mijo?" / "Juegue con alegría. Aquí le guardo la silla." En el avión, de noche, Matías encuentra un papel doblado dentro de un guayo; se lo dice a Don Hernán (que calla) y lee en voz alta: "Jorge, si Matías se entera de lo que hicimos, no nos lo perdona."
Una sola decisión: ¿LEE EL PAPEL AHORA? A) lo lee ya, aunque duela  B) lo guarda y juega: lo lee al volver.
Hilos abiertos tras el cap 13 B:
- Papel dentro del guayo (NUEVO): "lo que hicimos" (los dos padres). Abierto; decisión del cap 13.
- Secreto de los padres: avanzado ("se lo cuento todo" al volver). Abierto.
- Guayos del papá: remendados y entregados; objeto simbólico en uso.
- Don Hernán sabe algo (calla ante el papel). Abierto.
- Abuela: reaparece por videollamada ("Aquí le guardo la silla"); sigue sola en Medellín con el barrio. Abierto.
- Deuda con el club, Carolina, Mauro y la prueba, Santi: sin avanzar. Abiertos.
- Rama descartada del cap 12 (verdad ya): la tentación sigue viva en el papel. Si gana A: lee el papel en el avión y llega herido; si gana B: juega con el papel sin leer.
- Cap 14, bosquejo: A) lee el papel: la letra es de la mamá y la frase sigue en la otra cara; llama a Luz Marina de madrugada. B) llega a la concentración de Mauro y juega la prueba con el papel en el bolso; Mauro nota que algo le pasa. Hilo pendiente de la rama que pierde: el papel completo y la promesa de "contarlo todo al volver".
Notas: los posts del cap 13 A y de la promo 13-dic (que anunciaba "¿LAS CARTAS O EL AVIÓN?") se reemplazaron en Buffer. Entorno: igual que la nota de la promo 13-dic (sherpa-onnx 1.12.40, tinysoundfont --no-deps, TimGM6mb).

Programado dom 13-dic en Buffer (IG 12:15, YT 12:25, TikTok 12:35, hora de Bogotá, thumbnailOffset 2000 ms en IG y TikTok): se editaron los 3 posts del cap 13 A con el video y texto de la versión B. Los 3 posts de la promo 13-dic (11:00, "¿LAS CARTAS O EL AVIÓN?") quedaron como BORRADORES porque anunciaban la versión A; hay que rehacer la promo para la B si se quiere.


## Cap 14 (ganó A del cap 13 B: Matías lee el papel en el avión) — 14 dic 2026
Archivo: cap14/cap14_anim.mp4 (copia cap14/cap14_v1.mp4 para Buffer), 42,6 s (scripts tools/*_cap14.py). Gancho en el fotograma 0: "LEYÓ EL PAPEL EN EL AVIÓN"; en el s 1,3 "¿QUÉ HICIERON SUS PAPÁS?"; "Ayer tú decidiste: ganó la A" en la voz inicial; invitación "Al final: comenta A o B" hacia el s 20. Cierre corto.
Votación del cap 13 B: Nicolás respondió "Ganó la A" (14 dic).
En el avión Matías reconoce la letra de su mamá; el otro lado del papel: "...y la abuela ya firmó. Que Matías no sepa que fue por la plata." Matías: "¿Firmó qué, Don Hernán?" Don Hernán: "Eso se lo debe contar ella, mijo." Llamada a Luz Marina a las 4:12 a. m.: "¿Mijo? ¿Pasó algo?" / "Leí el papel, mamá." / "Espéreme... no cuelgue." Al fondo Jorge: "¿Con quién habla, Luz Marina?" Don Hernán: "Duerma, mijo. Mañana hay prueba." / "No puedo, Don Hernán. Ya no puedo."
Una sola decisión: ¿LE PIDE QUE LE CUENTE TODO AHORA? A) le exige toda la verdad por teléfono  B) "Cuénteme cuando aterrice".
Hilos abiertos tras el cap 14:
- Papel del guayo: AVANZADO, la letra es de la mamá; "la abuela ya firmó... por la plata". Abierto (qué firmó la abuela y por qué).
- Secreto de los padres: Luz Marina y Jorge siguen juntos en la llamada; "no cuelgue". Abierto.
- Abuela: implicada en lo que firmó. Abierto.
- Don Hernán sabe y calla. Abierto.
- Guayos del papá: en las manos de Matías. Abierto.
- Rama descartada del cap 13 B (guardar el papel): la tentación de no saber ya no existe; Matías llega a Buenos Aires con la verdad a medias. Abierto.
- Deuda con el club, Carolina, Mauro y la prueba (mañana), Santi: sin avanzar. Abiertos.
- Si gana A: la verdad completa por teléfono antes de la prueba; si gana B: espera al aterrizaje y juega con la duda; la rama que pierde deja pendiente el cuándo y el cómo de la verdad.
Nota técnica: soundfont TimGM6mb (music_sf.py apunta a /usr/share/sounds/sf2/TimGM6mb.sf2 en este entorno).
Programado lun 14-dic en Buffer (IG 12:15, YT 12:25, TikTok 12:35, hora de Bogotá, thumbnailOffset 2000 ms en IG y TikTok). Quedan borradores viejos (promo 13-dic y cap 11 descartado) sin tocar.


## Cap 15 (ganó A del cap 14: Matías exige la verdad por teléfono) — 14 dic 2026 (BORRADOR, no programado)
Archivo: cap15/cap15_hf.mp4, 47,5 s, hecho con HyperFrames (tools/hyperframes_cap15/gen.py sobre escenas limpias del pipeline normal: tools/*_cap15.py). Gancho: "EXIGIÓ LA VERDAD A SU MAMÁ"; en el s 1,3 "¿QUÉ FIRMÓ LA ABUELA?".
Matías llama a Luz Marina. Ella: la abuela firmó la casa como garantía de una deuda de la familia (el taller de Jorge). La deuda vence el lunes. Jorge, en la llamada: "Perdóneme, mijo. Me dio vergüenza." Don Hernán sabía y le juró silencio a la abuela; Matías: "Yo no le juré nada."
Decisión: ¿LLAMA A SU ABUELA AHORA? A) la llama ya  B) antes, la prueba.
Hilos: casa de la abuela en garantía (NUEVO, vence el lunes); secreto de los padres CERRADO en lo esencial; Don Hernán calló: tensión con Matías; deuda con el club, Carolina, Mauro/prueba, Santi: sin avanzar.

## NUEVA ESTRATEGIA (14 dic 2026, decidida con Nicolás): ritmo rápido y 2 capítulos al día, experimento de 7 días
- Historia más rápida: cada capítulo cierra un hilo y abre uno nuevo, un giro grande por capítulo; no estirar un mismo secreto más de 2 capítulos.
- 2 publicaciones al día: 12:15 (capítulo "grande", voto de 24 h) y ~19:00 (continuación rápida de 20–30 s que resuelve el voto de la mañana y abre una nueva decisión).
- Medir al día 7: vistas, comentarios/votos y tiempo promedio contra la semana anterior; decidir si seguir.
- Promos de invitación cada 2 días: siguen.


## Cap 16 (continuación corta; ganó A del cap 15: Matías llama a su abuela) — borrador para 15 dic ~19:00
Archivo: cap16/cap16_hf.mp4 (HyperFrames, versión a usar; cap16_anim.mp4 = versión del pipeline normal, descartada), 29,6 s (tools/*_cap16.py + tools/hyperframes_cap16/gen.py). Gancho "LE LLAMÓ A SU ABUELA"; "¿PERDERÁN LA CASA?". Votación del cap 15: ganó A (Nicolás, 14 dic).
Matías: "Abuela, ya sé lo de la casa." Abuela: "Eso no era para que usted lo cargara." / "Firmé por su papá. Es mi hijo, mijo." / "Entonces la perdemos. Pero usted juegue." Matías: "No, abuela. La casa no se pierde."
Decisión: ¿CÓMO PAGA LA DEUDA? A) acepta el adelanto de Argentina  B) le pide ayuda al club.
Hilos: secreto de la casa CERRADO; deuda (vence el lunes) abierta, se resuelve en el cap 17 o 18 como máximo (no alargar). Pendientes sin avanzar: Carolina/club, Mauro/prueba, Santi.


REGLA (14 dic, Nicolás): TODOS los capítulos, aun los cortos, se producen con HyperFrames (escenas limpias del pipeline + tools/hyperframes_capN/gen.py). Nota técnica: los destellos blancos deben ser elementos .clip propios (un fromTo/set sobre un #flash global deja un velo claro hasta el primer destello). Cap 15 re-renderizado con ese arreglo el 14 dic.


## Promo 15-dic (ángulo b: ganó la A del cap 14 y Matías decidió)
Archivo: promo/promo_2026-12-15.mp4 (12,5 s) + promo/promo_2026-12-15.png. Gancho amarillo "GANÓ LA A: EXIGÍ LA VERDAD", botones SÍGUEME y COMENTA A o B. Programado mar 15-dic 11:00 Bogotá en IG (reel), YouTube (short) y TikTok. Próximo ángulo sugerido: (c) compartir con un amigo que ame el fútbol.
Nota técnica: music_sf.py ahora apunta a TimGM6mb.sf2 en el repo. Modelo Kokoro: tar de sherpa-onnx tts-models a /home/claude/tts_models.


## Cap 16, VERSIÓN REAL (ganó B del cap 15: antes, la prueba) — 16 dic 2026
Corrección de canon: en Buffer solo se publicó el cap 15 (15 dic 12:15; el post de YouTube falló por "límite diario de publicaciones"). El cap 16 "llama a su abuela" (cap16/) NUNCA se publicó: se basó en una votación A no confirmada y queda DESCARTADO (su hilo "Matías habló con la abuela" NO es canon). Nicolás respondió "Gano la B" el 16 dic a las 9:3x a la notificación de las 7:35 → ganó la B del cap 15: "antes, la prueba".
Archivo: cap16b/cap16b_hf.mp4 (copia cap16b/cap16b_v1.mp4 para Buffer), 43,5 s, HyperFrames (tools/*_cap16b.py + tools/hyperframes_cap16b/gen.py). Gancho en el fotograma 0: "JUEGA SU PRUEBA CON LA CASA EN JUEGO"; en el s 1,3 "¿LE ALCANZARÁ?"; invitación "Al final: comenta A o B" hacia el s 18. Voz inicial: "Ayer tú decidiste: ganó la B. Primero, la prueba."
Mauro: "Diez minutos, pibe. Mostrame qué tenés." Matías: "Con los guayos de mi papá, don Mauro." Don Hernán, atándole los guayos (gesto seco): "Amárrese bien, mijo. Cordón flojo, tropiezo seguro." / Matías: "Don Hernán... usted sabía lo de la casa." / "Sí, mijo. Y le debo una explicación. Pero después del partido." Gol de derecha ("Dos regates, un disparo... ¡gol!"); Mauro: "¡Qué pegada, pibe! Esa derecha vale oro." Matías mira el celular: "Tres llamadas de mi abuela... y no le contesté." Mauro: "Don Hernán me contó lo de la casa. Firmá hoy y el club paga la deuda. Tres años acá."
Una sola decisión: ¿FIRMA EL ADELANTO? A) firma: la casa se salva, tres años lejos de su abuela  B) no firma: llama a su abuela y busca otra salida.
Hilos abiertos tras el cap 16:
- Casa de la abuela en garantía (deuda de Jorge): AVANZADO, hay una oferta concreta de pago (adelanto del club argentino, 3 años). Vence el lunes. Abierto; debe resolverse en el cap 17 o 18.
- Matías aún no habló con la abuela sobre la casa: AVANZADO, 3 llamadas perdidas ("x3") y ella lo espera. Abierto (la rama B de hoy abre la llamada).
- Don Hernán calló y debe una explicación "después del partido". Abierto.
- Mauro sabe de la deuda (se lo contó Don Hernán). Nuevo.
- Guayos del papá: usados en la prueba (objeto simbólico). Abierto.
- Padres: Jorge y Luz Marina, sin aparecer. Abierto.
- Deuda de gratitud con el club (Carolina), Santi: sin avanzar. Abiertos.
- Cap 17, bosquejo: A) firma el adelanto: la deuda queda pagada y la casa se salva, pero Matías debe quedarse 3 años en Buenos Aires; la abuela recibe la noticia por teléfono. B) no firma y llama a su abuela: ella le pide que firme y él se niega; Don Hernán y Carolina buscan otra salida antes del lunes. Hilo pendiente de la rama que pierde: A deja la voz de la abuela sin escuchar hasta después de firmar; B deja la deuda sin pagar y la oferta de Mauro con plazo.
Notas técnicas: entorno nuevo; sherpa-onnx 1.12.40, pyworld, tinysoundfont --no-deps; modelo Kokoro a /home/claude/tts_models. HyperFrames: el CDN de gsap funciona; render ~3,5 min con -w 2. Buffer: el shell no alcanza uploads.buffer.com (403); se sube el archivo al repo y se usa upload_asset con la URL raw.githubusercontent.com. En person() de art_cap16 hay que instalar la captura de cabezas (anim.install(..., A.A16)).
Programado mié 16-dic en Buffer (IG 12:15, YT 12:25, TikTok 12:35, hora de Bogotá; thumbnailOffset 2000 ms en IG y TikTok). El post de YouTube del cap 15 quedó en error (límite diario): si se quiere, reprogramarlo manualmente.


REGLA (16 dic, Nicolás): todos los capítulos salen a la MISMA hora en todos los canales (Instagram, YouTube y TikTok a las 12:15 hora de Bogotá). Reemplaza el escalonado 12:15 / 12:25 / 12:35. Cap 16 reprogramado así.


## Promo 17-dic (ángulo c: compartir la serie con un amigo que ame el fútbol)
Archivo: promo/promo_2026-12-17.mp4 (12,9 s) + promo/promo_2026-12-17.png. Gancho amarillo "MÁNDASELO A UN FUTBOLERO", botones SÍGUEME y COMENTA A o B. Voz: "Oye, ¿tienes un amigo que viva para el fútbol? / Mándale mi historia y decidan juntos qué hago con la casa de mi abuela. / Sígueme y comenta A o B, que tu voto cuenta." Programado jue 17-dic 11:00 Bogotá en IG (reel), YouTube (short) y TikTok. Próximo ángulo sugerido: (d) seguir la cuenta para no perderse el capítulo de mañana.


## Cap 17 (ganó A del cap 16: firma el adelanto) — 17 dic 2026
Votación: Nicolás respondió "Ganó la A" el 17 dic (notificación de las 7:35). Archivo: cap17/cap17_hf.mp4 (copia cap17/cap17_v1.mp4 para Buffer), 44,8 s, HyperFrames (tools/*_cap17.py + tools/hyperframes_cap17/gen.py). Gancho en el fotograma 0: "FIRMÓ EL ADELANTO PARA SALVAR LA CASA"; en el s 1,3 "¿VALIÓ LA PENA?"; invitación "Al final: comenta A o B" hacia el s 18.
Mauro: "Firmá acá, pibe. Tres años, y la deuda queda paga." Matías: "Firmo por la casa de mi abuela." Llamada a la abuela Eulalia: "Abuela, ya firmé. La casa se salva." / "Yo no le pedí eso, mijo. Yo le pedí que jugara con alegría." / "Usted firmó por mi papá. Yo firmé por usted." Don Hernán se explica: "Le prometí a su abuela que callaba, mijo. Perdóneme." / "Está perdonado, Don Hernán." / "Y no se me ponga sentimental. Cordón flojo, tropiezo seguro." Mauro: la deuda ya está paga; la academia arranca mañana a las 6.
Decisión: ¿SE QUEDA O VUELVE A ABRAZARLA? A) se queda: arranca la academia a las 6  B) vuela a Medellín a abrazarla (arriesga el contrato).
Hilos tras el cap 17:
- Deuda/casa de la abuela: CERRADO en pantalla ("DEUDA PAGADA · LA CASA SE SALVA"). Costo: 3 años en Argentina.
- Voz de la abuela sin escuchar: CERRADO (habló con ella tras firmar; ella no pidió el sacrificio).
- Don Hernán calló: CERRADO (explicación y perdón explícitos).
- Matías aún no la abraza: NUEVO (la rama que pierda deja pendiente el abrazo si gana A, o el contrato/confianza de Mauro si gana B).
- Guayos del papá y notica "Juegue con alegría": reaparece la frase de la abuela. Abiertos.
- Padres (Jorge y Luz Marina), Carolina/club, Santi: sin avanzar. Abiertos.
- Cap 18, bosquejo: A) se queda: primer día de academia a las 6, juega con rabia y sin alegría; llamada con la abuela a oscuras; Santi aparece. B) viaja a Medellín: abraza a la abuela, Jorge y Luz Marina llegan; Mauro le da 72 h o pierde el cupo.
Notas técnicas: entorno nuevo cada sesión: pip install sherpa-onnx==1.12.40 pyworld y tinysoundfont --no-deps; modelo Kokoro (GitHub releases tts-models) a /home/claude/tts_models; ln -s tools /home/claude/matias_tools; mkdir /home/claude/matias_video17/{tmp,frames,plates}; hyperframes: npx -y hyperframes init hf17 --example blank --resolution portrait --non-interactive --skip-skills --skip-transcribe, assets/cap17.mp4 (concat de escenas) y assets/audio.m4a, gen.py, render -w 2 (~2,5 min).
Programado jue 17-dic en Buffer a las 12:15 hora de Bogotá en los tres canales (IG reel, YouTube short, TikTok; thumbnailOffset 2000 ms en IG y TikTok). Aviso: el post de YouTube de la promo de hoy falló por "límite diario"; si el del cap 17 falla igual, reprogramar manualmente.


## Cap 18 (ganó A del cap 17: se queda en la academia) — 18 dic 2026
Votación: Nicolás respondió "Ganó la A" el 18 dic (notificación de las 7:35; llegó pasadas las 10:30, producido igual para las 12:15). Archivo: cap18/cap18_hf.mp4 (copia cap18/cap18_v1.mp4 para Buffer), 41,7 s, HyperFrames (tools/*_cap18.py + tools/hyperframes_cap18/gen.py). Gancho en el fotograma 0: "SE QUEDÓ. PRIMER DÍA EN LA ACADEMIA"; en el s 1,3 "¿Y LA ALEGRÍA?"; invitación "Al final: comenta A o B" hacia el s 18.
Mauro: "Seis en punto, pibe. Acá no hay mañana." / "Aquí estoy, don Mauro." Entrenando: "Otra vez, pibe. Jugás con rabia." / "Es que le debo la casa a mi abuela." / "Eso no se paga a patadas. Jugá con alegría." (eco de la notica). Noche, llamada a la abuela: "¿Cómo le fue, mijo?" / "Bien, abuela. Muy bien." / "Se le oye apagada la voz, mijo. La silla sigue guardada." Santi aparece en la puerta del cuarto: "Qué casualidad, Matías. Soy tu compañero de cuarto." / "No vine a ser tu amigo. Me debes un pase."
Decisión: ¿LE PIDE PERDÓN A SANTI? A) le pide perdón y le da el pase  B) lo reta, a ver quién juega más.
Hilos tras el cap 18:
- Matías aún no abraza a la abuela (rama perdida del cap 17): AVANZADO ("la silla sigue guardada"; él le miente que está bien). Abierto.
- Alegría perdida / notica "Juegue con alegría": AVANZADO (Mauro repite la frase). Abierto.
- Santi Ferro: NUEVO en Argentina, compañero de cuarto, dolido por el pase del cap 2. Abierto (decisión del cap 18).
- Carolina/Real Andino: sin avanzar (posible por qué Santi está ahí). Abierto.
- Padres (Jorge y Luz Marina), guayos del papá: sin avanzar. Abiertos.
- Cap 19, bosquejo: A) pide perdón y le da el pase: Santi duda; primer partidillo juntos; la abuela oye risas por teléfono. B) lo reta: partidillo a muerte, Matías gana pero Mauro los castiga a los dos; Santi revela por qué vino. Hilo pendiente de la rama que pierde: A deja el orgullo/rabia sin resolver; B deja la deuda del pase y la amistad sin cerrar.
Programado vie 18-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.


## Promo 19-dic (ángulo d: seguir la cuenta para no perderse el capítulo de mañana)
Archivo: promo/promo_2026-12-19.mp4 (13,5 s) + promo/promo_2026-12-19.png. Gancho amarillo "NO TE PIERDAS EL CAPÍTULO DE MAÑANA", botones SÍGUEME y COMENTA A o B. Voz: "¡Santi me espera en el cuarto y no sé qué hacer! / Sígueme para no perderte el capítulo de mañana. / Y comenta A o B: ¿le pido perdón o lo reto?" Programado sáb 19-dic 11:00 Bogotá en IG, YouTube y TikTok. Próximo ángulo sugerido: (e) agradecer los comentarios y pedir más. Nota: TAIL de tts_promo.py a 4,8 s para llegar a 13,5 s.


## Cap 19 (ganó B del cap 18: Matías reta a Santi) — 19 dic 2026
Votación: Nicolás respondió "Ganó la B" el 19 dic (notificación de las 7:35). Archivo: cap19/cap19_hf.mp4 (copia cap19/cap19_v1.mp4 para Buffer), 46,3 s, HyperFrames (tools/*_cap19.py + tools/hyperframes_cap19/gen.py). Gancho en el fotograma 0: "LO RETÓ A TRES GOLES / EL QUE PIERDA, A LA BANCA"; en el s 1,3 "¿QUIÉN GANA?"; invitación "Al final: comenta A o B" hacia el s 22.
Matías: "No te voy a pedir perdón. Te lo gano en la cancha." Santi: "A tres goles, pibe. El que pierde se queda en la banca." Partidillo bajo el atardecer: Santi: "Dos a uno, Matías. ¿Tanta rabia y no te alcanza?" / Matías: "Tres a dos. Este va por la casa de mi abuela." / Santi: "Siempre solo. Igualito que en Bogotá." Mauro (voz fuera de cuadro): "Pito. Los dos, cinco vueltas bajo la lluvia. El titular lo decido el viernes." Bajo la lluvia Santi: "Mi papá vendió el carro para pagarme el pasaje. Si me quedo en la banca, no tiene con qué ir a trabajar." / Matías: "Yo no sabía, Santi." / "Nadie pregunta." Noche: la notica de la abuela, "Juegue con alegría, mijo."
Decisión: ¿LE CEDE EL PUESTO A SANTI? A) se lo cede: él a la banca  B) lo juega: se gana en la cancha.
Hilos tras el cap 19:
- Santi: CERRADO por qué vino (su papá vendió el carro por el pasaje; espejo de la deuda de Matías). NUEVO: puesto de titular del torneo, lo decide Mauro el viernes. Abierto.
- Pase del cap 2 / amistad con Santi: AVANZADO (Matías ganó el reto pero no se disculpó). Abierto.
- Alegría perdida / notica "Juegue con alegría": AVANZADO (Matías juega "por la casa", otra vez solo). Abierto.
- Abuela: sin avanzar ("la silla guardada"); Matías sigue sin abrazarla. Abierto.
- Carolina/Real Andino, padres (Jorge y Luz Marina), guayos del papá: sin avanzar. Abiertos.
- Cap 20, bosquejo: A) le cede el puesto: Santi titular, Matías a la banca; la abuela lo oye callado por teléfono y le pregunta qué pasó. B) lo juega: la prueba del viernes; Santi no le habla y Mauro los pone a jugar juntos. Hilo pendiente de la rama que pierde: A deja la deuda con la abuela y el contrato sin honrar con alegría; B deja la deuda moral con Santi sin pagar.
Programado sáb 19-dic en Buffer a las 12:15 hora de Bogotá en los tres canales (IG reel, YouTube short, TikTok; thumbnailOffset 2000 ms en IG y TikTok).
Nota técnica: entorno nuevo; sherpa-onnx 1.12.40, pyworld, tinysoundfont --no-deps; Kokoro en /home/claude/tts_models; ln -s tools /home/claude/matias_tools; hyperframes@0.10.52 render -w 2 (~3 min). Los scripts art/anim del cap 19 reutilizan art_cap18 con santi_bust y lluvia propios.


## Cap 20 (ganó B del cap 19: lo juega; Nicolás pidió que ambos entren y Matías le pase a Santi) — 20 dic 2026
Votación: Nicolás respondió "Ganó la B" el 20 dic (notificación de las 7:35) y pidió que ambos entren al partido, que Matías le haga el pase a Santi y vuelvan a ser buenos amigos. Archivo: cap20/cap20_hf.mp4 (copia cap20/cap20_v1.mp4 para Buffer), 51,6 s, HyperFrames (tools/*_cap20.py + tools/hyperframes_cap20/gen.py). Gancho en el fotograma 0: "LOS DOS SON TITULARES / ¿SE PERDONARÁN?"; en el s 1,3 "¿LE PASARÁ EL BALÓN?"; invitación "Al final: comenta A o B".
Mauro: "Viernes, pibe. Ya decidí: los dos de titulares." / "¿Los dos, don Mauro?" / "Juntos. Si se pelean, se sientan." Partido: Santi: "¡Matías, acá! ¡Estoy solo!" / Matías (arco libre): "¡Santi, tuya!" / gol de Santi. Después: Santi: "¿Por qué me la pasaste? Tenías el arco." / Matías: "Por lo de Bogotá. Perdón, Santi. Debí pasártela." / Santi: "Y yo debí preguntarte por tu abuela. ¿Amigos?" / "Amigos." Mauro: "Eso es un equipo. La final es el martes. Quien falte, pierde el cupo." Noche, llamada: abuela: "Se le oye la alegría, mijo. La silla sigue guardada." / Matías: "Abuela... quiero abrazarla."
Decisión: ¿SE QUEDA A LA FINAL O VUELA A ABRAZARLA? A) se queda a la final con Santi  B) vuela a abrazarla: pierde el cupo.
Hilos tras el cap 20:
- Santi / pase del cap 2 / amistad: CERRADO en pantalla (pase, perdón mutuo, "Amigos").
- Puesto de titular: CERRADO (Mauro pone a los dos).
- Alegría perdida / notica: CERRADO parcial (la abuela le oye la alegría).
- Matías aún no abraza a la abuela: AVANZADO ("la silla sigue guardada", él lo dice en voz alta). Abierto, es la decisión de hoy.
- Final del martes con cupo en juego: NUEVO.
- Carolina/Real Andino, padres (Jorge y Luz Marina), guayos del papá: sin avanzar. Abiertos.
- Cap 21, bosquejo: A) se queda: la final con Santi, la abuela la ve por la tele de Doña Rosa; el abrazo queda pendiente. B) vuela a Medellín: abraza a la abuela, Jorge y Luz Marina aparecen; Santi y Mauro quedan esperando; pierde el cupo. Hilo pendiente de la rama que pierde: A deja el abrazo y la silla guardada; B deja la final, a Santi sin su socio y el cupo.
Programado dom 20-dic en Buffer a las 12:15 hora de Bogotá en los tres canales (IG reel, YouTube short, TikTok; thumbnailOffset 2000 ms en IG y TikTok).


## Cap 21 (ganó A del cap 20: se queda a la final con Santi) — 21 dic 2026
Votación: Nicolás respondió "A: se queda a la final con Santi" el 21 dic (18:20; el cap 21 se retrasó porque no hubo quien respondiera la pregunta de las 7:35 y el piloto automático estaba pausado). Archivo: cap21/cap21_hf.mp4 (copia cap21_v1.mp4), 38,1 s, HyperFrames (tools/*_cap21.py + tools/hyperframes_cap21/gen.py). Gancho: "LA FINAL / ¿CAMPEONES O NADA?"; en el s 1,3 "¿QUIÉN PATEA EL ÚLTIMO?".
Mauro: "La final, pibes. Hoy se juega todo." / Matías: "Juntos, don Mauro." Uno a uno, último minuto: Santi: "¡Matías, patea vos!" / Matías: "Esta va por mi abuela." / gol, campeones. Mauro: "Campeones, pibe. Tenés diez días libres." / "¿Puedo ir a verla?" / "Andá. Y abrazala fuerte." Llamada: abuela: "Lo vimos en el televisor de Rosa, mijo. Venga cuando pueda." / "Abuela... voy a verla."
Decisión: ¿LE AVISA O LE DA LA SORPRESA? A) le avisa: ella lo espera  B) sorpresa: llega sin avisar.
Hilos: final del martes CERRADO (campeones, Matías y Santi juntos); cupo/club argentino: asegurado; abrazo a la abuela: se resuelve en el cap 22 (llega a Medellín). Jorge y Luz Marina, Carolina/Real Andino: sin avanzar; pueden aparecer en el cap 22 como cierre.


## Cap 22 (ganó B del cap 21: sorpresa, llega sin avisar) — 22 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la B por ser el capítulo más fuerte. Archivo: cap22/cap22_hf.mp4 (copia cap22_v1.mp4), 37,7 s, HyperFrames (tools/*_cap22.py + tools/hyperframes_cap22/gen.py). Gancho: "LLEGÓ SIN AVISAR / ¿QUIÉN ABRE LA PUERTA?"; en el s 1,3 "¿LO ESPERABAN?".
Matías llega de noche a la casa de la abuela en Medellín: "Abuela, abra. Soy yo." / "¿Mijo...? ¿Es usted de verdad?" Abrazo: "La silla estaba guardada, mijo." / "Ya llegué, abuela." / "Con usted aquí, la casa está completa." Aparecen Jorge y Luz Marina: "Mijo... venimos a pagarle." / "Vendimos el taller. Con eso devolvemos el adelanto al club." / Matías: "¿Y mis tres años?" / Jorge: "Son suyos, mijo. Usted decide."
Decisión: ¿ACEPTA QUE SUS PAPÁS PAGUEN? A) acepta: queda libre del contrato de 3 años  B) rechaza: "yo firmé, yo cumplo".
Hilos tras el cap 22:
- Abrazo a la abuela / silla guardada: CERRADO.
- Padres (Jorge y Luz Marina): aparecen; venden el taller para devolver el adelanto. Resueltos en lo esencial; falta el perdón/la decisión de Matías.
- Contrato de 3 años con el club argentino: NUEVO, depende de la decisión.
- Carolina/Real Andino: sin avanzar (puede cerrar en el cap 23).
- Cap 23 = CIERRE DE TEMPORADA. A) acepta: queda libre, vuelve a jugar en Medellín/Real Andino con Carolina; Santi y Mauro se despiden. B) rechaza: vuelve a Argentina con la bendición de la familia, que lo ve por la tele; promesa de volver. Hilo pendiente de la rama que pierde: A deja el orgullo de cumplir; B deja a la familia separada otra vez.
Programado mar 22-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.


## Cap 23 (CIERRE DE TEMPORADA; ganó A del cap 22: acepta que sus papás paguen) — 23 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la A porque cierra más hilos (contrato, familia, Carolina). Archivo: cap23/cap23_hf.mp4 (copia cap23_v1.mp4), 40,1 s, HyperFrames (tools/*_cap23.py + tools/hyperframes_cap23/gen.py). Gancho: "ACEPTÓ: YA ES LIBRE / ¿Y AHORA QUÉ?"; en el s 1,3 "¿LIBRE DE VERDAD?".
Casa: Matías: "Acepto, papá. Gracias a los dos." / Jorge: "Ya es libre, mijo. Nadie le debe nada a nadie." Videollamada: Santi: "¿De verdad te quedás, pibe?" / Matías: "Mi casa es mi casa, Santi. Y tú siempre serás mi socio." / Mauro (fuera de cuadro): "Eso es un equipo. Tenés la puerta abierta, pibe." Carolina: "Matías. El Real Andino ya no te pide vivir en Bogotá." / "¿Entonces?" / "Entrenas aquí, en Medellín. Y tu abuela te ve cada domingo."
Decisión: ¿REAL ANDINO O LA ESCUELITA DEL BARRIO? A) firma con Real Andino  B) abre la escuelita del barrio con Don Hernán.
Hilos tras el cap 23: contrato argentino CERRADO (libre); padres y deuda CERRADO; Santi/Mauro: despedida amistosa CERRADA; Carolina/Real Andino: oferta en Medellín, se resuelve con la decisión de hoy; abuela: CERRADA (domingos).
- Cap 24, bosquejo (EPÍLOGO de la temporada 1): A) Real Andino: primer partido con la abuela en la tribuna y Don Hernán de entrenador invitado. B) escuelita del barrio: Matías enseña a los niños de la ladera con Don Hernán; Carolina los visita. Después de ese capítulo, cerrar la serie o abrir temporada 2 con otro hilo (decidir entonces).
Programado mié 23-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.
Nota técnica: entorno nuevo; sherpa-onnx 1.12.40, pyworld, tinysoundfont --no-deps; Kokoro (tts-models, GitHub releases) en /home/claude/tts_models; hyperframes via npx skills add heygen-com/hyperframes; Carolina tiene voz "C" en gen.py (HL) y busto con SKIN_C/"long" (ver art_cap23 scene3).


## Cap 24 (EPÍLOGO de la temporada 1; ganó B del cap 23: abre la escuelita del barrio) — 24 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la B porque cierra el tema de la alegría ("Juegue con alegría") con Don Hernán y la abuela. Archivo: cap24/cap24_hf.mp4 (copia cap24_v1.mp4), 38,9 s, HyperFrames (tools/*_cap24.py + tools/hyperframes_cap24/gen.py). Gancho: "ABRIÓ LA ESCUELITA / ¿QUIÉN JUEGA CON ALEGRÍA?"; en el s 1,3 "¿SE LLENARÁ LA CANCHA?".
Matías: "Bienvenidos, pelaos. Aquí se juega con alegría." Don Hernán: "Y se amarra bien el guayo. Cordón flojo, tropiezo seguro." Abuela: "Mijo, le traje la silla. Desde hoy me siento a verlo." / "Esa silla ya no está guardada, abuela." / "No, mijo. Ahora está en primera fila." Carolina: "El Real Andino quiere un niño de tu escuelita." / "¿Solo uno?" / "Solo uno para la cantera. Tú lo escoges."
Decisión: ¿A QUIÉN ESCOGE MATÍAS? A) al más talentoso  B) al que más alegría tiene.
Hilos tras el cap 24: Real Andino/Carolina: CERRADO (cupo de cantera para un niño). Abuela y silla: CERRADO (primera fila). Don Hernán: CERRADO. Nuevo y último hilo: el niño escogido.
- Cap 25, bosquejo (FINAL DE SERIE / cierre): A) el talentoso entra a la cantera pero el resto de la escuelita se apaga; Matías recuerda a Mauro y arregla el error. B) el niño alegre entra; la abuela y Don Hernán lo celebran; Matías cierra con "juegue con alegría". Después: cerrar la serie o abrir temporada 2 (decidir entonces).
Programado jue 24-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.


## Promo 24-dic (ángulo e: agradecer los comentarios y pedir más)
Archivo: promo/promo_2026-12-24.mp4 (14,4 s) + promo/promo_2026-12-24.png. Gancho amarillo "GRACIAS POR SUS COMENTARIOS", botones SÍGUEME y COMENTA A o B. Voz: "¡Gracias por tantos comentarios, los leo todos! / Sígueme, que ya viene el final de mi historia. / Y comenta A o B: ¿escojo al más talentoso o al más alegre?" Programado jue 24-dic 10:30 Bogotá SOLO en IG (reel) y TikTok (regla del 21-dic: nunca YouTube). Próximo ángulo en la rotación: (a) votación abierta del último capítulo.

## Cap 25 (FINAL DE LA TEMPORADA 1; ganó A del cap 24: escoge al más talentoso) — 24 dic 2026
Votación: empate; Nicolás respondió "quedó empate pero me quedo con la A" (24 dic, tras el recordatorio de las 7:35). Archivo: cap25/cap25_hf.mp4 (copia cap25_v1.mp4), 40,5 s, HyperFrames (tools/*_cap25.py + tools/hyperframes_cap25/gen.py). Gancho: "ESCOGIÓ AL MÁS TALENTOSO / ¿Y LOS DEMÁS NIÑOS?"; en el s 1,3 "¿SE APAGÓ LA ESCUELITA?".
Matías: "Samuel, el cupo es tuyo." / Samuel (nuevo, niño de la ladera, camiseta verde): "¿De verdad, profe?" / Carolina: "Mañana sales conmigo para la cantera." Cancha muda bajo la lluvia: Don Hernán: "Mijo, la cancha amaneció muda." / Matías: "Mauro dijo que eso es un equipo. Yo escogí a uno solo." Matías arregla el error con Carolina: "Samuel se va, pero la ladera no se queda sola. Que los sábados la cantera juegue aquí, con todos." / "Los sábados, en la ladera. Trato hecho." Abuela en primera fila: "Así sí, mijo. Así se juega con alegría."
Decisión final: ¿CUÁL ES EL SUEÑO DE MATÍAS? A) jugar en el Real Andino  B) ser el profe de la ladera (semilla de temporada 2; Nicolás decide si se abre).
Hilos tras el cap 25: niño escogido (Samuel): CERRADO. Escuelita apagada: CERRADO (sábados con la cantera). Mauro/"eso es un equipo": CERRADO. Abuela y silla: CERRADO. Hilo nuevo y abierto solo si hay temporada 2: el sueño de Matías (cancha profesional vs. ladera). Rama B del cap 24 (el niño alegre): queda sin contar; los sábados lo recuperan.
Nota técnica: entorno nuevo; sherpa-onnx 1.12.40, pyworld y tinysoundfont --no-deps por pip; Kokoro de GitHub releases (tts-models) en /home/claude/tts_models; HyperFrames con npx skills add heygen-com/hyperframes en /home/claude/hf_try; render ~3 min. Voz nueva "K" (Samuel) en tts_cap25.py y gen.py. Con "grep -m" sobre la salida del render se corta el render: redirigir a un log.
Programado vie 25-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.


## Cap 26 (TEMPORADA 2, cap 1; ganó B del cap 25: ser el profe de la ladera) — 26 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la B para abrir la temporada 2 con un conflicto nuevo y corto (2 capítulos). Archivo: cap26/cap26_hf.mp4 (copia cap26_v1.mp4), 39,3 s, HyperFrames (tools/*_cap26.py + tools/hyperframes_cap26/gen.py). Gancho: "SERÁ EL PROFE DE LA LADERA / ¿QUIÉN TRAE EL PAPEL?"; en el s 1,3 "¿QUÉ DICE EL PAPEL?".
Matías: "Pelaos, hoy empieza la escuelita de verdad." Niño: "¡Profe, llegó un señor con un papel!" Don Hernán: "Mijo, la alcaldía va a tumbar la cancha." / Matías: "¿La cancha donde crecí? No puede ser." / "El lunes llegan las máquinas." Carolina: "El Real Andino te ofrece una cancha nueva, sintética." / "¿Y los niños de la ladera?" / "Quedaría a una hora de aquí." Abuela: "Mijo, esta cancha me vio crecer a usted. Usted decide."
Decisión: ¿DEFIENDE LA CANCHA O ACEPTA LA NUEVA? A) defiende la cancha (el barrio entero)  B) acepta la cancha nueva del Real Andino.
Hilos tras el cap 26: sueño de Matías (cap 25): resuelto en B (profe). NUEVO hilo único: la cancha de la ladera será demolida el lunes. Resto de hilos de la temporada 1: cerrados.
- Cap 27, bosquejo (CIERRE DE TEMPORADA 2, ritmo corto): A) el barrio entero (niños, Don Hernán, abuela, Samuel y la cantera) planta cara a las máquinas con un partido; la alcaldía cede y la cancha se salva. B) acepta la cancha nueva; la ladera queda lejos, pero Matías la lleva a los niños en bus y deja un mural en la vieja cancha. Después: cerrar la serie.
Programado sáb 26-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.


## Cap 27 (CIERRE DE LA TEMPORADA 2; ganó A del cap 26: defiende la cancha) — 27 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la A porque cierra el único hilo de la temporada 2 con todo el barrio unido. Archivo: cap27/cap27_hf.mp4 (copia cap27_v1.mp4), 40,1 s, HyperFrames (tools/*_cap27.py + tools/hyperframes_cap27/gen.py). Gancho: "DEFIENDE LA CANCHA / ¿LAS PARARÁN LAS MÁQUINAS?"; en el s 1,3 "¿GANARÁ EL BARRIO?".
Matías: "Pelaos, la cancha no se toca. Hoy jugamos por ella." Niño: "¡Profe, ya se ven las máquinas!" Don Hernán: "Mijo, ahí vienen las máquinas." / Matías: "Que nos vean jugar. Un partido por la cancha." / "Todo el barrio está en las gradas." Carolina: "El partido salió por televisión. Todo el país vio la cancha." / "¿Y las máquinas?" / "Se devolvieron. La cancha se queda." Abuela: "Mijo, esta cancha ya es de todos. Póngale nombre."
Decisión: ¿CÓMO SE LLAMARÁ LA CANCHA? A) Cancha Eulalia (la abuela)  B) Cancha de la Alegría.
Hilos tras el cap 27: demolición de la cancha: CERRADO (se salva). Temporada 2: CERRADA. Único detalle pendiente: el nombre de la cancha (decisión de hoy).
- Cap 28, bosquejo (EPÍLOGO FINAL, último capítulo): inauguración de la cancha con el nombre ganador; la abuela corta la cinta, Don Hernán, Carolina, Samuel y Santi (por videollamada) presentes; Matías cierra la serie con "juegue con alegría". Cerrar la serie tras ese capítulo (sin decisión larga, solo mensaje final).
Nota técnica: entorno nuevo; pip sherpa-onnx==1.12.40 pyworld y tinysoundfont --no-deps; Kokoro de GitHub releases a /home/claude/tts_models; ln -s tools /home/claude/matias_tools; HyperFrames con npx skills add heygen-com/hyperframes en /home/claude/hf_try; render -w 2 ~2,5 min.


## Cap 28 (EPÍLOGO FINAL; ganó A del cap 27: Cancha Eulalia) — 28 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la A (Cancha Eulalia) por ser el cierre más emotivo, con la abuela. Archivo: cap28/cap28_hf.mp4 (copia cap28_v1.mp4), 42,3 s, HyperFrames (tools/*_cap28.py + tools/hyperframes_cap28/gen.py). Gancho: "LA CANCHA YA TIENE NOMBRE / ¿ÚLTIMO CAPÍTULO?"; en el s 1,3 "¿LLORARÁ LA ABUELA?".
Matías: "Pelaos, hoy inauguramos la Cancha Eulalia." / Don Hernán: "Que suene el pito. ¡A jugar!" / Santi (videollamada): "El año que viene, socio. Te lo prometo." / Abuela: "Mijo, una cancha con mi nombre. Qué orgullo." / Matías: "Juegue con alegría, abuela. Gracias por todo."
Decisión final: ¿QUIERES UNA TEMPORADA 3? A) que siga la historia  B) así está perfecto (cerrar la serie).
Hilos tras el cap 28: TODOS CERRADOS. Nombre de la cancha: cerrado. Único hilo abierto: temporada 3 (según el voto; semilla: Santi viene el año que viene a jugar a la ladera, torneo anual con el Real Andino).
- Cap 29, bosquejo (solo si gana A): temporada 3, capítulo 1: llega Santi a la ladera; torneo de barrios. Si gana B: serie cerrada; publicar agradecimiento final.
Nota técnica: entorno nuevo; pip sherpa-onnx==1.12.40 pyworld, tinysoundfont --no-deps; Kokoro a /home/claude/tts_models; ln -s tools /home/claude/matias_tools; hyperframes vía npx skills add heygen-com/hyperframes en /home/claude/hf_try (v0.10.80); render -w 2 ~2,7 min.
Programado lun 28-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.


## Cap 29 (TEMPORADA 3, cap 1; ganó A del cap 28: que siga la historia) — 29 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la A para abrir la temporada 3, corta (2 capítulos). Archivo: cap29/cap29_hf.mp4 (copia cap29_v1.mp4), 39,5 s, HyperFrames (tools/*_cap29.py + tools/hyperframes_cap29/gen.py). Gancho: "LLEGÓ SANTI A LA LADERA / ¿QUIÉN ES EL RIVAL?"; en el s 1,3 "¿QUIÉN GANA EL TORNEO?".
Santi: "¡Llegué, socio! Cumplí mi promesa." / Matías: "¡Santi! Bienvenido a la Cancha Eulalia." Don Hernán: "Mijo, empieza el torneo de barrios." / "¿Y quién es el rival más duro?" / "El Real Andino. Y trae una estrella." Carolina: "La estrella del Real Andino es Samuel." / "¿Mi Samuel?" / "Sí. Y el sábado juega contra ustedes." Samuel: "Profe, no sé con quién jugar." / Matías: "Samuel, esta decisión es tuya."
Decisión: ¿CON QUIÉN JUEGA SAMUEL? A) con el Real Andino  B) con la ladera.
Hilos tras el cap 29: Santi llegó: CERRADO (promesa cumplida). NUEVO hilo único: el torneo de barrios y Samuel dividido entre Real Andino y ladera.
- Cap 30, bosquejo (CIERRE DE TEMPORADA 3 y FIN DE SERIE): A) Samuel juega con el Real Andino: final contra la ladera, Matías y Santi lo felicitan; gana el mejor juego y todos abrazan a Samuel. B) Samuel juega con la ladera: junto a Santi ganan el torneo; Carolina acepta que la cantera juegue los sábados en la ladera. Cierre con "juegue con alegría" y agradecimiento final.
Nota técnica: entorno nuevo; pip sherpa-onnx==1.12.40 pyworld, tinysoundfont --no-deps; Kokoro (tts-models) a /home/claude/tts_models; ln -s tools /home/claude/matias_tools; hyperframes con npx skills add heygen-com/hyperframes en /home/claude/hf_try (v0.10.81); render -w 2 ~2 min.


## Promo 29-dic (ángulo a: votación abierta / recordar la decisión actual)
Archivo: promo/promo_2026-12-29.mp4 (14,0 s) + promo/promo_2026-12-29.png. Gancho amarillo "HOY LLEGA SANTI A LA LADERA", botones SÍGUEME y COMENTA A o B. Voz: "¡Hoy a las doce y cuarto llega Santi a la ladera! / Sígueme, que la votación se abre hoy. / Comenta A o B: ¿Samuel juega con el Real Andino o con la ladera?" Programado mar 29-dic 10:30 Bogotá SOLO en IG (reel) y TikTok. Próximo ángulo en la rotación: (b) qué opción ganó y que Matías decidió.


## Cap 30 (CIERRE DE LA TEMPORADA 3; ganó B del cap 29: Samuel juega con la ladera) — 30 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la B porque cierra la temporada con el barrio unido. Archivo: cap30/cap30_hf.mp4 (copia cap30_v1.mp4), 39,9 s, HyperFrames (tools/*_cap30.py + tools/hyperframes_cap30/gen.py). Gancho: "SAMUEL JUEGA CON LA LADERA / ¿GANARÁ LA FINAL?"; en el s 1,3 "¿QUIÉN GANA LA FINAL?".
Samuel: "¡Profe, yo juego con la ladera!" / Matías: "¡Bienvenido al equipo, Samuel!" Don Hernán: "Mijo, empieza la final del torneo." / "Contra el Real Andino. Todo el barrio mira." Santi: "¡Pásala, socio! ¡Samuel está solo!" / Matías: "¡Toma, Samuel! ¡Es tuya!" / Santi: "¡Golazo de Samuel! ¡Ganó la ladera!" Carolina: "Gran final, Matías. Los sábados, la cantera juega en la ladera." / Matías: "Gracias, seño. Juegue con alegría."
Decisión: ¿QUIERES UNA TEMPORADA 4? A) que siga la historia  B) así está perfecto (cerrar la serie).
Hilos tras el cap 30: torneo de barrios: CERRADO (gana la ladera). Samuel dividido: CERRADO. Cantera los sábados en la ladera: CERRADO. Único hilo abierto: temporada 4 (según el voto).
- Cap 31, bosquejo (solo si gana A): temporada 4, capítulo 1, conflicto nuevo y corto (2 capítulos). Si gana B: serie cerrada; publicar agradecimiento final.
Nota técnica: entorno nuevo; pip sherpa-onnx==1.12.40 pyworld, tinysoundfont --no-deps; Kokoro (tts-models) a /home/claude/tts_models; ln -s matias-videos/tools /home/claude/matias_tools; hyperframes con npx skills add heygen-com/hyperframes en /home/claude/hf_try (v0.10.82); render -w 2 ~2 min.
Programado mié 30-dic en Buffer a las 12:15 hora de Bogotá en los tres canales.


## Cap 31 (TEMPORADA 4, cap 1; ganó A del cap 30: que siga la historia) — 31 dic 2026
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la A para abrir la temporada 4, corta (2 capítulos). Archivo: cap31/cap31_hf.mp4 (copia cap31_v1.mp4), 40,7 s, HyperFrames (tools/*_cap31.py + tools/hyperframes_cap31/gen.py). Gancho: "CARTA DESDE CARTAGENA / ¿VAN AL TORNEO?"; en el s 1,3 "¿QUÉ DICE LA CARTA?".
Samuel: "¡Profe, llegó una carta de Cartagena!" / Don Hernán: "Mijo, es el Torneo Nacional de Laderas." / "Mañana a las seis cierran las inscripciones. Y nos falta un jugador." Santi: "Conozco a dos que nos salvan: Tomás, un zurdo goleador, y Valentina, una portera de hierro." (Tomás y Valentina son NUEVOS, aún sin aparecer en pantalla.) Carolina: "El campeón entrena con el Real Andino. No te equivoques." / Matías: "Solo cabe uno."
Decisión: ¿A QUIÉN LLAMA PRIMERO? A) a Tomás, el goleador  B) a Valentina, la portera.
Hilos tras el cap 31: NUEVO hilo único: completar el equipo para el Torneo Nacional de Laderas (inscripción mañana a las 6; el campeón entrena con el Real Andino). Resto de hilos: cerrados.
- Cap 32, bosquejo (CIERRE DE TEMPORADA 4 y FIN DE SERIE): A) Tomás llega, no pasa el balón; Matías le enseña a pasar y la ladera gana en Cartagena con un gol en equipo. B) Valentina llega y ataja todo; la ladera gana en penales. Cierre con "juegue con alegría" y agradecimiento final.
Nota técnica: entorno nuevo; pip sherpa-onnx==1.12.40 pyworld, tinysoundfont --no-deps; Kokoro a /home/claude/tts_models; ln -s matias-videos/tools /home/claude/matias_tools; hyperframes_skeleton + npx hyperframes init hf31; render -w 2 ~1 min. Gancho de 2 líneas: máx. ~22 caracteres por línea a 52 px para que no se corte.
Programado jue 31-dic 12:15 Bogotá en IG (reel) y TikTok. YouTube NO se pudo: Buffer respondió "Automatic publishing to YouTube is not available on the Free plan" (solo modo notificación); hay que subir el short a mano (cap31/cap31_v1.mp4) o cambiar de plan.


## Cap 32 (CIERRE DE LA TEMPORADA 4; ganó B del cap 31: llama primero a Valentina) — 1 ene 2027
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la B (Valentina, la portera) porque da un cierre de temporada con más tensión (penales). Archivo: cap32/cap32_hf.mp4 (copia cap32_v1.mp4), 44,6 s, HyperFrames (tools/*_cap32.py + tools/hyperframes_cap32/gen.py). Gancho: "LA PORTERA DE HIERRO / ¿ATAJARÁ EL PENAL?"; en el s 1,3 "¿QUIÉN GANA LA FINAL?". Voz nueva "V" (Valentina, niña, voz 28 con conversión infantil) y busto valentina_bust en art_cap32.py (camiseta morada, pelo largo).
Valentina: "¡Profe, soy Valentina! ¿Dónde está el arco?" / Matías: "¡Bienvenida, portera! Nos vamos a Cartagena." Don Hernán: "Mijo, ya estamos en Cartagena. Es la final." / "Contra el campeón. Y se define en penales." Santi: "¡Socio, penales! ¡Valentina, atájalo!" / Valentina: "¡Tranquilos! ¡Yo me encargo del arco!" / Santi: "¡Atajó Valentina! ¡Campeones de laderas!" Carolina: "Matías, la ladera ganó el Nacional. Entrenan con el Real Andino." / Matías: "Gracias, seño. Juegue con alegría."
Decisión: ¿QUIERES UNA TEMPORADA 5? A) que siga la historia  B) así está perfecto (cerrar la serie).
Hilos tras el cap 32: Torneo Nacional de Laderas: CERRADO (gana la ladera en penales). Equipo completo / Valentina: CERRADO. Rama A del cap 31 (Tomás, el zurdo goleador): queda sin contar. Único hilo abierto: temporada 5 (según el voto).
- Cap 33, bosquejo (solo si gana A): temporada 5, capítulo 1, conflicto nuevo y corto (2 capítulos); semilla: la ladera entrena con el Real Andino y llega Tomás, el zurdo goleador, como rival o fichaje. Si gana B: serie cerrada; publicar agradecimiento final.
Nota técnica: entorno nuevo; pip sherpa-onnx==1.12.40 pyworld, tinysoundfont --no-deps; Kokoro a /home/claude/tts_models; ln -s matias-videos/tools /home/claude/matias_tools; hyperframes_skeleton en /home/claude/hf32 + npx skills add heygen-com/hyperframes en /home/claude/hf_try (v0.10.85); render -w 2 ~2 min.


## Cap 33 (TEMPORADA 5, cap 1; ganó A del cap 32: que siga la historia) — 2 ene 2027
Votación: sin votos legibles (contar_votos: sin credenciales) y Nicolás no respondió; ELIGIÓ CLAUDE (piloto automático) la A para abrir la temporada 5, corta (2 capítulos). Archivo: cap33/cap33_hf.mp4 (copia cap33_v1.mp4), 40,9 s, HyperFrames (tools/*_cap33.py + tools/hyperframes_cap33/gen.py). Gancho: "TOMÁS NO PASA EL BALÓN / ¿LO ARREGLA MATÍAS?"; en el s 1,3 "¿POR QUÉ NO LA PASA?". Voz nueva "T" (Tomás, niño, sid 53 con conversión infantil) y busto tomas_bust en art_cap33.py (camiseta naranja, pelo castaño).
Tomás: "Soy Tomás, el goleador zurdo. Aquí tiro yo." / Matías: "Mucho gusto, Tomás. Soy Matías." Don Hernán: "Mijo, mañana hay amistoso contra el Real Andino." / "¿Y Tomás juega con nosotros?" / "Sí. Pero nunca pasa el balón." Santi: "¡Socio, Tomás tiró solo otra vez!" / Matías: "¡Tomás, estaba libre! ¡Pásala!" / Santi: "Así perdemos el amistoso, socio." Carolina: "Matías, Tomás no confía en nadie. Tú verás cómo le hablas." / Matías: "Yo lo arreglo, seño."
Decisión: ¿CÓMO LE HABLA MATÍAS A TOMÁS? A) le enseña a pasar  B) lo deja tirar solo.
Hilos tras el cap 33: NUEVO hilo único: Tomás (zurdo goleador del Real Andino/ladera) no pasa el balón; amistoso mañana contra el Real Andino. Resto de hilos: cerrados. La ladera entrena con el Real Andino.
- Cap 34, bosquejo (CIERRE DE TEMPORADA 5 y FIN DE SERIE): A) Matías juega con Tomás en el patio, le enseña a pasar; en el amistoso Tomás le da el pase del gol a Matías y ganan juntos. B) Matías lo deja tirar solo; pierden el primer tiempo, Tomás entiende solo y en el segundo pasa; empatan con abrazo. Cierre con "juegue con alegría" y agradecimiento final.
Nota técnica: entorno nuevo; pip sherpa-onnx==1.12.40 pyworld, tinysoundfont --no-deps; Kokoro a /home/claude/tts_models; ln -s matias-videos/tools /home/claude/matias_tools; hyperframes_skeleton en /home/claude/hf33 + npx skills add heygen-com/hyperframes en /home/claude/hf_try (v0.10.87); render -w 2 ~2,6 min. contar_votos.py solo en la rama auto/contar-votos.
Programado sáb 2-ene 12:15 Bogotá en IG (reel) y TikTok. YouTube NO se pudo: Buffer: "Automatic publishing to YouTube is not available on the Free plan"; subir a mano cap33/cap33_v1.mp4 o cambiar de plan.

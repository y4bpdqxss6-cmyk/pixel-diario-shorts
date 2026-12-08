# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-08** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 48 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 5, 10, 15, 20, 25, 30 y el último; volumen con `volumedetect`; duración y tamaño con `ffprobe`.

Revisados hoy a fondo: los **2 Shorts publicados desde la revisión anterior** (Super Mario Bros. te da clases, 8 dic 10:09; Fortnite iba a ser un juego de zombis, 8 dic 16:03). Los 3 mejores por % visto con .mp4 (Space Invaders 128 %, Pac-Man fantasmas 84 %, Pac-Man 256 82 %) y los 3 peores (Zelda nombre 35 %, Tetris creador 43 %, Doom traición 43 %) se volvieron a mirar en los s 0 y 10: los archivos no cambiaron y siguen como los anotó la revisión del 5–7 dic (resumen abajo).

## Ritmo (medidor)

- **Pasan 17 de 48.** Los **6 últimos Shorts pasan** (Pokémon número 1, Nintendo teléfono, Minecraft dentro, Pokémon color, Fortnite zombis 15 cambios / hueco 4.2 s, Mario clases 12 cambios / hueco 4.5 s).
- Las notas de Fortnite zombis y Mario clases traen la salida del medidor: **los dos fallaron el primer render y pasaron en el segundo** (Mario clases: hueco de 27.7 a 34.8 s en el 1.º; se partió la escena J y se agregó zoom al cierre). La tarea de producción sigue corriendo el medidor como pide la guía.
- Los 15 Shorts del motor nuevo del 29 nov al 5 dic siguen en NO PASA (Herobrine 0 cambios, Doom traición y Mew 1, Pokémon millón de manos hueco 25.5 s).
- Primeros datos de % visto de Shorts que PASAN con el motor nuevo: Nintendo teléfono 71 %, Pokémon número 1 58 % (provisionales, ~1 día de Analytics).

## Lo que ya está bien en los 2 Shorts nuevos

- **Gancho en el cuadro 0:** "MARIO TE DA CLASES" (blanco + amarillo) y "FORTNITE ERA DE ZOMBIS" (blanco + verde ácido), letra enorme, completo y con buen contraste. Franquicia como primera palabra.
- **Etiquetas que suman un dato (Fortnite):** "PRIMER TRÁILER", "2011 → 2017" con "tardó seis años", "≈60 DÍAS" con "dos meses", "26 SEP 2017", "EL ORIGINAL: 2011". Es justo lo que pedía el punto 1 de la revisión anterior.
- **Números iguales a la voz:** 2011, 2017, seis años, dos meses, 1985: todo cuadra (el calendario que se ve en "2016" en el s 10 es la animación que cuenta de 2011 a 2017).
- **Bucle:** Mario termina en el mismo pizarrón 1-1 con "y nunca lo notaste."; Fortnite en el mismo fuerte con manos verdes. Las dos últimas frases repiten la primera.
- **Guion:** Mario clases, 11 frases de 4–12 palabras, sin frases largas; giros "Pero lo raro viene después", "Pero hay bloques justo encima". Pronunciación escrita ("Súper Mario Bros", "Épic Guéims", años en letras).
- **Volumen:** −16.6 / −16.3 dB de media, pico −1.4 dB en los dos; la voz va por encima de la música. 1080×1920, 30 fps, nítidos. La mascota no tapa texto.
- **Sin personajes ni logos reconocibles:** cubo amarillo con cara, bola azul, hongo morado genérico, fuerte de tablas y manos verdes. Bien.

## Problemas encontrados

1. **Gancho casi quieto del s 0 al s 3 (Mario clases).** Los cuadros 0, 1, 2 y 3 son casi iguales: el mismo pizarrón con un zoom suave. El medidor lo da por bueno (se mueve), pero no pasa "algo grande" en los primeros 2 s. Fortnite sí: el fuerte se arma solo y salen las manos. Los 3 Shorts con más % visto arrancan con el juego moviéndose (marcianos, fantasmas, laberinto que se rompe).
2. **Subtítulos que terminan en una palabra que pide más (Mario clases):** "y casi ningún juego trae" (s 5), "lo armaron para" (s 10), "Pero lo raro viene" (s 15). Se lee cortado; el corte bueno era "trae tutorial." / "para enseñarte solo." Es el mismo problema del 7 dic ("a la", "y no").
3. **La etiqueta repite el subtítulo (Mario clases s 20):** "LO ESQUIVAN" + "esquivarlo.". Fortnite ya no lo hace.
4. **Escenas con el centro vacío:** Mario clases s 15, "OJO AQUÍ" con tres signos "!" sobre fondo rojo y nada más; Fortnite s 15, un termómetro solo sobre fondo azul. Pasa en el dato "flojo" del medio del video.
5. **La caja del subtítulo se monta sobre el objeto:** Mario clases, último cuadro, "y nunca lo notaste." tapa el borde del pizarrón; Fortnite s 25, la caja toca el reloj de "≈60 DÍAS".
6. **Ya no aparecen:** textos encimados en transiciones (último: 6 dic) y números distintos a la voz o cifras largas sin redondear (último: 5 dic). Pasan a "mantenlo".

## Guion y voz (leído en las notas)

- Mario clases: ~95 palabras en 34.8 s, el porqué (bloques encima) en el s ~22.6, bucle exacto. Sin palabras difíciles para la voz.
- Fortnite zombis: ~100 palabras en 37 s; la frase I ("Salió en septiembre de 2017, dos meses después del original.") es la más larga (10 palabras + año en letras), la voz la dice de corrido pero se entiende.
- Ninguno de los dos se pudo escuchar desde la sesión (voz sintética); las notas lo dicen.

## Qué tienen los mejores y les falta a los peores

- **Mejores por % visto** (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Pac-Man 256 82 %): un secreto que **se ve en el juego** desde el cuadro 0 (la pantalla de marcianos, el laberinto con los fantasmas, el nivel roto) y un final que regresa a la primera imagen.
- **Peores** (Zelda nombre 35 %, bug con alas 39 %, Tetris creador 43 %, Doom traición 43 %, Los Sims 44 %): anécdota de un nombre o de un creador; en el cuadro 0 hay un símbolo (corona, "$0", etiqueta) y no el juego. Doom traición tiene 1 solo cambio en 39 s.
- Los Shorts nuevos ya tienen el piso de calidad (gancho legible, ritmo, bucle, volumen). Lo que falta: que el gancho muestre el juego moviéndose desde el s 0 y que los subtítulos corten en frases completas.

## Qué mejorar (resumen para la guía)

1. Algo grande cambia en la imagen del gancho antes del s 2 (no solo un zoom suave).
2. Cortar los grupos de subtítulo en signos y nunca terminar en "para", "trae", "viene", "a la", "y no", "de", "que".
3. La etiqueta grande suma un dato, no repite el subtítulo (como en Fortnite).
4. Ninguna escena con el centro o el tercio de abajo vacío.
5. La caja del subtítulo no se monta sobre el objeto principal.

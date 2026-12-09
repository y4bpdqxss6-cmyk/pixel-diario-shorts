# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-09** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 50 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 5, 10, 15, 20, 25, 30 y el último; volumen con `volumedetect`; duración y tamaño con `ffprobe`.

Revisados hoy a fondo: los **2 Shorts publicados desde la revisión anterior** (Pac-Man prohíbe a los fantasmas subir aquí, 9 dic 10:09; Pokémon Go sumó 144 mil millones de pasos, 9 dic 16:03). Los 3 mejores por % visto con .mp4 (Space Invaders 128 %, Pac-Man fantasmas 84 %, Pac-Man 256 82 %) y los 3 peores (Zelda nombre 35 %, Doom traición 43 %, Tetris creador 43 %) se volvieron a mirar en los s 0, 5 y 10: los archivos no cambiaron y siguen como se anotó antes (resumen abajo).

## Ritmo (medidor)

- **Pasan 19 de 50.** Los **8 últimos Shorts pasan** (Pokémon número 1, Nintendo teléfono, Minecraft dentro 14 cambios, Pokémon color 13, Fortnite zombis 15, Mario clases 12, Pokémon Go pasos 13 / hueco 5.2 s, Pac-Man cruces 9 / hueco 5.0 s).
- Notas: **Pac-Man cruces pasó al 1.er render**; Pokémon Go pasos al 2.º (el 1.º tenía el gancho en una sola toma, hueco 0–6.2 s; se partió en 2). La tarea de producción sigue corriendo el medidor.
- **Lo que dicen los números del ritmo:** los 4 Shorts del motor nuevo que PASAN y ya tienen % visto (Pokémon número 1 59 %, Nintendo teléfono 70 %, Pokémon color 58 %, Minecraft dentro 45 %) promedian 58 %, contra 56 % de los 13 del mismo motor que NO PASAN. Pasar el medidor es el piso, pero solo no sube el % visto: lo que lo sube es el tema y que el secreto se vea.

## Lo que ya está bien en los 2 Shorts nuevos

- **Gancho en el cuadro 0:** "PAC-MAN: AQUÍ NO SUBEN" (blanco + rojo) y "POKÉMON GO: 144 MIL MILLONES" (blanco + lima), letra enorme, completo, buen contraste, franquicia como primera palabra.
- **Algo grande cambia antes del s 2 (punto 4 de ayer, cumplido):** en Pac-Man el laberinto se dibuja solo y caen las 4 señales rojas (s 0 → s 1); en Pokémon Go el contador gira de números al azar a 144,000,000,000.
- **El juego se ve desde el cuadro 0** en Pac-Man (laberinto con fantasmas y prohibiciones), como en los 3 Shorts con más % visto.
- **Etiquetas que suman un dato:** Pac-Man "HACE 46 AÑOS" + 1980, "¿POR AQUÍ?", "TÚ SUBES. ÉL NO.", "VENTAJA PARA TI", "MODO SUSTO"; Pokémon Go "3 MESES DE DATOS", "CADA DÍA, 30 DÍAS", "SOLO JUGANDO", "EN SOLO UN MES".
- **Bucle:** Pac-Man termina en el mismo laberinto con las señales rojas; Pokémon Go en el mismo contador de 144,000,000,000 con las zapatillas.
- **Volumen:** −16.5 / −16.6 dB de media, pico −1.4 / −1.3 dB; 1080×1920, 30 fps, nítidos. La mascota no tapa texto.
- **Sin personajes ni logos reconocibles:** fantasmas genéricos, cubo amarillo con cara, zapatillas y pesas genéricas. Bien.

## Problemas encontrados

1. **Volvieron los textos encimados en las transiciones (no se veían desde el 6 dic).** Pokémon Go s 30: la etiqueta "SOLO QUERÍAN JUGAR" sale encima de la anterior "LO CALCULARON", que todavía se ve detrás, y las zapatillas se montan sobre el celular y el calendario. Pac-Man s 15: el laberinto de la escena anterior queda transparente encima de la nueva y la etiqueta "LO DEMÁS SÍ SE PUEDE" se ve apagada. Es el fundido largo entre escenas: la escena vieja tiene que salir antes de que entre el texto nuevo.
2. **Subtítulos cortados a media idea (Pokémon Go, tercer día seguido con este problema):** "de Microsoft quisieron" (s 10), "deportivas de más de 30 mil" (s 15, sin decir de qué), "caminaban casi 1,500" (s 20, sin "pasos"), "Nadie salió" (s 30). Pac-Man casi no lo tiene ("derecha," y "El fantasma ve el pasillo" se entienden).
3. **El gancho se queda quieto después del s 2 (Pokémon Go):** del s 2 al s 5 es la misma imagen (contador ya parado y las dos zapatillas). El medidor lo da por bueno, pero la vista no cambia en 3 s justo cuando más gente se va.
4. **Centro vacío (Pokémon Go s 10):** una pizarra en blanco con una línea gris, sin datos, mientras la voz dice "de Microsoft quisieron…". Igual que Mario clases s 15 ayer: el dato "puente" del medio queda sin imagen.
5. **La caja del subtítulo sobre el objeto (Pac-Man s 15):** "El fantasma ve el pasillo" cae encima del laberinto.
6. **La etiqueta repite el subtítulo en el cierre (Pac-Man):** "AQUÍ NO SUBEN" + "no pueden subir.". En el bucle se acepta repetir el texto del gancho, pero el subtítulo podría llevar el remate ("y nunca lo notaste").

## Guion y voz (leído en las notas)

- Pac-Man cruces: ~85 palabras en 35.2 s, 2 pausas; el cómo se aprovecha llega en el s ~21–25. Frases cortas; sin palabras difíciles.
- Pokémon Go pasos: ~85 palabras en 37.3 s; frases con cifras largas ("144 mil millones", "más de 30 mil", "1,500"), que la voz sintética dice bien pero son las que quedan partidas en el subtítulo. Se recortó de 40.4 s a 37 s quitando relleno: bien.
- Ninguno se pudo escuchar desde la sesión (voz sintética); las notas lo dicen.

## Qué tienen los mejores y les falta a los peores

- **Mejores por % visto** (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Pac-Man 256 82 %): un secreto que **se ve en el juego** desde el cuadro 0 (marcianos que aceleran, fantasmas en el laberinto, el nivel roto) y un final que regresa a la primera imagen. Space Invaders y fantasmas tienen volumen más bajo (−22 dB) y letra chica: no es el pulido lo que los hace buenos, es el secreto.
- **Peores** (Zelda nombre 35 %, bug con alas 39 %, Doom traición 43 %, Tetris creador 43 %, Los Sims 44 %): anécdota de un nombre o un creador; en el cuadro 0 hay un símbolo (corona, "$0", etiqueta), no el juego. Doom traición tiene 1 solo cambio en 39 s. Minecraft dentro (45 %, provisional) entra cerca de los peores aunque pasa el medidor: es una construcción de jugadores, no un secreto del juego.
- Los Shorts nuevos ya tienen el piso (gancho legible, cambio antes del s 2, ritmo, bucle, volumen). Lo que falta: transiciones limpias, subtítulos en frases completas y que la imagen siga cambiando del s 2 al 5.

## Qué mejorar (resumen para la guía)

1. Transiciones limpias: la escena anterior sale del todo antes de que aparezca la etiqueta o el objeto nuevo (nada transparente encima).
2. Cortar los grupos de subtítulo en signos y nunca terminar en un verbo que pide más, en "de"/"para"/"que" ni en un número sin su palabra ("30 mil personas", "1,500 pasos").
3. Del s 2 al s 5 la imagen del gancho sigue cambiando (entra un objeto nuevo, cambia el plano).
4. Ninguna escena con el centro vacío, sobre todo en el dato "puente" del medio.
5. La caja del subtítulo no se monta sobre el objeto principal.
6. La etiqueta grande suma un dato, no repite el subtítulo.

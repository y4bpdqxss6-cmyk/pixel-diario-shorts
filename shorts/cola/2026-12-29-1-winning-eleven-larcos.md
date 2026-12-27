**Movido del 27 al martes 29 dic, #1 (Dany, 27 dic): el 27 en la mañana sale el pedido del suscriptor (Payback 3) y el lunes 28 es día de serie de 2 partes (regla 12). La tarea de la noche del 27 escribe la serie del 28 como siempre; la del 28 escribe solo el #2 del 29.** El guion va tal cual (ya cumple E2 y E4; E1 se quitó).

# Guion en cola — 2026-12-29 #1: Winning Eleven tenía un Roberto LARCOS ⚽

**Título:** Winning Eleven tenía un Roberto LARCOS ⚽ (41 caracteres)
Truco: el juego no tenía permiso de usar los nombres reales de los futbolistas famosos, así que les cambiaba un par de letras (y a una selección entera le puso números), y aun así todos sabían quién era quién.
Enfoque: un detalle que todos vieron en la pantalla de alineación (el nombre "mal escrito") explicado por algo del mundo real: las licencias.
Categoría: Conexión con el mundo real
Fórmula de gancho: **secreto de diseño** (regla 6 de mis propios videos: el detalle está ahí por una razón que nadie te dijo).
Prueba corta: terminó el 26 dic (decisión pendiente de Dany; el analista propone 25-30 s): este guion dura ~28 s, válido en los dos casos. Prueba qué pasa si: no (va en el #2). Prueba GTA VI: no.
Experimento E1: **se quitó el 26 dic (analista): NO pongas el chip del último 1.5 s ni la pregunta al final de la descripción; el comentario fijado con la pregunta sí va.** Antes decía: sí — "¿Jugaste Winning Eleven en tu PlayStation 2?" (última línea de la descripción) y chip "¿LO JUGASTE?" en el último 1.5 s. Comentario fijado = la misma pregunta.
Experimento E2: sí — última frase abierta: "Por eso, en la cancha de tu infancia," → (bucle) "Winning Eleven tenía a Roberto Larcos, y no es error de dedo."
Experimento E4: sí (25–30 s; este guion ya cumple).
Experimento E3: **sí — Winning Eleven / Pro Evolution Soccer (PlayStation 2)**, de la lista.
Técnica: **normal** (PlayStation 2, 2002 en adelante).
Render 3D: no (ninguna toma lista de fútbol; estilo sería realista). 2D.

**Primera línea (0-3 s, 11 palabras):** "Winning Eleven tenía a Roberto Larcos, y no es error de dedo."
Voz (pronunciación): "Uíning Ileven tenía a Roberto Larcos, y no es error de dedo."
**Texto en pantalla del gancho:** SE LLAMABA LARCOS (resalta "LARCOS"). 3 palabras.

## Guion con marcas de tiempo
78 palabras, ~28 s (voz es-419). 10 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Winning Eleven tenía a Roberto Larcos, y no es error de dedo." | Cuadro 0 = lo más fuerte: una tarjeta de jugador inventada, grande (60 % del ancho), estilo menú de alineación de los 2000 (marco plateado, fondo azul oscuro): un futbolista genérico (`persona("civil", col=...)` con playera lisa sin escudo, número 6) y debajo el nombre "R. LARCOS" con las letras "L" y "C" brillando en amarillo. Pasto con líneas detrás (`escenario` con cancha a mano: rectángulos verdes). La tarjeta ya gira un poco desde el cuadro 1. |
| 3-8 s | "Mira la lista: el mismo lateral, el mismo cañonazo… otro nombre." | LA MISMA tarjeta, mismo tamaño: las dos letras brillantes se levantan y cambian de lugar (C ↔ L) dos veces, como si alguien las acomodara; al lado entra un balón que sale disparado de la pierna del jugador (`cae`/`arco`). Chip "DEFENSA · 6". |
| 8-13 s | "Y no era el único: a una selección entera le pusieron números." | Lista de alineación (11 filas) donde cada nombre es un número de 3 cifras que va apareciendo fila por fila (001, 002…). Chip "11 JUGADORES". |
| 13-19 s | "Pero tú, en tu PlayStation 2, sabías perfecto quién era quién." | `escenario(F, t, "sala")` + `tele(...)` con la tarjeta dentro + `sillon(quien=[dos civil jugando con control])`; los dos festejan un gol (gesto festeja). Glitch (primera aparición, mínimo 3.5 s, "¡Era él!", duda → feliz). Sin año ni consola en letrero. |
| 19-25 s | "El problema: el juego no tenía permiso para usar los nombres reales." | Revelación (el porqué después del s 20): `carpeta(texto="LICENCIA")` que se abre y está vacía; un sello rojo "SIN PERMISO" cae encima (`hunde`). `camara(desde=2.2, hasta=1.0)` desde el sello. Glitch (segunda aparición, "Ahhh", sorpresa → feliz). |
| 25-28 s | "Así que cambiaron dos letras, y listo." | Vuelve la tarjeta: la L y la C dan un salto y quedan; destello. |
| 28-30 s | "Por eso, en la cancha de tu infancia," | Vuelve el cuadro 0 exacto (misma tarjeta, mismo encuadre), sin silencio al final; chip "¿LO JUGASTE?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Por eso, en la cancha de tu infancia," → "Winning Eleven tenía a Roberto Larcos, y no es error de dedo."
**Comentario fijado:** "¿Jugaste Winning Eleven en tu PlayStation 2?"
**Video relacionado (para el aviso):** el Short más visto de los últimos 30 días (hoy: "Mario esconde una canción si no juegas 🎵", https://youtube.com/shorts/MZY5lFQQFAY); no hay otro de fútbol en el canal.

Base: futbolista (Roberto Carlos) → persona("civil") con playera lisa de un color propio y número 6 (nunca el uniforme blanco, el número ni la cara del jugador real; nada de escudos ni marcas) · jugadores en la sala → persona("civil") · consola → `tele()` con la tarjeta, sin consola de marca.

## Checklist
- [x] "Winning Eleven" abre la frase; un solo dato (nombres cambiados por falta de licencia).
- [x] s 3-8: la misma tarjeta, le pasa algo nuevo (las letras se cambian de lugar) desde el s 3. Sin año ni consola en letrero.
- [x] s 8-16: dentro del juego (alineación) y la sala jugando (recuerdo, regla 22).
- [x] El porqué (licencia) llega en el s ~20.
- [x] Truco distinto a todos: Donkey Kong/Popeye (22 nov) es "no consiguieron la licencia y crearon personajes nuevos"; aquí el jugador real sigue ahí con el nombre cambiado y todos lo reconocen. Ningún Short de fútbol ni de nombres cambiados.
- [x] Categoría Conexión con el mundo real: distinta a la del Short anterior (Street Fighter II, Comparaciones). La última de esta categoría no está en los últimos 7 días. No es "el juego te ayuda o te engaña".
- [x] E3 (PS2 / Winning Eleven) y regla 22.

## Descripción
El nombre "mal escrito" que todos vimos en la alineación tenía una razón. Fuente: WhatCulture y Planet Football.
¿Jugaste Winning Eleven en tu PlayStation 2?
#WinningEleven #PES #Videojuegos #Curiosidades #Shorts

**Etiquetas:** winning eleven, pro evolution soccer, roberto larcos, pes 2, winning eleven ps2, nombres falsos pes, juegos de futbol, curiosidades gamer, datos curiosos videojuegos, playstation 2

## Fuentes (2 por dato, revisadas el 26 dic 2026)
- "Roberto Larcos" = Roberto Carlos con dos letras cambiadas; PES inventaba nombres por falta de licencias: WhatCulture, "PES: 15 Most Legendary Fake Player Names" ("licencing issues") https://whatculture.com/gaming/pes-15-most-legendary-fake-player-names · Planet Football, "An ode to R. Larcos, the best Pro Evo player who only sort of existed" (jugadores sin licencia con otros nombres, primeros años de PES) https://www.planetfootball.com/nostalgia/an-ode-to-r-larcos-the-best-pro-evo-player-who-only-sort-of-existed
- A una selección entera le pusieron números: Sports Illustrated ("PES 2 didn't have the license for any of the Dutch side, so they were all given numbers") https://www.si.com/soccer/2019/07/21/8-worst-player-names-unlicensed-football-video-games · Planet Football ("Oranges005", internacional holandés).
- No se dice qué juego tenía las licencias (una sola fuente): solo "no tenía permiso".

## Inspiración
- Regla 7 de outliers (un nombre famoso de fuera del juego en el título: "La REFERENCIA a LEO MESSI en GTA 6") y regla 6 (una palabra en MAYÚSCULAS + emoji). Outliers de hoy: los mapas "Which Country Makes the Best Video Games?" (~3.3-13.5×, 5 outliers): conectar el juego con algo del mundo real. Experimento E3 y regla 22 (recuerdo de PS2).

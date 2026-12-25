# Guion en cola — 2026-12-25 #2: Resident Evil: ¿Qué pasa si abres una puerta? 🚪

**Título:** Resident Evil: ¿Qué pasa si abres una puerta? 🚪 (47 caracteres; regla 21: "¿Qué pasa si…?", máximo 60)
Truco: la puerta que se abre despacio entre un cuarto y otro es la pantalla de carga disfrazada, y la hicieron así para que esos segundos den miedo.
Enfoque: cómo está hecho algo que ves en cada cuarto (la animación de la puerta) y qué hace la consola mientras tanto.
Categoría: Secretos de desarrollo
Fórmula de gancho: **secreto de diseño** (regla 6 de mis propios videos; algo que el jugador vio cien veces).
Prueba corta: no (25 dic es impar: 30-40 s, 85-100 palabras).
Prueba GTA VI: no (el de GTA VI es el #1 de hoy).
Prueba qué pasa si: sí (regla 21).
Experimento E1: sí — "¿Lo jugaste en tu PlayStation?" (última línea de la descripción) y chip "¿LO JUGASTE?" en el último 1.5 s. Comentario fijado = la misma pregunta.
Experimento E2: sí — última frase abierta: "Por eso, cada vez que" → (bucle) "Resident Evil te hace mirar cada puerta, y era un truco."
Experimento E3: **sí — Resident Evil (1996, PlayStation)**: clásico de PS1 de los 90 de la lista; sin sangre ni golpes (el zombi solo se asoma).
Render 3D: no hay toma lista que encaje (las generales son portal, pato y cubitos). Si la tarea de 3D prepara `2026-12-25-2-resident-evil-puerta*` en estilo **realista** (puerta de madera en un pasillo oscuro que se abre sola, regla 20), úsala en el gancho; si no, 2D.
Técnica: **polígonos** (PS1: `motor.POLIGONOS["on"] = True`, `escenario()` en todas las escenas, figuras `tam` ≥ 450).
Motor (director de arte, 25 dic): ya no hace falta dibujar la puerta a mano: `puerta()` (se abre en perspectiva, manija, luz, polvo y `detras=` para la silueta con `silueta()`), `escenario("pasillo")` para el pasillo de puertas, `consola_disco()` para la consola con disco que gira, `persona("superviviente")` con linterna + `oscuridad()`, y sfx `rechina`, `pasos`, `lee_disco`. Ver regla 7 de "Estilo de ilustración" en la guía.

**Primera línea (0-3 s, 11 palabras):** "Resident Evil te hace mirar cada puerta, y era un truco."
Para la voz: "Résident Ívil".

**Texto en pantalla del gancho:** LA PUERTA ESCONDE ALGO (resalta "PUERTA"). 4 palabras.

## Guion con marcas de tiempo
Unas 92 palabras, ~35 s (voz es-419). 11 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Resident Evil te hace mirar cada puerta, y era un truco." | Cuadro 0 = lo más fuerte: una puerta de madera ENORME (80 % del ancho, dibujada a mano con contorno y degradado) en fondo negro, ya abriéndose un poco con luz que se cuela por la rendija; polvo flotando. `escenario("castillo")` muy oscuro. |
| 3-8 s | "Tú solo apretaste un botón. Pero la puerta se abre… sola, lenta, en la oscuridad." | La MISMA puerta, mismo tamaño, sigue abriéndose a saltos (rechina: sfx `caja`); un `boton` grande que se aprieta en una esquina (x > 600) y la manija gira. Chip "1 BOTÓN". Sin año, creador ni consola. |
| 8-12 s | "Escuchas la manija, tus pasos, y del otro lado puede haber cualquier cosa." | Zoom fuerte a la rendija: del otro lado, una sombra: `persona("zombi", gesto="zombi")` en silueta oscura que se asoma y se esconde. Chip "¿QUÉ HAY?". |
| 12-16 s | "Y así en cada cuarto. Una puerta, otra puerta, otra más." | Pasillo con 3 puertas iguales que se abren una tras otra (cortes rápidos cada 1.3 s), cada una en otro color de luz. |
| 16-20 s | "Pero mientras miras la puerta, la consola está haciendo otra cosa." | Corte a `consola(F, …, col="gris")` genérica sin marca con un disco girando dentro (dibujo genérico); la puerta pequeña en la tele de al lado (`tele()` en `escenario("sala")`). Glitch (primera aparición, mínimo 3.5 s, "¿Qué hace?", duda → sorpresa). |
| 20-26 s | "Está leyendo el disco, cargando el cuarto que sigue. La puerta era la pantalla de carga." | Revelación con `camara()` desde la puerta hacia afuera: la puerta se aleja y alrededor aparece una `barra(texto="CUARTO 2")` que se llena justo cuando la puerta termina de abrirse (no escribir "CARGANDO" ni "PANTALLA DE CARGA": repiten la voz). Sin chip. |
| 26-32 s | "Y la hicieron así a propósito: en vez de un letrero aburrido, unos segundos de miedo." | La misma puerta otra vez, ahora con el letrero gris genérico "CARGANDO…" que se rompe en bloques (`desarma`) y la puerta queda; un `persona("soldado")` adulto (equipo genérico, sin el uniforme del juego) se acerca despacio con linterna. Glitch feliz (segunda aparición, mínimo 3.5 s, "¡Genial!"). |
| 32-35 s | "Por eso, cada vez que" | Vuelve el cuadro 0 exacto (la puerta enorme abriéndose con la rendija de luz), sin silencio al final; chip "¿LO JUGASTE?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Por eso, cada vez que" → "Resident Evil te hace mirar cada puerta, y era un truco."
**Comentario fijado:** "¿Lo jugaste en tu PlayStation?"
**Video relacionado (para el aviso):** el Short del canal con más vistas de Resident Evil o de terror clásico; si no hay uno reciente, el más visto de los últimos 30 días (hoy: "Mario esconde una canción si no juegas 🎵").

Base: zombi → `persona("zombi")` genérico (piel lila, vendas; nunca un enemigo concreto del juego) · protagonista → `persona("soldado")` adulto con linterna, sin el uniforme ni el emblema del juego · puerta → puerta de madera real · consola → `consola()` gris genérica sin marca · tele → `tele()` de bulbo. Sin logos ni letras del juego.

## Checklist
- [x] "Resident Evil" abre la frase; un solo dato (la puerta es la carga disfrazada).
- [x] s 3-8: la misma puerta, mismo tamaño, le pasa algo nuevo (se abre a saltos, gira la manija). Sin año, creador ni consola.
- [x] s 8-16: dentro del juego (la rendija, el pasillo de puertas); la consola sale hasta el s 16.
- [x] El porqué (cargando el cuarto que sigue) llega después del s 20.
- [x] Truco distinto a todos (ningún Short anterior trata de pantallas de carga; Mario 64 es el más cercano en "lo que no ves", pero es otro truco).
- [x] Categoría Secretos de desarrollo: distinta al #1 (Récords y números). Hay otro Secretos de desarrollo el 24 dic (misión), pero no seguido y con otro enfoque. No es "el juego te ayuda o te engaña".
- [x] E3 (clásico de PS1 de los 90). Regla 22 (público adulto que lo jugó de niño).

## Descripción
Esa puerta que se abría tan despacio no estaba ahí solo para asustarte. Fuente: Kotaku, Push Square y la historia del juego en GamesRadar.
¿Lo jugaste en tu PlayStation?
#ResidentEvil #PlayStation #Videojuegos #Curiosidades #Shorts

**Etiquetas:** resident evil, resident evil 1, resident evil puertas, resident evil ps1, playstation 1, pantalla de carga, juegos de los 90, survival horror, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 24 dic 2026)
- La animación de la puerta es la carga del cuarto siguiente: Kotaku ("slowly waiting for the next area to load" es parte de la experiencia del original) https://kotaku.com/resident-evil-modders-have-removed-the-games-doors-1681786342 · Push Square, reseña de Resident Evil Director's Cut (PS1) ("load times, which pop-up whenever you open a door") https://www.pushsquare.com/reviews/ps1/resident-evil-directors-cut · Dread Central ("really just fancy loading screens") https://www.dreadcentral.com/editorials/481530/pathways-to-ruin-the-masterful-design-of-resident-evils-doors/
- Hechas para dar miedo (sobria, fondo negro, el sonido de la manija): GamesRadar, la historia de Resident Evil con Shinji Mikami ("deliberately restrained… extremely effective in boosting both the player's fear and anticipation") https://www.gamesradar.com/making-of-resident-evil-shinji-mikami-interview · Dread Central ("impose these long, tense moments of dread").
- Descartado: "inspiradas en Sweet Home" (solo GamesRadar; va bien para otro Short); cuánto dura exactamente cada puerta (sin fuente: no se dice ni se pone en pantalla); que los mods quitaran las puertas por completo (Kotaku dice que solo las acortan).

## Inspiración
- Outlier de hoy: "What Happens If You Crouch in a Pool in GTA 6?" (GTA Verse, ~88×) y "¿Qué pasa si borras a Monika antes de empezar?" (Yandefiles, ~4.6×): "¿qué pasa si…?" con una acción que el jugador hizo mil veces. Regla 10 de outliers (explicar cómo funciona lo que el jugador ve) y Experimento E3.

# Guion en cola — 2026-12-25 #1: GTA VI ganó en 1 día más que cualquier PELÍCULA 🎬

**Título:** GTA VI ganó en 1 día más que cualquier PELÍCULA 🎬 (47 caracteres; afirmación, una palabra en mayúsculas)
Truco: un juego juntó en 24 horas más dinero que la película más taquillera de la historia en toda su vida en cines.
Enfoque: un número que no cuadra: lo que ganó un juego en un solo día contra lo que ganó la película más taquillera en meses de cine.
Categoría: Récords y números
Fórmula de gancho: **número que no cuadra** (con la comparación de tiempo imposible: 1 día contra meses).
Prueba corta: no (25 dic es impar: 30-40 s, 85-100 palabras).
Prueba GTA VI: sí (regla 19: el Short de la mañana del viernes 25 es de GTA VI; último día de la semana).
Prueba qué pasa si: no (va en el #2 de hoy, Resident Evil).
Experimento E1: sí — "¿Compraste el GTA de tu PS2 el primer día?" (última línea de la descripción) y chip "¿EL PRIMER DÍA?" en el último 1.5 s. Comentario fijado = la misma pregunta.
Experimento E2: sí — última frase abierta: "Y todo eso, mientras tú dormías," → (bucle) "GTA VI ganó en un solo día más que cualquier película en toda su vida."
Experimento E3: no (es el de GTA VI; el clásico va en la noche).
Render 3D: no hay toma lista que muestre esto (solo hay tomas de otros guiones); si la tarea de 3D prepara `2026-12-25-1-gta-vi-mas-que-una-pelicula*` (estilo realista: caja registradora/contador de dinero, sala de cine vacía), úsala; si no, 2D.
Técnica: normal (juego de 2026). Al menos 1 de cada 3 tomas de día (`ciudad_dia`, `playa_dia`).

**Primera línea (0-3 s, 14 palabras):** "GTA VI ganó en un solo día más que cualquier película en toda su vida."
Para la voz: "Ge Te A seis", "Rakstar", números con letra.

**Texto en pantalla del gancho:** 1 DÍA > CUALQUIER PELÍCULA (resalta "1 DÍA"). 4 palabras.

## Guion con marcas de tiempo
Unas 92 palabras, ~34 s (voz es-419). 11 tomas. Chips: ninguno repite la voz.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "GTA VI ganó en un solo día más que cualquier película en toda su vida." | Cuadro 0 = lo más fuerte: una `balanza()` enorme; en un plato, un `cartucho()`/caja de juego genérica sin marca con un `calendario()` que dice 1; en el otro, un rollo de película genérico con un montón de hojas de calendario. El plato del juego baja de golpe (`resorte`). Billetes (`billetes()`) cayendo desde el cuadro 1. |
| 3-8 s | "Y no hablo de su primer fin de semana. Hablo de veinticuatro horas." | La MISMA balanza, mismo tamaño; al lado del juego, un `cronometro()` que corre rapidísimo de 0 a 24 h y la balanza se hunde un poco más con cada vuelta. Chip "24 H". Sin año ni fuente. |
| 8-12 s | "Un contador empieza con las preventas..." | Zoom de golpe a un contador de números grandes (dibujado a mano con el acabado del canal) que gira: 0 → 1,000 MILLONES. `escenario("ciudad_dia")`. |
| 12-16 s | "y antes de que acabe el día, marca tres mil setecientos noventa millones de dólares." | El contador llega a 3,790 MILLONES y se traba; `billetes()` llenan la pantalla hasta y 1150. Chip "US$". Glitch (primera aparición, mínimo 3.5 s, "¿Tanto?", duda → sorpresa). |
| 16-20 s | "Pero aquí viene lo raro." | Corte a una sala de cine genérica (butacas rojas sin marca, pantalla blanca) que se va vaciando. |
| 20-26 s | "La película que más ha ganado en la historia estuvo meses en cines... y no llegó a tres mil millones." | Revelación con `camara()`: se abre desde un `calendario()` que arranca hojas mes a mes junto a la pantalla del cine; una `barra()` que sube despacio y se queda antes de la marca "3,000". Al lado, la barra del juego que la rebasa en un salto. Chip "MESES VS 1 DÍA". |
| 26-31 s | "Un juego cuesta lo que varias entradas al cine, y millones lo compraron el mismo día." | Fila de `persona("civil")` en 3 colores con cajas de juego genéricas en las manos; una `tienda` (escenario "tienda") de día. Glitch feliz (segunda aparición, mínimo 3.5 s, "¡Todos!"). |
| 31-34 s | "Y todo eso, mientras tú dormías," | Vuelve el cuadro 0 exacto (la balanza con el plato del juego abajo, billetes cayendo), sin silencio al final; chip "¿EL PRIMER DÍA?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Y todo eso, mientras tú dormías," → "GTA VI ganó en un solo día más que cualquier película en toda su vida."
**Comentario fijado:** "¿Compraste el GTA de tu PS2 el primer día?"
**Video relacionado (para el aviso):** el Short del canal con más vistas de GTA VI (hoy: "GTA VI: ¿Qué pasa si nadie te ve? 👀", 1,465 vistas; revisa al publicar).

Base: compradores → `persona("civil")` en 3 colores · juego → caja/cartucho genérico sin marca ni logo · película → rollo de película genérico · cine → sala genérica sin marca. Ningún personaje, logo ni portada del juego ni de una película (no se nombra ni se dibuja ninguna película concreta).

## Checklist
- [x] "GTA VI" abre la frase; un solo dato (1 día > la película más taquillera en toda su vida).
- [x] s 3-8: la misma balanza, le pasa algo nuevo (el cronómetro corre y se hunde). Sin año, creador ni fuente.
- [x] s 8-16: dentro del "juego" (contador que avanza y no termina); la referencia externa (el cine) va después del s 16.
- [x] El porqué (cuesta como varias entradas y millones lo compran el mismo día) llega después del s 20.
- [x] Truco distinto a todos (ningún Short anterior trata de ventas o dinero recaudado; Pokémon Go pasos y Tetris vueltas son récords de juego, no de dinero).
- [x] Categoría Récords y números: distinta al anterior (misión, Secretos de desarrollo) y al siguiente (#2). No es "el juego te ayuda o te engaña".

## Descripción
Ni la película más taquillera de la historia llegó a esto en toda su vida en cines. Fuente: Take-Two/Rockstar (vía Variety y Game Informer).
¿Compraste el GTA de tu PS2 el primer día?
#GTA6 #GTAVI #Videojuegos #Curiosidades #Shorts

**Etiquetas:** gta 6, gta vi, gta 6 ventas, gta 6 record, gta 6 primer dia, gta 6 millones, gta 6 vs peliculas, rockstar, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 24 dic 2026)
- US$3,790 millones en preventas y primer día; récord de entretenimiento en cualquier medio: Variety (Take-Two: "a new record for entertainment across any medium") https://au.variety.com/2026/more/news/gta-6-sales-billions-first-day-42778/ · Game Informer (20 nov 2026) https://gameinformer.com/2026/11/20/grand-theft-auto-6-shatters-records-making-379-billion-in-24-hours-as-the-biggest · CNN en Español https://keyt.com/latino/cnn-spanish/2026/11/20/con-us-3-000-millones-en-ventas-en-un-dia-gta-6-es-uno-de-los-mayores-lanzamientos-de-entretenimiento-de-la-historia/
- Más que la película más taquillera en toda su vida (ninguna llega a 3,000 millones): Variety ("has already out-grossed the highest grossing movie of all time") · Game Informer ("more than any movie's total box office… still short of $3 billion").
- "Millones lo compraron el mismo día": Game Informer (32.5 millones de copias antes del lanzamiento) · TweakTown https://www.tweaktown.com/news/114806/gta-6-makes-3-79-billion-with-32-5-million-copies-sold/index.html . No se dice la cifra exacta de copias en voz (Variety dice que Take-Two no la confirmó).
- Cuidado: no decir "en 24 horas exactas" en pantalla con decimales; "en un solo día" incluye preventas (así lo reportan las fuentes). No nombrar la película (Variety dice Endgame y en otras listas es Avatar).

## Inspiración
- Outliers de hoy: "POLICÍAS EN GTA 5 VS POLICÍAS EN GTA 6" (Alex Crashers, ~3×) y la regla 12 de outliers (lado a lado); regla 2 (palabra extrema o contradicción: "un día" contra "toda su vida").

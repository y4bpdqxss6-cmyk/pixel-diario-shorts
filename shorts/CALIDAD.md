# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-18** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 69 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros de Ms. Pac-Man y Tetris (18 dic) en los s 0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 20, 22, 25 y el último, más otros 8 cada uno; de Mario canción y Sonic Santa, su caída más fuerte (s 4–8), el tramo s 8–25 y el final. Todos reducidos (un cuarto a un tercio de su tamaño), en tiras. Volumen con `volumedetect`; duración con `ffprobe`. 25 curvas de retención leídas hoy.

Revisados hoy: los **2 Shorts publicados desde la revisión anterior** (Ms. Pac-Man, 11:38; Tetris bolsa, 16:26), los **2 que entran a contar** (Mario canción y Sonic Santa) y, en cuadros chicos de repaso (s 0, 2, 5, 8, 15, 25), los mejores y peores por % visto que tienen .mp4: Space Invaders, Pac-Man fantasmas y Mario 64 / Zelda nombre, Doom traición y Tetris creador. BioShock, Creeper y bug con alas no tienen .mp4.

## Dónde se va la gente (25 curvas, todas medidas igual)

**Corrección:** hasta ayer la caída de cada Short se medía con ventanas distintas (2, 3 o 4 s) y se comparaban entre sí. Hoy se midieron todos en los mismos dos tramos: de los que seguían viendo al empezar el tramo, qué parte se fue. El resultado de la regla 7 no cambia. Ordenados por el s 8–16:

| Short | % visto | Se va s 4–8 | Se va s 8–16 | Qué hay en pantalla |
|---|---|---|---|---|
| Space Invaders | 128 % | 16 % | 7 % | El juego sigue; el contador 55 → 52 baja |
| BioShock | 109 % | 21 % | 8 % | Sin .mp4 |
| Pac-Man 256 | 81 % | 18 % | 13 % | La mitad de la pantalla se rompe |
| Pac-Man fantasmas | 84 % | 13 % | 14 % | Cada fantasma en el laberinto (su bajada más fuerte es el s 24–29, con el creador y el año) |
| Mario reloj | 76 % | 17 % | 15 % | El reloj del juego contra un cronómetro |
| Mario 64 | 83 % | 23 % | 16 % | Escalera que no acaba |
| **Mario canción (nuevo)** | 77 % | 25 % | 17 % | Cronómetro que corre a 2:30 y "nada" |
| Zelda Ocarina | 58 % | 43 % | 20 % | Quita el objeto; idea de Miyamoto |
| Pikachu | 65 % | 30 % | 21 % | La silueta crece, le caen rayos |
| Creeper | 97 % | 23 % | 22 % | Sin .mp4 |
| Mario 3 Parte 1 | 67 % | 36 % | 24 % | El bloque se va a un cuarto casi negro; luego, reloj 5 → 0 |
| Bowser buey | 57 % | 38 % | 24 % | "Es 1985…"; película |
| Mario 3 | 63 % | 31 % | 25 % | Teatro; tornillos y sombras |
| Tetris creador | 43 % | 56 % | 27 % | Moscú; mundo |
| Yoshi | 56 % | 41 % | 28 % | Dinosaurio quieto |
| Doom traición | 43 % | 48 % | 30 % | "Es 1993."; mirilla sola |
| Mario cuaderno | 47 % | 43 % | 32 % | "Es 1985…"; los creadores |
| Zelda Kioto | 52 % | 41 % | 37 % | Ciudad y oficina |
| Mario ladrillos | 53 % | 27 % | 38 % | El manual; deja de verse el juego que rompes |
| Pokémon ballena | 53 % | 36 % | 41 % | Ficha, cinta de medir y autobús |
| Minecraft gripe | 65 % | 26 % | 41 % | El compositor y sus aparatos |
| Bug con alas | 39 % | 47 % | 41 % | Sin .mp4 |
| Zelda nombre | 35 % | 55 % | 42 % | Años 80, Miyamoto, libro |
| Mario 3 Parte 2 | 58 % | 30 % | 45 % | Cómo quitarle la bota al enemigo |
| **Sonic Santa (nuevo)** | 60 % | 32 % | 46 % | Pantalla partida con "?", disco y bota de Michael Jackson |

**Lo que se repite**
- **s 4–8 (la caída más fuerte en casi todos):** los 10 que quitan el objeto del gancho pierden 42 %; los 11 que siguen con él, 26 %. (BioShock, Creeper, bug con alas y fantasmas no entran en esa comparación.)
- **s 8–16 (nuevo):** los 9 que se salen del juego pierden 34 % y tienen 51 % visto; los 13 que se quedan, 23 % y 72 % (67 % sin Space Invaders). La separación se hizo a mano según el guion; BioShock, Creeper y ballena quedan fuera por dudosos o sin .mp4.
- **Mario canción contra Sonic Santa, el mismo día, mismo motor, misma duración y casi los mismos cambios de imagen (21 y 23):** hasta el s 8 van parecidos (0.87 y 0.76). Entre el s 8 y el s 16, Mario canción se queda con el cronómetro y baja a 0.72; Sonic pasa a un disco y una bota y baja a 0.41.

## Medidor de ritmo (69 .mp4)

- **38 PASAN y 31 NO PASAN; los 27 últimos PASAN.** Ms. Pac-Man: 28 cambios, hueco 2.4 s, 2.º render (el 1.º también pasó). Tetris: 12 cambios, hueco 4.3 s, 1.er render.
- Prueba de ritmo (82 Shorts con 48 h+, 65 medidos): PASA 62.1 % visto (34) vs NO PASA 56.6 % (31); mismo motor: 61.5 % (23) vs 56.0 % (13). **No llega a 10 puntos.**

## Shorts nuevos

**Ms. Pac-Man con patas (18 dic, 28.1 s).** **El mejor s 0–6 hasta ahora:** cuadro 0 claro y chistoso (bolita con piernas largas y "MS. PAC-MAN TENÍA PATAS"), cambio fuerte de fondo y de cara en el s ~2, y en el s 3–6 a la misma bolita se le encogen las piernas, le vuelven a salir y le llega el gafete "OTTO". El giro es la bolita con las piernas gigantes (s 18), no un "?". El porqué llega en el s ~19. Bucle redondo. Problemas: el letrero más grande del s 4 es "1981"; "una bolita de piernas", "Para que no los demandaran:" y "A LA VENTA: ENERO 1982" ocupan ~91 % del ancho. En el s 12–16 habla de los dueños y los estudiantes (fuera del juego): habrá que ver su curva. Volumen −16.4 / −1.4 dB.

**Tetris bolsa de siete (18 dic, 27.1 s).** Cuadro 0 claro (bolsa, piezas y dado tachado), dado gigante en el s 2 y un conteo 1 → 7 sobre la misma bolsa en el s 3–6: es justo lo que pide la regla 7. La "duda" (¿por qué nunca llega la larga?) y el conteo hasta 12 se quedan dentro del juego (regla 9). Problemas: en el s 8 la bolsa se achica a la mitad y las piezas quedan chicas; piezas a un 3 % de la orilla (s 4–6); en el s 20, la revelación, el subtítulo (~91 % de ancho) tapa la boca de la bolsa y la mascota tapa piezas; s 11 la pieza que cae pasa por detrás del subtítulo y Glitch tapa la base de la torre. Volumen −16.5 / −1.5 dB.

Los guiones no tienen frases largas (13 palabras la más larga en pantalla de una vez) ni pausas raras a la vista; "Creisi Oto" y "Mis Pac Man" llevan ayuda de pronunciación. La voz no se escuchó: solo se leyó el guion y se midió el volumen. Nada se ve borroso ni pixelado sin querer.

## Problemas que se repiten

- **Subtítulos y letreros de orilla a orilla (~91 %):** Mario canción, los dos Minecraft, Ms. Pac-Man y Tetris. Es el más constante.
- **Subtítulo encima de la parte de arriba del dibujo:** bajó mucho hoy (solo dos momentos de Tetris).
- **Personajes del canal tapando lo que se explica:** Tetris s 11, 20 y 25.

## Ya corregido

- Cambio grande antes del s 2.5: los dos de hoy (los Minecraft del 17 no lo tenían).
- Giro con dibujo y no con "?": los dos de hoy. Cuadro 0 con el personaje y el objeto: los dos.
- Palabras pegadas ("Por esoMinecraft") y nombres de juego partidos: no aparecen en los cuadros de hoy; el guion de Ms. Pac-Man ya lo cuida a propósito.

## Qué tienen los mejores y les falta a los peores

- Space Invaders, Pac-Man fantasmas y Mario 64 muestran el mismo juego o el mismo número en el s 0, 5 y 8, y siguen dentro del juego hasta el s 16.
- Zelda nombre, Doom traición y Tetris creador cambian todo en el s 5 (un nombre, un año o una ciudad), y Zelda y Tetris ya no vuelven al juego.

## Qué mejorar (va a "Calidad: corregir en los próximos Shorts" de la guía)

1. El objeto del gancho sigue en el s 3–8, del mismo tamaño, sin desaparecer ni un segundo.
2. En el s 3–8, ni año ni fuente en un letrero.
3. Nada pasa del 85 % del ancho.
4. El subtítulo no tapa la parte de arriba del dibujo.
5. Ni la mascota ni Glitch tapan lo que se explica.

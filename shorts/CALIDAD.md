# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-17** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 67 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros de los dos Minecraft (17 dic) en los s 0, 1, 2, 3, 4, 5, 6.5, 8, 10, 12, 15, 17, 20, 22, 25 y el último, más otros 5–8 cada uno; de Yoshi y Pikachu, su caída más fuerte (s 4–8) y, en Pikachu, también el s 20–23 y el final. Todos a un tercio o la mitad de su tamaño, en tiras. Volumen con `volumedetect`; duración con `ffprobe`. Curvas de retención de YouTube Analytics: 4 hoy (25 en total).

Revisados hoy: los **2 Shorts publicados desde la revisión anterior** (Minecraft Parte 1, 17 dic 11:32; Parte 2, 16:37), los **2 que entran a contar** (Yoshi y Pikachu) y, en cuadros chicos de repaso (s 0, 2, 5, 8, 15, 25), los 3 mejores y 3 peores por % visto que tienen .mp4: Space Invaders, Pac-Man fantasmas, Mario 64 / Zelda nombre, Doom traición, Tetris creador. BioShock, Creeper y bug con alas no tienen .mp4.

## Dónde se va la gente (curvas de retención, 25 Shorts)

Caída = cuánto baja la curva en el tramo, en veces la audiencia inicial. "Se va" = esa caída como parte de los que seguían viendo al empezar el tramo.

| Short | % visto | Caída más fuerte (después del s 3) | Qué pasa en pantalla y en la voz justo ahí |
|---|---|---|---|
| **Yoshi (nuevo)** | 56 % | s 4–8, **−0.44** (se va 40 %) | "Y no es un rumor: lo dijo Nintendo en una entrevista oficial". La silla sigue ahí, pero **el dinosaurio está quieto** con "NO ES RUMOR" y "LO DIJO NINTENDO"; la grúa entra hasta el s 6. En el s 7.5 queda la silla sola. |
| **Pikachu (nuevo)** | 65 % | s 4–8, **−0.34** (se va 30 %) | Mismo "no es un rumor", pero la silueta crece (s 5) y le caen rayos (s 6.5). Después casi plana del s 8 al s 20 (0.77 → 0.58). Segunda bajada en el s 20–23 (0.58 → 0.51): el cartucho lleno y 9 criaturas chicas en tres filas. |
| Mario 3 Parte 1 | 67 % | s 4–8, −0.43 (se va 37 %) | El bloque blanco del gancho desaparece y queda un cuarto casi negro. |
| Mario 3 Parte 2 | 58 % | s 4–8, −0.34 (se va 31 %) | La bota sigue en los pinchos, pero sigue bajando hasta el s 16 (cómo quitársela al enemigo). |
| Zelda Kioto | 52 % | s 4–8, −0.44 (se va 40 %) | "Es Kioto, en Japón": mapa estirado y edificio. |
| Mario ladrillos | 53 % | s 4–8, −0.28 (se va 26 %) | El bloque se rompe (bien); después ya no vuelve a verse el juego. |
| Minecraft gripe | 65 % | s 6–10, −0.37 | "Daniel Rosenfeld, el compositor del juego". |
| BioShock | 109 % | s 4–8, −0.37 | Sin .mp4. Desde el s 10 casi no baja. |
| Creeper | 97 % | s 4–8, −0.39 | Sin .mp4. Desde el s 11 la curva queda plana. |
| Bug con alas | 39 % | s 4–8, −0.51 | Sin .mp4. En el s 10 ya queda 0.47. |
| Pokémon ballena | 53 % | s 4–8, −0.42 | "Se llama Wailord" + ficha; la báscula se va. |
| Zelda Ocarina | 58 % | s 4–8, −0.47 | "Nintendo armaba su primer Zelda en 3D". |
| Mario 64 | 83 % | s 5–7, −0.22 | ★70 del gancho en el letrero del juego. |
| Mario 3 | 63 % | s 4–7, −0.25 | Sigue el teatro del gancho. |
| Space Invaders | 128 % | s 4–6, −0.22 | Sigue el juego; el número cuenta. |
| Pac-Man 256 | 81 % | s 4–6, −0.14 | "NIVEL ???" → "256" gigante. |
| Mario reloj | 76 % | s 4–6, −0.15 | Pantalla del juego y flecha al reloj. |
| Pac-Man fantasmas | 84 % | s 24–29, −0.18 | Creador + año al final. |
| Mario cuaderno | 47 % | s 4–7, −0.40 | "Es 1985…". |
| Bowser buey | 57 % | s 4–8, −0.42 | "Es 1985, y Miyamoto dibuja…". |
| Doom traición | 43 % | s 4–6, −0.39 | "Es 1993." con mirilla sola. |
| Zelda nombre | 35 % | s 4–6, −0.46 | "Mediados de los ochenta…". |
| Tetris creador | 43 % | s 4–8, −0.60 | "Alexey Pajitnov… en Moscú". |
| Pokémon ataque al revés | 47 % | s 4–7, −0.51 (37 personas) | "Se llama Foco Energía…". |

**Lo que se repite:** en casi todas las curvas la caída fuerte empieza entre el s 4 y el s 6.5, cuando se va el texto del gancho (la excepción es Pac-Man fantasmas). Los **10** que ahí quitan el objeto del gancho caen en promedio **−0.44** y tienen **52 % visto**; los **9** que lo dejan caen **−0.26** y tienen **74 %** (67 % sin Space Invaders). **Lo nuevo:** Yoshi es la primera excepción; dejó el objeto y cayó igual que los que lo quitan. Comparado con Pikachu, que dice casi la misma frase, lo que cambia es que a Pikachu le pasa algo. Son 2 videos: es una pista, no una prueba.

**"No es un rumor / no es un error":** 5 Shorts, 58 % visto vs 60 % del resto; caída −0.39 vs −0.35 de los otros 14 comparados. No hace diferencia; sale de la lista de corregir.

## Medidor de ritmo (67 .mp4)

- **36 PASAN y 31 NO PASAN; los 25 últimos PASAN.** Minecraft Parte 1: 17 cambios, hueco 4.5 s, 1.er render (después se corrigió un brazo). Parte 2: 12 cambios, hueco 4.6 s; la nota trae la salida, pero no dice cuántos renders.
- **En los dos, el hueco más largo es el gancho:** del s 0 al s ~4.5 el medidor no ve ningún cambio grande.
- Prueba de ritmo (80 Shorts con 48 h+, 63 medidos): PASA 61.7 % visto (32) vs NO PASA 56.7 % (31); mismo motor: 60.8 % (21) vs 56.0 % (13). **No llega a 10 puntos.** 15 cambios o más: 68 % vs 57 %, pero sin Space Invaders, 62 % vs 57 %.

## Shorts nuevos

**Minecraft Parte 1, nombre mal escrito (17 dic, 32.5 s).** **El cuadro 0 se entiende sin sonido:** los cubos dicen MINCERAFT y arriba "MINECRAFT ESCRIBE MAL SU NOMBRE". En el s 2 un lápiz encierra la C y la E, y los mismos cubos siguen hasta el s ~8 con lupa, cubos apagados y letreros que suman ("9 LETRAS", "POSICIÓN 4 Y 5"). El "¿qué tan rara?" llega en el s ~21 y el calendario que corre hasta 10,000 con la persona que envejece (s 25–28) es muy claro. Problemas: los cubos llegan a un 2–3 % de la orilla (s 4–5 y 12.5); "la E cambiaron de lugar." ocupa ~90 % del ancho (s 10); el subtítulo tapa el borde de la copa (s 17); la copa tapa la T del nombre (s 20); el puntito rojo entre los 10,000 casi no se ve en un teléfono (s 24, lo salva el círculo). Bucle bien, con "PARTE 2 HOY →". Volumen −16.5 / −1.4 dB.

**Minecraft Parte 2, de cabeza (17 dic, 30.3 s).** **El mejor bucle hasta ahora:** el cerdo del gancho regresa y la etiqueta "?????" ya trae el nombre. Cuadro 0 claro y divertido; s 3–8 siguen los animales de cabeza (el cerdo falta solo en el s ~6.5, con el zombi). El porqué llega en el s ~20 y el nombre real del programador después, en un letrero. Problemas: el cerdo solo se balancea del s 0 al s 3.5; el subtítulo tapa el cordón de la etiqueta (s 12), los zapatos del programador (s 20) y su cabeza mientras gira (s 24.5); "SOLO CAMBIA EL DIBUJO" (86 %) y "que en el juego también." (~90 %) muy anchos; s 26.5 se lee "Por esoMinecraft", pegado. Voz: "Dínerboun" lleva ayuda. Volumen −16.6 / −1.4 dB.

Chip "PARTE N/2" visible en las dos. Frase más larga: 13 palabras en las dos. Los guiones no tienen frases largas ni pausas raras a la vista (la voz no se escuchó, solo se leyó el guion y se midió el volumen).

## Problemas que se repiten

- **Subtítulo encima de la parte de arriba del dibujo:** 7 de los últimos 8 Shorts. Es el más constante; llega a pasar cuando el dibujo entra, gira o hace zoom.
- **Textos y dibujos de orilla a orilla:** Mario canción y los dos Minecraft.
- **Gancho sin un cambio grande:** los dos Minecraft (s 0–4.5).

## Ya corregido

- Cuadro 0 con el personaje y el objeto: bien en los dos de hoy (Sonic y Yoshi no).
- El giro sin "?" sobre fondo liso: bien en los dos de hoy.
- Letreros que no repiten la voz; animales y personas por lo que son (regla 18); sin golpes de luz; volumen parejo. Nada se ve borroso ni pixelado sin querer.

## Qué tienen los mejores y les falta a los peores

- Space Invaders, Pac-Man fantasmas y Mario 64 muestran el mismo juego o el mismo número en el s 0, en el s 5 y en el s 8, y ese objeto se mueve o cuenta todo el tiempo.
- Zelda nombre, Doom traición y Tetris creador cambian todo en el s 5: un nombre, un año o una ciudad sobre una pantalla casi vacía.

## Qué mejorar (va a "Calidad: corregir en los próximos Shorts" de la guía)

1. El objeto del gancho sigue en el s 3–8 y hace algo nuevo desde el s 3–4.
2. Un cambio grande antes del s 2.5.
3. El cuadro 0 enseña al personaje y el objeto del que habla la primera frase.
4. El subtítulo no tapa la parte de arriba del dibujo, tampoco mientras gira o hace zoom.
5. Nada pasa del 85 % del ancho; palabras sin pegarse; nombre del juego sin partir.
6. El giro lleva un dibujo grande, no un "?".

# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-16** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 65 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros de Mario canción y Sonic Santa en los s 0, 1, 2, 3, 4, 5, 6.5, 8, 10, 12, 15, 17, 20, 22, 25 y el último (Sonic, 8 más); de Mario 3 Partes 1 y 2, segundo a segundo en su caída más fuerte (s 3–8), s 10 y el final. Volumen con `volumedetect`; duración con `ffprobe`. Curvas de retención de YouTube Analytics: 4 hoy (23 en total).

Revisados hoy: los **2 Shorts publicados desde la revisión anterior** (Mario canción, 16 dic 11:30; Sonic Santa, 16 dic 16:24), los **2 que entran a contar** (serie de Mario 3) y, en cuadros chicos de repaso (s 0, 2, 5, 8, 15, 25), los 3 mejores y 3 peores por % visto que tienen .mp4: Space Invaders, Pac-Man fantasmas, Mario 64 / Zelda nombre, Doom traición, Tetris creador. BioShock, Creeper y bug con alas no tienen .mp4.

## Dónde se va la gente (curvas de retención, 23 Shorts)

Caída = cuánto baja la curva en el tramo, en veces la audiencia inicial. "Se va" = esa caída como parte de los que seguían viendo al empezar el tramo.

| Short | % visto | Caída más fuerte (después del s 3) | Qué pasa en pantalla y en la voz justo ahí |
|---|---|---|---|
| **Mario 3 Parte 1 (nuevo)** | 68 % | s 4–8, **−0.43** (se va 36 %) | "Y no es un error: te lleva a un cuarto escondido": **el bloque blanco del gancho desaparece** y queda un cuarto casi negro con un plomero oscuro; "NO ES UN ERROR" repite la voz. Del s 10 en adelante baja despacio. |
| **Mario 3 Parte 2 (nuevo)** | 60 % | s 4–8, **−0.32** (se va 29 %) | La bota sigue en los pinchos (bien). Pero sigue bajando del s 8 al s 16 (0.78 → 0.39): "Lo trae un enemigo del nivel 5-3" y cómo quitárselo, con la cara del enemigo tapada. |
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

**Lo que se repite:** en casi todas las curvas la caída fuerte empieza entre el s 4 y el s 6.5, cuando se va el texto del gancho (la excepción es Pac-Man fantasmas). Los **10** que ahí quitan el objeto del gancho caen en promedio **−0.44** y tienen **52 % visto**; los **7** que lo dejan caen **−0.23** y tienen **78 %**. Lo nuevo: Mario 3 Parte 1 cae igual que los demás sin decir año, lugar ni creador, solo por cambiar de escenario.

## Medidor de ritmo (65 .mp4)

- **34 PASAN y 31 NO PASAN; los 23 últimos PASAN.** Mario canción (21 cambios, hueco 2.4 s) y Sonic Santa (23 cambios, hueco 2.9 s) pasaron al 1.er render; las dos notas traen la salida del medidor. Mario canción se volvió a renderizar para corregir dos escenas, no por el ritmo.
- Prueba de ritmo (78 Shorts con 48 h+, 61 medidos): PASA 61.8 % visto (30) vs NO PASA 56.6 % (31); mismo motor: 60.9 % (19) vs 56.0 % (13). **No llega a 10 puntos.** 15 cambios o más: 69 % vs 57 %, pero sin Space Invaders, 63 % vs 57 %.

## Shorts nuevos

**Mario canción (16 dic, 27.1 s).** **Buen gancho y buen s 3–8:** el control con telaraña y la nota se ven completos en el cuadro 0, salen más notas en el s 2, y el mismo control gigante sigue hasta el s ~7 ("0 VIDAS", "MANOS QUIETAS"). El reloj que llega a 2:29 hace esperar con ganas. El porqué (la firma) llega en el s ~21. Problemas: **el nombre del juego queda partido** ("En Super Mario Land" / "2, quédate", s 6.5–8); "MANOS QUIETAS" y "NO TOQUES NADA" ocupan cerca del 90 % del ancho; s 17 el letrero nuevo se encima con el anterior; s 20 el subtítulo tapa la parte de arriba del tercer cartucho y s 22 la de la partitura. Bucle bien. Voz: "Guéim Óuver" y "Ánimal Crósin" ya llevan ayuda. Volumen −16.6 / −1.4 dB.

**Sonic Santa (16 dic, 26.8 s).** El gorro se lee perfecto, **pero el cuadro 0 no dice nada de Sonic ni de zapatos**: el erizo entra en el s ~1.6, descalzo y entre dos cubetas de pintura, y el primer calzado (la bota de rock) aparece en el s ~14. La voz habla de "los pies" desde la primera frase. s 3–5: "Lo contó el mismo que lo dibujó" + "ENTREVISTA REAL" es otra forma de "no es un rumor" y mete al creador; el gorro se queda en pantalla (bien). El subtítulo tapa la punta del gorro (s 5), el borde de la bota (s 15) y la frente y los ojos del erizo durante el zoom (s 20). s 17.5–20: un "?" sobre rojo liso justo antes de la respuesta. Muy bien: el vinilo que llena la pantalla (s 12) y "ROJO = VELOCIDAD" con el erizo corriendo (s 23). Bucle bien. Frase más larga: la de la portada, 15 palabras. Volumen −16.7 / −1.4 dB.

**Mario 3 Partes 1 y 2 (14 dic).** Chip "PARTE N/2" visible siempre y "PARTE 2 HOY →" al final de la 1. Volumen −16.6 / −1.4 dB las dos.

## Problemas que se repiten

- **Subtítulo encima de la parte de arriba del dibujo:** Sonic s 5, 15 y 20; Mario canción s 20 y 22; Mario 3 Parte 2 s 10; antes Yoshi s 8 y Pikachu s 5. Es el problema más constante: 5 de los últimos 6 Shorts.
- **El gancho no enseña de qué habla:** Sonic (zapatos que no se ven) y Yoshi (la X tapa la silla).
- **Jurar que es verdad en el s 3:** 6 de los últimos 8 Shorts, contando la variante de Sonic.
- **"?" en lugar de un dibujo en el giro:** Yoshi s 17.5 y Sonic s 17.5–20.

## Ya corregido

- El letrero ya no repite la voz en los dos Shorts de hoy (regla de Dany del 15 dic).
- Los animales y personas se dibujan por lo que son (regla 18): erizo café y plomero genérico.
- El gancho cambia en el s 2 en los dos. Sin golpes de luz. Volumen parejo. Nada se ve pixelado sin querer (pixel art a propósito: Game Boy, NES y Mega Drive).

## Qué tienen los mejores y les falta a los peores

- Space Invaders, Pac-Man fantasmas y Mario 64 muestran el mismo juego o el mismo número en el s 0, en el s 5 y en el s 8.
- Zelda nombre, Doom traición y Tetris creador cambian todo en el s 5: un nombre, un año o una ciudad sobre una pantalla casi vacía.

## Qué mejorar (va a "Calidad: corregir en los próximos Shorts" de la guía)

1. El objeto del gancho no sale de pantalla en el s 3–8 y va bien iluminado.
2. El cuadro 0 enseña al personaje y el objeto del que habla la primera frase.
3. La frase del s 3 muestra algo, no jura que es verdad.
4. El subtítulo no tapa la parte de arriba del dibujo, tampoco durante un zoom.
5. El nombre del juego no se parte en dos subtítulos; letreros de 85 % del ancho como máximo.
6. El giro lleva un dibujo grande, no un "?"; frases de 14 palabras como máximo.

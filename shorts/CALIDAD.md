# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-15** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 63 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros de Yoshi y Pikachu en los s 0, 1, 2, 3, 4, 5, 6.5, 8, 10, 12, 15, 17.5, 20, 22, 25, 27.5/30 y el último; de Mario ladrillos y Zelda Kioto, segundo a segundo en su caída más fuerte (s 3–10). Volumen con `volumedetect`; duración con `ffprobe`. Curvas de retención de YouTube Analytics: 6 hoy (21 en total).

Revisados hoy: los **2 Shorts publicados desde la revisión anterior** (Yoshi, 15 dic 11:31; Pikachu, 15 dic 16:32) y los **3 que entran a contar** (Minecraft gripe, Mario ladrillos, Zelda Kioto). De los 3 mejores y 3 peores por % visto: Space Invaders y Zelda nombre, Doom traición se revisaron el 13 dic y no cambiaron; BioShock, Creeper y bug con alas no tienen .mp4 en el repo, así que hoy solo se sacó su curva.

## Dónde se va la gente (curvas de retención, 21 Shorts)

Caída = cuánto baja la curva en el tramo, en veces la audiencia inicial. "Se va" = esa caída como parte de los que seguían viendo al empezar el tramo (nuevo hoy, solo para las curvas de hoy).

| Short | % visto | Caída más fuerte (después del s 3) | Qué pasa en pantalla y en la voz justo ahí |
|---|---|---|---|
| **Zelda Kioto (nuevo)** | 52 % | s 4–8, **−0.44** (se va 40 %) | "Y no es una ciudad inventada: **es Kioto, en Japón**": el mapa del gancho se estira hasta verse borroso, entra "KIOTO, JAPÓN" con un pin y en el s 8 ya es un edificio. Lo peor es el s 4–6 (−0.30). |
| **Mario ladrillos (nuevo)** | 53 % | s 4–8, **−0.28** (se va 27 %) | El bloque con ojos se rompe (s 5–6, bien); sigue "No es una teoría de fans…" con ladrillos sueltos y medio cuadro vacío. Después no se recupera: baja parejo hasta 0.48 en el s ~17. |
| **Minecraft gripe (final)** | 67 % | s 6–10, **−0.37** (se va 36 %) | "Daniel Rosenfeld, el compositor del juego": micrófono y teclado solos. |
| BioShock (primera vez) | 109 % | s 4–8, −0.37 (se va 21 %) | Sin .mp4. Empieza en 2.06 (mucha gente lo repite) y desde el s 10 casi no baja. |
| Creeper (primera vez) | 97 % | s 4–8, −0.39 (se va 26 %) | Sin .mp4. Desde el s 11 la curva queda plana (0.98 → 0.71 al final). |
| Bug con alas (primera vez) | 39 % | s 4–8, −0.51 (se va 48 %) | Sin .mp4. En el s 10 ya queda 0.47. |
| Pokémon ballena | 54 % | s 4–8, −0.42 | "Se llama Wailord" + ficha; la báscula se va. |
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

**Lo que se repite:** en 19 de las 20 curvas de la tabla la caída fuerte empieza entre el s 4 y el s 6.5, cuando se va el texto del gancho (la excepción es Pac-Man fantasmas). Los **9** que ahí cambian a contexto caen en promedio **−0.44** y tienen **51 % visto**; los **6** que siguen con el objeto del gancho caen **−0.21** y tienen **81 %**. Pasa también en los mejores (BioShock y Creeper): la diferencia es que ellos dejan de perder gente en el s 10–11 y los flojos siguen bajando. Por eso Mario ladrillos, que sí cumplió el s 4–6, se queda en 53 %: después del bloque roto ya no vuelve a verse el juego.

## Medidor de ritmo (63 .mp4)

- **32 PASAN y 31 NO PASAN; los 21 últimos PASAN.** Yoshi (16 cambios, hueco 4.8 s) y Pikachu (**28 cambios, hueco 2.3 s: el ritmo más rápido del canal**) pasaron al 1.er render y las dos notas traen la salida del medidor.
- Prueba de ritmo (76 Shorts con 48 h+): PASA 61.8 % visto (28) vs NO PASA 56.6 % (31) → 5.2 puntos; mismo motor: 60.8 % (17) vs 55.9 % (13). **No llega a 10 puntos.** Pikachu va a servir para ver si un ritmo mucho más rápido cambia algo.

## Shorts nuevos

**Yoshi (15 dic, 30.5 s).** Texto del gancho completo y con buen contraste; el fondo cambia a rojo en el s 1.6. **La X roja tapa la silla** en el cuadro 0 y en el cierre, y la silla es el tema del Short. s 3–5: dinosaurio quieto con "NO ES RUMOR" repitiendo la voz; la sorpresa (la grúa levanta al dinosaurio entero, s 5.5–7) es lo mejor del video y llega tarde. s 8: **la caja del subtítulo tapa la cara del plomero**. s ~17.5: **un "?" chico en un escenario vacío y "ES OTRA COSA" diminuto**. s ~23: el caparazón aparece muy claro, pero el letrero "ES SU CAPARAZÓN" toca las dos orillas. Bucle bien. Voz sin nombres difíciles; frases de 14 palabras o menos. Volumen −16.5 / −1.3 dB.

**Pikachu (15 dic, 34.7 s).** **El mejor gancho de los últimos días:** tres vitrinas en el cuadro 0, el rayo pega en la tercera (s 1), se rompe (s 2) y la silueta crece con relámpagos (s 3). La silueta sigue en pantalla hasta el s 7 (regla 7, bien) y el nombre llega en el s 12. Problemas: s 4–5 "NO ES UN RUMOR" repite la voz y **la caja del subtítulo tapa los cuernos**, que son el dato del gancho; s ~25 seis criaturas muy chicas en tres renglones; las formas 1 y 2 son criaturas genéricas azul y verde que no recuerdan a un ratón (ya lo corrige la regla 18 de Dany, escrita el mismo día). Bucle bien. Volumen −16.4 / −1.4 dB.

## Problemas que se repiten

- **La misma frase de arranque del cuerpo:** "No es un rumor / no es inventada / no es una teoría / no es un error" en 5 de los últimos 6 Shorts (Mario ladrillos, Zelda Kioto, Mario 3 Parte 1, Yoshi, Pikachu). No muestra nada nuevo y cae justo donde se va la gente. El guion de Sonic en la cola (16 dic) también la trae ("Y no es broma navideña").
- **Letrero que repite la voz** en Yoshi y Pikachu: Dany ya puso la regla el 15 dic (checklist "Sin texto repetido").
- **Subtítulo encima de la cabeza del dibujo:** Yoshi s 8, Pikachu s 5, Mario 3 Parte 2 s 15–20.
- **Escena del giro vacía o diminuta:** Yoshi s 17.5, Pikachu s 25.

## Ya corregido

- El gancho ya no se congela del s 1.5 al s 3.5 (Pikachu, completo; Yoshi, a medias: cambia el color y la X, pero no el dibujo).
- Sin golpes de luz, restos de números ni dibujos borrosos en los 2 nuevos. Volumen parejo. Nada se ve pixelado sin querer (pixel art a propósito: SNES y Game Boy).

## Qué tienen los mejores y les falta a los peores

- Los 5 con más % visto (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Mario 64 83 %) cuentan un secreto del propio juego, y los que tienen .mp4 muestran el juego o el número del gancho casi todo el video.
- Los 5 peores (Zelda nombre 35 %, bug con alas 39 %, Doom traición 43 %, Tetris creador 43 %, Los Sims 44 %) son de origen, nombre o creador, salvo Doom, que abre con año.

## Qué mejorar (va a "Calidad: corregir en los próximos Shorts" de la guía)

1. En el s 3–8 nada de contexto, tampoco el lugar (Zelda Kioto).
2. No abrir siempre el cuerpo con "Y no es un rumor…": poner la prueba haciéndose.
3. El subtítulo no tapa la cabeza ni el dato del dibujo.
4. El objeto del secreto completo en el cuadro 0; la X o el sello, al lado.
5. El giro llena la pantalla y ningún letrero toca las orillas.
6. Frases de 14 palabras como máximo y nada semitransparente que parezca error.

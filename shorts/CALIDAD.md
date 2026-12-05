# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-05** (analista automático). Se miraron 11 cuadros por video (s 0, 1, 2, 3, 5, 10, 15, 20, 25, 30 y el último), el volumen con `volumedetect`/`astats` y el ritmo con `shorts/medir_ritmo.sh` (los 42 .mp4 de `shorts/`; tabla en `METRICAS-POR-VIDEO.md`).

Revisados: **3 mejores por % visto** con .mp4 (Space Invaders 128 %, Pac-Man fantasmas 84 %, Donkey Kong 74 %), **3 peores** (Zelda nombre 35 %, Doom traición 43 %, Tetris creador 43 %) y los **4 publicados desde la revisión anterior** (Mario 3, Pac-Man 256, Tetris espacio, Minecraft biblioteca).

## Ritmo (medidor)

- **Pasan 11 de 42.** Todos los que pasan son del motor viejo (12–25 nov). **Ninguno de los 13 Shorts del motor nuevo (desde el 29 nov) pasa:** tienen 0 a 12 cambios (media 2.7 en los que tienen % visto) y huecos de 6.9 a 36.9 s. Herobrine: 0 cambios en 37 s; Doom traición: 1 cambio; Pokémon millón de manos: hueco de 25.5 s.
- Pac-Man 256 es el mejor del motor nuevo (12 cambios, hueco 6.9 s) y es el que mejor arrancó de ese motor después de Mario 3.
- **Primer segundo quieto** en 9 Shorts del motor viejo (cumpleaños, fantasmas, Game Boy, Silent Hill, TLOU, Sims, Zelda nombre, Fortnite, Minecraft Tierra). En el motor nuevo siempre se mueve.
- Las notas de los 4 Shorts nuevos **no traen la salida del medidor** (el medidor se agregó hoy, 5 dic; desde el próximo Short es obligatorio).

## Problemas encontrados

1. **Subtítulo de una sola palabra, chiquito, arriba y dentro de un recuadro azul con dos bolitas en las esquinas** (parece un recuadro de selección de un editor, no un subtítulo). Aparece en todos los Shorts del motor nuevo (Doom traición, Mario 3, Pac-Man 256, Tetris espacio, Minecraft biblioteca). A tamaño completo la palabra mide ~50 px de alto en 1080×1920 y se ve una palabra a la vez ("se", "la", "Es"), sin contexto. Los mejores (Space Invaders, fantasmas) muestran la frase completa, grande, en el centro.
2. **Los segundos 0 a 3 son casi el mismo cuadro** en los 5 Shorts del motor nuevo: el texto del gancho y la escena no cambian, solo se mueve algo pequeño. El medidor lo confirma: el primer cambio grande llega en el s 4.0 (Pac-Man 256), 4.9 (Tetris espacio), 5.2 (Mario 3), 7.5 (Minecraft biblioteca) y 32 (Doom traición). Space Invaders cambia en el s 0.3, 0.6, 1.0 y 1.3.
3. **Mitad de abajo vacía o muy oscura** en Doom traición y Pac-Man 256 (fondo café/negro con la mascota sola) y en Mario 3 de los s 10 a 30. Referencia de Dany (@CeseLabs): pantalla llena.
4. **Contraste bajo del subtítulo sobre fondo con mucho detalle:** Minecraft biblioteca s 25 ("La abrió Reporteros sin") va encima de los estantes de libros y casi no se lee.
5. **Cuadro con una franja negra** en Mario 3, s 20 ("¿A DÓNDE VA?"): un tercio derecho de la pantalla en negro durante la transición.
6. **Dato en pantalla que no coincide con la voz:** Pac-Man fantasmas, s 25: la tarjeta dice "TORU IWATANI 1970" y la voz y el subtítulo dicen 1980.
7. **El gancho en pantalla no nombra la franquicia** en Zelda nombre ("UN NOMBRE PRESTADO"), Doom traición ("MONSTRUOS QUE SE TRAICIONAN"), Pac-Man 256 ("EL NIVEL IMPOSIBLE") y Minecraft biblioteca ("LA BIBLIOTECA PROHIBIDA"). En Mario 3 tampoco ("NUNCA PASÓ DE VERDAD"), aunque el título sí. Los dos peores % visto revisados (Zelda 35 %, Doom 43 %) son de estos.
8. **Etiquetas diminutas** que no se leen en el celular: "UN COSMONAUTA" en Tetris espacio s 10; "Secretos de videojuegos" y "Zelda" en Zelda nombre.

## Lo que está bien

- **Volumen:** motor nuevo ~−16 dB de media y pico −1.4 dB (bien para Shorts); motor viejo ~−22 dB (más bajo pero no molesta). En ningún video la música tapa la voz (la diferencia entre pausas y voz es de 3 a 7 dB, la voz siempre arriba). No se puede separar voz y música del .mp4 final, así que no hay medida exacta de la música.
- **Nitidez:** 1080×1920 a 30 fps, 1.5–3.8 Mb/s; nada borroso ni pixelado salvo el estilo pixel a propósito.
- **Bucle:** los 10 revisados terminan con el texto o la imagen del inicio (Mario 3 "NUNCA PASÓ DE VERDAD", Tetris "3,000 VUELTAS", Minecraft "LA BIBLIOTECA PROHIBIDA").
- **La mascota no tapa texto** en ningún cuadro revisado.
- **Voz y guion:** frases cortas (85–97 palabras en 33–40 s, 1–2 pausas). Palabras que la voz sintética puede leer mal: "Reporteros sin Fronteras" partido entre dos tomas (Minecraft biblioteca), "9,750,794" (Minecraft biblioteca, se lee larguísimo), "URSS" (Tetris espacio, mejor "Unión Soviética", que es lo que dice la voz).

## Qué tienen los mejores y les falta a los peores

- Mejores (Space Invaders 128 %, fantasmas 84 %, Donkey Kong 74 %): **la mecánica se VE** (marcianos que aceleran, cada fantasma con su ruta), frase completa grande en pantalla, una toma nueva cada 2–4 s (Space Invaders 21 cambios).
- Peores (Zelda nombre 35 %, Doom traición 43 %, Tetris creador 43 %): **anécdota sin nada que ver en el juego** (un nombre, un pago), gancho en pantalla sin el nombre de la franquicia, y en Doom traición 1 solo cambio de imagen en 39 s.
- Ojo: Pac-Man fantasmas también tenía el primer segundo quieto y aun así llegó a 84 %; el tema (algo que se ve al jugar) pesa más que ese detalle.

## Qué mejorar (resumen para la guía)

1. Subtítulo de 3–6 palabras por vez, grande (≥70 px de alto), en el tercio central, sin el recuadro con bolitas.
2. Primer cambio grande antes del s 2 (el gancho entra y algo cambia de verdad), no 3 s del mismo cuadro.
3. Llenar la mitad de abajo (escenario, objetos, fondo con textura); nada de mitad oscura vacía.
4. Nombre de la franquicia en el texto del gancho en pantalla.
5. Revisar que cada número o fecha en pantalla sea el mismo que dice la voz; cifras largas redondeadas ("casi 10 millones").
6. Correr el medidor y partir las tomas hasta que pase (ya está en el checklist).

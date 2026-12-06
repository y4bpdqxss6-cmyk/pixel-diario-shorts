# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-06** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 44 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 5, 10, 15, 20, 25, 30 y el último, volumen con `volumedetect`.

Revisados hoy a fondo: los **2 Shorts publicados desde la revisión anterior** (Pokémon número 1, Nintendo teléfono) y **Pac-Man 256**, que entró al top 3 de % visto (82 %). Los otros mejores y peores por % visto (Space Invaders 128 %, Pac-Man fantasmas 84 %; Zelda nombre 35 %, Doom traición 43 %, Tetris creador 43 %) no cambiaron desde ayer: sus problemas siguen como los anotó la revisión del 5 dic (resumidos abajo).

## Ritmo (medidor)

- **Pasan 13 de 44.** Por primera vez pasan dos Shorts del motor nuevo: **Pokémon número 1** (12 cambios, hueco 4.6 s) y **Nintendo teléfono** (10 cambios, hueco 5.2 s). Los dos fallaron el primer render y pasaron en el segundo (las notas traen la salida del medidor y el número de intentos: bien).
- Los otros 15 del motor nuevo (29 nov–5 dic) siguen en NO PASA: Herobrine 0 cambios, Doom traición y Mew 1 cambio, Pokémon millón de manos hueco de 25.5 s.
- Pac-Man 256 NO PASA (12 cambios pero un hueco de 6.9 s) y aun así llegó a 82 % visto: el medidor ayuda, pero el tema y el bucle pesan más.

## Lo que ya quedó arreglado (en Pokémon número 1 y Nintendo teléfono)

- **Subtítulos:** ahora son de 3–6 palabras, ~76 px, en el tercio central, sobre caja oscura, con la palabra actual en color. Se acabó el recuadro azul con bolitas y la palabra suelta de ~50 px.
- **Primeros 2 s:** el "#1" se parte en el s 1.5 (Pokémon) y el teléfono suena con golpe de cámara en el s 1.7 (Nintendo). Antes el primer cambio llegaba en el s 4–7.5.
- **Franquicia en el gancho en pantalla:** "POKÉMON TIENE OTRO NÚMERO 1", "NINTENDO TE AYUDABA POR TELÉFONO".
- **Bucle:** los dos terminan con el texto y la imagen del inicio (#1 dorado; teléfono sonando).
- **Volumen:** −16.6 / −16.9 dB de media, pico −1.4 dB; la voz siempre por encima de la música. Nitidez bien (1080×1920, 30 fps). La mascota no tapa texto.

## Problemas encontrados

1. **El subtítulo tapa el dato clave justo en la revelación.** Pokémon número 1, s 20: la caja de "verdad? Rhydon," queda encima de la casilla amarilla "1" del cartucho, que es la imagen del momento más importante del video. En el s 10 la caja de "lista." pisa el borde de arriba del cartucho. Con subtítulos más grandes (bien) ahora hay que cuidar que no caigan sobre el objeto que se está explicando.
2. **Grupos de subtítulo que mezclan dos frases:** "verdad? Rhydon," junta el final de una pregunta con el comienzo de la respuesta; se lee raro y le quita fuerza a la revelación. Cada grupo debería cortarse en el punto o signo de pregunta.
3. **Transición con dos textos y dos tarjetas encimados:** Pokémon número 1, s 25: la etiqueta "DE LOS PRIMEROS DIBUJOS" aparece con un "112" fantasma encima y dos tarjetas a medio cruzar. Dura poco, pero en ese cuadro no se lee nada. (Ayer: franja negra en Mario 3, s 20.)
4. **Tercio de abajo vacío:** en Pokémon número 1 (s 5–25) y Pac-Man 256 (s 3–30) la parte de abajo es solo piso de cuadrícula oscuro con la mascota. Nintendo teléfono lo llena mejor (bloques, carpeta, papeles que vuelan).
5. **Pronunciación de la voz sintética:** en Pokémon número 1 la ayuda de pronunciación dice "Pokedéx" (acento en la última sílaba; se dice "Pokédex"). Las ayudas tienen que mantener la sílaba fuerte correcta.
6. **Pendientes de ayer que no se han vuelto a ver:** número en pantalla distinto a la voz (Pac-Man fantasmas "1970" vs "1980") y cifras largas sin redondear (Minecraft biblioteca 9,750,794). Los Shorts nuevos no tienen este problema, pero la regla sigue.

## Qué tienen los mejores y les falta a los peores

- **Mejores por % visto** (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Pac-Man 256 82 %): un secreto que **se ve en el juego** (marcianos que aceleran, fantasmas con rutas distintas, el nivel 256 roto con letras y colores desde el cuadro 0) y un final que regresa a la primera imagen. Pac-Man 256 abre con el laberinto roto en pantalla desde el primer cuadro: la imagen rara ya es el gancho.
- **Peores** (Zelda nombre 35 %, bug con alas 39 %, Tetris creador 43 %, Doom traición 43 %, Los Sims 44 %): anécdota de un nombre o de un creador, nada que ver en el juego; Doom traición además tiene 1 solo cambio de imagen en 39 s.
- Los Shorts con subtítulos viejos y hueco largo (Pac-Man 256) pueden ir muy bien si el tema se ve; los arreglos de calidad suben el piso, no reemplazan al tema.

## Qué mejorar (resumen para la guía)

1. Que el subtítulo nunca tape el objeto que se está explicando (sobre todo en la revelación): mover la caja o el objeto.
2. Cortar los grupos de subtítulo en cada punto o signo de pregunta.
3. Transiciones limpias: un solo texto de etiqueta y una sola tarjeta a la vez.
4. Llenar el tercio de abajo con objetos o escenario.
5. Revisar que las ayudas de pronunciación conserven la sílaba fuerte ("Pokédex", no "Pokedéx").
6. Números en pantalla iguales a la voz y cifras largas redondeadas.

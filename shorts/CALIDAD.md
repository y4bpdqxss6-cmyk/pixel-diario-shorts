# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-10** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 52 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 5, 10, 15, 20, 25, 30 y el último; volumen con `volumedetect`; duración y tamaño con `ffprobe`.

Revisados hoy a fondo: los **2 Shorts publicados desde la revisión anterior** (Super Mario Bros. no cuenta segundos, 10 dic 10:09; Bowser iba a ser un buey, 10 dic 16:05). Los 3 mejores por % visto con .mp4 (Space Invaders 128 %, Pac-Man fantasmas 84 %, Pac-Man 256 81 %) y los 3 peores (Zelda nombre 35 %, Doom traición 43 %, Tetris creador 43 %) se volvieron a mirar en el cuadro 0: los archivos no cambiaron (git) y siguen como se anotó antes (resumen abajo).

## Ritmo (medidor)

- **Pasan 21 de 52.** Los **10 últimos Shorts pasan**. Mario reloj: 16 cambios, hueco 4.9 s, **1.er render**. Bowser buey: 17 cambios, hueco 4.3 s, **2.º render** (el 1.º tenía 7 cambios y hueco 6.5 s; lo arreglaron con un "golpe de luz en cada toma").
- **Ojo con el golpe de luz:** el medidor cuenta el destello como cambio, pero no es algo nuevo para el que mira. En Bowser lo nuevo de verdad son ~9 escenas en 37 s y el mismo dibujo (la silueta del buey) se repite en 3 escenas (s 10, 15 y 30). El destello ayuda, pero no reemplaza un objeto o una toma nueva.
- **Lo que dicen los números del ritmo:** PASA 62.5 % visto (17) vs NO PASA 56.6 % (31): 5.9 puntos. Con el mismo motor (desde el 29 nov): 61.2 % (6) vs 55.9 % (13). Por cambios: 10+ 62.2 %, 6–9 56.7 %, 0–5 55.2 % (7 puntos). Sigue sin llegar a 10 puntos: pasar el medidor es el piso, no lo que sube el % visto. Mario clases (PASA, 12 cambios) entra con 71 %.

## Lo que ya está bien en los 2 Shorts nuevos

- **Gancho en el cuadro 0:** "MARIO: NO SON SEGUNDOS" (blanco + rojo) y "BOWSER IBA A SER BUEY" (blanco + amarillo), letra enorme, completo, franquicia primero, buen contraste.
- **Algo grande cambia antes del s 2:** el contador de 7 segmentos baja de 400 a 387 con la esfera girando; en Bowser el garabato se vuelve la cabeza del buey.
- **Transiciones (punto 1 de ayer, mejoró pero no del todo):** no hay dos etiquetas encimadas, pero en Bowser s 3 la hoja con el buey sigue transparente encima del castillo nuevo, y en Mario reloj s 5 queda una sombra de la toma anterior dentro de la pantalla del juego.
- **Etiquetas que suman un dato:** "UN JUEGO DE 1985", "24 CUADROS", "160 S REALES", "400 = 2:40"; "HACE 66 AÑOS" + 1960, "MITAD Y MITAD", "LA CAJA DE 1985", "EL PLAN ORIGINAL".
- **Bucle:** Mario reloj termina en el mismo contador rojo; Bowser en la misma hoja con el buey.
- **Volumen:** −16.6 / −16.3 dB de media, pico −1.4 dB; 1080×1920, 30 fps, nítidos. La mascota no tapa texto (en el último cuadro de Bowser roza la esquina de la hoja, sin tapar nada).
- **Sin personajes ni logos reconocibles:** buey y tortuga genéricos dibujados en una hoja, silueta sin rasgos, pantalla de juego genérica (bloques y colinas). Bien.

## Problemas encontrados

1. **Mario reloj es casi todo el mismo contador rojo.** En 6 de 11 cuadros (s 0, 2, 20, 30, final y parte de s 15) se ve la misma caja de 7 segmentos; el juego solo aparece en el s 5. Pasa el medidor (los números cambian), pero la imagen se siente igual. Los 3 Shorts con más % visto muestran el juego (marcianos, laberinto, nivel roto) en casi todas las tomas.
2. **Subtítulos cortados a media idea (cuarto día seguido):** Mario reloj "los 400 son dos minutos" (s 25, falta "y 40 segundos": el número queda incompleto), "en la esquina," (s 5); Bowser "Y eso no es" (s 25). Mejoró (ya no hay "de"/"para" sueltos en estos cuadros), pero sigue.
3. **Golpe de luz para pasar el medidor y la misma imagen repetida (Bowser):** la silueta del buey se usa en el póster (s 15), en la escena de la película (s 10) y en la caja de 1985 (s 30), donde la voz habla del dibujante. La caja de 1985 debería mostrar algo distinto (la tortuga ya hecha, el cambio).
4. **Centro con poco (Bowser s 25):** signos "? ! ?" y un caparazón chiquito para "Y eso no es lo más raro". Es el giro, pero la imagen no dice nada.
5. **Restos transparentes en las transiciones (Bowser s 3; Mario reloj s 5 y s 20):** la hoja del buey transparente sobre el castillo, un rectángulo borroso de la toma anterior dentro de la pantalla del juego y una forma amarilla gigante detrás de "24 CUADROS".
6. **El gancho de Mario reloj se queda en la misma imagen del s 0 al s 3:** solo cambian los números del contador (400 → 378); la escena nueva entra recién en el s ~4. El medidor lo da por bueno.

## Guion y voz (leído en las notas)

- Mario reloj: ~92 palabras en 34.7 s, 1 pausa; el porqué ("cuatro décimas") llega en el s 20.5. Frases cortas; "cuatro décimas" y "2 minutos y 40" son lo más difícil y la voz los tiene escritos en palabras.
- Bowser buey: ~95 palabras en 37.5 s, 1 pausa; quién lo cambió llega en el s 20. "Yoichi Kotabe" y "Miyamoto" son nombres japoneses que la voz sintética puede leer raro; la nota dice que se puso ayuda de pronunciación. "Tezuka dijo" se dejó fiel a la fuente.
- Ninguno se pudo escuchar desde la sesión (voz sintética); las notas lo dicen. La producción corrió el medidor en los dos y anotó los intentos (1 y 2).

## Qué tienen los mejores y les falta a los peores

- **Mejores por % visto** (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Pac-Man 256 81 %; y Mario clases entra con 71 %): un secreto que **se ve en el juego** desde el cuadro 0 y un final que regresa a la primera imagen. Space Invaders y fantasmas tienen volumen más bajo (−22 dB) y letra chica: no es el pulido, es el secreto.
- **Peores** (Zelda nombre 35 %, bug con alas 39 %, Doom traición 43 %, Tetris creador 43 %, Los Sims 44 %): anécdota de un nombre o un creador; en el cuadro 0 hay un símbolo (corona, "$0", etiqueta), no el juego. Doom traición tiene 1 solo cambio en 39 s.
- Los Shorts nuevos ya tienen el piso (gancho legible, cambio antes del s 2, ritmo, bucle, volumen, transiciones mejores). Lo que falta: mostrar el juego en más tomas (no solo un ícono que se repite), subtítulos en frases completas, y que lo que cuenta el medidor sean tomas nuevas, no solo destellos.

## Qué mejorar (resumen para la guía)

1. El juego (o el objeto del secreto) en pantalla en la mayoría de las tomas, sin repetir el mismo dibujo en más de 2 escenas.
2. Subtítulos en frases completas; nunca un número partido ("dos minutos" sin "y 40 segundos").
3. Cada cambio que cuenta el medidor es una toma u objeto nuevo; el golpe de luz se suma, no reemplaza.
4. El giro ("y eso no es lo más raro") con una imagen que adelanta el dato nuevo, no solo signos.
5. Transiciones sin restos transparentes de la toma anterior.

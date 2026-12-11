# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-11** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 54 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 5, 10, 15, 20, 25, 30 y el último (más 1.5, 2.5, 3.5 y 4.5 s en el gancho de los nuevos); volumen con `volumedetect`; duración con `ffprobe`.

Revisados hoy a fondo: los **2 Shorts publicados desde la revisión anterior** (Mario 64 pide 70 estrellas y se pasa con 0, 11 dic 11:56; Pokémon Rojo tiene un ataque al revés, 11 dic 16:14). También se volvieron a mirar los 3 mejores por % visto con .mp4 (Space Invaders 128 %, Pac-Man fantasmas 84 %, Pac-Man 256 81 %) y los 3 peores (Zelda nombre 35 %, Tetris creador 43 %, Doom traición 43 %); siguen como se anotó antes (resumen abajo).

## Ritmo (medidor)

- **Pasan 23 de 54.** Los **12 últimos Shorts pasan**. Mario 64: 18 cambios, hueco 4.8 s, **1.er render**. Pokémon ataque al revés: 17 cambios, hueco 3.1 s (el más corto del canal), **1.er render**. Los dos se mueven en el primer segundo.
- **Lo que dicen los números del ritmo:** PASA 62.4 % visto (19) vs NO PASA 56.6 % (31): 5.8 puntos. Con el mismo motor (desde el 29 nov): 61.1 % (8) vs 55.9 % (13). Por cambios: 10+ 62.0 % (22), 6–9 57.2 % (15), 0–5 55.2 % (13): 6.8 puntos. Sigue sin llegar a 10. Pac-Man cruces (PASA) entra con 64 % y Pokémon Go (PASA) con 57 %.

## Lo que ya está bien en los 2 Shorts nuevos

- **Gancho en el cuadro 0:** "MARIO 64: 0 ESTRELLAS" (blanco + amarillo) y "POKÉMON: ATAQUE AL REVÉS" (blanco + lima), letra enorme, completo, franquicia primero, buen contraste.
- **Subtítulos (punto 2 de ayer): mejoró.** Ya no hay grupos cortados a media idea en los cuadros revisados: "El propio juego te avisa:", "la escalera nunca se acaba.", "en menos de siete minutos.", "Pero no es mala suerte.", "Debía multiplicarlos por cuatro.". Los cortes caen en punto o dos puntos.
- **Etiquetas que suman un dato:** "SEMANAS DE JUEGO", "MENOS DE 7 MIN", "CARTUCHO ORIGINAL", "×4 → ÷4", "PROMETE MÁS CRÍTICOS".
- **No se repite el mismo dibujo en más de 2 escenas** (punto 1 de ayer): Mario 64 usa la escalera 2 veces (s 10 y 30); Pokémon repite flecha + cartucho solo en el gancho y el bucle.
- **Bucle:** Mario 64 termina en el "0" rojo del inicio ("pero se termina con cero"); Pokémon en la misma flecha hacia abajo sobre el cartucho.
- **Volumen:** −16.3 / −16.5 dB de media, pico −1.4 dB (igual que los anteriores); 1080×1920, nítidos.
- **Sin personajes ni logos reconocibles:** estrella, escalera y una bolita verde genérica; cartucho rojo sin marca, menú de batalla genérico, dos bolitas con cara. Bien.

## Problemas encontrados

1. **Etiquetas encimadas otra vez (Pokémon s 20 y s 25).** Al cambiar de toma, la etiqueta vieja sigue visible encima de la nueva: "BAJAN, NO SUBEN" debajo de "EL PLAN ORIGINAL" y "UNA INSTRUCCIÓN AL REVÉS" debajo de "CADA BATALLA": no se lee ninguna. En el s 3.5 la flecha y el cartucho del gancho siguen transparentes encima del menú. En el s 20 el texto "CRÍTICOS" queda fantasma sobre el código. Es el mismo problema de transiciones que el 9 y 10 dic.
2. **Escena casi vacía y sin contraste (Mario 64 s 10).** Para "la escalera nunca se acaba" el fondo es gris claro con niebla, la escalera casi blanca y la etiqueta "ESCALERA INFINITA" diminuta y gris: no se lee. Es justo el dato que hay que ver.
3. **El gancho de Mario 64 tarda en cambiar.** El "70" se queda igual del s 0 al s ~3.5 (solo brilla); el derrumbe a "0" llega en el s ~4. Lo que ya estaba corregido ("algo grande cambia antes del s 2") se perdió en este Short. Pokémon sí gira la flecha en el s ~2.5.
4. **Subtítulo encima del objeto (Mario 64 s 15; Pokémon s 5).** La caja "Así que todos juntamos estrellas" pisa la parte de arriba del calendario; "y promete más golpes críticos." pisa el borde del menú. Además el menú de Pokémon se sale por la derecha del cuadro.
5. **La mascota toca el texto (Mario 64 s 20):** el "!" de la mascota se pega a la "M" de "MENOS DE 7 MIN". Leve.
6. **Centro vacío (Pokémon s 10):** "EL PLAN" y "1. FOCO ENERGÍA" arriba y abajo un aro vacío sobre el piso verde: medio cuadro sin nada.

## Guion y voz (leído en las notas)

- Mario 64: ~100 palabras en 38.6 s (en el límite de la guía), 1 pausa; el porqué (salto de espaldas) llega en el s 21. Cambiaron una línea de la cola para que el 70 sea el mensaje del juego (fiel a la fuente). "Super Mario 64" y "70" son fáciles para la voz.
- Pokémon: ~95 palabras en 33.8 s, 1 pausa; el porqué (×4 que quedó ÷4) llega en el s ~20-24. "Foco Energía" se lee bien. Frases cortas, varias terminan en dos puntos ("O sea:", "Así que sí:") para el remate.
- Ninguno se pudo escuchar desde la sesión (voz sintética). La producción corrió el medidor en los dos y pasaron al 1.er render.
- **Proceso:** Metricool rechazó los dos Shorts del 11 dic por **límite de la cuenta** ("You have reached your Metricool account limit"). Salieron por Zapier, tarde: Mario 64 a las 11:56 (no 10:00) y Pokémon a las 16:14 (no 16:00).

## Qué tienen los mejores y les falta a los peores

- **Mejores por % visto** (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Pac-Man 256 81 %): el secreto **se ve en el juego** desde el cuadro 0 (marcianos que aceleran, fantasmas en el laberinto, el nivel roto) y la imagen cambia con el dato; final que vuelve a la primera imagen. Space Invaders y fantasmas tienen letra más chica y volumen más bajo (−22 dB): no es el pulido, es el secreto visible.
- **Peores** (Zelda nombre 35 %, Tetris creador 43 %, Doom traición 43 %): anécdota de un nombre o un creador, o un solo plano largo (Doom: 1 cambio en 39 s). En el cuadro 0 hay un símbolo (corona, "$0"), no el juego.
- Los Shorts nuevos ya tienen el piso (gancho legible, ritmo, subtítulos en frases completas, bucle, volumen). Lo que falta: transiciones limpias (sin etiquetas encimadas), que la escena del dato clave se lea (contraste) y que el gancho cambie antes del s 2.

## Qué mejorar (resumen para la guía)

1. Transiciones limpias: la etiqueta y la toma anterior desaparecen del todo antes de que entre la nueva (nunca dos etiquetas a la vez).
2. La escena del dato clave con fondo oscuro o de color fuerte y la etiqueta grande; nada de niebla clara con texto gris.
3. Algo grande cambia en el gancho antes del s 2 (el número cae, la flecha gira).
4. Subtítulo y objeto principal sin pisarse; nada se sale del cuadro.
5. El juego (o el objeto del secreto) en la mayoría de las tomas; el giro con una imagen que adelanta lo que viene, no un centro vacío.

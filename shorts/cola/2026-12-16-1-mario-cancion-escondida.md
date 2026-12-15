# Guion en cola — 2026-12-16 #1: Mario esconde una canción si no juegas

**Título:** Mario esconde una canción si no juegas 🎵 (40 caracteres)
Truco: si pierdes y no tocas nada por dos minutos y medio, la música cambia sola a una melodía de 19 notas que se repite escondida en muchos otros juegos de la misma compañía.
Enfoque: un secreto que solo aparece cuando el jugador deja de jugar, y que es el mismo en muchos juegos distintos.
Categoría: Comunidad y cultura
Fórmula de gancho: **secreto de diseño** (además se puede probar).
Prueba corta: sí (16 dic es par: 25-30 s, 70-80 palabras).

**Primera línea (0-3 s, 9 palabras):** "Mario esconde una canción que solo suena sin jugar."
Para la voz: "Mário", "Lúigis Mánshon" no se dice (solo va en chip).

**Texto en pantalla del gancho:** MARIO ESCONDE UNA CANCIÓN (resalta "CANCIÓN")

## Guion con marcas de tiempo
Unas 78 palabras, ~28 s (voz es-419, velocidad 1.04-1.10). 9-10 tomas. Técnica: PIXEL ART (Game Boy): `motor.RETRO["on"] = True`. Sin ningún muñeco que represente a Mario: los protagonistas son una consola portátil inventada, un reloj y notas musicales.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Mario esconde una canción que solo suena sin jugar." | Cuadro 0 = lo más fuerte: control gigante con telaraña y una nota musical enorme que sale de él latiendo; en el s 1.5 la nota se parte en una fila de notas que cruza la pantalla. |
| 3-7 s | "Y la puedes sacar tú: pierde, y suelta el control." | Segunda sorpresa con el mismo objeto: las notas se apagan de golpe, letrero "GAME OVER" en píxeles y el control cae con rebote. Chip "SUÉLTALO". |
| 7-11 s | "En Super Mario Land 2, quédate en la pantalla de Game Over." | El letrero GAME OVER en una consola portátil genérica (morada, forma inventada); chip "NO TOQUES NADA". |
| 11-15 s | "Pasa un minuto. Pasan dos. Nada." | Reloj grande que corre 0:00 → 2:00; `reloj_arena`; Glitch dormido/duda "¿Ya?". |
| 15-19 s | "Pero a los dos minutos y medio… la música cambia." | El cambio más fuerte: el reloj llega a 2:30, golpe de color, las notas vuelven en fila (19 notas contadas 1 → 19). Chip "19 NOTAS". |
| 19-24 s | "Y la misma melodía está escondida en Zelda, en Animal Crossing y en Mario Kart 8." | Tres cartuchos genéricos de colores distintos (texto ZELDA / ANIMAL CROSSING / MARIO KART 8) que se abren y sueltan la MISMA fila de notas. |
| 24-27 s | "Es la firma secreta del que hacía la música." | Partitura genérica con un garabato de firma al final; chip "SU FIRMA". |
| 27-30 s | "Por eso Mario esconde una canción que solo suena sin jugar." | Regresa el control gigante con la nota latiendo. |

**Ojo con el audio:** NO reproducir ni imitar la melodía real (tiene derechos). Al "cambiar la música" usar solo un ding/`magia` y el modo de música del motor.
**Final en bucle:** repite la primera frase con "Por eso…" y la imagen del cuadro 0.
**Comentario fijado:** "¿Aguantarías dos minutos y medio sin tocar nada? 🎵"

## Checklist
- [x] "Mario" es la primera palabra; un solo dato (la canción escondida). Título 40 caracteres, afirmación, una emoji.
- [x] s 3-8 sin año, creador ni "Se llama…": la prueba que puede hacer el jugador. El porqué (la firma) llega en el s ~24.
- [x] Truco distinto: lo más cercano es "Atari tuvo un secreto que ni Atari conocía" (2 dic: un nombre en un cuarto secreto, por protesta); aquí es una melodía que solo suena si esperas y que se repite en muchos juegos. No es "el juego te ayuda o te engaña".
- [x] Categoría distinta a la del Short anterior (Pikachu, Secretos de desarrollo).
- [x] Nada de Mario, Zelda ni logos: solo control, consola inventada, reloj, notas y cartuchos genéricos con texto.

## Descripción
Hay una melodía escondida en un juego de Mario que solo aparece cuando dejas de jugar. Fuente: Super Mario Wiki y Vida Extra. #Mario #Nintendo #SuperMario #DatosCuriosos #Shorts

**Etiquetas:** mario, super mario land 2, cancion secreta nintendo, totaka song, cancion escondida mario, zelda secretos, animal crossing secretos, mario kart 8 secretos, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 15 dic 2026)
- Suena en la pantalla de Game Over de Super Mario Land 2 tras unos 2:30 (2:34): Super Mario Wiki https://www.mariowiki.com/Totaka%27s_Song · Vida Extra https://www.vidaextra.com/musica/totakas-song-la-melodia-oculta-en-los-juegos-de-nintendo
- Tiene 19 notas: Super Mario Wiki · Vida Extra · Wikipedia https://en.wikipedia.org/wiki/Kazumi_Totaka
- Está en Zelda: Link's Awakening, Animal Crossing y Mario Kart 8: Wikipedia (tabla de juegos) · SVG https://www.svg.com/312708/the-music-easter-egg-thats-hidden-in-dozens-of-nintendo-games/
- Es un easter egg de su compositor, Kazumi Totaka, en casi todos los juegos en que trabajó: Wikipedia · Vida Extra. "Firma secreta" es nuestra forma de decirlo, no una cita.
- Ojo: no decir "en todos los juegos de Nintendo" ni un número exacto de juegos (las fuentes dan 15, 20 o 24).

## Inspiración
- Outlier propio (paso 10.3): "Super Mario Bros. 3 nunca pasó de verdad 🎭" (3,436 vistas, ~2.5× el promedio de 14 días): mismo tipo de gancho (un juego de Mario con algo escondido que no notaste), otro juego y otro dato.
- Reglas 8 ("esconde") y 9 (algo que el jugador puede probar) de outliers.

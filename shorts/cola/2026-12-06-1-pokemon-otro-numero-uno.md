# Guion en cola — 2026-12-06 #1: Pokémon tiene otro número 1 escondido

**Título:** Pokémon tiene otro número 1 escondido 🔢 (38 caracteres)
Truco: la lista que ves no es la que usa el juego: adentro del cartucho hay otra, ordenada como los fueron programando, y su número 1 es un monstruo que en tu lista está en el puesto 112.
Enfoque: la lista secreta del código, que no coincide con la lista oficial que ve el jugador.
Categoría: Secretos de desarrollo
Fórmula de gancho: **número que no cuadra** (1 contra 112), con la estructura de gancho de Mario 3 ("[juego famoso] + negación de lo que crees": "Super Mario Bros. 3 nunca pasó de verdad").

**Primera línea (0-3 s, 9 palabras):** "Pokémon tiene otro número 1, y no es Bulbasaur."
Para la voz: "Pokémon" (Pokemon), "Bulbasaur" (Bulbasáur), "Pikachu" (Pikachú), "Rhydon" (Ráidon), "Pokédex" (Pokedéx), números con letra.

**Texto en pantalla del gancho:** POKÉMON TIENE OTRO NÚMERO 1 (resalta "1")

## Guion con marcas de tiempo
Unas 95 palabras, ~35 s (voz es-419, velocidad 1.05-1.1).

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Pokémon tiene otro número 1, y no es Bulbasaur." | Un "#1" gigante dorado que gira y se parte en dos, con una lista de tarjetas numeradas que corre detrás; mascota sorprendida. Texto POKÉMON TIENE OTRO NÚMERO 1. |
| 3-7 s | "En tu Pokédex, Bulbasaur abre la lista. Pero esa lista es para ti." | Libreta roja genérica (sin el diseño de la Pokédex) que se abre: tarjetas #001, #002, #003 en fila, con una silueta de huevo en cada una; chip "TU LISTA". |
| 7-11 s | "Adentro del cartucho de Rojo y Verde hay otra lista." | Zoom fuerte a un cartucho genérico sin etiqueta que se vuelve transparente; adentro, filas de casillas brillantes. Chip "LA DEL JUEGO". |
| 11-16 s | "Y ahí el orden parece un desastre… porque sigue el orden en que los fueron programando." | Las tarjetas se barajan solas y se reacomodan en otro orden (números saltados: #4, #21, #84…); flechas de "programado 1.º, 2.º, 3.º". |
| 16-21 s | "Pero el más famoso no está ni cerca del principio." | Una tarjeta con un rayo amarillo (sin dibujar a Pikachu) se aleja hasta el fondo de la fila; chip "NI CERCA". |
| 21-28 s | "¿Y el número 1 de verdad? Rhydon, el 112 de tu lista. Uno de los primeros que se dibujaron." | El cambio visual más fuerte: la casilla #1 del código se ilumina; una tarjeta con "112" vuela y se encaja en el #1, con destellos. Nada de dibujar a Rhydon: solo la tarjeta con el número y un lápiz que traza una silueta de huevo. |
| 28-32 s | "Para ti es el 112. Para el juego, siempre fue el primero." | Pantalla partida: a la izquierda la libreta con "#112", a la derecha el cartucho con "#1". |
| 32-35 s | "Por eso Pokémon tiene otro número 1, y no es Bulbasaur." | Regresa el "#1" dorado del inicio; texto POKÉMON TIENE OTRO NÚMERO 1. |

**Final en bucle:** repite la primera frase con "Por eso…".
**Pregunta para comentario fijado:** "¿Cuál pondrías tú de número 1? 🔢"

## Checklist
- [x] "Pokémon" es la primera palabra.
- [x] Un solo dato (la lista interna del código y su número 1); quién es el número 1 llega en el s 21-22.
- [x] Algo cambia cada 2-4 s (9 tomas); 1 pausa "…", ninguna en la primera frase.
- [x] Cierre en bucle; sin pedir suscripción.
- [x] Título sin fecha, <50 caracteres, afirmación, una emoji, ninguna palabra en mayúsculas.
- [x] No es de "el juego te ayuda o te engaña en secreto".
- [x] Truco distinto a Mew 300 bytes (personaje metido en el hueco que sobró), MissingNo (error que daba objetos) y Pokémon millón de manos (multitud jugando).
- [x] Nada de Pokémon dibujados, Poké Ball, Pokédex con su diseño ni logos: tarjetas con números, huevos y un rayo genérico.
- [x] Cuidado con la fuente: el guion dice "uno de los primeros que se dibujaron" (Sugimori nombra a Rhydon, Clefairy y Lapras; Guinness dice que Rhydon fue el primero). Por eso se descartó en la cola del 25 nov la versión "Rhydon fue EL primero".

## Descripción
La lista que ves en Pokémon no es la única: el juego guarda otra, y empieza por alguien que no esperas. #Pokemon #Videojuegos #Curiosidades #DatosCuriosos #Shorts

**Etiquetas:** pokemon, primer pokemon, pokemon rojo y verde, numero interno pokemon, pokedex, secretos de pokemon, curiosidades gamer, datos curiosos videojuegos, game freak, pokemon curiosidades

## Fuentes (2 por dato, revisadas el 5 dic 2026)
- The Cutting Room Floor, "Pokémon Red and Blue/Internal Index Number": el índice 001 es Rhydon (#112 de la Pokédex); el número interno "representa el orden en que se programó en el juego" (en su mayoría). https://tcrf.net/Pok%C3%A9mon_Red_and_Blue/Internal_Index_Number
- Fandom, "The First Pokemon Ever Created Isn't What You Think": "Rhydon listed as the first Pokemon in Pokemon Red and Green's programming data". https://www.fandom.com/articles/1163-the-first-pokemon-ever-created-isnt-what-you-think
- Guinness World Records, "First Pokémon character": "the first Pokémon character ever was the rhino-like Rhydon designed by artist Ken Sugimori". https://www.guinnessworldrecords.com/world-records/118127-first-pokemon-character
- SVG, "The First Pokémon Ever Designed Aren't What You Think" (entrevista de Ken Sugimori traducida por GlitterBerri): "The first Pokémon were Rhydon, Clefairy, and Lapras"; Pikachu "isn't even remotely close". https://www.svg.com/616521/the-first-pokemon-ever-designed-arent-what-you-think/
- Nota: no se dice el número interno exacto de Pikachu (84) ni de Bulbasaur (153) porque solo TCRF los trae.

## Inspiración
- **Mi propio outlier (paso 10.3):** "Super Mario Bros. 3 nunca pasó de verdad 🎭" lleva 2,255 vistas en 32 h, más del doble del promedio del canal (~1,100): misma estructura de gancho (juego famoso + "no es lo que crees"), otra franquicia top y otro truco.
- Reglas 2 y 5 de "Aprendizajes diarios" (contradicción en el título: "otro número 1"; prometer un detalle sin decir cuál) y regla 1 de "Aprendizajes de mis propios videos" (franquicia top).

# Guion en cola — 2026-12-19 #1: Pokémon tiene un número antes del 1 (responde un comentario)

**Título:** Pokémon tiene un número ANTES del 1 🐰 (37 caracteres)
Truco: hay un personaje al que le dieron el cero para que saliera antes que los tres iniciales, y el propio juego explica que es para contagiarte su suerte.
Enfoque: un número que no debería existir en la lista oficial que ve el jugador, y la razón que da el juego.
Categoría: Récords y números
Fórmula de gancho: **número que no cuadra** (misma estructura que "Pac-Man tiene un nivel que no se puede pasar").
Prueba corta: no (19 dic es impar: 30-40 s).
**Respuesta a comentario: Ugz_wi8bQcHX-tQPYRd4AaABAg (GmvFUsGnzbM)** — es el Short "Pokémon tiene otro número 1 escondido 🔢" (6 dic). El comentario dice: "De hecho NO EXISTE pokemon #1…". Nunca el nombre, el usuario ni la foto de quien comentó.

**Primera línea (0-3 s, 9 palabras):** "Pokémon tiene un número que va antes del 1."
Para la voz: "Pokémon" y "Victini" (Victíni); los números con letra ("uno", "cuatrocientos noventa y cuatro").

**Texto en pantalla del gancho:** EL POKÉMON NÚMERO 0 (resalta "0")

## Guion con marcas de tiempo
97 palabras, ~35 s (voz es-419, velocidad 1.05-1.10). 11-12 tomas. Técnica: **normal** (Pokémon Negro y Blanco, 2010-2011; no es 8/16 bits).

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Pokémon tiene un número que va antes del 1." | Cuadro 0 = lo más fuerte: un "0" gigante que empuja a un "1" y lo tira de la fila; sobre ellos, burbuja de comentario con "De hecho NO EXISTE pokemon #1" y el letrero "UN SEGUIDOR NOS CORRIGIÓ". La burbuja va debajo del texto del gancho, sin ocupar y 300-820. Cambio grande antes del s 2.5: el 1 sale volando y el fondo cambia de color. |
| 3-6 s | "Es el cero, y sale antes que los tres iniciales." | El MISMO 0 gigante sigue, del mismo tamaño, y de su hueco se asoma un conejo con chispas de fuego; detrás llegan 1, 2 y 3 empujándose. Chip "000". |
| 6-11 s | "En Pokémon Negro y Blanco abres la lista, y ahí está, solito." | `carpeta()` que se abre y sale la tarjeta 000 antes que todas. Chip "REGIÓN TESELIA". |
| 11-16 s | "Pero no podías atraparlo sin un boleto que se regaló unas semanas." | Un boleto enorme con sello y un calendario que pierde hojas; se cierra un barco en el muelle. Chip "2011". Glitch duda → sorpresa (mínimo 3.5 s). |
| 16-20 s | "Y en la lista grande, ese mismo Pokémon es el 494." | Golpe visual: la tarjeta 000 se voltea y por atrás dice 494; el conejo, confundido. Chip "MISMO CONEJO". |
| 20-23 s | "Entonces… ¿por qué le dieron el cero?" | `camara()` se acerca al 0 hasta que llena la pantalla; adentro se ve una luz. |
| 23-28 s | "Te lo dice la profesora del juego: para contagiarte su poder de ganar." | `persona()` científico con una libreta; del 0 sale un brillo que le llega al jugador (`persona()` civil) y este festeja. Chip "SUERTE INCLUIDA". |
| 28-31 s | "Se llama Victini, el Pokémon de la victoria." | El conejo con `poder("fuego")` sobre un podio, `trofeo()`. Chip "0.4 METROS". Glitch feliz. |
| 31-35 s | "Así que tenías algo de razón: Pokémon tiene un número que va antes del 1." | Vuelve la burbuja del comentario, ahora con una palomita, y el 0 empuja al 1 como en el cuadro 0. |

**Final en bucle:** la última frase repite el gancho y regresa el 0 empujando al 1.
**Comentario fijado:** "¡Gracias por la corrección! ¿Qué secreto quieres que respondamos el próximo sábado? 👇"
**Para el aviso a Dany:** el comentario respondido está en https://www.youtube.com/watch?v=GmvFUsGnzbM (6 dic, "De hecho NO EXISTE pokemon #1…"). Video relacionado: Pokémon tiene otro número 1 escondido 🔢 (ese mismo enlace).

Base: Victini → conejo real (`animal("conejo")`, colores naturales: gris o café) con `poder(..., "fuego")` aparte; nunca crema con orejas naranjas, orejas en "V" ni alas · profesora → `persona()` científico · jugador → `persona()` civil. Nada de Poké Ball, Pokédex con su diseño ni logos.

## Checklist
- [x] "Pokémon" es la primera palabra; un solo dato (el número cero). Título 37 caracteres, afirmación, una palabra en mayúsculas, una emoji.
- [x] s 3-8 con el mismo 0 del gancho haciendo algo nuevo, sin año ni creador. El porqué llega en el s ~23.
- [x] Truco distinto. Lo más cercano: "Pokémon tiene otro número 1 escondido" (6 dic): aquel era el orden INTERNO del código (el 112 es el 1 de la máquina); este es la lista oficial que sí ve el jugador, con un cero puesto a propósito y su explicación dentro del juego. Es la continuación natural porque responde al comentario de ese video. Pasaron 13 días (la regla de enfoque mira 7).
- [x] Categoría distinta a la de Tetris (Secretos de desarrollo). No es de "el juego te ayuda o te engaña en secreto".
- [x] No decir "el único Pokémon con cero" como dato oficial ni "casi nadie lo tiene": no hay dos fuentes buenas.

## Descripción
Un seguidor nos corrigió y tenía algo de razón: en una lista de Pokémon, el 1 no es el primero. Fuente: Bulbapedia y GamesRadar. #Pokemon #Videojuegos #PokemonNegro #DatosCuriosos #Shorts

**Etiquetas:** pokemon, pokemon numero 0, victini, pokemon 000, pokemon negro y blanco, pokedex, curiosidades pokemon, secretos pokemon, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 18 dic 2026)
- 000 en la lista de Teselia y 494 en la nacional: Bulbapedia https://bulbapedia.bulbagarden.net/wiki/Victini_(Pokémon) · GamesRadar https://gamesradar.com/pokemon-black-and-white-pokedex-victini
- Sale antes que los iniciales (Snivy es el 1 de esa lista): Pokémon GO Hub https://pokemongohub.net/post/article/opinion/why-is-victini-before-snivy-in-the-pokedex/ · Sportskeeda https://sportskeeda.com/pokemon/why-victini-dex-number-0-pokemon-black-white
- La razón, en palabras de la profesora ("a special number: zero", para compartir su poder de victoria con el entrenador): Bulbapedia, frases de la profesora https://bulbapedia.bulbagarden.net/wiki/Professor_Juniper/Quotes · texto del propio juego https://projectpokemon.org/rawdb/black2/msg2/300.php (esta es de Negro 2; es la razón que da el JUEGO, los creadores nunca la explicaron: por eso se dice "te lo dice la profesora del juego").
- Solo con el Liberty Pass, repartido por tiempo limitado (Estados Unidos: 6 mar-10 abr 2011; Europa: hasta el 22 abr): GamesRadar https://www.gamesradar.com/uk/victini-wi-fi-distribution-announced-for-us-pokemon-black-and-white-release · Pokémon Database https://pokemondb.net/news/38/victini-event-on-black-white-release
- "Pokémon de la victoria": texto del juego (arriba) · Bulbapedia. Mide 0.4 m: Bulbapedia (letrero; si no se confirma con otra fuente al producir, quitarlo).

## Inspiración
- Outlier propio: "Pac-Man tiene un nivel que no se puede pasar 👾" (2,913 vistas, ~2× del promedio de 14 días): "[juego] tiene + algo que no debería existir".
- Regla 13 de CLAUDE.md (sábado: responder un comentario) y regla 2 de outliers (contradicción en el título).

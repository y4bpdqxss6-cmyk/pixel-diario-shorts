# Guion en cola — 2026-12-18 #2: Tetris no te da las piezas al azar

**Título:** Tetris NO te da las piezas al azar 🧱 (36 caracteres)
Truco: las piezas salen de una bolsa con una de cada una; hasta que se vacía no se rellena, así que nunca puedes esperar más de doce por la que te falta.
Enfoque: una regla de reparto que el jugador puede comprobar contando con los dedos.
Categoría: Secretos de desarrollo
Fórmula de gancho: **secreto de diseño** (lo tenías enfrente y lo puedes contar).
Prueba corta: sí (18 dic es par: 25-30 s, 70-80 palabras).

**Primera línea (0-3 s, 11 palabras):** "Tetris nunca te da las piezas al azar, aunque lo parezca."

**Texto en pantalla del gancho:** TETRIS NO ES AL AZAR (resalta "AZAR")

## Guion con marcas de tiempo
80 palabras, ~29 s (voz es-419, velocidad 1.04-1.10). 10-11 tomas. Técnica: **normal** (habla de los Tetris de hoy). Las piezas son figuras de 4 cubos redondeados con **colores propios del canal, distintos a los del juego** (p. ej. la larga en magenta, la cuadrada en violeta), sin el marco, el logo ni la pantalla de Tetris.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Tetris nunca te da las piezas al azar, aunque lo parezca." | Cuadro 0 = lo más fuerte: una bolsa de tela enorme que se sacude y escupe una pieza gigante tras otra; un dado al lado, tachado. |
| 3-7 s | "Empieza una partida y cuenta siete: ninguna se repite." | La MISMA bolsa, mismo tamaño: salen las siete piezas y se forman en fila con contador 1 → 7. Chip "LOS TETRIS DE HOY" (obligatorio: los viejos sí eran al azar). |
| 7-11 s | "¿Las siete que siguen? Otra vez, una de cada una." | Otra tanda de siete cae debajo; líneas de luz unen cada pieza con su gemela. Chip "SOLO CAMBIA EL ORDEN". |
| 11-16 s | "Pero si todo está tan ordenado… ¿por qué nunca llega la larga?" | El cambio más fuerte: fondo rojo, una torre de cubos con un hueco angosto a un lado; una `persona()` civil desesperada. Glitch duda → sorpresa (mínimo 3.5 s). |
| 16-20 s | "Sí llega: entre una y otra caben, máximo, doce piezas." | Dos piezas largas en las orillas y doce chicas en medio; contador a 12. Chip "EL PEOR CASO". |
| 20-25 s | "Es que mete las siete en una bolsa, y no la rellena hasta vaciarla." | `camara()` se abre: se ve el interior de la bolsa, se vacía, y solo entonces caen siete nuevas. Chip "TRUCO DE 7". |
| 25-29 s | "Así que no es mala suerte: Tetris nunca te da las piezas al azar." | La larga cae en el hueco de la torre y la limpia; corte a la bolsa del cuadro 0. Glitch feliz. |

**Final en bucle:** la última frase repite el gancho y vuelve la bolsa sacudiéndose.
**Comentario fijado:** "¿Cuál pieza odias más: la S o la Z? 👇"

Base: no hay personajes; jugador → `persona()` civil. Piezas → figuras de cubos con colores propios. Bolsa, piezas, torre y dado → ya están en el motor desde el 18 dic: `bolsa()`, `pieza()`, `torre()`, `dado()` y `arco()` (regla 7 de "Estilo de ilustración"); no los dibujes a mano.

## Checklist
- [x] "Tetris" es la primera palabra; un solo dato (la bolsa de siete). Título 36 caracteres, afirmación, una palabra en mayúsculas.
- [x] s 3-8 con la misma bolsa del gancho, sin año ni creador. El porqué llega en el s ~20.
- [x] Truco distinto. Lo más cercano: "Pokémon tiene un color que casi nunca sale" (7 dic: una probabilidad diminuta); aquí es lo contrario: el juego quita la suerte. Los otros Tetris del canal fueron del creador sin cobrar (15 nov) y del cartucho en el espacio (5 dic).
- [x] Categoría distinta a la de Ms. Pac-Man (Historia u origen). Cuenta como el único de "el juego te ayuda o te engaña en secreto" de la semana: no hay otro en los últimos 7 días ni en la cola. **No meter otro de ese tipo hasta el 25 dic.**
- [x] Sin logo, marco ni colores del juego.

## Descripción
Cuenta siete piezas en tu próxima partida y vas a ver el truco. Pasa en los Tetris modernos; los primeros sí eran al azar. Fuente: Tetris Wiki y Hard Drop. #Tetris #Videojuegos #SecretosDeVideojuegos #DatosCuriosos #Shorts

**Etiquetas:** tetris, tetris secreto, tetris piezas al azar, 7 bag tetris, trucos tetris, tetris curiosidades, pieza larga tetris, como funciona tetris, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 17 dic 2026)
- Las siete piezas salen revueltas "como de una bolsa" y hasta repartirlas todas no se arma otra; lo usan los juegos de la marca que siguen la guía oficial: Tetris Wiki https://tetris.fandom.com/wiki/Random_Generator?oldid=5216 · Hard Drop https://harddrop.com/wiki/Bag
- Máximo 12 piezas entre una larga y la siguiente: Tetris Wiki · Hard Drop · https://dinogame.gg/blog/how-tetris-randomizers-work/
- Los viejos no: la primera versión repartía sin control (FlowingData https://flowingdata.com/2019/09/23/history-of-tetris-randomizers) y el de NES es famoso por sus sequías de piezas largas (dinogame.gg). Por eso es obligatorio el chip "LOS TETRIS DE HOY".
- Ojo: el orden dentro de cada bolsa sí es al azar; por eso el chip "SOLO CAMBIA EL ORDEN". No decir "siempre salen en el mismo orden". "Empieza una partida": contar siete a media bolsa sí puede repetir.

## Inspiración
- Reglas 9 y 10 de outliers (algo que el jugador puede probar, explicado paso a paso) y los outliers de hoy que enseñan algo para hacer en el juego (Gamer Zone Retro ~8.2×, Sasquatch Gaming ~17.4×, Onaga ~5.7×).
- Tema #48 de `temas.md`; regla 6 de mis propios videos ("secreto de diseño" antes que "el juego te engaña").

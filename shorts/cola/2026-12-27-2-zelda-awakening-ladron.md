# Guion en cola — 2026-12-27 #2: Zelda Link's Awakening: ¿Qué pasa si robas en la tienda?

**Título:** Zelda Link's Awakening: ¿Qué pasa si robas en la tienda? 🏪 (58 caracteres; regla 21: "¿Qué pasa si…?", máximo 60)
Truco: si te sales de la tienda sin pagar, el juego te cambia el nombre para siempre por "ladrón" y el tendero te elimina de un rayo si vuelves.
Enfoque: una acción que cualquiera intentó de niño (robar) y el castigo escondido que los programadores dejaron para quien lo hiciera.
Categoría: Secretos de desarrollo
Fórmula de gancho: **lo has hecho mal toda la vida** ("Si haces X, resultado sorprendente") con "¿qué pasa si?" en el título (regla 9 de outliers).
Prueba corta: terminó el 26 dic (decisión pendiente; ~29 s, válido en los dos casos). Prueba qué pasa si: **sí** (regla 21). Prueba GTA VI: no.
Experimento E1: **se quitó el 26 dic (analista): NO pongas el chip del último 1.5 s ni la pregunta al final de la descripción; el comentario fijado con la pregunta sí va.** Antes decía: sí — "¿Tú también robaste en esa tienda?" (última línea de la descripción) y chip "¿TE ATREVISTE?" en el último 1.5 s. Comentario fijado = la misma pregunta.
Experimento E2: sí — última frase abierta: "Así que piénsalo dos veces, porque" → (bucle) "Zelda Link's Awakening te cambia el nombre si robas en la tienda."
Experimento E4: sí (25–30 s; este guion ya cumple).
Experimento E3: no (el clásico de los 90 del día es el #1, Winning Eleven).
Técnica: **píxeles** (Game Boy, 1993): `motor.RETRO["on"] = True`; al menos 2 tomas con `mundo_pixel(...)` (la tienda se dibuja con `escenario("tienda")` en píxeles y la pantalla de nombre a mano).
Render 3D: no (ninguna toma de cubitos de una tienda). 2D.
Zelda (regla 8 de mis videos): la última fue el 13 dic (Kioto), hace 14 días; el secreto se ve en el juego y el título no es "de dónde nació algo".

**Primera línea (0-3 s, 11 palabras):** "Zelda Link's Awakening te cambia el nombre si robas en la tienda."
Voz (pronunciación): "Zelda Links Awéikening te cambia el nombre si robas en la tienda."
**Texto en pantalla del gancho:** ROBAS Y PIERDES TU NOMBRE (resalta "NOMBRE"). 5 palabras.

## Guion con marcas de tiempo
80 palabras, ~29 s (voz es-419). 10 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Zelda Link's Awakening te cambia el nombre si robas en la tienda." | Cuadro 0 = lo más fuerte: tienda en píxeles (`escenario("tienda")` con RETRO); un explorador genérico (`persona("explorador")`, sin túnica verde, gorro en punta ni escudo) ya caminando hacia la puerta con un arco genérico en las manos, y arriba un recuadro de nombre de 8 bits con "TÚ" que parpadea en rojo. |
| 3-8 s | "Agarras algo, le das vueltas al tendero… y sales sin pagar." | LA MISMA tienda y mismo tamaño: el tendero (`persona("civil")` con mandil, de color propio) gira la cabeza a un lado y al otro, el explorador da vueltas a su alrededor (2 vueltas, una cada ~1.5 s) y sale por la puerta; chip "PRECIO: 980". |
| 8-13 s | "Pero cuando guardas la partida, tu nombre ya no es el tuyo." | Pantalla de guardar de 8 bits a mano (fondo negro, recuadro blanco): las letras "TÚ" se borran y entran letra por letra "T-H-I-E-F". Chip "ARCHIVO 1". |
| 13-18 s | "Dice THIEF: ladrón en inglés. Y se queda así todo el juego." | `mundo_pixel(lugar="dia", quien="explorador", accion="corre")` con el letrero "THIEF" flotando sobre su cabeza; dos personas del pueblo lo señalan al pasar. Glitch (primera aparición, mínimo 3.5 s, "¡Ups!", duda → sorpresa). |
| 18-25 s | "Pero eso no es lo peor: si vuelves a la tienda… el tendero te fulmina con un rayo." | Revelación (después del s 20): el explorador entra otra vez a la tienda; el tendero levanta la mano y `rayo(...)` de lado a lado con destello blanco; `mundo_pixel(letrero="GAME OVER")` al final. `camara(desde=2.2, hasta=1.0)` desde el tendero. Glitch (segunda aparición, "¡Te lo dije!", sorpresa → feliz). |
| 25-28 s | "Los programadores lo dejaron así, como castigo." | Pantalla de nombre otra vez con "THIEF" fijo y un candado de 8 bits que se cierra encima. |
| 28-30 s | "Así que piénsalo dos veces, porque" | Vuelve el cuadro 0 exacto (tienda, explorador hacia la puerta, recuadro "TÚ"), sin silencio al final; chip "¿TE ATREVISTE?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Así que piénsalo dos veces, porque" → "Zelda Link's Awakening te cambia el nombre si robas en la tienda."
**Comentario fijado:** "¿Tú también robaste en esa tienda?"
**Video relacionado (para el aviso):** el Short de Zelda con más vistas del canal (revisar al publicar: "Zelda Breath of the Wild nació sobre Kioto 🗺️" u "Ocarina iba a ser en primera persona 👁️").

Base: Link → persona("explorador") con espada/arco genéricos y ropa de color propio (nunca túnica verde, gorro en punta, escudo ni pelo rubio) · tendero → persona("civil") con mandil · pueblo → persona("civil") en 2 colores · la palabra "THIEF" es texto del juego (no logo).

## Checklist
- [x] "Zelda" abre la frase; un solo dato (robar = te renombran y te castigan).
- [x] s 3-8: la misma tienda, le pasa algo nuevo cada ~1.5 s (vueltas al tendero). Sin año, creador ni consola.
- [x] s 8-16: dentro del juego (pantalla de guardar, pueblo).
- [x] El porqué (castigo de los programadores) cierra en el s ~27; el rayo, después del s 20.
- [x] Truco distinto a todos (ningún Short de robar/castigo con el nombre; GTA VI robar coches es la dificultad para robar coches, otro truco).
- [x] Categoría Secretos de desarrollo: distinta a la del #1 (Conexión con el mundo real). La última de esta categoría en los últimos 7 días: GTA VI misión (24 dic), otro enfoque. No es "el juego te ayuda o te engaña" (te castiga y te lo dice en pantalla).

## Descripción
Un secreto que muchos descubrieron de niños, a la mala. Fuente: RPG Site y SoraNews24.
¿Tú también robaste en esa tienda?
#Zelda #LinksAwakening #GameBoy #Videojuegos #Shorts

**Etiquetas:** zelda links awakening, links awakening game boy, robar en la tienda zelda, thief zelda, zelda game boy, juegos retro, secretos de zelda, curiosidades gamer, datos curiosos videojuegos, nintendo

## Fuentes (2 por dato, revisadas el 26 dic 2026)
- Si robas en la tienda, en el original de Game Boy tu nombre cambia a THIEF y los personajes te llaman ladrón el resto del juego: RPG Site ("In the Game Boy original, your name is changed… to THIEF"; "the citizens of Koholint Island will know Link is a Thief") https://www.rpgsite.net/feature/9023-zelda-link-s-awakening-stealing-how-to-steal-from-the-shop · SoraNews24 ("Marin and all the fairies call him 'Thief'" el resto del juego) https://soranews24.com/2019/10/09/new-zelda-games-old-cheat-teaches-japanese-kid-a-valuable-lesson-about-actions-and-consequences/
- Si vuelves, el tendero te mata con un rayo: RPG Site ("a powerful magic attack that causes an instant Game Over") · SoraNews24 ("the shopkeeper shot out a beam of energy and killed the hero").
- Truco de darle vueltas al tendero: Destructoid https://www.destructoid.com/the-memory-card-88-the-mark-of-a-thief/ ("Link can run around the shopkeeper several times, distract him, and quickly jet out the front door") · RPG Site (guía "how to steal from the shop").

## Inspiración
- Regla 9 de outliers ("¿qué pasa si…?" con una acción mínima que cualquiera hizo: piscina ~88×, prisión ~24×) y regla 5 (decir que hay algo escondido sin decir qué). Regla 22 (Game Boy, recuerdo de infancia).

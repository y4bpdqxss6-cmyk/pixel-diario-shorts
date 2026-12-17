# Guion en cola — 2026-12-18 #1: Ms. Pac-Man nació con patas

**Título:** Ms. Pac-Man nació con patas y otro nombre 🦵 (43 caracteres)
Truco: la secuela más famosa empezó como un juego modificado sin permiso por unos estudiantes, y al personaje le pusieron piernas para que no los demandaran.
Enfoque: una copia sin permiso que los dueños del juego terminaron comprando y volviendo oficial.
Categoría: Historia u origen
Fórmula de gancho: **iba a ser otra cosa**.
Prueba corta: sí (18 dic es par: 25-30 s, 70-80 palabras).

**Primera línea (0-3 s, 10 palabras):** "Ms. Pac-Man nació con patas, y ni siquiera era ella."
Para la voz: "Mis Pac-Man", "Creisi Oto".

**Texto en pantalla del gancho:** MS. PAC-MAN TENÍA PATAS (resalta "PATAS")

## Guion con marcas de tiempo
78 palabras, ~28 s (voz es-419, velocidad 1.04-1.10). 10-11 tomas. Técnica: **píxeles (juego retro: arcade de 1981-82)**, `motor.RETRO["on"] = True`. El personaje es una `criatura()` redonda **coral o turquesa** con piernas largas y zapatos: nunca amarilla, nunca con boca de rebanada, sin moño ni labios. Laberinto de líneas inventado, sin copiar ninguno real.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Ms. Pac-Man nació con patas, y ni siquiera era ella." | Cuadro 0 = lo más fuerte: la bolita coral enorme con dos piernas larguísimas y zapatos, corriendo en su lugar; en el s 1.5 se asoma al marco y saluda. |
| 3-7 s | "Era él, una bolita de piernas largas: Crazy Otto." | La MISMA bolita, mismo tamaño: se le estiran las piernas de golpe y le cae una etiqueta de nombre. Chip "1981". |
| 7-11 s | "Corría por el laberinto y no comía fantasmas: comía monstruos." | Laberinto propio de orilla a orilla; la bolita persigue a tres criaturas (violeta, cielo, lima) que también corren. Chip "TODOS CON PRISA". |
| 11-14 s | "Pero Otto no era de los dueños de Pac-Man." | El cambio más fuerte: `escenario("tormenta")`, sello rojo "NO OFICIAL" que cae junto a la bolita (nunca encima). Glitch duda → sorpresa (mínimo 3.5 s, entra desde aquí y sigue). |
| 14-19 s | "Lo armaron unos estudiantes, metiéndole mano a la máquina sin permiso." | `escenario("arcade")`: dos `persona()` civil de distinto color abren por detrás una maquinita genérica; salen chispas. Chip "EQUIPO DEL MIT". |
| 19-24 s | "¿Y las patas? Para que no los demandaran: así ya no era Pac-Man." | `balanza()` de juzgado: en un plato la bolita sin piernas, en el otro con piernas; `camara()` se abre y la balanza se inclina. Chip "PLAN LEGAL". |
| 24-27 s | "Los que vendían Pac-Man lo compraron… y adiós patas." | Maletín con monedas; `desarma()` rompe las piernas en bloques y la bolita cae al suelo. Chip "EN ENERO DE 1982, A LA VENTA". Glitch feliz. |
| 27-29 s | "Por eso Ms. Pac-Man nació con patas." | Le vuelven a salir las piernas con rebote: es la imagen del cuadro 0. |

**Final en bucle:** repite el gancho y la bolita queda corriendo igual que en el cuadro 0.
**Comentario fijado:** "¿Le hubieras dejado las patas? 🦵 Sí o no 👇"

Base: Ms. Pac-Man / Crazy Otto → criatura redonda coral con piernas (sin amarillo, moño, labios ni boca de rebanada) · monstruos → criaturas genéricas · estudiantes → `persona()` civil inventada.

## Checklist
- [x] Nombre famoso en las primeras 3 palabras; un solo dato (las patas). Título 43 caracteres, afirmación, una emoji.
- [x] s 3-8 con el mismo objeto del gancho (la bolita con piernas), sin creador; el año solo como chip. Si el analista ve caída por el chip, quitarlo. El porqué de las patas llega en el s ~20.
- [x] Truco distinto a todos. Lo más cercano: "Donkey Kong iba a ser de Popeye" (22 nov: perdieron una licencia y cambiaron el personaje) y "Pikachu iba a tener una evolución más" (15 dic: una forma que se borró). Aquí la secuela nació como modificación sin permiso y la compraron.
- [x] Categoría distinta a la de Minecraft Parte 2 (Comunidad y cultura). No es de "el juego te ayuda o te engaña".

## Descripción
El primer dibujo de Ms. Pac-Man tenía piernas, zapatos y otro nombre. Fuente: Game Informer y MIT Technology Review. #PacMan #Videojuegos #Arcade #DatosCuriosos #Shorts

**Etiquetas:** ms pac man, pac man, crazy otto, ms pac man historia, pac man curiosidades, arcade retro, maquinitas, curiosidades gamer, datos curiosos videojuegos, historia de los videojuegos

## Fuentes (2 por dato, revisadas el 17 dic 2026)
- Crazy Otto tenía piernas y se las pusieron para evitar problemas legales: Game Informer https://gameinformer.com/b/features/archive/2015/11/03/inside-the-development-of-ms-pac_2d00_man · MIT Technology Review https://www.technologyreview.com/2019/08/21/133463/game-on/amp/
- Comía monstruos, no fantasmas: Mental Floss https://www.mentalfloss.com/fun/video-games/11-fun-facts-about-ms-pac-man · Game Informer (2009) https://gameinformer.com/b/news/archive/2009/12/17/news-ms-pac-man-was-once-a-man-named-otto.aspx
- Lo hicieron Doug Macrae y Kevin Curran, del MIT, sin el código oficial (ingeniería inversa): Game Informer · Game Developer https://www.gamedeveloper.com/business/upgrade-kits-lawsuits-and-lite-brite-how-i-ms-pac-man-i-was-made
- Midway (distribuía Pac-Man en Estados Unidos; por eso "los que vendían") lo compró, pidió quitar al personaje con piernas, y salió a la venta en enero de 1982: Game Informer · Game Developer · Wikipedia https://en.wikipedia.org/wiki/Ms._Pac-Man (Game Informer dice "fines de 1981"; si hay duda, cambiar el chip por "VENDIÓ 125,000 MÁQUINAS", dato de Wikipedia y Mental Floss).
- Ojo: "estudiantes" según Game Informer y Mental Floss; otras fuentes dicen que ya habían dejado la universidad. No decir "seguían en clases".

## Inspiración
- Outlier propio (paso 10.3): "Pac-Man tiene un nivel que no se puede pasar 👾" (2,911 vistas, ~2.1× el promedio de 14 días): misma franquicia y mismo gancho de "lo que conoces no es lo que crees", con otro dato.
- Regla 3 de mis propios videos ("iba a ser otra cosa" es la fórmula que más suscriptores da) y los 3 outliers de "El Creeper es un CERDO que salió mal" (~6.6× a ~10.7×): personaje famosísimo + la forma rara que tenía antes.

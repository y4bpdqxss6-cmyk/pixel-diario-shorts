# Guion en cola — 2026-12-17 #2: Minecraft voltea a quien se llame así (Parte 2)

**Título:** Minecraft voltea a quien se llame así 🙃 (Parte 2) (49 caracteres)
Serie: minecraft-nombres, parte 2 de 2
Truco: si le pones a un animal cierto nombre, se queda de cabeza para siempre, y es una broma para uno de los que programan el juego.
Enfoque: un nombre común y corriente funciona como un código que cualquier jugador puede probar.
Categoría: Comunidad y cultura
Fórmula de gancho: **secreto de diseño** (además se puede probar).
Prueba corta: no (17 dic es impar: 30-40 s, 85-100 palabras).

**Primera línea (0-3 s, 11 palabras):** "Minecraft pone de cabeza a casi cualquier animal con este nombre."
Para la voz: "Máincraft", "Dínerboun".

**Texto en pantalla del gancho:** MINECRAFT LOS PONE DE CABEZA (resalta "CABEZA")

## Guion con marcas de tiempo
Unas 90 palabras, ~33 s (voz es-419, velocidad 1.04-1.10). 11-12 tomas. Técnica: NORMAL (juego moderno, 2011). Chip "PARTE 2/2" toda la escena. Los animales son los reales del motor (`animal()` cerdo y oveja), volteados con `F.save()` + escala vertical negativa en los dos lienzos (`F.both()`), no los cuadrados del juego.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Minecraft pone de cabeza a casi cualquier animal con este nombre." | Cuadro 0 = lo más fuerte: un cerdo enorme YA de cabeza, con las patas moviéndose al aire y una etiqueta colgando con "?????"; en el s 1.5 la etiqueta gira y brilla. |
| 3-7 s | "Un cerdo, una oveja… hasta un zombi: todos patas arriba." | Cada palabra trae un golpe: cerdo, oveja y una criatura zombi genérica (`criatura()` violeta con ojeras, nunca verde con camisa azul) caen y se voltean en el aire (`cae()`). Chip "3 DE 3". |
| 7-11 s | "Y siguen caminando igual, como si no pasara nada." | Los tres de cabeza cruzan un bosque caminando; `escenario("bosque", x=300*lt)`. Chip "NO LES DUELE". |
| 11-16 s | "Solo necesitas una etiqueta, y escribir Dinnerbone, con la D mayúscula." | Etiqueta gigante donde se teclean las letras una por una (`tecla`); la D en amarillo. Chip "10 LETRAS". |
| 16-20 s | "Pero… ¿por qué justo ese nombre tan raro?" | El cambio más fuerte: fondo liso rojo, signo "?" enorme que también se voltea. Glitch duda → sorpresa (mínimo 3.5 s). |
| 20-25 s | "Porque así se hace llamar uno de los que programan el juego." | `camara()` se abre: oficina, una persona `civil` sentada frente a la computadora… de cabeza. Chip "NATHAN ADAMS". |
| 25-30 s | "En internet siempre salía volteado, así que en el juego también." | Ventana de chat genérica con un retrato inventado que gira 180°; junto, la persona `civil` de cabeza saluda. Chip "SU BROMA". Glitch feliz. |
| 30-34 s | "Por eso Minecraft pone de cabeza a casi cualquier animal con este nombre." | Regresa el cerdo de cabeza del cuadro 0; la etiqueta ahora dice DINNERBONE. |

**Final en bucle:** repite el gancho con "Por eso…"; al volver a empezar, la etiqueta otra vez trae "?????".
**Comentario fijado:** "¿Te perdiste la Parte 1? Está en el canal 👆"

Base: cerdo y oveja → `animal()` real · zombi → criatura genérica violeta · Dinnerbone (persona real) → `persona()` civil inventada, sin parecido ni foto.

## Checklist
- [x] "Minecraft" es la primera palabra; un solo dato (el nombre que voltea). Título 49 caracteres, afirmación, una emoji antes del paréntesis.
- [x] s 3-8 con el mismo efecto del gancho, sin año ni creador. El porqué llega en el s ~20.
- [x] Truco distinto a todos. Lo más cercano: "Atari tuvo un secreto que ni Atari conocía" (2 dic: un nombre escondido en un cuarto, por protesta); aquí el jugador escribe el nombre y cambia cómo se ve el animal.
- [x] Categoría distinta a la Parte 1 (Récords y números) y a la de Sonic. Mario canción (Comunidad y cultura) salió tres Shorts antes: no son seguidos. No es de "el juego te ayuda o te engaña".
- [x] Sin logo, sin Creeper, sin Steve, sin los animales cuadrados del juego.

## Descripción
Segunda parte: hay un nombre que pone de cabeza a casi todo lo que vive en Minecraft, y puedes probarlo tú. Fuente: Minecraft Wiki y Sportskeeda. #Minecraft #Videojuegos #SecretosDeMinecraft #DatosCuriosos #Shorts

**Etiquetas:** minecraft, dinnerbone, minecraft de cabeza, etiqueta minecraft, name tag minecraft, trucos minecraft, minecraft secretos, easter egg minecraft, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 16 dic 2026)
- Una criatura con el nombre "Dinnerbone" se ve de cabeza: Minecraft Wiki, Name Tag https://minecraft.wiki/w/Name_Tag · Sportskeeda https://www.sportskeeda.com/minecraft/minecraft-dinnerbone-name-tag-easter-egg-everything-need-know
- Se comporta igual; hay que escribirlo exacto, con mayúscula: Sportskeeda · digminecraft https://www.digminecraft.com/getting_started/dinnerbone_name_tag.php (esta última salió en la búsqueda, no se abrió: revisarla al producir).
- Es el apodo de Nathan Adams, desarrollador de Mojang; su avatar de Twitter estaba volteado y su modelo en el juego también sale de cabeza: Minecraft Wiki, Nathan Adams https://minecraft.wiki/w/Nathan_Adams · Sportskeeda ("a tribute to the Technical Director… famously upside down").
- Excepciones: calamar, calamar brillante y dragón del End (Sportskeeda). Por eso la voz dice "casi cualquier animal": no quitar el "casi".
- Descartado: que Adams programaba colgado de cabeza (solo ExpertBeacon, sin fuente).

## Inspiración
- SrJayYT "Los CÓDIGOS SECRETOS de las etiquetas en Minecraft 😱" (~2.7×, no llega a outlier, pero es el mejor tema de Minecraft en español de la revisión de hoy junto a El Curioso): aquí un solo nombre en vez de una lista.
- Regla 9 de outliers: un secreto que el jugador puede probar.

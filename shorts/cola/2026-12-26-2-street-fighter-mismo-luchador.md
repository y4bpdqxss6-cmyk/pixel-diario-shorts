# Guion en cola — 2026-12-26 #2: Street Fighter II: ¿Qué pasa si eligen al mismo? 🥊

**Título:** Street Fighter II: ¿Qué pasa si eligen al mismo? 🥊 (51 caracteres; regla 21: "¿Qué pasa si…?", máximo 60)
Truco: en la primera versión los dos jugadores no podían escoger al mismo luchador; cuando por fin se pudo, a uno lo pintaron de otros colores para que supieras cuál eras tú.
Enfoque: comparar la primera versión con la siguiente: lo que no se podía hacer y el detalle de diseño (otros colores) que lo hizo posible.
Categoría: Comparaciones
Fórmula de gancho: **secreto de diseño** (regla 6 de mis propios videos), con "¿qué pasa si?" en el título (regla 9 de outliers).
Prueba corta: **sí** (26 dic es par: 25-30 s). Prueba qué pasa si: **sí** (regla 21). Prueba GTA VI: no.
Experimento E1: sí — "¿Peleabas contra tu primo en la maquinita?" (última línea de la descripción) y chip "¿TE PASÓ?" en el último 1.5 s. Comentario fijado = la misma pregunta.
Experimento E2: sí — última frase abierta: "Y pensar que, al principio," → (bucle) "Street Fighter II no te dejaba elegir al mismo luchador que tu amigo."
Experimento E3: **sí — Street Fighter II (maquinita, 1991-1992)**, clásico de la lista. Sin golpes que se vean feos: los luchadores solo posan, se miran y saltan; nada de sangre.
Técnica: **píxeles** (arcade de 16 bits): `motor.RETRO["on"] = True`; al menos 2 tomas con `mundo_pixel(...)`.
Render 3D: estilo cubitos solo si hay una toma lista que encaje (dos figuras frente a frente); si no, 2D.

**Primera línea (0-3 s, 12 palabras):** "Street Fighter II no te dejaba elegir al mismo luchador que tu amigo."
**Texto en pantalla del gancho:** DOS IGUALES: PROHIBIDO (resalta "PROHIBIDO"). 3 palabras.

## Guion con marcas de tiempo
67 palabras, ~26 s (voz es-419). 9 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Street Fighter II no te dejaba elegir al mismo luchador que tu amigo." | Cuadro 0 = lo más fuerte: pantalla de selección inventada (cuadrícula de 8 retratos genéricos, caras de `persona()` de colores lisos) con DOS cursores (1P amarillo, 2P cian) sobre el MISMO retrato; una X roja enorme late encima. `escenario("arcade")` detrás, en píxeles. |
| 3-8 s | "Tú apuntabas a tu favorito… y la máquina simplemente no te lo daba." | La MISMA cuadrícula, mismo tamaño: el cursor 2P choca con el retrato y rebota (sfx `tecla` + zumbido), la X se pone más grande cada vez (3 intentos, uno cada ~1.5 s). Chip "2P". Sin año ni consola. |
| 8-13 s | "Pero un año después salió otra versión en las maquinitas." | Dentro de la sala: una maquinita genérica (`escenario("arcade")`) con la pantalla prendida mostrando la cuadrícula, que se apaga y se vuelve a prender con un destello. Chip "VERSIÓN 2". |
| 13-19 s | "Y ahí sí: los dos podían agarrar al mismo, cara a cara." | Dos luchadores IGUALES (`persona("civil", musculo=1, gesto="festeja")`, misma ropa y mismo color) frente a frente en un escenario de pelea inventado (`mundo_pixel(lugar="desierto", quien=None)` de fondo); saltan a la vez. Glitch (primera aparición, mínimo 3.5 s, "¿Cuál es cuál?", duda → sorpresa). |
| 19-25 s | "El problema era otro: ¿cómo sabes cuál eres tú? La respuesta: uno sale con otros colores." | Revelación (después del s 20): `camara(desde=2.2, hasta=1.0)` sobre el de la derecha; su ropa cambia de color de golpe (barrido de píxeles de arriba abajo) y quedan dos iguales en distinto color. Chip "1P · 2P" con los dos colores. |
| 25-26.5 s | (sigue la frase) | Los dos se saludan; Glitch feliz (segunda aparición, mínimo 3.5 s; entra en el s ~22, "¡Ahora sí!"). |
| 26.5-28 s | "Y pensar que, al principio," | Vuelve el cuadro 0 exacto (cuadrícula, dos cursores, X roja), sin silencio al final; chip "¿TE PASÓ?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Y pensar que, al principio," → "Street Fighter II no te dejaba elegir al mismo luchador que tu amigo."
**Comentario fijado:** "¿Peleabas contra tu primo en la maquinita?"
**Video relacionado (para el aviso):** "Street Fighter" del canal (20 nov, combos por accidente) si tiene más vistas que el más visto de los últimos 30 días; si no, "Mario esconde una canción si no juegas 🎵".

Base: luchadores → persona("civil", musculo=1) genéricos en colores lisos (nunca el karategi blanco con cinta roja, el gi rojo, el kimono, la diadema ni ningún peinado o traje firma de un luchador del juego) · maquinita → mueble de arcade genérico sin marca · retratos → caras genéricas de persona(). Sin logos, letras ni nombres de luchadores.

## Checklist
- [x] "Street Fighter II" abre la frase; un solo dato (no se podía elegir al mismo; cuando se pudo, otros colores).
- [x] s 3-8: la misma cuadrícula y los mismos cursores, le pasa algo nuevo cada ~1.5 s (el cursor rebota, la X crece). Sin año, creador ni consola.
- [x] s 8-16: dentro de la maquinita y del juego.
- [x] El porqué de los colores llega en el s ~21.
- [x] Truco distinto a todos (Street Fighter combos del 20 nov es otro truco; Duck Hunt segundo control es otro juego y otro truco).
- [x] Categoría Comparaciones: distinta a la del #1 (Historia u origen). La última Comparaciones fue GTA VI robar coches (24 dic), con otro enfoque. No es "el juego te ayuda o te engaña".
- [x] E3 (maquinita de los 90) y regla 22.

## Descripción
En la primera versión era imposible, y la solución fue más simple de lo que crees. Fuente: Wikipedia y Giant Bomb.
¿Peleabas contra tu primo en la maquinita?
#StreetFighter #Arcade #Videojuegos #Curiosidades #Shorts

**Etiquetas:** street fighter 2, street fighter ii, street fighter champion edition, mismo personaje street fighter, maquinitas, arcade 90s, juegos retro, curiosidades gamer, datos curiosos videojuegos, capcom

## Fuentes (2 por dato, revisadas el 25 dic 2026)
- En Street Fighter II original no se podía escoger al mismo luchador; Champion Edition (1992) fue la primera de la serie con "mirror matches": Wikipedia, Street Fighter II: Champion Edition ("the first game in the series to feature mirror matches") https://en.wikipedia.org/wiki/Street_Fighter_II:_Champion_Edition · Giant Bomb, "Mirror Match" (el original no dejaba escoger al mismo; Champion Edition lo hizo posible "with different colored sprites") https://Giantbomb.Com/mirror-match/3015-2541/
- Uno sale con otros colores: Wikipedia ("the opponent will be wearing an alternate color scheme") · Giant Bomb ("different colored sprites").
- "Un año después": SFII original 1991, Champion Edition 1992 (Wikipedia). No se pone en pantalla en el s 3-16 (regla 2 de calidad).

## Inspiración
- Regla 9 de outliers ("¿qué pasa si…?" con una acción que cualquiera hizo) y regla 12 (lado a lado: la versión vieja contra la nueva). Experimento E3. Outlier de hoy: "Mario 1's SECRET Double Jump" / "Secret Animations Hidden in CS2" (~7.5×): una acción mínima que el jugador puede probar.

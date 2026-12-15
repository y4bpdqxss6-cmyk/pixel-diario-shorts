# Guion en cola — 2026-12-15 #2: Pikachu iba a tener una evolución más

**Título:** Pikachu iba a tener una evolución más ⚡ (39 caracteres)
Truco: el personaje eléctrico más famoso tenía planeada una tercera forma con colmillos y cuernos, y el equipo la quitó por balance y por espacio en el cartucho.
Enfoque: una forma final de un personaje famoso que se borró antes de que saliera el juego.
Categoría: Secretos de desarrollo
Fórmula de gancho: **iba a ser otra cosa** (regla 3 de mis videos: la que más suscriptores da; van 5 Shorts sin ella).
Prueba corta: no (15 dic es impar: 30-40 s, 85-100 palabras).

**Primera línea (0-3 s, 11 palabras):** "Pikachu iba a tener una evolución más, con colmillos y cuernos."
Para la voz: "Píkachu", "Góro chu", "Ráichu".

**Texto en pantalla del gancho:** PIKACHU TENÍA OTRA EVOLUCIÓN (resalta "OTRA")

## Guion con marcas de tiempo
Unas 98 palabras, ~37 s (voz es-419, velocidad 1.04-1.10). 10-11 tomas. Técnica de dibujo: PIXEL ART (Pokémon Rojo/Verde es de Game Boy): `motor.RETRO["on"] = True` y paleta corta tipo pantalla de Game Boy (verdes) solo en el fondo; criaturas grandes (tam ≥ 380).

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Pikachu iba a tener una evolución más, con colmillos y cuernos." | Cuadro 0 = lo más fuerte: tres casillas de evolución con flechas; en las dos primeras, criaturas genéricas (`criatura`, "cielo" y "violeta", NUNCA amarillas con mejillas rojas, orejas en punta ni cola de rayo); la tercera casilla con una silueta negra con cuernos que palpita con rayos. Texto PIKACHU TENÍA OTRA EVOLUCIÓN. |
| 3-7 s | "Y no es un rumor de fans: tiene nombre." | Segunda sorpresa con la misma silueta: zoom de golpe a la tercera casilla, una etiqueta en blanco que se escribe letra por letra "G O R…"; chip "TIENE NOMBRE". Nada de año ni creadores. |
| 7-11 s | "Se llamaba Gorochu, y su diseñadora lo vio como un dios del trueno." | La etiqueta completa "GOROCHU"; nubes de tormenta y un rayo detrás de la silueta. |
| 11-15 s | "Iba a ser la tercera forma, justo después de Raichu." | Las tres casillas de nuevo con números 1 → 2 → 3 que caen con rebote; la 3 brilla. |
| 15-20 s | "Pero cuando salió el juego, Pikachu solo evolucionaba una vez." | El cambio más fuerte: la tercera casilla se rompe en píxeles; fondo rojo; Glitch "sorpresa" ("¿Y el 3?"). |
| 20-26 s | "El equipo lo quitó por dos cosas: el balance del juego… y el espacio en el cartucho." | Revelación con `camara()`: una balanza genérica (`balanza` del motor) que se inclina, luego un `cartucho` del motor lleno hasta el tope (barra de memoria al 100 %). Chips "BALANCE" y "ESPACIO". |
| 26-32 s | "Años después, apareció su dibujo de espaldas en archivos viejos del juego." | Una carpeta genérica que se abre y sale una silueta de espaldas en píxeles (sin copiar el sprite filtrado: solo una forma con cuernos de espaldas); chip "ARCHIVOS VIEJOS". |
| 32-37 s | "Por eso Pikachu iba a tener una evolución más, con colmillos y cuernos." | Regresan las tres casillas del cuadro 0 con la silueta palpitando. |

**Final en bucle:** la última frase repite la primera y regresa la imagen del cuadro 0.
**Comentario fijado:** "¿Lo habrías evolucionado o lo dejabas como estaba? ⚡"

## Checklist
- [x] "Pikachu" es la primera palabra; un solo dato (la tercera evolución que se quitó).
- [x] s 3-8: segunda sorpresa con el mismo objeto (la silueta y su nombre), sin año ni creadores. El porqué (balance y espacio) llega en el s ~20.
- [x] Cierre en bucle; sin pedir suscripción. Título 39 caracteres, afirmación, sin mayúsculas extra, una emoji al final.
- [x] Truco distinto a todos los anteriores: lo más cercano es "Bowser iba a ser un buey" (10 dic, el diseño de un personaje era otro animal) y "Mew se coló con 300 bytes" (30 nov, un Pokémon que se agregó al final); aquí es un Pokémon que se QUITÓ. No es de "el juego te ayuda o te engaña".
- [x] Categoría distinta a la del guion anterior en la cola (Yoshi, Historia u origen).
- [x] Nada de Pikachu, Raichu, Gorochu ni ningún diseño de Pokémon: criaturas genéricas del motor en otros colores, silueta negra sin rasgos de ningún diseño (solo cuernos genéricos), balanza y cartucho del motor.

## Descripción
Pikachu no siempre iba a quedarse en dos formas: había una tercera que nunca viste. Fuente: entrevista a los creadores en Pokemon.com (2018) y GameSpot. #Pikachu #Pokemon #Nintendo #DatosCuriosos #Shorts

**Etiquetas:** pikachu, gorochu, pokemon, pikachu evolucion, raichu evolucion, pokemon rojo y verde, pokemon cortado, pokemon curiosidades, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 14 dic 2026)
- Pikachu iba a tener una evolución más allá de Raichu llamada Gorochu, con colmillos y cuernos, "como un dios del trueno" (Atsuko Nishida): entrevista de Yomiuri (mayo 2018) publicada en inglés en Pokemon.com, citada por Lava Cut Content https://lavacutcontent.com/gorochu-developer-interviews-leak/ · CBR, "Pokémon: Pikachu's unused final form Gorochu explained" https://www.cbr.com/pokemon-pikachu-unused-final-form-gorochu-explained/
- Se quitó por el balance del juego (Ken Sugimori) y por el tamaño de los datos (Koji Nishino): Lava Cut Content (mismas citas) · CBR ("left out to keep the game balanced").
- En febrero de 2019 se filtraron archivos del desarrollo de la primera generación con su dibujo de espaldas (sin dibujo de frente): Lava Cut Content · CBR ("A data leak in 2019 showed an in-game sprite").
- Ojo al producir: no decir que el nombre viene del sonido del trueno (regla 5 de mis videos: nada de orígenes de nombres) ni dibujar el sprite filtrado; decir "años después", no "en 2019", si hace falta acortar.

## Inspiración
- Regla 3 de mis videos ("iba a ser otra cosa" da más suscriptores, con franquicia top y sin abrir con año ni creador).
- Outlier del nicho del 14 dic: Crónicas del cartucho "Este Pokémon NUNCA debió existir 😱" (~4.3×): Pokémon + un Pokémon que no debía estar; aquí al revés (uno que sí debía estar y se quitó). Regla 2 de outliers (contradicción) y regla 5 (promete el detalle sin decirlo).

## Ayudas de dibujo (director de arte, 15 dic; el motor ya las tiene)
- Tres casillas: `casilla(..., num=1-3, brilla=1 en la tercera)` + `criatura(...)`; la tercera con `silueta=True, cuernos=True`. Flechas con `flecha()`.
- Dios del trueno: `escenario(F, t, "tormenta")` + `rayo()` + sonido `trueno`. "Se rompe en píxeles": `desarma()` + sonido `rompe`.
- Balance: `escenario(..., "oficina")` + `balanza()`. Espacio: `escenario(..., "circuito")` + `cartucho()` + `barra(..., texto="MEMORIA", lleno_rojo=True)`.
- Archivos viejos: `carpeta(abre=0→1)` y la silueta sale de adentro, sonido `magia`. Muestra: `shorts/ilustracion/2026-12-15/pikachu-antes-despues.jpg`.

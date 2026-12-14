# Guion en cola — 2026-12-15 #1: Yoshi no lleva una silla de montar

**Título:** Yoshi NO lleva una silla de montar 🐢 (36 caracteres)
Truco: lo que parece una silla de montar en la espalda del dinosaurio es parte de su cuerpo: un caparazón, porque su especie es pariente de las tortugas.
Enfoque: un accesorio que todos ven en un personaje famoso en realidad es parte de su cuerpo.
Categoría: Historia u origen
Fórmula de gancho: **secreto de diseño** ("lo que ves es otra cosa", variación de mi outlier "Super Mario Bros. 3 nunca pasó de verdad 🎭").
Prueba corta: no (15 dic es impar: 30-40 s, 85-100 palabras).

**Primera línea (0-3 s, 9 palabras):** "Yoshi no lleva una silla de montar en la espalda."
Para la voz: "Yóshi".

**Texto en pantalla del gancho:** YOSHI: NO ES SILLA (resalta "SILLA")

## Guion con marcas de tiempo
Unas 92 palabras, ~35 s (voz es-419, velocidad 1.04-1.10). 10-11 tomas, una cada 3-4 s. Técnica de dibujo: PIXEL ART (Super Mario World es de SNES): `motor.RETRO["on"] = True`, figuras grandes (tam ≥ 400).

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Yoshi no lleva una silla de montar en la espalda." | Cuadro 0 = lo más fuerte: un dinosaurio genérico grande (`animal(..., "dragon")` o `criatura` naranja con cuernos chicos, NUNCA verde con silla roja ni botas) con una "silla" cian en la espalda; una X roja gigante cae sobre la silla con rebote. Texto YOSHI: NO ES SILLA. |
| 3-7 s | "Y no es un rumor: lo dijo Nintendo en una entrevista oficial." | Segunda sorpresa con el mismo objeto: zoom de golpe a la "silla"; un sello "OFICIAL" cae a un lado (sin tapar la silla); chip "LO DIJO NINTENDO". Nada de año ni nombres. |
| 7-11 s | "Todos creímos que era para que el plomero se sentara." | El plomero genérico del motor (`persona("plomero")`, casco amarillo, overol verde, sin gorra roja ni bigote) se sienta encima con un brinco; chip "¿UNA SILLA?". |
| 11-15 s | "Tiene borde, tiene otro color… y está justo donde te sientas." | Tres cortes rápidos sobre la silla: el borde brilla, el color parpadea, una flecha señala el asiento. |
| 15-20 s | "Pero el que dirigió el juego dejó una nota en el diseño original." | El cambio visual más fuerte: fondo oscuro, una hoja de papel genérica entra girando con una línea tachada; Glitch "duda" ("¿Qué dice?"). |
| 20-26 s | "Yoshi es de una especie pariente de las tortugas." | Revelación con `camara()`: una tortuga real (`animal(..., "tortuga")`) aparece al lado del dinosaurio; chip "PARIENTE DE LAS TORTUGAS". |
| 26-31 s | "Esa silla… es su caparazón." | La silla se transforma en caparazón (se curva y le salen placas); Glitch "sorpresa". Chip "ES SU CAPARAZÓN". |
| 31-34 s | "O sea, cada vez que te subías, te sentabas en su caparazón." | El plomero sentado encima, el caparazón brilla. |
| 34-37 s | "Por eso Yoshi no lleva una silla de montar en la espalda." | Regresa la imagen del cuadro 0 con la X. |

**Final en bucle:** la última frase repite la primera y regresa la imagen del cuadro 0 (dinosaurio + silla + X).
**Comentario fijado:** "¿Tú también creías que era una silla? 🐢"

## Checklist
- [x] "Yoshi" es la primera palabra; un solo dato (la "silla" es un caparazón).
- [x] s 3-8: prueba con el mismo objeto (zoom a la silla + "lo dijo Nintendo"), sin año, consola ni nombre del creador. El porqué (pariente de las tortugas) llega en el s ~20.
- [x] Cierre en bucle; sin pedir suscripción. Título 36 caracteres, afirmación, una mayúscula (NO), una emoji al final.
- [x] No es de "el juego te ayuda o te engaña". Categoría distinta a la del Short anterior (Mario 3 zapato, Récords y números).
- [x] Nada de Yoshi, Mario, logo ni arte de Nintendo: dinosaurio o criatura genérica en otros colores (sin verde + rojo, sin botas, sin nariz grande redonda), plomero genérico del motor, tortuga real.

## Descripción
La cosa roja en la espalda de Yoshi no es lo que todos pensamos, y lo dijo el propio equipo que lo creó. Fuente: entrevista oficial de Nintendo (2017), vía SoraNews24. #Yoshi #SuperMarioWorld #Nintendo #DatosCuriosos #Shorts

**Etiquetas:** yoshi, super mario world, yoshi caparazon, yoshi silla de montar, yoshi tortuga, mario y yoshi, snes, nintendo curiosidades, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 14 dic 2026)
- Lo rojo en la espalda de Yoshi no es una silla de montar sino un caparazón; según las especificaciones de diseño de Takashi Tezuka (director de Super Mario World), Yoshi es de una especie relacionada con las tortugas: SoraNews24, "Nintendo confirms that yes, Mario is punching Yoshi…" (29 sep 2017; "The red thing on Yoshi's back? That's not a saddle.") https://soranews24.com/2017/09/29/nintendo-confirms-that-yes-mario-is-punching-yoshi-in-the-back-of-the-head-in-super-mario-world/amp/ · GameZone, "Nintendo confirms Mario is hitting Yoshi on the back of his head; Yoshi's 'saddle' is actually a shell" https://gamezone.com/?p=295375
- Viene de la entrevista oficial de Nintendo con Takashi Tezuka y Shigefumi Hino (diseñador del personaje) sobre Super Mario World (2017): SoraNews24 (misma nota) · Engadget, "Yes, Mario was punching Yoshi in the head" (28 sep 2017) https://www.engadget.com/2017/09/28/yes-mario-was-punching-yoshi/
- Ojo al producir: NO meter el dato del golpe en la cabeza (es otro dato, y ya es muy conocido); solo el caparazón. Al dibujar, la "silla" en cian o naranja, nunca roja sobre verde.

## Inspiración
- Outlier propio (paso 10.3): "Super Mario Bros. 3 nunca pasó de verdad 🎭" (3,436 vistas, 2.5× el promedio de 14 días): mismo tipo de gancho ("lo que ves es otra cosa", secreto de diseño), otro juego y otro dato.
- Outliers del nicho del 14 dic: Vradum "3 Mario 64 Secrets You Probably Missed" (~4.3×) y El HIPPO "el DETALLE OCULTO de FARCRY 3" (~35×): un detalle que tenías enfrente; reglas 5 y 8 de outliers (promete algo escondido sin decir qué en el título).

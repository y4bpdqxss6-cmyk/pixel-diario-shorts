# Guion en cola — 2026-12-14 #1: Mario 3 tiene un bloque que te saca del escenario (Parte 1)

**Título:** Mario 3 te deja salir del escenario 🎭 (Parte 1) (47 caracteres)
Serie: mario3-secretos, parte 1 de 2
Truco: si te agachas unos segundos sobre cierto bloque, caes detrás del decorado y, corriendo por atrás, llegas a una casa secreta con un objeto que salta mundos enteros.
Enfoque: un movimiento simple del jugador saca al personaje del escenario y lo lleva a una zona escondida detrás del decorado.
Categoría: Secretos de desarrollo
Fórmula de gancho: **secreto de diseño** (algo del escenario que ves está ahí por una razón que nadie te dijo; además se puede probar).
Prueba corta: sí (14 dic es par: 25-30 s, 70-80 palabras).

**Primera línea (0-3 s, 10 palabras):** "Mario 3 tiene un bloque que te saca del escenario."
Para la voz: "Mário tres".

**Texto en pantalla del gancho:** MARIO 3 FUERA DEL ESCENARIO (resalta "ESCENARIO")

## Guion con marcas de tiempo
Unas 78 palabras, ~28 s (voz es-419, velocidad 1.04-1.10). 9-10 tomas. Técnica de dibujo: PIXEL ART (juego de NES): `motor.RETRO["on"] = True`. Chip "PARTE 1/2" toda la escena (arriba a la derecha, fuera de la zona del gancho y de la mascota); en el último segundo, chip "PARTE 2 HOY →" sin cambiar la voz.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Mario 3 tiene un bloque que te saca del escenario." | Cuadro 0 = lo más fuerte: escenario de teatro genérico (telón rojo a los lados, tablas) con plataformas de colores; un plomero genérico (casco amarillo, overol verde, sin gorra roja ni bigote ni letras) parado en un bloque blanco que parpadea; el plomero ya se está hundiendo hacia atrás (se oscurece). Texto MARIO 3 FUERA DEL ESCENARIO. |
| 3-6 s | "Y no es un error: te lleva a un cuarto escondido." | Segunda sorpresa: detrás del decorado se ilumina una puerta secreta; chip "NO ES UN ERROR". |
| 6-10 s | "Es un bloque blanco, igual que los demás." | Zoom fuerte a una fila de bloques blancos iguales; uno brilla. Chip "MUNDO 1-3". |
| 10-14 s | "Pero si te agachas encima… y esperas cinco segundos…" | El plomero se agacha (gesto); reloj grande 5 → 0 en píxeles. |
| 14-18 s | "caes detrás del decorado. Ahora caminas por atrás de todo." | El cambio más fuerte: el plomero cae a una capa oscura detrás de las plataformas (se ve en sombra); chip "DETRÁS DEL DECORADO". Glitch "¿En serio?". |
| 18-22 s | "Corres por detrás, pasas atrás de la meta…" | Paneo lateral rápido: el plomero en sombra pasa detrás de una meta genérica (cuadro con estrella). |
| 22-26 s | "y te espera una casita con un silbato que te salta mundos enteros." | Casita con techo de hongo genérica, cofre que se abre (`cofre`), silbato genérico de píxeles con destellos; chip "SALTA MUNDOS". |
| 26-29 s | "Por eso Mario 3 tiene un bloque que te saca del escenario." | Regresa el escenario del cuadro 0; chip "PARTE 2 HOY →" el último segundo. |

**Final en bucle:** la última frase repite la primera y regresa la imagen del cuadro 0.
**Comentario fijado:** "La Parte 2 sale hoy en la noche 👀 ¿qué crees que pasó?"

## Checklist
- [x] "Mario" es la primera palabra; un solo dato (el bloque blanco que te saca del escenario).
- [x] Segunda sorpresa en el s 3 (no es error: cuarto escondido); nada de año ni creador en el s 3-8. El porqué/premio (la casita con el silbato) llega después del s 20.
- [x] Cierre en bucle; sin pedir suscripción. Título 47 caracteres con "(Parte 1)", afirmación, una emoji antes del paréntesis, sin mayúsculas.
- [x] Truco distinto a todos los anteriores (shorts/notas/, cola/usados/, 50 títulos del canal). Lo más cercano: "Super Mario Bros. 3 nunca pasó de verdad" (todo el juego es una obra de teatro): aquí es un bloque concreto que el jugador puede usar para salir del decorado y llegar a un premio; es la variación pedida por el outlier propio (mismo juego y mismo tipo de gancho, otro dato).
- [x] No es de "el juego te ayuda o te engaña". Categoría distinta a la del Short anterior (Zelda Kioto, Conexión con el mundo real) y a la Parte 2 (Récords y números).
- [x] Nada de Mario, Toad, bloques "?", logo ni tipografía de Nintendo: plomero genérico (casco amarillo, overol verde), casita con techo de hongo genérico, silbato y cofre genéricos.

## Descripción
En el primer castillo de Mario 3 hay un bloque blanco que esconde una salida que casi nadie encuentra. Fuente: Super Mario Wiki y Thonky. #SuperMarioBros3 #Mario #Nintendo #DatosCuriosos #Shorts

**Etiquetas:** super mario bros 3, mario 3, mario bros 3 secretos, bloque blanco mario 3, silbato mario 3, mario curiosidades, nintendo, nes, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 13 dic 2026)
- Agacharse sobre un bloque blanco unos segundos hace caer a Mario detrás del escenario: Super Mario Wiki, "White Block (platform)" (≈6 segundos del juego) https://www.mariowiki.com/White_Block_(platform) · Thonky, World 1-3 ("crouch for five seconds to fall behind the scenery") https://thonky.com/super-mario-bros-3/world-1-3 · Screen Rant https://screenrant.com/super-mario-bros-3-hidden-areas/
- En el 1-3, al llegar al final por detrás, entras a una casa de Toad especial con el silbato (Warp Whistle) que lleva a la zona de saltos de mundo: Super Mario Wiki (misma página y "Warp Whistle" https://mariowiki.com/Warp_Whistle) · Thonky (misma página) · Screen Rant.
- Ojo: la voz dice "cinco segundos" (Thonky, Screen Rant: "unos segundos"); Super Mario Wiki dice unos 6 segundos del reloj del juego. Si se quiere evitar la diferencia, cambiar a "unos segundos".
- Descartado: decir que los enemigos no te ven estando atrás (Thonky dice que hay que esquivarlos).

## Inspiración
- Outlier propio (paso 10.3): "Super Mario Bros. 3 nunca pasó de verdad 🎭" 3,436 vistas = 2.5× el promedio de 14 días (~1,352): variación con el mismo juego y el mismo tipo de gancho (secreto de diseño del escenario), otro dato.
- Outliers del nicho del 13 dic: "¿Y Ahora Qué? | GTA VI" "Cómo conseguir GRATIS… (truco secreto)" (~7×) y AJgamingtips "4 GTA 6 Driving Secrets…" (~4.9×): algo que el jugador puede probar (regla 9 de outliers) + "secreto" (regla 8).

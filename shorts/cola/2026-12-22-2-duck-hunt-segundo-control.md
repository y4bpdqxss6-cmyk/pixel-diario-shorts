# Guion en cola — 2026-12-22 #2: Duck Hunt: ¿Qué pasa si usas el segundo control? 🦆

**Título:** Duck Hunt: ¿Qué pasa si usas el segundo control? 🦆 (50 caracteres; regla 21: única excepción a "nunca una pregunta")
Truco: con el segundo control, otra persona maneja al pato y lo puede esquivar de cada disparo.
Enfoque: una función que venía desde el primer día en un juego de la infancia y que casi nadie probó, aunque estaba escrita en el manual.
Categoría: Secretos de desarrollo
Fórmula de gancho: **lo has hecho mal toda la vida** ("Si haces X, resultado sorprendente").
Prueba corta: sí (22 dic es par: 25-30 s, 70-80 palabras).
Prueba GTA VI: no (el de GTA VI del día es el #1).
Prueba qué pasa si: sí (regla 21).
Experimento E1: sí — pregunta "¿Jugaste Duck Hunt con tu hermano?" (última línea de la descripción, comentario fijado y chip "¿LO JUGASTE?" en el último 1.5 s).
Render 3D: sí — **Short completo en 3D** (cubitos), con losetas de 2D a 3D en el s 1.2 del gancho; ver "Toma 3D lista" al final (pedido de Dany, 21 dic).
Técnica: píxeles (juego retro: NES, 1984) — `motor.RETRO["on"] = True` y al menos 2 tomas con `mundo_pixel()`.

**Primera línea (0-3 s, 10 palabras):** "Duck Hunt tenía un segundo jugador, y casi nadie lo usó."
Para la voz: "Dak Jant".

**Texto en pantalla del gancho:** EL PATO TENÍA DUEÑO (resalta "DUEÑO"). 4 palabras.

## Guion con marcas de tiempo
Unas 76 palabras, ~28 s (voz es-419, velocidad 1.0). 10 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Duck Hunt tenía un segundo jugador, y casi nadie lo usó." | Cuadro 0 = lo más fuerte: un pato real en píxeles (`animal("pajaro", pixel=12)`, café y verde, colores naturales, nunca el diseño del juego) grande en el centro, volando, con una mira genérica persiguiéndolo... y el pato la esquiva a saltos, como si alguien lo manejara. Un cable de control cuelga del pato y sale del cuadro. |
| 3-8 s | "Tú, con la pistola de plástico, y alguien más en el sillón, con el control." | El MISMO pato del mismo tamaño sigue esquivando; la cámara abre de golpe y se ve que el cable llega a un control genérico (`control()`) en manos de un `persona("civil")` sentado en un sillón, junto a otra persona que apunta con una pistola de juguete genérica (sin colores de la real). Chip "JUGADOR 2". |
| 8-11 s | "Pero ese control no estaba de adorno." | `mundo_pixel(lugar="dia", quien=None)` con el pato encima; zoom de golpe a la cruceta del control, que se ilumina. |
| 11-15 s | "En el modo de un pato, la cruceta del control dos lo mueve." | `mundo_pixel(lugar="dia")`: flechas (`flecha()`) arriba/abajo/izquierda/derecha y el pato las sigue a saltos, con su sombra. Chip "MODO A". |
| 15-20 s | "Arriba, abajo, a los lados: tu hermano podía salvarlo de cada disparo." | Tres disparos (destellos blancos) y el pato los esquiva uno por uno; la persona del control festeja, la de la pistola se enoja. Glitch "¿En serio?" (sorpresa → feliz, mínimo 3.5 s). |
| 20-25 s | "Y no era un truco escondido: venía en el manual, y casi nadie lo leyó." | `carpeta()` / libreto genérico que se abre (sin portada ni logo real) y una flecha apunta a una línea resaltada con un dibujo de cruceta; la cámara revela (`camara()`) que el librito estaba bajo el sillón, empolvado. Chip "DESDE EL PRIMER DÍA". |
| 25-28 s | "Así que Duck Hunt tenía un segundo jugador, y casi nadie lo usó." | Regresa el pato del cuadro 0 esquivando la mira; chip "¿LO JUGASTE?" arriba en el último 1.5 s. |

**Final en bucle:** termina en "y casi nadie lo usó" y el video vuelve a la misma frase del inicio.
**Comentario fijado:** "¿Jugaste Duck Hunt con tu hermano?"
**Video relacionado (para el aviso):** Super Mario Bros. no cuenta segundos ⏱️ (https://www.youtube.com/watch?v=quR8npqjsyY), el Short de NES con más vistas del canal.

Base: pato → `animal("pajaro")` en píxeles y colores naturales de pato (nunca el pato ni el perro del juego; el perro NO sale) · jugadores → `persona("civil")` en dos colores · pistola de luz → pistola de juguete genérica, gris y azul, sin la forma ni los colores de la real · control → `control()` genérico · manual → librito sin portada ni letras reales. Sin logos ni la pantalla del juego.

## Checklist
- [x] "Duck Hunt" abre la frase; un solo dato (el segundo control maneja al pato).
- [x] s 3-8: el mismo pato del mismo tamaño, y le pasa algo nuevo (se ve quién lo maneja). Sin año, lugar ni fuente.
- [x] El "por qué nadie lo sabía" (estaba en el manual) llega después del s 20.
- [x] Truco distinto a todos (ningún Short anterior de un segundo jugador oculto ni de manejar al enemigo); distinto al #1 de hoy.
- [x] Categoría Secretos de desarrollo: distinta a la del #1 (Comparaciones). No es "el juego te ayuda o te engaña".
- [x] Público de 25-44 años (regla 22): clásico de NES, recuerdo del sillón con el hermano.
- [x] Nada de personas reales (no se menciona al actor que lo hizo viral en 2018).

## Descripción
Mientras tú disparabas, alguien más pudo estar del lado del pato. Fuente: el manual de 1984 (vía Truth or Fiction) y Digital Trends.
¿Jugaste Duck Hunt con tu hermano?
#DuckHunt #Nintendo #NES #Videojuegos #Shorts

**Etiquetas:** duck hunt, duck hunt secreto, duck hunt segundo control, duck hunt nes, nintendo nes, juegos retro, secretos de videojuegos, curiosidades gamer, datos curiosos videojuegos, que pasa si

## Fuentes (2 por dato, revisadas el 21 dic 2026)
- En el modo A, el segundo jugador mueve al pato con la cruceta del control 2 (el manual: "Used with Game A for second player to control duck's flight pattern"): Truth or Fiction, 2 nov 2021 https://www.truthorfiction.com/does-the-second-controller-control-the-duck-in-duck-hunt/ · Digital Trends, 18 sep 2018 https://digitaltrends.com/gaming/seth-rogen-duck-hunt-trick (también lo cuenta ComicBook https://comicbook.com/gaming/news/duck-hunt-nes-secret-viral-two-player-seth-rogen/).
- Venía en el manual y no era secreto, aunque casi nadie lo sabía: Digital Trends ("the instruction booklet mentions it") · Truth or Fiction (cita el manual).
- No se dice: que el perro se pueda controlar; botones de START/SELECT del jugador 2 (no confirmado).

## Inspiración
- Regla 9 de outliers (algo que el jugador puede probar él mismo) y regla 21 ("¿Qué pasa si…?").
- Outlier del 21 dic "Si escuchas a un perro ladrar en gta 6 síguelo" (~4.2×): una acción concreta del jugador con consecuencia escondida. Regla 22 (clásicos de NES).

## Toma 3D lista — SHORT COMPLETO EN 3D (pedido de Dany, 21 dic noche)
Dany pidió que este Short vaya **completo en 3D, con transición**: el gancho arranca en 2D (cuadro 0 como dice el guion) y en el s 1.2 se parte en losetas y entra el 3D; desde ahí **todas las tomas son 3D** (estilo **cubitos**: Duck Hunt es de NES). Una sola transición. Voz, subtítulos, letreros, chips y glitch van encima como siempre; la mascota 2D no sale. Tomas en `noticias-bots/shorts/motor3d/tomas/listas/` (código `tomas/duckhunt_3d.py`), 24 fps, sin audio:

| Toma del guion | Clip 3D | Qué se ve | Cómo se coloca |
|---|---|---|---|
| 0-3 s | `2026-12-22-2-duck-hunt-segundo-control-a` (3.6 s) | pato real de cubitos al centro, con un cable que le cuelga y sale por abajo; la mira llega y dispara (s 0.9), el pato esquiva hacia arriba; otro disparo (s 2.3), esquiva hacia abajo | `losetas3d(F, "2026-12-22-2-duck-hunt-segundo-control-a", lt, lambda f: escena_2d(f, t, lt), t, t0=1.2, dur=0.9)`; el 2D del gancho con el pato grande al centro (mismo lugar que el 3D) |
| 3-8 s | `…-b` (5.0 s) | la cámara arranca pegada a la pantalla de una tele de bulbo (se ve el pato del gancho), se aleja y la rodea por arriba hasta ver el cuarto de los 90: sillón mostaza, una persona con el control (el cable llega a la consola) y otra apuntando con una pistola de juguete | `clip3d(F, "…-b", lt)` |
| 8-11 s | `…-c` (3.2 s) | acercamiento al control en las manos; en el s 1.0 la cruceta se ilumina y parpadea; la persona pone cara de sorpresa | `clip3d(F, "…-c", lt)` |
| 11-15 s | `…-d` (4.5 s) | campo de día: flechas de cubitos aparecen junto al pato (arriba s 0.5, derecha 1.5, abajo 2.5, izquierda 3.5) y el pato salta hacia cada una | `clip3d(F, "…-d", lt)` |
| 15-20 s, 1.ª parte | `…-e1` (2.8 s) | tres disparos con destello: el pato esquiva arriba (s 0.45), abajo (1.3) y hacia un lado (2.1) | `clip3d(F, "…-e1", lt)` hasta lt = 2.6 |
| 15-20 s, 2.ª parte | `…-e2` (3.0 s) | el cuarto: ella dispara tres veces (la tele destella), él suelta el control y festeja con los brazos arriba, ella se enoja | `clip3d(F, "…-e2", lt - 2.6)` |
| 20-25 s | `…-f` (5.0 s) | un manual genérico abierto bajo el sillón, con polvo; una flecha señala un renglón que se ilumina (s 0.7) y la cámara se aleja hasta ver el sillón y a los dos | `clip3d(F, "…-f", lt)` |
| 25-28 s | `…-a` otra vez | regresa el pato del gancho (cierre en bucle) | `clip3d(F, "…-a", lt)` |

(`…` = `2026-12-22-2-duck-hunt-segundo-control`.) Si un clip no existe, `clip3d` devuelve False: dibuja esa toma en 2D como dice el guion. Si la voz de una toma dura más que su clip, se queda el último cuadro; mejor cortar la toma.
Revisa los cuadros de la mitad de las losetas (s 1.4-1.9): si el pato 2D y el 3D no coinciden, usa corte directo en el s 1.2.
Nada del juego: pato real en colores naturales (diseño propio), sin perro, sin pasto alto, sin la pantalla, la pistola ni el control del juego; consola, control, tele y pistola genéricos; personas inventadas.
En la nota: "Render 3D: sí (Short completo en 3D, cubitos, desde el s 1.2, losetas en el gancho)".

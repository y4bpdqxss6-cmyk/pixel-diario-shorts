# 2026-12-22 (noche) — Duck Hunt: ¿Qué pasa si usas el segundo control? 🦆

Origen: cola de pixel-diario-shorts (2026-12-22-2-duck-hunt-segundo-control.md), usado tal cual. Cambios: (1) "la cruceta del control dos" → "la cruceta del otro control" (las fuentes no coinciden en qué puerto: el manual dice "segundo jugador", StrategyWiki dice el control del puerto 1 porque la pistola va en el 2); (2) última frase por el experimento E2; (3) letreros ajustados para no repetir la voz.
Fórmula de gancho: lo has hecho mal toda la vida ("Si haces X, resultado sorprendente").
Truco: con el segundo control, otra persona maneja al pato y lo puede esquivar de cada disparo.
Enfoque: una función que venía desde el primer día en un juego de la infancia y que casi nadie probó, aunque estaba escrita en el manual.
Categoría: Secretos de desarrollo
Revisión YouTube (paso 4d, Zapier, 22 dic ~15:15 CST): ni el título ni el dato están en el canal (50 videos revisados).
Truco (4b): ningún Short anterior trata de un segundo jugador oculto ni de manejar al enemigo.
Variedad (4c): anterior = GTA VI ni sus creadores (Comparaciones); este = Secretos de desarrollo. No es "el juego te ayuda/engaña". Enfoque distinto a los últimos 7 días.
Prueba corta: sí (día par, 25.4 s, ~72 palabras). Prueba GTA VI: no (el de GTA VI del día fue el de la mañana). Prueba qué pasa si: sí.
Render 3D: sí (Short completo en 3D, cubitos, desde el s 1.2, losetas en el gancho; tomas a, b, c, d, e1, e2, f y a otra vez; el último 0.35 s vuelve al plano 2D del cuadro 0 para el bucle).
Técnica: píxeles (juego retro: NES, 1984) en el 2D del gancho con mundo_pixel() y animal(pixel=12). RETRO quedó apagado a propósito porque pixelaba las tomas 3D; solo 1 toma con mundo_pixel (el resto del Short es 3D de cubitos, pedido de Dany).
Experimento E1: sí — "¿Jugaste Duck Hunt con tu hermano?" (descripción, comentario fijado y chip "¿LO JUGASTE?" en el último 1.5 s).
Experimento E2: sí —
  Última: "Así que, aunque lo tenías en la sala,"
  Primera: "Duck Hunt tenía un segundo jugador, y casi nadie lo usó."

## Ganchos (3)
1. "Duck Hunt tenía un segundo jugador, y casi nadie lo usó." (6/6) ← el de la cola
2. "En Duck Hunt, el pato tenía dueño." (5/6)
3. "Duck Hunt dejaba que tu hermano salvara al pato." (5/6)

## Datos y fuentes (revisadas el 22 dic 2026)
- En el juego de un pato (Juego A), un segundo jugador mueve al pato con la cruceta de un control: Mental Floss https://mentalfloss.com/article/557540/seth-rogen-reveals-duck-hunt-secret-nintendo (cita el manual: "Used with Game A for second player to control duck's flight pattern") · Almar's Guides https://almarsguides.com/retro/walkthroughs/nes/games/duckhunt/misc/controls/ (D-Pad, Juego A) · StrategyWiki https://StrategyWiki.org/wiki/Duck_Hunt · Truth or Fiction https://www.truthorfiction.com/does-the-second-controller-control-the-duck-in-duck-hunt/
- Venía en el manual y casi nadie lo sabía: Digital Trends https://digitaltrends.com/gaming/seth-rogen-duck-hunt-trick ("the instruction booklet mentions it") · Mental Floss.
- No se dice: qué dirección hace qué, ni que se pueda controlar al perro.

## Visual
Base: pato → animal("pato_vuela", pixel=12) en el 2D y pato real de cubitos en el 3D (colores naturales, nunca el pato del juego; sin perro) · jugadores → personas inventadas de cubitos · pistola de luz → pistola de juguete genérica · control → control genérico · manual → librito sin portada ni letras.
Cambios respecto al último video (GTA VI ni sus creadores): todo en 3D de cubitos (antes 2D normal), música "retro" (antes "misterio"), entrada del gancho (pato en píxeles con mira que se parte en losetas, texto del gancho abajo en y 1210 en vez de arriba), chips arriba en y 250, cámara viva apagada.
Glitch: 1 aparición de ~4.5 s en el giro (s 13.5-17.8), abajo a la derecha sobre el piso para no tapar a los jugadores.

## Medidor de ritmo
DURACION: 25.4 s · CAMBIOS: 23 · HUECO_MAX: 2.0 s · PRIMER_SEGUNDO: se mueve (24 cuadros) · HUECOS_DE_MAS_DE_5_5S: ninguno · RESULTADO: PASA

## Checklist antes de producir
- [x] No empieza con Hola/Hoy/¿Sabías que? · [x] "Duck Hunt" en el s 0 · [x] un solo dato · [x] el porqué (estaba en el manual) después del s 17.8/20 · [x] cambio cada 2-4 s (medido: PASA) · [x] letreros sin repetir la voz · [x] cuadro 0 se mueve · [x] la última frase lleva a la primera · [x] sin suscríbete/like · [x] título escrito, 50 caracteres (regla 21) · [x] fuentes anotadas.
Base: pato → pato real (animal "pato_vuela" en píxeles en el 2D; pato real de cubitos en el 3D)
Base: jugadores (el que dispara y el del control) → personas inventadas de cubitos (persona "civil")
Base: pistola de luz → pistola de juguete genérica · control → control genérico · manual → librito sin portada ni letras

## Video largo:
- Juego: Duck Hunt (NES, 1984)
- Secreto en 6-8 palabras: El segundo control maneja al pato
- Puente de entrada: "Y si creías conocer los juegos de tu sala, Duck Hunt tenía un truco:"
- Grupo: Nintendo / NES
- Nada importante fuera de x 60-1020 (chips centrados, subtítulos centrados).

Video relacionado (para el aviso): Super Mario Bros. no cuenta segundos ⏱️ (https://www.youtube.com/watch?v=quR8npqjsyY)

YouTube (Zapier, 22 dic 2026 21:28 UTC): ID U5vbQubo7fQ · https://www.youtube.com/watch?v=U5vbQubo7fQ

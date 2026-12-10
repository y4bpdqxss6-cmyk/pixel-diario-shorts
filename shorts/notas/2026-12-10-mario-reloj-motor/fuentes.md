# Fuentes — Super Mario Bros. no cuenta segundos (2026-12-10, mañana)

Tema: **de la cola** (`shorts/cola/2026-12-10-1-super-mario-bros-no-cuenta-segundos.md`, el más antiguo), usado tal cual: título, primera línea, texto del gancho (MARIO: NO SON SEGUNDOS, resalta "NO"), guion con tiempos y tomas, cierre en bucle, descripción, hashtags y etiquetas. Adaptaciones: pronunciación ("Súper", números con letra); chips que suman dato en vez de repetir el subtítulo (UN JUEGO DE 1985, TU TIEMPO, A TODA PRISA, 400 × 1 S, 6 MIN 40 S… ¿O NO?, PRUEBA LADO A LADO, 1 VUELTA = 60 S, CARRERA DE RELOJES, 2.5 VECES MÁS RÁPIDO, 24 CUADROS, POR CADA NÚMERO, Y AÚN FALTA, 400 × 0.4 S, 160 S REALES, 1 DEL JUEGO = 0.4 S, MEDIDA PROPIA, ARRIBA A LA DERECHA, 400 = 2:40); la carrera de relojes va acelerada ×4 en los dos lados (misma proporción) y lo dice en pantalla ("VISTA ACELERADA"); subtítulos con cortes a mano; comentario fijado con "Mañana sale otro secreto.".

**Fórmula de gancho:** número que no cuadra (inspirada en mis outliers Pac-Man 256 y Mario 3). Cuánto dura cada número llega en el s ~20.5 ("cuatro décimas").
**Truco:** el reloj de la esquina no mide segundos: cada número dura cuatro décimas, y los 400 de "tiempo" son 2 minutos y 40 segundos reales.
**Enfoque:** un número que ves en pantalla todo el juego no mide lo que crees.
**Categoría:** Récords y números (el anterior, Bowser buey, fue Historia u origen).
No es de la serie "el juego te ayuda o te engaña en secreto" (el reloj es igual para todos).

## Revisión de YouTube (Zapier, youtube_find_video, 50 últimos)
Funcionó. Ningún título sobre el reloj o el tiempo de Mario. Cercanos: "Doom te miente con tu barra de vida" (te ayuda: otro truco), "Pac-Man tiene un nivel que no se puede pasar" (contador que se desborda), "Super Mario Bros. te da clases sin avisar" y "Super Mario Bros. 3 nunca pasó de verdad" (misma franquicia, otro truco). Título no repetido. Bowser buey (9 dic noche) aún no aparece en el canal (programado en Metricool).

## Regla del truco
Ningún "Truco:" anterior ni título publicado trata de una unidad de medida en pantalla que no es la que crees. Pac-Man 256 (contador que no pasa de 255 y rompe el nivel), Mew 300 bytes, Tetris 3,000 vueltas, Doom barra de vida (te ayuda): distintos.

## Últimos 14 Shorts (enfoque)
Bowser buey (primer dibujo era otro animal) · Pac-Man cruces (regla escondida del mapa) · Pokémon Go pasos (efecto en el cuerpo) · Mario clases (nivel tutorial escondido) · Fortnite zombis (el juego original era otro) · Pokémon color (probabilidad rara) · Minecraft dentro (computadora de fans) · Pokémon número 1 (lista secreta del código) · Nintendo teléfono (ayuda antes de internet) · Tetris espacio (primer juego fuera de la Tierra) · Minecraft biblioteca (escondite de prensa) · Mario 3 (obra de teatro) · Pac-Man 256 (contador que rompe el nivel) · Pokémon millón de manos (multitud). En la cola: Pokémon Rojo ataque al revés. Ninguno con "una unidad en pantalla que no es la que crees". En los últimos 7 días no hay ninguno de "el juego te ayuda/engaña en secreto".

## Ganchos (1 punto c/u: conocido · contradice · "tú" · ≤7 palabras · sin audio · imagen fuerte)
1. "Super Mario Bros. tiene un reloj que no cuenta segundos." — 4/6. **Elegido (cola).**
2. "Super Mario Bros. no cuenta segundos." — 5/6 (título).
3. "Tu tiempo en Mario no son segundos." — 5/6.

## Datos y fuentes (cola: revisadas el 9 dic; reconfirmadas hoy con WebSearch/WebFetch)
| Dato | Fuentes |
|---|---|
| En Super Mario Bros. cada unidad del reloj dura 0.4 s (24 cuadros a 60 Hz) | Super Mario Wiki, "Time Limit" https://www.mariowiki.com/Time_Limit · NESdev, "Timer in 'Super Mario Bros.' not in seconds" ("400 time units of 24 frames each") https://nesdev.nes.science/f5/t14000.xhtml |
| La mayoría de los niveles empiezan en 400 = 160 s reales (2:40) | Super Mario Wiki ("400 time units (160 seconds in real time)") · NESdev (400 × 24 cuadros ÷ 60 = 160 s) |
| 400 s = 6 min 40 s ("casi siete minutos"); 1 ÷ 0.4 = 2.5 veces más rápido | cuentas propias |
| Super Mario Bros. es de 1985 | Super Mario Wiki · conocimiento general |
Nota: en el hilo de NESdev un usuario sugiere 21 cuadros, sin confirmarlo; la wiki y el autor del hilo dicen 24. No se dice por qué lo hicieron así (ninguna fuente lo dice).

## Cambios visuales vs. el último video (Bowser buey)
Paleta "reloj LED" (negro azul verdoso + rojo LED + amarillo, con cian) en vez de "estudio de dibujo" naranja/lima; música "retro" (antes "epico"); gancho: un contador de 7 segmentos que entra de golpe y baja rápido, con una esfera de reloj gigante con aguja que barre detrás (antes una hoja que cae y un lápiz que dibuja); palabra actual del subtítulo en cian (antes naranja). Todo genérico: contador de 7 segmentos, plataformas inventadas, reloj de arena, cronómetro y balanza sin marca. Nada de Mario, bloques "?", tipografía, música ni logo del juego.

## Checklist antes de producir
- [x] No empieza con "Hola", "Hoy" ni "¿Sabías que…?" · [x] "Super Mario Bros." son las 1.as palabras · [x] un solo dato · [x] cuánto dura cada número después del s 20 · [x] algo cambia cada 2-4 s (medido abajo) · [x] cuadro 0 se mueve · [x] cierre en bucle · [x] sin pedir suscripción · [x] título escrito, 38 caracteres · [x] fuentes anotadas.

## Ritmo (medir_ritmo.sh)
```
DURACION: 34.7 s
CAMBIOS: 16
HUECO_MAX: 4.9 s
PRIMER_SEGUNDO: se mueve (14 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```
1.er render, PASA a la primera.
Voz sintética (Kokoro es-419): no se pudo escuchar desde la sesión.

# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-12** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 56 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 4, 5, 6, 7, 10, 15, 20, 25, 30 y el último; volumen con `volumedetect`; duración con `ffprobe`. **Nuevo hoy:** curvas de retención de YouTube Analytics (8 Shorts) cruzadas con los cuadros del segundo donde más gente se va.

Revisados hoy: los **2 Shorts publicados desde la revisión anterior** (Zelda Ocarina iba a ser en primera persona, 11 dic 20:58; Pokémon tiene una ballena que pesa 398 kilos, 12 dic 08:33), los 3 mejores por % visto con .mp4 (Space Invaders 128 %, Pac-Man fantasmas 84 %, Pac-Man 256 81 %), los 3 peores (Zelda nombre 35 %, Tetris creador 43 %, Doom traición 43 %) y los 2 que entran a contar (Mario reloj 72 %, Bowser buey 56 %).

## Dónde se va la gente (curvas de retención)

| Short | % visto | Caída más fuerte (después del s 3) | Qué pasa en pantalla y en la voz justo ahí |
|---|---|---|---|
| Space Invaders | 128 % | s 4–6, −0.22 | Sigue el juego en pantalla; el número grande cuenta 1978 → 28 → 55. "En Space Invaders, de 1978, empiezas contra 55 marcianos." |
| Pac-Man 256 | 81 % | s 4–6, −0.14 | "NIVEL ???" → "256" gigante → escalera de niveles. Es el dato, no contexto. |
| Mario reloj | 72 % | s 4–6, −0.15 | Etiqueta "UN JUEGO DE 1985", pero con la pantalla del juego y la flecha al reloj ("Arriba, en la esquina"). |
| Pac-Man fantasmas | 84 % | s 24–29, −0.18 (en el s 4–7 baja 0.15) | "Toru Iwatani los programó así para Pac-Man, en 1980": creador + año. La etiqueta dice **1970** y la voz **1980**. |
| Bowser buey | 56 % | s 4–8, **−0.42** | "¿CUÁNDO?" / "Es 1985, y Miyamoto dibuja al jefe final": el buey del gancho desaparece y entra un castillo dibujado. |
| Doom traición | 43 % | s 4–6, **−0.39** | "Es 1993." con "1993" gigante y una mirilla sola en un fondo vacío por 3 s; los monstruos del gancho se van. |
| Zelda nombre | 35 % | s 4–6, **−0.46** | "Mediados de los ochenta. Miyamoto tenía juego, pero no tenía nombre": cartucho gris con "???". |
| Tetris creador | 43 % | s 4–8, **−0.60** | "Alexey Pajitnov lo programó en Moscú, en los años ochenta": computadora vieja, el $0 del gancho se va. |

**Lo que se repite (8 de 8 curvas):** la primera caída fuerte llega en el **s 4–6, justo cuando termina el texto del gancho**. Cuánto se va depende de lo que entra ahí: en los 4 peores entra **contexto** (año, década, creador, "¿cuándo?") y **desaparece el objeto del gancho** → caen 0.39–0.60. En los 3 mejores se queda el juego en pantalla y **el número o el objeto del gancho sigue cambiando** (contador, "256", flecha al reloj) → caen 0.14–0.22. Pac-Man fantasmas confirma lo mismo más adelante: su peor tramo es la frase del creador y el año. Entra como regla 7 en "Aprendizajes de mis propios videos" (va en la misma dirección que la "Prueba de gancho y duración" de Dany).

## Ritmo (medidor)

- **Pasan 25 de 56.** Los **14 últimos Shorts pasan**. Pokémon ballena: 15 cambios, hueco 5.1 s, **1.er render**. Zelda Ocarina: 1.er render **NO PASA** (8 cambios, huecos de 5.7 s y 6.5 s); pasó al 2.º (16 cambios, hueco 3.6 s) partiendo la escena final y con golpe de luz en cada cambio.
- **Números:** PASA 62.4 % visto (21) vs NO PASA 56.6 % (31): 5.8 puntos. Mismo motor (desde el 29 nov): 61.5 % (10) vs 55.9 % (13). Por cambios: 10+ 62.2 % (24), 6–9 57.1 % (15), 0–5 55.2 % (13): 7.0 puntos. En % que se queda no hay diferencia (43.2 % vs 43.1 %). **No llega a 10 puntos: el medidor es el piso, no lo que sube el % visto.**

## Lo que ya está bien en los 2 Shorts nuevos

- **Gancho que cambia antes del s 2 (punto 3 de ayer): corregido.** Ballena: la báscula sube 0 → 363 → 398 KG en el s 0–2. Zelda: el ojo se abre del s 0 al s 1. Pasa a "mantenlo".
- **Lo más fuerte en el cuadro 0:** "POKÉMON: BALLENA DE 398 KG" (398 en amarillo) con la báscula, y "ZELDA: SIN LINK"; franquicia primero, letra enorme, buen contraste.
- **Segunda sorpresa en el s 3–8 (ballena):** "FICHA OFICIAL" con largo 14.5 m y peso 398 kg: prueba del gancho, no contexto. Así se pide en la prueba de Dany.
- **Bucle:** ballena termina en la báscula de 398 KG; Zelda en el ojo, el escudo y la espada del s 0.
- **Subtítulos** cortados en punto o coma, 3–6 palabras, sobre caja oscura.
- **Volumen:** −16.5 / −16.7 dB de media, pico −1.4/−1.5 dB, igual que los anteriores; la música no tapa la voz. 1080×1920, nítidos.
- **Sin personajes ni logos reconocibles:** la ballena es una gota con aleta (original), el héroe es un maniquí gris genérico, la consola no tiene marca. Bien.

## Problemas encontrados

1. **Zelda Ocarina hace justo lo que más hace caer la curva (s 4–7):** "Nintendo armaba su primer Zelda en 3D, para el Nintendo 64" con una consola genérica y luego un cubo de alambre: contexto y el ojo del gancho desaparece. Se produjo el 11 dic, antes de la prueba de Dany, pero es el patrón de Zelda nombre, Tetris, Doom y Bowser.
2. **Restos de transición, quinto día:** Zelda s 15 ("COMO UN SHOOTER" medio transparente y la mirilla fantasma sobre la malla) y s 25 (etiqueta fantasma arriba de "Hicieron pruebas en primera persona"); ballena s 25 ("COMO UN GLOBO" diminuta y desvanecida).
3. **Escenas lavadas donde va un dato:** Zelda s 10 ("SIN HÉROE", fondo rosa pálido y maniquí gris: casi no hay contraste); ballena s 25 ("como un globo": fondo azul grisáceo claro y la ballena transparente). Es el remate del porqué.
4. **El objeto se sale o se tapa:** ballena s 0 (la ballena entra cortada por la derecha), s 20 (la ballena de verdad cortada por el borde) y s 7 (el sello "OFICIAL" tapa el "398 kg", que es el dato).
5. **Poco juego en pantalla (Zelda):** del s 4 al s 25 casi no se ve nada del juego (consola, cubo, maniquí, triángulo de alerta, dos pantallitas). Los mejores muestran el juego casi todo el video.
6. **Frase larga con nombre difícil (Zelda, frase F):** "Pero había un problema: Yoshiaki Koizumi estaba modelando a Link… y no soportaba que no se viera" — 17 palabras y un nombre japonés que la voz sintética no marca bien; mejor "el que modelaba a Link".
7. **Dato que no cuadra en pantalla (viejo, Pac-Man fantasmas s 25):** etiqueta "TORU IWATANI 1970" con voz "en 1980". Ya está en "mantenlo" (cada número en pantalla igual al de la voz); se anota porque cae justo en su peor tramo.

## Proceso (notas de producción)

- Las 2 notas nuevas traen fórmula, medidor con cuántos renders y la subida (ID). Ballena: Zapier, 08:32 ET, "Metricool no se usó". Zelda: subido por Zapier el **11 dic a las 20:58 ET** sin hora programada en la nota: fue el **tercer Short del 11 dic** (11:56, 16:14, 20:58). El de las 16:14 (Pokémon ataque al revés) se quedó en **111 vistas en ~29 h**; la causa no se ve en los datos (público, procesado, no "para niños"), pero rompió "máximo 2 por día".
- Las notas de Zelda y ballena no traen "Prueba corta" ni "Video largo": esas reglas de Dany entraron la tarde del 12 dic, después de producirlas.
- **A las ~21:40 ET del 12 dic no hay Short de la noche** en el canal ni nota del 12 dic noche, y el guion de la cola (Minecraft zombis con gripe) sigue sin usar.

## Qué tienen los mejores y les falta a los peores

Los 3 mejores por % visto (Space Invaders, fantasmas, Pac-Man 256) tienen fondo oscuro, el juego moviéndose casi todo el video y, del s 3 al s 8, el mismo objeto del gancho cambiando (número que cuenta, fantasma que se mueve, nivel que sube). Los 3 peores (Zelda nombre, Tetris, Doom traición) dejan el gancho quieto del s 0 al s 3 y en el s 4 saltan a una escena de contexto (década, ciudad, año) sin el objeto del gancho.

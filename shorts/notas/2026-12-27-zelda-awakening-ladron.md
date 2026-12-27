# 2026-12-27 (noche) — Zelda Link's Awakening: ¿Qué pasa si robas en la tienda? 🏪

Origen: guion de la cola `2026-12-27-2-zelda-awakening-ladron.md` (pixel-diario-shorts), usado tal cual; solo se ajustó al motor (ver abajo).
Fórmula de gancho: **lo has hecho mal toda la vida** ("Si haces X, resultado sorprendente"), con "¿qué pasa si…?" en el título (regla 9 de outliers).
Truco: si te sales de la tienda sin pagar, el juego te cambia el nombre para siempre por "ladrón" y el tendero te elimina de un rayo si vuelves.
Enfoque: una acción que cualquiera intentó de niño (robar) y el castigo escondido que los programadores dejaron para quien lo hiciera.
Categoría: Secretos de desarrollo (el anterior, Payback 3 mapa, fue Récords y números).
Prueba qué pasa si: sí (regla 21). Prueba GTA VI: no. Prueba corta: terminó el 26 dic (E4 la reemplaza).
Experimento E1: no (se quitó el 26 dic): sin chip final ni pregunta en la descripción; la pregunta queda solo en el comentario fijado.
Experimento E2: sí — última: "Así que piénsalo dos veces, porque" → primera: "Zelda Link's Awakening te cambia el nombre si robas en la tienda." Último cuadro = cuadro 0 (tienda, explorador, recuadro "TU").
Experimento E3: no (Game Boy, no es clásico de arcade/PC/PS1).
Experimento E4: sí — 75 palabras, 27.3 s.
Técnica: píxeles (Game Boy, 1993) con RETRO; mundo_pixel() en 4 tomas (C, D, F, G).
Render 3D: no (no hay toma lista de una tienda en cubitos).
Variedad (4c): últimos 7 días — Payback 3 mapa (Récords), Street Fighter II mismo luchador (Comparaciones, no salió), Mario 2 otro juego (Historia), RE puerta (Secretos de desarrollo: carga disfrazada, no salió), GTA VI película (Récords), GTA VI robar coches (Comparaciones), GTA VI misión (Secretos de desarrollo: rutas alternas), GTA VI nadie te ve (Conexión), Mario 3 caballo (Historia), Duck Hunt segundo control (Secretos de desarrollo: 2.º jugador). Ningún enfoque igual; categoría distinta a la del anterior; no es "el juego te ayuda o te engaña" (te castiga y te lo dice).
Zelda (regla 8 de mis videos): la última fue el 13 dic (Kioto), 14 días.

## Revisión de YouTube (paso 4d)
Zapier respondió (50 últimos videos del canal, 27 dic). Ningún Short de robar ni de Link's Awakening. Zelda en el canal: Ocarina primera persona, ninjas, Kioto, nombre: otros trucos.

## Fuentes (2 por dato, revisadas el 26 y 27 dic 2026)
- Si robas, en el original de Game Boy tu nombre cambia a THIEF y te llaman así el resto del juego: RPG Site https://www.rpgsite.net/feature/9023-zelda-link-s-awakening-stealing-how-to-steal-from-the-shop · Destructoid https://www.destructoid.com/the-memory-card-88-the-mark-of-a-thief/ · SoraNews24 https://soranews24.com/2019/10/09/new-zelda-games-old-cheat-teaches-japanese-kid-a-valuable-lesson-about-actions-and-consequences/
- Si vuelves, el tendero te mata con un rayo (Game Over): RPG Site · SoraNews24 · Nintendo World Report https://nintendoworldreport.com/feature/26331/a-legacy-of-personality-the-characters-of-the-legend-of-zelda-the-shop-keeper-the-legend-of-zelda-links-awakening
- Darle vueltas al tendero para salir: Destructoid · RPG Site.

## Ganchos (3)
1. "Zelda Link's Awakening te cambia el nombre si robas en la tienda." (elegido, de la cola)
2. "En Zelda Link's Awakening, robar te deja sin nombre."
3. "Zelda Link's Awakening castiga a los ladrones para siempre."

## Cambios visuales respecto al último (Payback 3 mapa)
Fondo/paleta: tienda de 8 bits morada y cueva/día de píxeles (antes mapa realista); música "retro"; entrada del gancho con recuadro de nombre que parpadea; destello blanco en el rayo; chips en y 285.

## Ajustes al motor
- La frase del rayo se partió en 2 líneas (E/F) para que la cámara revele al tendero y el rayo caiga en su palabra.
- Glitch sale 2 veces: D ("¿Ups?", junto al explorador con THIEF) y E ("¡Uy!", sobre el tendero, ~3.3 s). Se quitó el pueblo que señala en D porque Glitch lo tapaba.
- Tendero = persona("tendero") (nuevo del 27 dic). Pantalla de guardar = pantalla_nombre().

## Base de cada personaje
Base: Link → persona("explorador") con ropa morada (sin túnica verde, gorro en punta, escudo ni pelo rubio)
Base: tendero → persona("tendero") con mandil y paliacate (no el vendedor del juego)

## Medidor de ritmo
```
DURACION: 27.3 s
CAMBIOS: 21
HUECO_MAX: 3.3 s
PRIMER_SEGUNDO: se mueve (25 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

## Video largo:
- **Juego:** The Legend of Zelda: Link's Awakening (Game Boy, 1993)
- **Secreto en 6-8 palabras:** Si robas, el juego te llama ladrón
- **Puente de entrada:** "Y si eso te sorprendió, en Zelda robar sale carísimo:"
- **Grupo:** Nintendo / Game Boy

Video relacionado: Zelda Ocarina iba a ser en primera persona 👁️ (https://youtube.com/shorts/_3nj69txWjQ)

## Publicación
- Zapier: falló 2 veces (16:2x ET, "429 Too Many Requests"); el video no apareció en el canal.
- Respaldo Metricool: programado el 27 dic 2026 a las 4:45 pm hora del Este (la hora de la regla 17, 4:30 pm, ya casi pasaba). ID 488846701 · https://app.metricool.com/planner/calendar?blogId=8066507&openWithPostUuid=-7142480710401176262
- Metricool: a las 4:45 pm dio ERROR "You have reached your Metricool account limit." Tercer intento con Zapier (4:50 pm ET): 429 otra vez.
- Quedó en shorts/pendientes/2026-12-27-2-zelda-awakening-ladron.mp4 (+ .txt) para subirlo a mano.

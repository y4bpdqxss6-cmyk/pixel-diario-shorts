# 2026-12-26 (noche) — Street Fighter II: ¿Qué pasa si eligen al mismo? 🥊

Origen: guion de la cola `2026-12-26-2-street-fighter-mismo-luchador.md` (pixel-diario-shorts), usado tal cual; solo se ajustó al motor (ver abajo).
Fórmula de gancho: **secreto de diseño** (regla 6 de mis propios videos), con "¿qué pasa si…?" en el título (regla 9 de outliers).
Truco: en la primera versión los dos jugadores no podían escoger al mismo luchador; cuando por fin se pudo, a uno lo pintaron de otros colores para que supieras cuál eras tú.
Enfoque: comparar la primera versión con la siguiente: lo que no se podía hacer y el detalle de diseño (otros colores) que lo hizo posible.
Categoría: Comparaciones (el anterior, Mario 2 otro juego, fue Historia u origen).
Prueba corta: sí (día par) — 25.4 s. Prueba qué pasa si: sí (regla 21). Prueba GTA VI: no.
Experimento E1: sí — "¿Peleabas contra tu primo en la maquinita?" + chip "¿TE PASÓ?" en el último 1.5 s.
Experimento E2: sí — última: "Y pensar que, al principio," → primera: "Street Fighter II no te dejaba elegir al mismo luchador que tu amigo." Último cuadro = cuadro 0 (pantalla de selección con la X roja).
Experimento E3: sí — Street Fighter II (maquinita, 1991-1992). Sin golpes: los luchadores solo se ponen en guardia y saltan.
Técnica: píxeles (arcade de 16 bits) con RETRO; mundo_pixel() en 3 tomas (D, E, F).
Render 3D: sí (2026-12-26-2-street-fighter-mismo-luchador, s 18.9-23.5; cubitos; corte directo, sin losetas).
Variedad (4c): últimos 7 días — Mario 2 otro juego (Historia u origen), Resident Evil puerta (Secretos de desarrollo, no salió), GTA VI película (Récords y números), GTA VI robar coches (Comparaciones, 24 dic: otro enfoque, policía/dificultad), GTA VI misión (Secretos de desarrollo), GTA VI nadie te ve, Mario 3 caballo (no salió), Duck Hunt segundo control, GTA VI ni sus creadores. Ninguno con este enfoque; categoría distinta a la del anterior; no es "el juego te ayuda o te engaña".

## Revisión de YouTube (paso 4d)
Zapier respondió (50 últimos videos del canal, 26 dic). Ningún Short de Street Fighter ni de "elegir al mismo personaje". El único de Street Fighter del canal (20 nov, combos por accidente) es otro truco.

## Fuentes (2 por dato, revisadas el 26 dic 2026)
- En Street Fighter II original no se podía escoger al mismo luchador; Champion Edition fue la primera con "mirror matches": Wikipedia, Street Fighter II: Champion Edition ("the first game in the series to feature mirror matches") https://en.wikipedia.org/wiki/Street_Fighter_II:_Champion_Edition · Giant Bomb, "Mirror Match" (el original no dejaba escoger al mismo; Champion Edition lo hizo posible "with different colored sprites") https://Giantbomb.Com/mirror-match/3015-2541/
- Uno sale con otros colores: Wikipedia ("the opponent will be wearing an alternate color scheme") · Giant Bomb ("different colored sprites").
- "Un año después": SFII original 1991, Champion Edition marzo-abril 1992 (Wikipedia). No se pone en pantalla.

## Ganchos (3, puntaje sobre 6)
1. "Street Fighter II no te dejaba elegir al mismo luchador que tu amigo." — 6 (el elegido, de la cola).
2. "Street Fighter II prohibía dos luchadores iguales." — 5.
3. "En Street Fighter II, tu amigo no podía copiarte." — 4.

## Cambios visuales respecto al último (Mario 2 otro juego)
Fondo/paleta: sala de maquinitas de noche, neón morado (antes día de 8 bits con cielo azul); música "aventura" (antes "retro"); entrada del gancho con pantalla de selección y X roja que late + zoom de golpe en el s 2 (antes toma 3D); chips arriba (y 250) en vez de y 300; la toma 3D va en la revelación y no en el gancho.

## Ajustes al motor
- La revelación quedó en 2 líneas (E: "¿cómo sabes cuál eres tú?", F: "uno sale con otros colores") para que el repintado de la toma 3D caiga en "otros colores"; la toma se corta al empezar la última frase para que el bucle regrese al cuadro 0.
- Glitch sale 2 veces: escena C ("¿Otra?") y escena D (sin globo, para no encimarse con los subtítulos). La segunda aparición que pedía el guion después del 3D no cabía antes del bucle.
- Peleadores en x 450 y 830, tam 400 (con 440 en x 400 tapaban a la mascota).
- Chip "EDICIÓN 2" en vez de "VERSIÓN 2" (no repetir la voz); en B el chip cuenta "INTENTO 1-2-3".
- Voz un poco más lenta (0.94-1.0) para llegar a 25 s y que el porqué empiece en el s 20.2.

## Base de cada personaje
Base: luchadores → persona("civil", musculo=1) en verde lima, luego uno repintado a azul cielo (sin karategi blanco, cinta roja, gi rojo, diadema ni peinado firma)
Base: retratos de la selección → bustos genéricos de persona() en colores propios
Base: maquinita → mueble de arcade genérico sin marca · 3D → peleadores de cubitos genéricos en un desierto inventado

## Medidor de ritmo
```
DURACION: 25.4 s
CAMBIOS: 16
HUECO_MAX: 2.6 s
PRIMER_SEGUNDO: se mueve (26 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

Video relacionado (aviso): Mario esconde una canción si no juegas 🎵 (https://youtube.com/shorts/MZY5lFQQFAY)

Subida: Zapier falló 2 veces (26 dic ~21:25 UTC, "429 Too Many Requests", reintento a los 75 s igual; el video NO quedó en el canal). Respaldo Metricool: programado hoy 26 dic a las 5:00 pm hora del Este (id 487349974; https://app.metricool.com/planner/calendar?blogId=8066507&openWithPostUuid=4627950618662422589). Las 4:30 pm de la regla 17 ya habían pasado; se usó la siguiente media hora libre.

## Video largo:
- **Juego:** Street Fighter II / Street Fighter II: Champion Edition (maquinita, 1991-1992)
- **Secreto en 6-8 palabras:** No podías elegir al mismo luchador
- **Puente de entrada:** "Y si eso te sorprendió, en las maquinitas pasaba algo peor:"
- **Grupo:** Arcade / juegos de pelea

Metricool también falló: a las 5:00 pm ET el post quedó en ERROR "You have reached your Metricool account limit." (revisado 17:05 ET; el video no está en el canal). Guardado en shorts/pendientes/2026-12-26-2-street-fighter-mismo-luchador.mp4 (+ .txt) para subirlo después.

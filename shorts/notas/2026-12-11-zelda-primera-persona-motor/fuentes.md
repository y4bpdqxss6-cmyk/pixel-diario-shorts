# 2026-12-11 (noche) — Zelda Ocarina iba a ser en primera persona 👁️

Origen: guion de la cola `shorts/cola/2026-12-11-2-zelda-ocarina-primera-persona.md` (pixel-diario-shorts), usado tal cual salvo lo indicado abajo.

- **Fórmula de gancho (de las 8):** iba a ser otra cosa.
- **Truco:** el creador propuso que el héroe no saliera en pantalla y vieras todo por sus ojos; lo salvó el que lo estaba modelando, que no soportaba que su trabajo no se viera.
- **Enfoque:** la cámara de un juego famoso iba a ser otra: el héroe no se iba a ver al caminar.
- **Categoría:** Historia u origen.
- Regla del truco: distinto a Zelda ninjas (combate inspirado en un show), Zelda nombre (origen del nombre), Metroid (se ocultaba quién era el héroe), Bowser buey / Eggman / Kirby / Lara Croft (el diseño del personaje era otro; aquí cambia la cámara).
- Regla de variedad: el Short anterior producido (Mario 64, 11 dic mañana) fue Comunidad y cultura; ninguno de los últimos 7 días tiene este enfoque. No es de "el juego te ayuda/engaña en secreto".
- Revisión YouTube (Zapier, find_video, 50 títulos, 11 dic ~19:45 CST): el tema y el título no están en el canal.

## Ganchos (puntaje de 6: conocido · contradice · "tú" · ≤ 7 palabras · sin audio · imagen fuerte)
1. "Zelda: Ocarina of Time iba a jugarse sin ver a Link." — conocido, contradice, sin audio (ZELDA: SIN LINK), imagen fuerte (visor + ojo) → 4/6. **Elegido** (el de la cola; la guía pide 8-12 palabras y manda sobre el límite de 7).
2. "Nunca ibas a ver a Link en Ocarina." — conocido, contradice, tú, ≤ 7, sin audio, imagen → 5/6, pero el nombre famoso no va en las primeras 3 palabras.
3. "Zelda Ocarina iba a ser un shooter." — conocido, contradice, ≤ 7, sin audio, imagen → 5/6, pero exagera (era primera persona con peleas de lado, no un shooter).

## Datos y fuentes (verificados el 11 dic 2026)
- Miyamoto propuso que Link no apareciera y que fuera un juego en primera persona: Iwata Asks, "The Legend of Zelda: Ocarina of Time 3D" vol. 1 (Koizumi: "How about making it so that Link will not show up?") https://iwataasks.nintendo.com/interviews/3ds/zelda-ocarina-of-time/1/1 · Kotaku, "The Legend of Zelda: Ocarina of Time Was Almost an FPS" https://kotaku.com/the-legend-of-zelda-ocarina-of-time-was-almost-an-fps-5813501 · Vandal https://vandal.elespanol.com/noticia/1350791778/zelda-ocarina-of-time-podria-haber-sido-un-juego-muy-distinto-miyamoto-propuso-que-fuese-en-primera-persona/
- Al aparecer un enemigo, la pantalla cambiaba a una pelea vista de lado: Kotaku · Vandal ("la batalla se desarrollase desde una perspectiva lateral").
- Koizumi estaba haciendo el modelo de Link y no soportaba que no se viera: Kotaku ("I was making the model for Link, so I couldn't stand to see my Link not appear") · Vandal.
- Se hicieron pruebas en primera persona y se abandonaron: Kotaku ("wasn't visually interesting") · Shacknews https://www.shacknews.com/article/68950/zelda-ocarina-time-was-once
- **Cambio respecto a la cola:** se quitó "nunca" del gancho y del cierre ("sin ver nunca a Link" → "sin ver a Link") y de la descripción, porque en la idea de Miyamoto Link sí aparecía en las peleas vistas de lado. Lo demás, tal cual. No se dice el año del cambio ni que Koizumi "convenció" a Miyamoto en una reunión.

## Variación visual respecto al último video (Mario 64)
- Paleta "bosque de noche" (verde muy oscuro + lima + magenta; cian solo en la malla 3D) en vez de azul marino + oro + cian.
- Música "aventura" (antes "epico").
- Entrada del gancho: visor en primera persona con el campo que avanza y un ojo gigante que se abre (s ~0.5) y parpadea (s ~1.9), en vez del contador 70 → 0.
- Palabra actual del subtítulo en lima (antes oro); luciérnagas en el fondo en vez de estrellitas; cámara con vaivén de paso en primera persona.
- Todo genérico: espada recta y escudo redondo de madera, maniquí de polígonos sin rasgos, cubo de malla, monitor y consola genérica (consola() del motor), criatura() con cuernos. Nada de Link, su gorro, la espada maestra, el escudo hyliano, la Trifuerza, la ocarina, la tipografía ni el logo.

## Ritmo (medir_ritmo.sh)
1.er render: 8 cambios, huecos 0.0-5.7 s y 27.3-33.8 s → NO PASA. Se agregó una toma nueva en la escena final (monitor de modelado → visor) y golpe de luz en cada cambio de escena. 2.º render:
```
DURACION: 33.8 s
CAMBIOS: 16
HUECO_MAX: 3.6 s
PRIMER_SEGUNDO: se mueve (10 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

## Checklist antes de producir
- [x] Primera palabra no es "Hola", "Hoy" ni "¿Sabías que...?" ("Zelda").
- [x] Nombre famoso en los primeros 2 s.
- [x] Un solo dato (iba a ser en primera persona, sin ver al héroe).
- [x] El porqué (Koizumi y su modelo) llega en el s ~19-22.
- [x] Algo cambia cada 2-4 s (17 tomas; medidor PASA).
- [x] El cuadro 0 se mueve; el ojo se abre antes del s 1.
- [x] La última frase repite la primera (bucle con el visor y el ojo).
- [x] Sin pedir suscripción ni like.
- [x] Título escrito, sin fecha, 45 caracteres, afirmación, una emoji, ninguna palabra en mayúsculas.
- [x] Cada dato con fuente.
- Nota: la voz es sintética (Kokoro, es-419); no se pudo escuchar desde la sesión.

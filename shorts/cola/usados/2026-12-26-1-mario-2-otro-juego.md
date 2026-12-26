# Guion en cola — 2026-12-26 #1: Super Mario Bros. 2 era OTRO juego disfrazado 🥕

**Título:** Super Mario Bros. 2 era OTRO juego disfrazado 🥕 (47 caracteres)
Truco: el juego que conociste fuera de Japón era un juego distinto al que le cambiaron los personajes por los famosos (y ese otro juego había nacido como prueba de la misma saga).
Enfoque: un juego entero que en realidad era otro: el mismo nivel con otros personajes, y por qué lo cambiaron.
Categoría: Historia u origen
Fórmula de gancho: **iba a ser otra cosa** (regla 3 de mis propios videos: no hay ninguno en los últimos 4 Shorts).
Respuesta a comentario: no (sábado; de los comentarios de los últimos 14 días ninguno sirve: una petición de un juego de nicho y uno que no se entiende). Va un Short normal.
Prueba corta: **sí** (26 dic es par: 25-30 s, 70-80 palabras). Prueba qué pasa si: no (va en el #2). Prueba GTA VI: no (terminó el 25).
Experimento E1: sí — "¿Arrancabas verduras en tu Nintendo?" (última línea de la descripción) y chip "¿TE ACUERDAS?" en el último 1.5 s. Comentario fijado = la misma pregunta.
Experimento E2: sí — última frase abierta: "Por eso, aunque era suyo," → (bucle) "Super Mario Bros. 2, el de tu Nintendo, no era de Mario."
Experimento E3: no (el clásico de maquinita va en el #2, Street Fighter II).
Técnica: **píxeles** (NES, 1988): `motor.RETRO["on"] = True`; al menos 2 tomas con `mundo_pixel(...)` (pedido de Dany).
Render 3D: si hay una toma `retro-cubitos` que muestre un personaje en un nivel de píxeles, puede ir en el s 0-3; si no, 2D. Nunca otro estilo.

**Primera línea (0-3 s, 11 palabras):** "Super Mario Bros. 2, el de tu Nintendo, no era de Mario."
**Texto en pantalla del gancho:** NO ERA DE MARIO (resalta "NO"). 4 palabras.

## Guion con marcas de tiempo
75 palabras, ~27 s (voz es-419). 9-10 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Super Mario Bros. 2, el de tu Nintendo, no era de Mario." | Cuadro 0 = lo más fuerte: `mundo_pixel(lugar="dia", quien="plomero", accion="quieto", pixel=24)`; el plomero (sprite genérico, sin gorra roja ni overol azul) ya jalando una verdura enorme del pasto (nabo dibujado a mano con contorno, 40 % del ancho) que se estira y sale con rebote. |
| 3-8 s | "Mira: el plomero cambia de cara… y es otra persona, mismo nivel." | El MISMO nivel, mismo tamaño, desde el s 3: el sprite del plomero se deshace en píxeles (`desarma(al_reves=True)`) y se arma otra persona distinta (`persona("civil", col=…)`, sin turbante ni ropa del juego original) con la misma verdura en las manos. Chip "MISMO NIVEL" no (repite): chip "1-1". |
| 8-13 s | "Ese juego ya existía en Japón, con otros personajes." | Dentro del juego: 4 personas genéricas (`civil` en 4 colores) en fila sobre el pasto, cada una brinca al entrar; un `cartucho` genérico azul cae detrás con etiqueta "?" . Chip "OTRO NOMBRE". |
| 13-19 s | "Pero el Mario 2 japonés era tan difícil que en América lo vieron como castigo." | `mundo_pixel(lugar="castillo", quien="plomero", accion="cae", enemigo="huesos", extras=[("pinchos", 40, 0)], letrero="GAME OVER")`; un contador de vidas que baja 5 → 0 (cambia cada ~1 s). Glitch (primera aparición, mínimo 3.5 s, "¡Imposible!", duda → sorpresa). |
| 19-24 s | "Así que al otro juego le pusieron encima a Mario y sus amigos." | Revelación (el porqué después del s 20): las 4 personas del s 8 en fila y, una por una, un "disfraz" de píxeles les cae encima (`desarma(al_reves=True)` por cada una): plomero, plomero de otro color, princesa, y un hongo-persona genérico. `camara(desde=2.2, hasta=1.0)`. Sin chip. |
| 24-28 s | "Y lo más raro: ese juego había nacido como prototipo de Mario." | `cuaderno(dibujo=…)` con un boceto a lápiz de un nivel que sube hacia arriba (scroll vertical) y un plomero chiquito; cobra color. Chip "PRIMER BOCETO". Glitch feliz (segunda aparición, mínimo 3.5 s, "¡Vuelta entera!"). |
| 28-30 s | "Por eso, aunque era suyo," | Vuelve el cuadro 0 exacto (plomero jalando la verdura, mismo encuadre), sin silencio al final; chip "¿TE ACUERDAS?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Por eso, aunque era suyo," → "Super Mario Bros. 2, el de tu Nintendo, no era de Mario."
**Comentario fijado:** "¿Arrancabas verduras en tu Nintendo?"
**Video relacionado (para el aviso):** el Short de Mario más visto del canal: "Mario esconde una canción si no juegas 🎵" (https://youtube.com/shorts/MZY5lFQQFAY).

Base: plomero (Mario) → persona/sprite "plomero" genérico (sin gorra roja, overol azul, bigote ni "M") · amigos (Luigi, Peach, Toad) → plomero de otro color, princesa genérica, persona con gorro redondo de color liso (nunca blanco con manchas rojas) · familia del juego original → persona("civil") en 4 colores, sin turbante ni ropa del original · verdura → nabo real dibujado a mano · enemigos → "huesos" genérico del mundo_pixel. Sin logos ni letras del juego.

## Checklist
- [x] "Super Mario Bros. 2" abre la frase; un solo dato (el juego era otro, con los personajes cambiados).
- [x] s 3-8: el mismo nivel y la misma verdura, le pasa algo nuevo desde el s 3 (el personaje se transforma). Sin año, creador ni consola.
- [x] s 8-16: dentro del juego (las 4 personas en el nivel, el castillo con game over).
- [x] El porqué (lo cambiaron porque el japonés era un castigo) se completa en el s ~20.
- [x] Truco distinto a todos: Mario 3 obra de teatro (todo es un escenario) y Mario 3 caballo (idea que se volvió otro personaje) son otros trucos. Ningún Short anterior trata de un juego que era otro.
- [x] Categoría Historia u origen: distinta a la del Short anterior (Resident Evil puerta, Secretos de desarrollo). No es "el juego te ayuda o te engaña".
- [x] Regla 22 (NES, recuerdo de infancia). Duración corta (día par).

## Descripción
El Mario 2 que jugaste fuera de Japón escondía otro juego debajo. Fuente: Nintendo Life y Den of Geek.
¿Arrancabas verduras en tu Nintendo?
#Mario #SuperMarioBros #Nintendo #Videojuegos #Shorts

**Etiquetas:** super mario bros 2, mario 2, doki doki panic, mario 2 nes, nintendo nes, juegos de los 80, secretos de mario, curiosidades gamer, datos curiosos videojuegos, retro gaming

## Fuentes (2 por dato, revisadas el 25 dic 2026)
- Mario 2 de América era Doki Doki Panic con los personajes de Mario: Nintendo Life, "Mario History: Super Mario Bros. 2 - 1988" ("re-produce it as a Mario title") https://www.nintendolife.com/news/2015/08/mario_history_super_mario_bros_2_-_1988 · Den of Geek ("reskin the game with Super Mario characters") https://www.denofgeek.com/games/why-weve-always-been-wrong-about-the-real-super-mario-bros-2 · Super Mario Wiki.
- El Mario 2 japonés era tan difícil que no lo sacaron en América: Nintendo Life ("intense difficulty… wasn't deemed to be a good fit") · Den of Geek (Howard Phillips: "It was punishment. Undeserved punishment.").
- Doki Doki Panic empezó como prototipo de Mario: Den of Geek ("originally envisioned as a Super Mario prototype") · Super Mario Wiki ("started as a Super Mario–style tech demo using vertical-scrolling mechanics") https://www.mariowiki.com/Yume_Kojo:_Doki_Doki_Panic
- No se dice: el nombre del juego original ni de la feria (nombres difíciles, regla 7), ni los nombres de los personajes originales.

## Inspiración
- Regla 3 de mis propios videos ("iba a ser otra cosa" da más suscriptores; no hay en los últimos 4) y regla 11 de outliers (personaje famosísimo + forma rara en la que nació). Outlier de hoy: "Soplar el cartucho NO funcionaba 😱" (Neón y Cartucho, ~4.4×): recuerdo de NES + "NO" en mayúsculas.

## Toma 3D lista
- **Toma:** `2026-12-26-1-mario-2-otro-juego` (`noticias-bots/shorts/motor3d/tomas/listas/2026-12-26-1-mario-2-otro-juego.mp4`, código `tomas/nabo_jalon.py`). **Estilo: cubitos** (NES = juego de píxeles). 5.0 s, 24 fps, sin audio.
- **Qué pasa en cada segundo:**
  - 0-1.0 s: plano de 8 bits, como el juego. El plomero genérico (gorro naranja, overol gris verdoso, sin bigote) ya está agachado jalando las hojas de un nabo enorme que asoma morado del pasto y se sacude (cuadro 0 = lo más fuerte).
  - 1.05 s: el nabo sale disparado con terrones, en cámara lenta; de 1.0 a 2.2 s el mundo se vuelve de cubitos 3D y la cámara gira a un lado.
  - 2.1-3.0 s: el plomero lo atrapa sobre la cabeza (rebote).
  - 3.0-4.25 s: sin moverse del lugar, el plomero se deshace en cubitos que salen volando y se arma OTRA persona (suéter mostaza, cola de caballo) con el mismo nabo arriba, con brillitos.
  - 4.25-5.0 s: ella brinca con el nabo. Mismo nivel, mismo tamaño.
- **Dónde va:** s 0-5 del guion, a pantalla completa desde el cuadro 0: `clip3d(F, "2026-12-26-1-mario-2-otro-juego", lt)` en la toma 0-3 y, en la toma 3-8, `clip3d(F, "2026-12-26-1-mario-2-otro-juego", lt + 3.0)` hasta el s 5; del s 5 al 8 sigue el 2D con la otra persona y su verdura (ya transformada, chip "1-1"). La transformación del 3D (s 3.0-4.25) cae justo en "Mira: el plomero cambia de cara… y es otra persona". El texto del gancho y los subtítulos van encima como siempre (lo importante queda abajo de la franja de subtítulos: el nabo desde ~37 % de la altura, la persona entre 50 y 75 %).
- **Bucle (28-30 s):** el cuadro 0 exacto es el primer cuadro de la toma: `clip3d(F, "2026-12-26-1-mario-2-otro-juego", min(lt, 0.9))` para que el final regrese idéntico al inicio.
- **Transición:** **corte directo, sin losetas3d**: la toma empieza plana como un juego de 8 bits desde el cuadro 0, así que no hace falta pasar de 2D a 3D (la vuelta a 3D pasa dentro de la toma). La mascota 2D no sale en esos cuadros.
- **Render 3D en la nota:** "Render 3D: sí (2026-12-26-1-mario-2-otro-juego, s 0-5 y bucle)".
- Base (3D): plomero (Mario) → plomero de cubitos genérico · personaje del otro juego → persona inventada de cubitos (sin turbante ni ropa del original) · verdura → nabo real de cubitos.
> descartado: no — usado 2026-12-26 (mañana), publicado como shorts/2026-12-26-mario-2-otro-juego.mp4

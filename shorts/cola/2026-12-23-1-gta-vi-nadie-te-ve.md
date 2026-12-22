# Guion en cola — 2026-12-23 #1: GTA VI: ¿Qué pasa si nadie te ve? 👀

**Título:** GTA VI: ¿Qué pasa si nadie te ve? 👀 (35 caracteres; regla 21: única excepción a "nunca una pregunta")
Truco: la policía solo se entera de un crimen si alguien lo vio o sonó una alarma, y te busca por lo que vieron de ti (ropa, cara, coche, si ibas acompañado), no por un radar mágico.
Enfoque: la policía del juego trabaja como la de verdad: con testigos y una descripción; cambiar lo que vieron (el coche) te vuelve invisible para una patrulla.
Categoría: Conexión con el mundo real
Fórmula de gancho: **secreto de diseño** (regla 6 de mis propios videos: cómo está hecho algo que ves en el juego).
Prueba corta: no (23 dic es impar: 30-40 s, 85-100 palabras).
Prueba GTA VI: sí (regla 19: miércoles 23, Short de la mañana).
Prueba qué pasa si: sí (regla 21).
Experimento E1: sí — "¿Te escapabas de la policía en San Andreas?" (última línea de la descripción, comentario fijado y chip "¿TE ESCAPABAS?" en el último 1.5 s).
Experimento E2: sí — última frase abierta: "Y lo más raro es que" → (bucle) "GTA VI no te pone estrellas si nadie te vio."
Render 3D: no (la única toma realista lista es `portal-ladron`, un portal: no muestra esto; no forzarla).
Técnica: normal (juego de 2026). Al menos 1 de cada 3 tomas de día (`ciudad_dia`, `playa_dia`).

**Primera línea (0-3 s, 10 palabras):** "GTA VI no te pone estrellas si nadie te vio."
Para la voz: "Ge Te A seis", "Rakstar", "Vais Síti".

**Texto en pantalla del gancho:** SIN TESTIGOS, SIN ESTRELLAS (resalta "TESTIGOS"). 4 palabras.

## Guion con marcas de tiempo
Unas 91 palabras, ~35 s (voz es-419, velocidad 1.0). 11 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "GTA VI no te pone estrellas si nadie te vio." | Cuadro 0 = lo más fuerte: `escenario("ciudad_dia")`; una `persona("ladrona")` grande (tam ≥ 540) sale de una tienda con un costal de dinero (`bolsa(icono="$", col="menta")`), mira a los lados; arriba (y 900-1000, fuera de la zona del gancho), una fila de 6 focos de sirena genéricos APAGADOS (nunca las estrellas del juego). Ya se mueve desde el cuadro 1. |
| 3-7 s | "Robas, te vas caminando, y ni una patrulla." | La MISMA ladrona, mismo tamaño, camina (`camina=1`, `escenario(x=300*lt)`); al fondo pasa una `coche(tipo="patrulla")` de lado a lado y NO se detiene; los 6 focos siguen apagados. Chip "0 DE 6". |
| 7-11 s | "Pero basta con que una persona lo vea… y saque el celular." | Corte: en la esquina, un `persona("civil")` voltea (cara "sorpresa") y levanta un `celular()`; en su pantalla, un `sobre()` que sale volando. El primer foco se prende rojo con `("sirena", t, 0.07)`. Glitch "¿En serio?" (duda → sorpresa, mínimo 3.5 s). |
| 11-15 s | "Y ojo: la policía no sabe dónde estás." | `escenario("autopista_dia", x=700*lt)`: la patrulla corre con el faro girando, y un `helicoptero()` con el faro apagado busca a ciegas (barrido que no da con nadie). Chip "NI IDEA". |
| 15-20 s | "Sabe lo que te vieron: tu ropa, tu cara, tu coche." | Una `persona("policia")` frente a un pizarrón de corcho (`escenario("pizarron")`): van cayendo tres tarjetas dibujadas, una por palabra (`pin()` + tarjeta con la playera a rayas, una silueta de cara con antifaz, un `coche(tipo="sedan")` chico). |
| 20-24 s | "Y hasta si ibas con alguien más." | Cae una cuarta tarjeta con dos siluetas juntas; la policía (gesto "apunta") las encierra con un círculo rojo. Chip "4 PISTAS". |
| 24-30 s | "Lo explicó Rockstar: para que te busquen, alguien tiene que verlo, o sonar una alarma." | Revelación con `camara()` que revela: empieza pegada al ojo del civil y se abre a la calle entera (la ladrona lejos, el civil con el celular); luego una `camara_seguridad()` gira y suena una alarma (destello rojo). Chip "TESTIGO O ALARMA". |
| 30-34 s | "Por eso, si cambias de coche, la patrulla pasa junto a ti y ni voltea." | `escenario("playa_dia")`: la ladrona baja de un sedán y sube a una camioneta de otro color (`coche(tipo="camioneta")`); la patrulla pasa pegada, el policía mira al frente; el foco rojo se apaga. Glitch "feliz" (segunda aparición, mínimo 3.5 s si cabe; si no, no sale). |
| 34-36 s | "Y lo más raro es que" | Regresa el cuadro 0 exacto (misma ladrona, mismo costal, focos apagados), sin silencio al final; chip "¿TE ESCAPABAS?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Y lo más raro es que" → el video vuelve a "GTA VI no te pone estrellas si nadie te vio".
**Comentario fijado:** "¿Te escapabas de la policía en San Andreas?"
**Video relacionado (para el aviso):** GTA VI esconde un PORTAL al año 2002 🌀 (https://www.youtube.com/watch?v=XDZ_OVakln8), o el GTA VI con más vistas del canal ese día.

Base: protagonista → `persona("ladrona")` (antifaz y playera a rayas genéricos; nunca la ropa, el pelo ni los tatuajes de los protagonistas) · testigo → `persona("civil")` · policía → `persona("policia")` · coches → `coche()` sedán, camioneta y patrulla genéricos, sin marcas · helicóptero → `helicoptero()` · alarma → `camara_seguridad()` + destello · nivel de búsqueda → 6 focos de sirena genéricos (NUNCA las estrellas del juego) · ciudad → `ciudad_dia`, `autopista_dia`, `playa_dia` genéricos. Sin logos, letras ni diseños del juego.

## Checklist
- [x] "GTA VI" abre la frase; un solo dato (la policía depende de un testigo o una alarma y de lo que vieron de ti; el cambio de coche es la prueba de eso mismo).
- [x] s 3-8: la misma ladrona del mismo tamaño, y le pasa algo nuevo desde el s 3 (pasa la patrulla y no se detiene). Sin año, lugar ni fuente.
- [x] El porqué (lo explicó Rockstar: hace falta testigo o alarma) llega después del s 20.
- [x] Truco distinto a todos: ningún Short anterior trata de testigos o de cómo te identifica la policía (GTA policía del 21 nov era "existe por un error"); distinto al #2 de hoy.
- [x] Categoría Conexión con el mundo real: distinta a la del Short anterior (Duck Hunt, Secretos de desarrollo) y a la del #2 (Historia u origen). No es "el juego te ayuda o te engaña" (es cómo funciona la policía, no una ayuda escondida).
- [x] Enfoque distinto a los últimos 7 días (portal, perro, aves, peso, mapa, Duck Hunt segundo control, Fortnite hoyo negro).
- [x] Nada de cómo cometer delitos reales: solo la regla del juego.

## Descripción
En Vice City, la policía no lo sabe todo: depende de quién te vio. Fuente: Rockstar a IGN (vía GamesRadar) y VICE.
¿Te escapabas de la policía en San Andreas?
#GTA6 #GTAVI #Videojuegos #Curiosidades #Shorts

**Etiquetas:** gta 6, gta vi, gta 6 policia, gta 6 nivel de busqueda, gta 6 testigos, gta 6 que pasa si, gta 6 secretos, rockstar, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 22 dic 2026)
- Para que la policía se entere, alguien tiene que ver el crimen o tiene que sonar una alarma (Rob Nelson, Rockstar North, a IGN): GamesRadar, 27 ago 2026 https://www.gamesradar.com/games/grand-theft-auto/gta-6-wanted-system-goes-up-to-6-stars-and-lets-police-track-your-face-your-clothes-and-your-car/ · VICE, 16 nov 2026 https://www.vice.com/en/article/gta-6-wanted-system-explained/ ("can go unreported if nobody sees it"; un testigo que llama o las cámaras de seguridad).
- La policía reconoce tu ropa, tu cara, tu coche y si van juntos (íconos del juego): GamesRadar (cuatro íconos) · VICE (descripción, ir en pareja) · GamesRadar 15 sep 2026 https://www.gamesradar.com/games/grand-theft-auto/rockstar-boss-says-gta-6s-police-can-be-harder-to-shake-off-than-before-but-its-fun-because-it-forces-you-to-think-more/ (la policía sabe tu ropa o tu vehículo).
- Cambiar a un coche que no conocen quita ese ícono y una patrulla pasó sin reaccionar: GamesRadar 27 ago · VICE ("switching vehicles helps").
- Seis niveles de búsqueda ("0 DE 6"): GamesRadar 27 ago · VICE.
- No se dice: sobornar testigos, cámaras que te graban la cara, ni que separarse "borra" la búsqueda (solo baja la percepción; queda fuera por ser otro dato). Nada de filtraciones.

## Inspiración
- Regla 9 de outliers (algo que el jugador puede probar él mismo) y regla 21 ("¿Qué pasa si…?"); regla 4 (GTA 6 sigue en casi todos los outliers del nicho).
- Outlier del 22 dic: Crónicas del cartucho "Un luchador secreto MATABA al jefe 😱" (~3.3×): una condición escondida (si nadie…/si haces casi perfecto) que cambia lo que pasa.

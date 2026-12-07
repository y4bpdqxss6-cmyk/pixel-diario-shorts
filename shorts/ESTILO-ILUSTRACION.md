# Estilo de ilustración — Pixel Diario

Lo escribe y actualiza el director de arte automático (una tarea diaria). Aquí va qué dibujo funciona, qué no, con evidencia, y qué mejorar en el motor (`noticias-bots/shorts/motor.py`).

## Cómo se mide (y sus límites)

- % visto y vistas salen de `shorts/METRICAS-POR-VIDEO.md` (analista automático; la última actualización es del 5 dic con datos hasta ~3 dic) y `shorts/CALIDAD.md` (revisión del 5 dic).
- Revisé cuadros (s 0, 2, 5, 10, 15, 20, 25 y el último) de los 3 mejores y los 3 peores Shorts con `.mp4` en `shorts/`.
- **Cuidado:** estos videos salieron de versiones distintas del motor y tratan temas distintos. El tema y el gancho pesan más que el dibujo, así que el dibujo explica solo una parte. Las conclusiones de abajo son señales, no pruebas.
- De otros canales (@yotelocuentoviral y similares) no puedo ver los videos cuadro por cuadro desde aquí, y la búsqueda web no da descripciones de su estilo. Me apoyé en guías de ilustración que sí pude leer (abajo, en Fuentes). Solo tomo ideas de técnica, nunca personajes ni diseños.

## Evidencia 2026-12-05

| Short | % visto | Qué tiene el dibujo |
|---|---|---|
| Space Invaders (11-12) | 128 % | La pantalla llena: un bloque de 55 marcianitos de borde a borde, colores puros (verde y amarillo) sobre fondo casi negro, números gigantes (55, 31). Cada escena tiene **una sola** idea grande. |
| Fantasmas de Pac-Man (11-14) | 84 % | Dibujo muy simple (laberinto plano, cuadritos de color), pero cada color es una idea (rojo persigue, rosa embosca) y se ve a la primera. Aquí el tema pesa más que el dibujo. |
| Donkey Kong / Popeye (11-22) | 74 % | Vigas rojas que cruzan **todo el ancho**, cuadrícula neón con perspectiva al fondo (profundidad), colores muy saturados (rojo, amarillo, cian, magenta). |
| Zelda nombre (11-24) | 35 % | Objetos chicos (corona, libro, máquina de escribir de ~20-25 % del ancho) flotando en el centro; más de la mitad de la pantalla es fondo azul oscuro vacío; colores crema y dorado apagados. |
| Doom traición (11-29) | 43 % | Personajes grandes y con expresión (bien), pero fondo café-anaranjado oscuro y turbio: poco contraste entre figura y fondo. |
| Tetris creador (11-15) | 43 % | Íconos chicos (monedero, personita, edificio) en el centro, fondo verde muy oscuro y apagado con mucho espacio vacío. |

Referencia actual (Tetris espacio, 12-05, motor de hoy): degradados, brillos y mascota se ven bien; los fondos de espacio llenan la pantalla. Faltaba: la mascota "flotaba" (sin sombra), las esquinas tenían el mismo peso que el centro y los degradados oscuros mostraban bandas.

## Evidencia 2026-12-06

- Las métricas no cambiaron desde ayer: los 3 mejores (Space Invaders 128 %, Fantasmas 84 %, Donkey Kong 74 %) y los 3 peores con .mp4 (Zelda nombre 35 %, Doom traición 43 %, Tetris creador 43 %) son los mismos. Volví a sacar sus cuadros (s 0, 2, 5, 10, 15, 20, 25 y el último): confirman lo de ayer.
- Revisé el Short de hoy (Pokémon otro número 1, primero hecho con el motor del 5 dic): colores vivos, protagonistas grandes (#1 gigante, cuadrícula del cartucho), fondo con cuadrícula en perspectiva. **Lo que todavía le falta:** (1) fuera del protagonista, el fondo es un plano sin nada cerca de la cámara: no hay sensación de "capas"; (2) las orillas izquierda y derecha quedan quietas y vacías; (3) el cambio de escena es un fundido plano, sin movimiento de cámara (el comentario del motor decía "fundido con zoom" pero no había zoom).
- CALIDAD.md (5 dic) pide lo mismo por otro lado: los cuadros casi iguales de los s 0-3 y la mitad de abajo oscura hacen que el video se sienta quieto.
- De fuera: la técnica de partículas desenfocadas (bokeh) con paralaje para dar profundidad es estándar en motion graphics (ver Fuentes). De @yotelocuentoviral sigo sin encontrar descripciones de su estilo y no puedo ver sus videos cuadro por cuadro desde aquí.

## Evidencia 2026-12-07

- METRICAS-POR-VIDEO.md (6 dic) cambió el ranking por % visto: Pac-Man 256 (82 %) entra a los 3 mejores con .mp4 (Space Invaders 128 %, Fantasmas 84 %, Pac-Man 256 82 %; BioShock 109 % y Creeper 97 % no tienen .mp4). Peores con .mp4: Zelda nombre 35 %, Tetris creador 43 %, Doom traición 43 %, y Sims incendio 44 %.
- Cuadros de Pac-Man 256 (s 0, 2, 5, 10, 15, 20, 25 y el último): laberinto neón grande y colores puros (bien), pero **del laberinto para abajo, ~40 % del cuadro es azul marino vacío** (solo una cuadrícula casi invisible). Es exactamente la "mitad de pantalla vacía" que Dany marcó con @CeseLabs y @CuriosidexPok.
- Cuadros de Sims incendio (44 %, motor viejo): casa y ventana chicas (~25 % del ancho), fondo azul plano con cuadrícula de plano casi invisible, colores crema/café. Confirma "objetos chicos + fondo plano".
- Cuadros de Pokémon color (hoy, motor del 6 dic): huevo-criatura grande con cara, pasto y agua que llenan la parte baja, luces en las orillas. Este Short ya no tiene el problema; los del estilo "neón sobre azul oscuro" (Pac-Man, Tetris) sí.
- De fuera: el suelo de cuadrícula en perspectiva que se mueve hacia la cámara ("retro grid", synthwave) es un recurso estándar de fondos animados para dar profundidad (ver Fuentes). De @yotelocuentoviral sigo sin encontrar descripciones de su estilo, y no puedo ver sus videos cuadro por cuadro desde aquí.

## Qué sirve

1. **Un objeto protagonista grande** (40-80 % del ancho) o un patrón que llene el ancho de borde a borde. (Space Invaders 128 %, Donkey Kong 74 % vs Zelda 35 %, Tetris creador 43 %.)
2. **Colores puros y saturados sobre fondo oscuro**, con 1-2 colores de acento claros. (Space Invaders, Donkey Kong.)
3. **Profundidad en el fondo**: cuadrícula en perspectiva, capas, niebla o luz detrás del objeto. (Donkey Kong.)
4. **Una idea por escena**, que se entienda sin sonido. (Space Invaders, Fantasmas.)
5. **Personajes con expresión** (ojos, cejas) cuando hay criaturas. (Doom: lo que mejor se ve de ese video.)

## Qué no sirve

1. Objetos chicos flotando en medio de un fondo vacío (Zelda, Tetris creador).
2. Fondos oscuros y turbios, del mismo tono que la figura (Doom traición: café sobre café).
3. Colores apagados (crema, dorado sucio, verde oscuro) como color principal (Zelda, Tetris creador).

## Cambios al motor

### 2026-12-05 — "acabado" de imagen + mascota asentada ✅ guardado
- **Qué:** (a) en todas las escenas, color un poco más vivo (sube más los colores apagados que los que ya son vivos, sin tocar los negros), viñeta suave que oscurece las esquinas (~25 %) para llevar la vista al centro y dar profundidad a los fondos planos, y un tramado fijo de ±1 nivel que quita las bandas de los degradados oscuros. Se aplica antes del logo y los subtítulos, así que esos no cambian. (b) La mascota tiene sombra en el piso (se achica cuando bota), un reflejo de vidrio en la pantalla y un brillo en el borde de arriba del monitor. Es el mismo robotito, en su zona (x 60–310, y 1300–1660).
- **Por qué:** lo que más falla en los peores Shorts son los colores apagados y los fondos sin profundidad. Este cambio mejora todos los Shorts sin tocar los guiones.
- **Prueba:** guion de Tetris espacio renderizado con el motor viejo y con el nuevo: 36,03 s los dos, audio idéntico byte a byte, sin errores, mismo tiempo de render. El gancho y los subtítulos se leen igual. Prueba extra con cuadros del guion de Minecraft biblioteca: se nota más en los fondos apagados (estantería, verde oscuro). Comparación en `shorts/ilustracion/2026-12-05/`.
- **Apagar en un guion:** `import motor; motor.ACABADO["on"] = False` (o cambiar `ACABADO["sat"]` / `ACABADO["vin"]`).

### 2026-12-06 — luces de primer plano + empuje de cámara en las transiciones ✅ guardado
- **Qué:** (a) `LUCES`: 16 partículas de luz desenfocadas (chispas chicas nítidas y bolas grandes suaves, con un aro más claro como el bokeh de una lente) que suben despacio por las **orillas** del cuadro (x < ~170 y x > ~910), con paralaje: las grandes van más rápido, como si estuvieran cerca de la cámara. Toman el tono vivo más abundante de cada escena (cian en una escena azul-verde, rosa en una morada) y suman luz (mezcla "pantalla"), sin oscurecer nada. No salen durante el gancho (el cuadro 0 queda idéntico), ni en el centro, ni en la zona de la mascota. (b) `EMPUJE`: en cada cambio de escena (los mismos 0,3 s) la escena nueva entra con un zoom 1,06 → 1,0 y la anterior se aleja 1,0 → 1,04 mientras se funden. El zoom se ancla en la mascota, así ella no se mueve.
- **Por qué:** lo que falla en los peores y en el Short de hoy son fondos sin profundidad y cuadros que se sienten quietos. Esto da capas y movimiento constante a todas las escenas sin cambiar ningún guion.
- **Prueba:** guion de Pokémon otro número 1, motor viejo vs nuevo: 32,40 s los dos, audio idéntico (mismo MD5), cuadro 0 idéntico píxel a píxel, sin errores, medidor de ritmo PASA en los dos, render ~3-4,5 min (igual que antes). Subtítulos, gancho, logo y mascota iguales. Comparación en `shorts/ilustracion/2026-12-06/`.
- **Intentos dentro de la prueba:** la primera versión de las luces era muy tenue y grisácea (parecían manchas) y la segunda salía verde-gris porque promediaba cian con amarillo; se corrigió con mezcla "pantalla" y tomando solo el tono más abundante. El primer empuje hacía zoom desde el centro y corría la mascota ~30 px durante 0,1 s; se ancló en ella.
- **Apagar en un guion:** `motor.LUCES["on"] = False` (o `motor.LUCES["fuerza"] = 0.5`), `motor.EMPUJE["on"] = False`.

### 2026-12-07 — fondo de pantalla llena automático ✅ guardado
- **Qué:** `FONDO_LLENO`. En cada cuadro el motor mide qué parte está vacía (zona oscura y lisa, a más de ~40 px de cualquier cosa dibujada). Si es más de ~28 % del cuadro, rellena **solo esas zonas** con un patrón genérico en el tono de la escena: abajo del horizonte (y 1150) un suelo de baldosas neón en perspectiva que avanza despacio hacia la cámara, con algunas baldosas más claras y una línea de horizonte suave; arriba, una matriz fina de puntitos que titilan. Los objetos quedan sobre un "hueco" más oscuro que los hace resaltar. Mezcla "pantalla" (solo suma luz, nunca tapa). Más suave si la escena ya tiene su propio fondo de color. No sale en el gancho (cuadro 0 idéntico), ni en la zona de la mascota; va antes del logo, las luces y los subtítulos.
- **Por qué:** era la mejora n.º 0 (Dany la pidió el 5 y el 6 dic con @CeseLabs y @CuriosidexPok) y es lo que falla en Pac-Man 256, Sims y Tetris creador: media pantalla vacía. Ahora ningún guion puede dejar la mitad del cuadro vacía, sin tener que llamar nada.
- **Prueba:** guion de Pokémon color (el más reciente) con motor viejo y nuevo: 34,67 s los dos, audio idéntico (mismo MD5), cuadros 0 y 2 idénticos píxel a píxel, sin errores, medidor de ritmo PASA, render ~5 min (igual). En ese Short el cambio es leve (ya tenía fondos llenos: solo puntitos arriba y suelo tenue abajo en las escenas oscuras). Prueba extra con cuadros del guion de Pac-Man 256 (s 3, 6, 12, 20): ahí el cambio es grande, el suelo neón llena toda la mitad de abajo. Comparación en `shorts/ilustracion/2026-12-07/`.
- **Intentos dentro de la prueba:** (1) medir "vacío" con un brillo fijo no detectaba nada (el azul marino de fondo ya tiene brillo 30-50); se cambió a "liso respecto a su alrededor". (2) Motas sueltas (fallos de pantalla, estrellas) cortaban el relleno en escenas casi vacías; se mide sobre el promedio de bloques de 8 px, que las borra pero conserva líneas y objetos. (3) La línea de horizonte se veía como mancha; se bajó a la mitad. (4) En el agua de Pokémon el suelo se veía de más; se suaviza cuando la escena ya tiene fondo de color.
- **Apagar en un guion:** `motor.FONDO_LLENO["on"] = False` (o `motor.FONDO_LLENO["fuerza"] = 0.5`; `["horizonte"]` cambia la altura del suelo).

## Referencias que manda Dany

### 2026-12-05 · @CeseLabs, "por esto te acorralan los fantasmas de pacman" (~2 mil likes)
Enlace: https://youtube.com/shorts/0JkzCDaDyro · Captura: `shorts/ilustracion/referencias/2026-12-05-ceselabs-pacman.png`; cuadro nuestro para comparar: `2026-12-05-nuestro-pacman256-s6.jpg`.
- **Lo que hace mejor y SÍ copiamos (técnica):** el dibujo llena el 100 % de la pantalla, de orilla a orilla, sin zonas vacías; textura fina y densa (patrón repetido, puntitos, bordes dobles con brillo neón); 2-3 colores saturados (azul eléctrico, morado, toques naranjas) sobre fondo casi negro; el texto gigante blanco con contorno negro grueso arriba; el objeto protagonista en el centro y grande.
- **Lo nuestro, en comparación:** más de la mitad del cuadro es fondo oscuro vacío; líneas delgadas y pocas; el dibujo ocupa ~40 % del ancho.
- **Lo que NO copiamos:** ese video usa el laberinto y los fantasmas reales del juego (diseños de Namco). Nosotros no dibujamos personajes, logos ni diseños reconocibles; usamos laberintos, patrones y criaturas genéricas inventadas con la misma técnica (pantalla llena, textura densa, neón).
- **Mejora pendiente n.º 0 (la más importante ahora):** ayudante en el motor para fondos "de pantalla llena": un patrón genérico (cuadrícula, laberinto inventado, mosaico de píxeles, puntos) que cubra todo el cuadro con bordes dobles brillantes, para que ningún guion deje la mitad de la pantalla vacía. Probarlo antes/después como siempre.

### 2026-12-06 · @CuriosidexPok, "El Pokémon que nadie debía encontrar" (~5.4 mil likes)
Enlace: https://youtube.com/shorts/Y0j5ivGCaBk · Captura: `shorts/ilustracion/referencias/2026-12-06-curiosidexpok-151.png`. Dany: "lo dibujaron mucho mejor que el nuestro, que solo era un punto".
- **Técnica que SÍ copiamos:** (1) suelo de baldosas neón en **perspectiva 3D** que llena todo el cuadro hasta el horizonte (cada baldosa con borde brillante, unas más claras que otras, línea de fuga al centro); (2) un hueco o zona más oscura detrás del protagonista para que resalte; (3) el protagonista **grande (~45 % del ancho)**, con volumen (degradado de luz, brillo de contorno, ojos con reflejo, sombra), no un punto ni un ícono plano; (4) el dato en una placa de vidrio oscuro con número neón gigante ("N.º 151"); (5) paleta de 2 acentos: azul eléctrico + rosa/magenta. (6) **Las baldosas cuentan la historia** (Dany, 6 dic): son las celdas de memoria del cartucho, y la cámara se aleja (zoom out) para revelar que el personaje estaba escondido dentro. O sea, el fondo no es decoración: es el dato dibujado (la memoria, el código), y la revelación se hace con un movimiento de cámara. Para copiar: dibujar el "lugar" del dato (dentro de un cartucho, de un chip, de un mapa) y usar un zoom out o zoom in para la revelación, justo en el giro del guion (después del segundo 20).
- **Lo que NO copiamos:** la criatura es un personaje de Pokémon (diseño protegido de Nintendo/Game Freak); que ese canal lo dibuje no lo vuelve libre. Nosotros hacemos lo mismo con **criaturas originales inventadas** (formas propias, sin orejas/cola/silueta que recuerden a un personaje real).

## Mejoras pendientes (de más a menos impacto)

1. **Criatura original con volumen** (`criatura(F, x, y, tam, color, expresion)`): cuando un guion habla de un personaje, monstruo o "Pokémon", dibujar una criatura inventada grande (~40-50 % del ancho), con degradado de luz, brillo de contorno, ojos con reflejo y sombra. Varias formas propias (gota, nube, esfera con patitas, foquito) para no repetir; nunca parecida a un personaje real. (El huevo con cara del Short de hoy va en esa línea, pero lo hizo el guion a mano.) Anotarla en la guía cuando exista.
2. **Ayudante de brillo de borde (luz de contorno)** para protagonistas: separa la figura del fondo oscuro (el problema de Doom traición).
3. **Ayudante `sombra_suelo(F, x, y, ancho)`** para asentar objetos sobre el nuevo suelo (hoy casi todos flotan). Anotarlo en la guía cuando exista.
4. **Más vida en la mascota:** inclinar la cabeza en "duda", saltito en "wow", mirada hacia el objeto de la escena. Mismo diseño.
5. **Paletas listas** (`PALETA["espacio"]`, `["retro"]`, `["misterio"]`…) con fondo oscuro + 2 acentos saturados.
6. **Variantes del fondo lleno:** hoy siempre es suelo de baldosas + puntitos. Probar un laberinto inventado o mosaico de píxeles para escenas "dentro de la máquina", elegible desde el guion.
7. ~~Fondo de pantalla llena automático~~ (7 dic), ~~capa de primer plano con paralaje~~ y ~~transición con empuje de cámara~~ (6 dic): hechas.

## Intentos que no sirvieron
(ninguno todavía)

## Fuentes
- [Shutterstock: técnicas para dar profundidad a vectores planos](https://www.shutterstock.com/blog/techniques-transform-flat-design-vectors) (degradados de luz y sombra con 2-3 tonos, grano sutil, sombreado puntual).
- [GetIllustrations: guía de ilustración vectorial plana](https://getillustrations.com/blog/flat-vector-illustration-guide/) (3-6 colores, un color dominante, un solo lenguaje de formas, profundidad con capas y sombras suaves).
- Búsqueda sobre @yotelocuentoviral (5 y 6 dic): no apareció ninguna descripción de su estilo visual en la web.
- [Videobolt: glosario de motion graphics, "bokeh"](https://videobolt.net/motion-graphics-glossary/bokeh) y ["parallax"](https://videobolt.net/motion-graphics-glossary/parallax) (luces desenfocadas y capas que se mueven a distinta velocidad para dar profundidad).
- [Lynda/LinkedIn Learning: "Create depth with particles"](https://www.lynda.com/Motion-tutorials/Create-depth-particles/2825272/2363110-4.html) (partículas en primer plano para dar profundidad).
- Fondos "retro grid" / synthwave en perspectiva: [Framer, componente Retro Grid](https://www.framer.com/marketplace/components/retro-grid/), [PremiumBeat: crear un fondo retrowave en bucle](https://www.premiumbeat.com/blog/create-retrowave-background-loop-after-effects/) (cuadrícula en perspectiva que avanza hacia la cámara, línea de horizonte brillante).
- Búsqueda sobre @yotelocuentoviral (7 dic): otra vez sin descripciones de su estilo.

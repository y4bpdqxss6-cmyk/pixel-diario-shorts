# Estilo de ilustración — Pixel Diario

Lo escribe y actualiza el director de arte automático (una tarea diaria). Aquí va qué dibujo funciona, qué no, con evidencia, y qué mejorar en el motor (`noticias-bots/shorts/motor.py`).

## Cómo se mide (y sus límites)

- % visto y vistas salen de `shorts/METRICAS-POR-VIDEO.md` (analista automático, datos hasta ~2 dic). `shorts/CALIDAD.md` todavía no existe.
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

## Referencias que manda Dany

### 2026-12-05 · @CeseLabs, "por esto te acorralan los fantasmas de pacman" (~2 mil likes)
Enlace: https://youtube.com/shorts/0JkzCDaDyro · Captura: `shorts/ilustracion/referencias/2026-12-05-ceselabs-pacman.png`; cuadro nuestro para comparar: `2026-12-05-nuestro-pacman256-s6.jpg`.
- **Lo que hace mejor y SÍ copiamos (técnica):** el dibujo llena el 100 % de la pantalla, de orilla a orilla, sin zonas vacías; textura fina y densa (patrón repetido, puntitos, bordes dobles con brillo neón); 2-3 colores saturados (azul eléctrico, morado, toques naranjas) sobre fondo casi negro; el texto gigante blanco con contorno negro grueso arriba; el objeto protagonista en el centro y grande.
- **Lo nuestro, en comparación:** más de la mitad del cuadro es fondo oscuro vacío; líneas delgadas y pocas; el dibujo ocupa ~40 % del ancho.
- **Lo que NO copiamos:** ese video usa el laberinto y los fantasmas reales del juego (diseños de Namco). Nosotros no dibujamos personajes, logos ni diseños reconocibles; usamos laberintos, patrones y criaturas genéricas inventadas con la misma técnica (pantalla llena, textura densa, neón).
- **Mejora pendiente n.º 0 (la más importante ahora):** ayudante en el motor para fondos "de pantalla llena": un patrón genérico (cuadrícula, laberinto inventado, mosaico de píxeles, puntos) que cubra todo el cuadro con bordes dobles brillantes, para que ningún guion deje la mitad de la pantalla vacía. Probarlo antes/después como siempre.

## Mejoras pendientes (de más a menos impacto)

1. **Ayudante `sombra_suelo(F, x, y, ancho)`** en el motor para que los guiones asienten sus objetos con la misma sombra suave que ya tiene la mascota (hoy casi todos los objetos flotan).
2. **Capa de primer plano con paralaje** (polvo/partículas suaves que se mueven más rápido que el fondo) disponible con una línea, para dar profundidad a fondos planos.
3. **Ayudante de brillo de borde (luz de contorno)** para objetos protagonistas: separa la figura del fondo oscuro (el problema de Doom traición).
4. **Más vida en la mascota:** inclinar la cabeza en "duda", saltito en "wow", mirada hacia el objeto de la escena. Mismo diseño.
5. **Transición entre escenas** con un pequeño empuje de cámara además del fundido (hoy solo fundido de 0,3 s).
6. **Paletas listas** (`PALETA["espacio"]`, `["retro"]`, `["misterio"]`…) con fondo oscuro + 2 acentos saturados, para que los guiones no inventen colores apagados.

## Intentos que no sirvieron
(ninguno todavía)

## Fuentes
- [Shutterstock: técnicas para dar profundidad a vectores planos](https://www.shutterstock.com/blog/techniques-transform-flat-design-vectors) (degradados de luz y sombra con 2-3 tonos, grano sutil, sombreado puntual).
- [GetIllustrations: guía de ilustración vectorial plana](https://getillustrations.com/blog/flat-vector-illustration-guide/) (3-6 colores, un color dominante, un solo lenguaje de formas, profundidad con capas y sombras suaves).
- Búsqueda sobre @yotelocuentoviral: no apareció ninguna descripción de su estilo visual en la web.

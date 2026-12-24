# Guion en cola — 2026-12-24 #1: GTA VI hizo DIFÍCIL robar coches 🚗 (Parte 1)

**Título:** GTA VI hizo DIFÍCIL robar coches 🚗 (Parte 1) (45 caracteres; afirmación, una palabra en mayúsculas, emoji antes del paréntesis)
Serie: gta-vi-reglas-nuevas, parte 1 de 2 (jueves 24 dic: regla 19 + "Series de 2 partes"; la Parte 2 es `2026-12-24-2-gta-vi-mision.md`)
Truco: en un juego que se llama "robo de autos", los coches nuevos ya no se roban con un botón: aunque rompas el vidrio no arrancan sin una herramienta para copiar la llave.
Enfoque: comparar cómo se robaba un coche en la saga durante más de 20 años (un botón) con cómo se roba ahora (herramienta según el coche, o quitárselo al que maneja).
Categoría: Comparaciones
Fórmula de gancho: **lo has hecho mal toda la vida** ("Si haces X, pasa algo que no esperas": rompes la ventana y no arranca).
Prueba corta: sí (24 dic es par: 25-30 s, 70-80 palabras).
Prueba GTA VI: sí (regla 19: jueves 24, la serie es de GTA VI; los dos Shorts).
Prueba qué pasa si: no (va en la Parte 2).
Experimento E1: sí — "¿Robabas coches en el GTA de tu PS2?" (última línea de la descripción y comentario fijado). En la Parte 1 el chip del final es "PARTE 2 HOY →" (no la pregunta).
Experimento E2: sí — última frase abierta: "Así que no te sorprendas si" → (bucle) "GTA VI te deja romper la ventana, pero el coche no arranca."
Experimento E3: no (la serie del 24 es toda de GTA VI; E3 empieza el 25 en la noche).
Render 3D: sí, toma lista `2026-12-24-1-gta-vi-robar-coches.mp4` (estilo realista; ver "## Toma 3D lista" al final). Anotar en la nota los segundos en que se usó.
Técnica: normal (juego de 2026). Al menos 1 de cada 3 tomas de día (`ciudad_dia`, `autopista_dia`).

**Primera línea (0-3 s, 11 palabras):** "GTA VI te deja romper la ventana, pero el coche no arranca."
Para la voz: "Ge Te A seis", "Rakstar".

**Texto en pantalla del gancho:** EL COCHE NO ARRANCA (resalta "ARRANCA"). 4 palabras.

## Guion con marcas de tiempo
Unas 73 palabras, ~27 s (voz es-419, velocidad 1.0). 9 tomas. Chip "PARTE 1/2" pequeño toda la escena (fuera del gancho y de la mascota).

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "GTA VI te deja romper la ventana, pero el coche no arranca." | Cuadro 0 = lo más fuerte: `escenario("ciudad_dia")`; un `coche(tipo="deportivo", vel=0)` grande (tam ≥ 800) con el vidrio lateral estallando en pedazos (`desarma` sobre la ventana) y una `persona("ladrona")` adentro girando una llave imaginaria; el motor tose (humo chico del escape) y no prende. Ya se mueve desde el cuadro 1. |
| 3-7 s | "Te subes, buscas los cables, y no hay forma." | El MISMO coche, mismo tamaño: bajo el volante cuelgan dos cables que se juntan y sueltan chispas… y nada (`rayo()` corto que se apaga). Un foco del tablero parpadea en rojo. Chip "0 DE 3 INTENTOS" (cuenta 1, 2, 3 con cada chispa). |
| 7-10 s | "Y eso, en un juego que se llama Robo de Autos." | Zoom de golpe a la ladrona: cara "confundido"; encima, chip "GRAND THEFT AUTO = ROBO DE AUTOS" partido en dos líneas (se dice qué significa). Glitch "¿En serio?" (duda → sorpresa, mínimo 3.5 s). |
| 10-13 s | "Por más de veinte años, un botón bastaba." | `escenario("autopista_dia", x=700*lt)`: una fila de coches genéricos (sedán, camioneta, taxi) que se van robando solos uno tras otro con un "pop" cada 0.8 s (la persona salta de uno a otro). Chip "1 BOTÓN". |
| 13-17 s | "Rockstar lo cambió: los nuevos piden copiar la llave." | Corte a un taller: en la mano de la ladrona, un aparatito genérico con pantalla (`celular()` chico con barra de "copiando" que se llena, `barra(p=0→1)`); el coche deportivo se ilumina al llegar a 100. Chip "COPIADORA". |
| 17-20 s | "Los viejos, una barrita de metal." | Un `coche(tipo="sedan")` viejo y sin brillo; una barra delgada de metal entra por la orilla del vidrio y el seguro salta (clic). Chip "MODELO VIEJO". |
| 20-24 s | "Y si no tienes nada, le quitas el coche al que va manejando." | Revelación con `camara()`: un `persona("civil")` maneja tranquilo, la ladrona abre la puerta y él sale corriendo (`gesto="corre"`); ella se sube. Glitch feliz (segunda aparición, mínimo 3.5 s). |
| 24-27 s | "Así que no te sorprendas si" | Regresa el cuadro 0 exacto (vidrio que estalla, mismo coche, mismo lugar y tamaño), sin silencio al final; chip "PARTE 2 HOY →" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Así que no te sorprendas si" → el video vuelve a "GTA VI te deja romper la ventana, pero el coche no arranca".
**Comentario fijado:** "La Parte 2 sale hoy en la noche 👀 ¿qué crees que pasó?" (regla de series) — y en la descripción, la pregunta de recuerdo de E1.
**Video relacionado (para el aviso):** el Short de GTA VI con más vistas del canal ese día (hoy: GTA VI tiene un PERRO que te rescata 🐶, https://www.youtube.com/watch?v=_NSZ-DzOfCg).

Base: protagonista → `persona("ladrona")` (antifaz y playera a rayas genéricos; nunca la ropa, el pelo ni los tatuajes de los protagonistas) · conductor → `persona("civil")` · coches → `coche()` deportivo, sedán, camioneta y taxi sin marcas · copiadora de llaves → aparatito genérico con pantalla (sin marca) · barra de metal → tira de metal dibujada con el acabado del canal. Sin logos ni letras del juego; ciudad tropical genérica.

## Checklist
- [x] "GTA VI" abre la frase; un solo dato (robar coches ya no es un botón).
- [x] s 3-8: el mismo coche y la misma ladrona, mismo tamaño; le pasa algo nuevo (cables que chispean, contador de intentos). Sin año, creador ni fuente.
- [x] El porqué (Rockstar lo cambió a propósito) en el s ~13 y la salida inesperada (quitárselo al que maneja) en el s ~20; corto, día par.
- [x] Truco distinto a todos: no repite la policía de testigos (23 dic) ni el rastreador de coches (no se menciona); ningún Short anterior trata de cómo se roba un coche.
- [x] Categoría Comparaciones: distinta a la del Short anterior (Mario 3 caballo, Historia u origen) y a la Parte 2 (Secretos de desarrollo). No es "el juego te ayuda o te engaña".
- [x] Público de 25-44 años (regla 22): la pregunta de E1 lleva al GTA de PS2.

## Descripción
En Leonida ya no basta con romper el vidrio: cada coche pide otra cosa. Esta es la primera parte; la segunda sale hoy en la noche. Fuente: Rockstar a IGN (vía Kotaku y GamesRadar).
¿Robabas coches en el GTA de tu PS2?
#GTA6 #GTAVI #Videojuegos #Curiosidades #Shorts

**Etiquetas:** gta 6, gta vi, gta 6 robar coches, gta 6 copiar llave, gta 6 key cloner, gta 6 slim jim, gta 6 secretos, rockstar, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 23 dic 2026)
- Algunos coches necesitan un copiador de llaves; puedes romper la ventana pero no arranca sin él: Kotaku, 28 ago 2026 (Rob Nelson, Rockstar North, a IGN) https://kotaku.com/for-the-first-time-in-25-years-gta-6-will-make-stealing-cars-hard-2000729419 · GamesRadar, 27 ago 2026 ("this car needs a key cloner. This other car will just need a Slim Jim") https://www.gamesradar.com/games/grand-theft-auto/rockstar-says-gta-6-wont-let-you-magically-hotwire-every-car-you-acquire-certain-tools-to-get-into-them/
- Antes bastaba un botón para robar cualquier coche: GamesRadar (Nelson: "Previously, you could just press triangle to automatically hotwire and steal any vehicle") · Kotaku ("For the first time in 25 years…").
- La barra de metal (Slim Jim) solo sirve con coches viejos: Kotaku ("only on older vehicles") · GamesRadar (Nelson, el ejemplo del Slim Jim).
- Siempre puedes quitarle el coche a quien lo maneja: GamesRadar (Nelson: "You can always carjack any driver you see") · Kotaku (no todos se pueden puentear; hay que buscar otra vía).
- "Más de veinte años": la saga de un botón va de 1997 a 2013; Kotaku dice "25 years". Se dice "más de veinte" para no fallar.
- Descartado: el rastreador que avisa a la policía (cercano al truco de la policía del 23 dic); los nombres de las herramientas del juego.

## Inspiración
- Regla 12 de outliers (lado a lado: antes y ahora) y regla 4 (el juego famoso de la semana).
- Outlier de hoy: Antena Curiosa "El primer hongo de Mario es una TRAMPA 🍄" (~6.4×): algo que todos hicieron sin pensar y que funciona distinto.

## Toma 3D lista (Short completo en 3D, 24 dic)
**Short COMPLETO en 3D** (Dany, 24 dic, madrugada: "Te pedí usar más 3D. Usar un pedazo de 3D se ve muy mal"). Estilo **realista** en todo el Short (GTA VI → realista, regla 20); nada de tomas 2D en medio. Sin transición de losetas: el 3D va desde el cuadro 0. El texto del gancho, los chips, los glitches y los subtítulos van encima como siempre; la mascota 2D no sale en estos cuadros.

Todas en `noticias-bots/shorts/motor3d/tomas/listas/` (1080 × 1920, 24 cuadros por segundo, sin audio). Código: `tomas/coche_sin_arrancar.py` (A) y `tomas/gta_robar_coches.py` (B a G).

| Tiempo del guion | Toma 3D | Dura | Qué se ve |
|---|---|---|---|
| 0-3 s | `2026-12-24-1-gta-vi-robar-coches` (A), s 0-3 | 4 s | Cuadro 0: la ventana ya va estallando hacia la cámara; ella se cubre, pone la mano en la llave, primer giro: el coche tiembla y el foco rojo parpadea. |
| 3-7 s | `2026-12-24-1-gta-vi-robar-coches-b` | 4 s | Bajo el volante: dos cables (rojo y amarillo) se juntan 3 veces (s 0.9, 1.9, 2.9), chispas, el coche tiembla, foco rojo… y nada. Cuadra con el chip "0 DE 3 INTENTOS" (una cuenta por chispa). |
| 7-10 s | `…-c` | 3 s | Su cara de cerca: duda y, en el s 1.3, sorpresa (para el glitch "¿En serio?"). |
| 10-13 s | `…-d` | 3 s | Fila de tres coches genéricos (blanco, rojo, amarillo): cada uno "prende" de golpe con faros y un brinco (s 0.45, 1.25, 2.05), la cámara los recorre. |
| 13-17 s | `…-e` | 4 s | Ella frente al coche con un aparatito: la barra verde se llena y en el s 2.75 el coche se ilumina; ella sonríe. |
| 17-20 s | `…-f` | 3 s | Coche viejo color arena: una tira de metal con mango rojo baja por la orilla del vidrio, se mueve y en el s 1.95 el seguro salta (clic). |
| 20-24 s | `…-g` | 4 s | El que manejaba, junto al coche con las manos arriba, sale corriendo (s 1.3); ella llega caminando y se queda junto a la puerta. |
| 24-27 s | `2026-12-24-1-gta-vi-robar-coches` (A), s 0-3 otra vez | — | Regreso exacto al cuadro 0 (bucle). |

**Código para `guion.py`** (cada escena del guion llama a su toma; si faltara un .mp4, sale el 2D del guion):
```python
def toma3d(nombre, ini=0.0, vel=1.0, dur=None):
    def esc(F, t, lt, e):
        x = ini + lt * vel
        if dur: x = min(x, dur - 0.02)
        if not clip3d(F, nombre, x): escena_2d(F, t, lt)
    return esc
N = "2026-12-24-1-gta-vi-robar-coches"
ESCENAS = [toma3d(N, dur=4), toma3d(N + "-b", dur=4), toma3d(N + "-c", dur=3), toma3d(N + "-d", dur=3),
           toma3d(N + "-e", dur=4), toma3d(N + "-f", dur=3), toma3d(N + "-g", dur=4), toma3d(N, dur=4)]
```
- Si una escena del guion dura un poco más que su toma, ajusta `vel` (ej. `vel=0.9`) en vez de dejar un cuadro congelado.
- El medidor de ritmo cuenta cada corte; las 8 tomas dan un cambio cada 3-4 s y dentro de cada toma siempre hay movimiento.

**Base (regla 18):** ladrona y el que manejaba → personas adultas realistas inventadas (`L.persona("ladrona", panuelo=None)`, `L.persona("civil")`) · coches → `L.Coche()` genéricos sin marca ni placas (azul, blanco, rojo, amarillo y uno viejo color arena) · copiadora → aparatito negro con barra verde, sin marca · tira de metal → `L.caja` gris con mango rojo · ciudad → `L.calle_dia()` tropical genérica.

Usado: 2026-12-24 (mañana). Nota: el commit 147f863 había borrado sin querer el guion de este archivo; se restauró de e07c057 al moverlo a usados/.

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
Render 3D: sí, toma lista `2026-12-24-1-gta-vi-robar-coches.mp4` (estilo realista; ver "## Toma 3D lista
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

# 2026-12-09 (mañana) — Pac-Man prohíbe a los fantasmas subir aquí

Hecho con `motor.py` de noticias-bots (con mascota). Carpeta: `noticias-bots/shorts/videos/2026-12-09-pacman-cruces/`; copia del guion en `shorts/notas/2026-12-09-pacman-cruces-motor/`.
Tema: **de la cola** (`shorts/cola/2026-12-09-1-pac-man-cruces-prohibidos.md`, movido a `cola/usados/`), tal cual (solo pronunciación y chips que suman un dato).
**Fórmula de gancho:** secreto de diseño.
Truco: en unos pocos cruces del laberinto los enemigos tienen prohibido girar hacia arriba, aunque te persigan, y el jugador puede usarlos para escapar.
Enfoque: una regla escondida del mapa que les quita una dirección a los enemigos en lugares fijos.
Categoría: Secretos de desarrollo
Inspiración: mis outliers Mario 3 teatro (secreto de diseño que se ve) y Pac-Man 256 (laberinto desde el cuadro 0); regla 5 de "Aprendizajes de mis propios videos" (secreto que se ve: cómo se mueve un enemigo).

Duración 35,2 s, ~85 palabras, 2 pausas. Cómo se aprovecha llega en el s ~21-25; dónde está la regla, en el s ~25. Fuentes en `fuentes.md` (The Pac-Man Dossier, ShortList, Today I Found Out).
Cambios visuales vs. Pokémon Go pasos: paleta "laberinto eléctrico" (violeta + azul eléctrico + amarillo + magenta, rojo para lo prohibido), música "misterio", gancho con laberinto que se dibuja solo y 4 señales rojas que caen, palabra actual del subtítulo en magenta. 10 escenas, 15 tomas.
Revisión de YouTube (Zapier): funcionó; ningún Short igual, título no repetido.

Medidor (`medir_ritmo.sh`), 1.er render:
```
DURACION: 35.2 s
CAMBIOS: 9
HUECO_MAX: 5.0 s
PRIMER_SEGUNDO: se mueve (13 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

Salida real (anotada por el analista, 2026-12-09): 2026-12-09 10:09 ET, ID de YouTube DQNRyiwuHNw. (La nota no traía la línea de programación en Metricool.)

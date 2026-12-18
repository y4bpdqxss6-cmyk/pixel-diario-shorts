# 2026-12-18 (noche) — Tetris NO te da las piezas al azar 🧱

Hecho con `motor.py` de noticias-bots (con mascota). Carpeta: `noticias-bots/shorts/videos/2026-12-18-tetris-bolsa-de-siete/`; copia del guion en `shorts/notas/2026-12-18-tetris-bolsa-de-siete-motor/`.
Tema: **de la cola** (`shorts/cola/2026-12-18-2-tetris-bolsa-de-siete.md`, movido a `cola/usados/`).
**Fórmula de gancho:** secreto de diseño.
Truco: las piezas salen de una bolsa con una de cada una; hasta que se vacía no se rellena, así que nunca puedes esperar más de doce por la que te falta.
Enfoque: una regla de reparto que el jugador puede comprobar contando con los dedos.
Categoría: Secretos de desarrollo
Prueba corta: sí (día par) · duración final 27.1 s. En el s 3-7 sigue la misma bolsa del gancho, contando piezas de 1 a 7. El porqué (la bolsa) llega en el s ~20.
Técnica: normal (los Tetris de hoy). Glitch 2 veces (s ~11 y ~23).
Base: jugador → `persona()` civil · piezas → cubos con colores propios del canal · sin logo, marco ni pantalla del juego.
Cambios visuales vs. Ms. Pac-Man: técnica normal, música "aventura", dado gigante tachado, contadores grandes.
Revisión de YouTube (Zapier): funcionó; dato y título no repetidos.

Fuentes: Hard Drop, Tetris Wiki y dinogame.gg. Enlaces en `fuentes.md`.

Medidor (`medir_ritmo.sh`), 1.er render:
```
DURACION: 27.1 s
CAMBIOS: 12
HUECO_MAX: 4.3 s
PRIMER_SEGUNDO: se mueve (21 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

Video largo:
- **Juego:** Tetris (versiones modernas)
- **Secreto en 6-8 palabras:** Las piezas salen de una bolsa de siete
- **Puente de entrada:** "Y si eso te sorprendió, Tetris lleva años contándote las piezas:"
- **Grupo:** clásicos / puzzle

Video relacionado (para Dany): Tetris dio 3,000 vueltas a la Tierra 🚀 (https://www.youtube.com/watch?v=Wt0r991gHA0)

Subido con Zapier (youtube_upload_video) el 2026-12-18 15:26 CST (21:26 UTC, 16:26 America/New_York): ID `OjLWB3FT76g` · https://www.youtube.com/watch?v=OjLWB3FT76g (público, Educación). Metricool no se usó.

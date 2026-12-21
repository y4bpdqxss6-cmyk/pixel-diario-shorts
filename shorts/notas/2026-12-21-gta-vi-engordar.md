# 2026-12-21 (noche) — GTA VI: ¿Qué pasa si comes demasiado? 🍔 (Parte 2)

Hecho con `motor.py` de noticias-bots (con mascota). Carpeta: `noticias-bots/shorts/videos/2026-12-21-gta-vi-engordar/`; copia del guion en `shorts/notas/2026-12-21-gta-vi-engordar-motor/`.
Tema: **de la cola** (movido a `cola/usados/`).
Serie: gta-vi-lunes-21, parte 2 de 2
**Fórmula de gancho:** lo has hecho mal toda la vida.
Truco: si comes mucha comida rápida tu personaje engorda, el gimnasio lo cambia y hasta dormir poco se le nota en la cara.
Enfoque: una función de un juego de hace 22 años regresa, y ahora el cuerpo del personaje guarda lo que hiciste.
Categoría: Historia u origen
Prueba corta: no (día impar) · duración final 31.5 s. En el s 3-8 sigue la misma persona del mismo tamaño en la misma tienda: caen hamburguesas, engorda a saltos y sube la barra PESO.
Prueba GTA VI: sí
Prueba qué pasa si: sí
Experimento E1: sí — pregunta "¿Tú también comías de más en San Andreas?" (última línea de la descripción y comentario fijado) y chip "¿LO JUGASTE?" en el último 1.5 s.
Render 3D: no (ninguna toma lista muestra comida ni gimnasio)
Técnica: normal (juego de 2026); la versión de 2004 con `bloques()` (s ~23-27). Glitch 2 veces (escena E, s ~14.5-19, duda → sorpresa; escena G, s ~22.4-27, feliz → sorpresa).
Base: protagonista → `persona("ladron")` (antifaz y playera a rayas, con `cuerpo=` y `musculo=`) · comida rápida → `hamburguesa()` genérica · gimnasio → `pesa` del gesto "levanta" y `escenario("gimnasio")` · no dormir → `celular()` con la hora, lluvia de noche, cara "cansado" · fiestas → `escenario("discoteca")` y `calendario()`. Sin logos, letras ni tiendas del juego.
Cambios visuales vs. 62 aves: música "epico", paleta de tienda morada y gimnasio rosa, gancho con hamburguesas que caen, barras PESO/MÚSCULO.
Revisión de YouTube (Zapier): funcionó; dato y título no repetidos.
Comentario fijado: ¿Te perdiste la Parte 1? Está en el canal 👆 ¿Tú también comías de más en San Andreas?
Calidad pendiente: escena G, Glitch pegado a la persona de "HOY".

Fuentes: Kotaku, GamesRadar, Vandal. Enlaces en `fuentes.md`.

Medidor (`medir_ritmo.sh`), 1.er render:
```
DURACION: 31.5 s
CAMBIOS: 19
HUECO_MAX: 3.6 s
PRIMER_SEGUNDO: se mueve (15 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

Video largo:
- **Juego:** Grand Theft Auto VI
- **Secreto en 6-8 palabras:** Tu cuerpo cambia según comes y duermes
- **Puente de entrada:** "Y si eso te sorprendió, GTA VI también se fija en lo que comes:"
- **Grupo:** GTA / Rockstar

Video relacionado (para Dany): GTA VI te pide encontrar 62 AVES 🐦 (Parte 1) (https://www.youtube.com/shorts/N5Eraqno5JI)

Subido con Zapier (youtube_upload_video) el 2026-12-21 15:26 CST (21:26 UTC, 16:26 America/New_York): ID `-cWHr2uUphI` · https://www.youtube.com/watch?v=-cWHr2uUphI (público, Educación). Metricool no se usó.

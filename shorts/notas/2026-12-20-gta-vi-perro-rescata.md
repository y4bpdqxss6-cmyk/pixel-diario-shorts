# 2026-12-20 (mañana) — GTA VI tiene un PERRO que te rescata 🐶

Hecho con `motor.py` de noticias-bots (con mascota). Carpeta: `noticias-bots/shorts/videos/2026-12-20-gta-vi-perro-rescata/`; copia del guion en `shorts/notas/2026-12-20-gta-vi-perro-rescata-motor/`.
Tema: **de la cola** (movido a `cola/usados/`).
**Fórmula de gancho:** objeto con historia.
Truco: si te quedas solo mar adentro, llega un perro manejando una moto de agua, y todo apunta a que está basado en una perra real que se hizo viral.
Enfoque: un personaje que parece un chiste del juego se parece demasiado a un animal de la vida real.
Categoría: Conexión con el mundo real
Prueba corta: sí (día par) · duración final 27.8 s. En el s 3-5.6 sigue el mismo perro del mismo tamaño y le caen los lentes y el chaleco; en el s 5.6-9 el que nada mar adentro.
Prueba GTA VI: sí
Prueba qué pasa si: no (empieza el 21 dic)
Render 3D: no (ninguna toma lista encaja)
Técnica: normal (juego de 2026). Glitch 2 veces (s ~5.6 y ~20.8; la segunda dura 3.4 s).
Base: perro del juego → `animal("perro")` gris con lentes rojos y chaleco verde propios · Loosy → `animal("perro")` dorado (golden real) · jugador y dueño → `persona()` civil. Sin logos ni escenarios del juego.
Piezas nuevas para el motor (están en el guion.py): `perro()` con lentes y chaleco, `moto_frente()` y `moto_lado()` (moto de agua), `cartera()`, `dia()` (canal de día), `en_agua()` (persona flotando).
Cambios visuales vs. GTA VI portal: música "aventura", todo 2D, fondo de día para la vida real, pantalla partida.
Revisión de YouTube (Zapier): funcionó; dato y título no repetidos.
Comentario fijado: ¿Te subes con el perro o nadas tú solo? 🐶👇

Fuentes: Beebom, VGC, EarlyGame, KeenGamer, GameSpot. Enlaces en `fuentes.md`.

Medidor (`medir_ritmo.sh`), 3.er render (los 3 pasaron):
```
DURACION: 27.8 s
CAMBIOS: 10
HUECO_MAX: 3.6 s
PRIMER_SEGUNDO: se mueve (13 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

Video largo:
- **Juego:** Grand Theft Auto VI
- **Secreto en 6-8 palabras:** El perro rescatista parece salir de Florida
- **Puente de entrada:** "Y si eso te sorprendió, en GTA VI te puede salvar un perro:"
- **Grupo:** GTA / Rockstar

Video relacionado (para Dany): GTA existe gracias a policías locos 🚓 (https://www.youtube.com/watch?v=sRuO5Ix25lA)

Subido con Zapier (youtube_upload_video) el 2026-12-20 10:40 CST (16:40 UTC, 11:40 America/New_York): ID `_NSZ-DzOfCg` · https://www.youtube.com/watch?v=_NSZ-DzOfCg (público, Educación). Metricool no se usó.

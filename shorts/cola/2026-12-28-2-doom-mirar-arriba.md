# Guion en cola — 2026-12-28 #2 (lunes, serie, noche): Doom: ¿Qué pasa si intentas mirar arriba? ⬆️ (Parte 2)

**Título:** Doom: ¿Qué pasa si intentas mirar arriba? ⬆️ (Parte 2) (54 caracteres; regla 21: "¿Qué pasa si…?", máximo 60)
Serie: doom-secretos, parte 2 de 2.
Truco: un mundo que parece 3D es en realidad un mapa plano visto desde arriba con paredes levantadas, por eso no puedes mirar arriba ni hay nunca un cuarto encima de otro.
Enfoque: cómo está hecho por dentro lo que ves en cada nivel: probar algo simple (mirar arriba) descubre que el mundo es un plano.
Categoría: Secretos de desarrollo (la Parte 1 fue Historia u origen; el siguiente en la cola, Winning Eleven, es Conexión con el mundo real).
Fórmula de gancho: **secreto de diseño** (regla 6 de mis videos), con "¿qué pasa si…?" en el título (regla 9 de outliers: una acción mínima que cualquiera puede probar).
Prueba qué pasa si: **sí** (regla 21). Prueba GTA VI: no.
Experimento E2: sí — última frase abierta: "Por eso, aunque se ve en 3D," → (bucle) "Doom no te deja mirar hacia arriba, y hay una razón."
Experimento E3: sí — Doom (PC, 1993).
Experimento E4: sí — 75 palabras, ~27 s.
Técnica: píxeles con `motor.RETRO["on"] = True` (igual que la Parte 1: no mezclar estilos en la serie); `mundo_pixel(...)` en al menos 2 tomas.
Render 3D: no (no hay toma lista; si se prepara `2026-12-28-2-doom-mirar-arriba.mp4` de cubitos, va en la revelación del plano que se levanta).

**Primera línea (0-3 s, 11 palabras):** "Doom no te deja mirar hacia arriba, y hay una razón."
Voz (pronunciación): "Dum no te deja mirar hacia arriba, y hay una razón."
**Texto en pantalla del gancho:** NO PUEDES MIRAR ARRIBA (resalta "ARRIBA"). 4 palabras.

## Guion con marcas de tiempo
75 palabras, ~27 s (voz es-419). 10 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Doom no te deja mirar hacia arriba, y hay una razón." | Cuadro 0 = lo más fuerte: el mismo soldado genérico de la Parte 1 (`persona("soldado")`, colores propios) en un pasillo de píxeles, mirando hacia arriba con cara de duda; una `flecha(rot=-pi/2)` grande hacia arriba que choca contra un techo invisible y rebota, con una X roja que late. Chip "PARTE 2/2". |
| 3-8 s | "Intentas levantar la mira… y la pantalla ni se mueve." | LA MISMA toma y tamaño: la mira (cruz) sube y rebota 3 veces contra la misma línea (una cada ~1.5 s); el contador "0°" no cambia. Chip "ÁNGULO: 0°". |
| 8-13 s | "Pero eso no es lo más raro: nunca hay un cuarto encima de otro." | Dentro del juego: el soldado sube una escalera de bloques (`mundo_pixel(lugar="castillo", accion="corre")`); al llegar arriba, el "segundo piso" está al lado, no encima. Glitch (1.ª aparición, "¿Y el piso?", duda → sorpresa). |
| 13-17 s | "Subes escaleras y elevadores, pero nunca quedas encima de otro cuarto." | Un elevador de píxeles sube con el soldado; una línea punteada muestra que abajo no hay nada. Chip "1 SOLO PISO". |
| 17-23 s | "La razón: cada nivel es un dibujo plano, visto desde arriba, como un mapa." | Revelación (después del s 20): `camara(desde=1.0, hasta=2.2)` al revés: la vista se voltea y se ve el nivel desde arriba: un plano de líneas neón (dibujo a mano con contorno, como en un `pizarron`), con el soldado como un puntito. Glitch (2.ª aparición, "¡Es un mapa!", sorpresa → feliz). |
| 23-26 s | "La computadora levanta las paredes desde ese mapa." | Las líneas del plano suben y se vuelven paredes (barrido de abajo arriba, como `repinta`), hasta volver al pasillo. |
| 26-28 s | "Por eso, aunque se ve en 3D," | Vuelve el cuadro 0 exacto (soldado mirando arriba, flecha que rebota), sin silencio al final. |

**Final en bucle (E2):** "Por eso, aunque se ve en 3D," → "Doom no te deja mirar hacia arriba, y hay una razón."
**Comentario fijado:** "¿Te perdiste la Parte 1? Está en el canal 👆"
**Video relacionado (para el aviso):** la Parte 1 ("Doom casi fue un juego de ALIENS 👽 (Parte 1)"); pedirle a Dany que, al salir esta, cambie el de la Parte 1 para que apunte a esta.

Base: marine → `persona("soldado")` en colores propios (sin casco verde ni visor naranja) · niveles → pasillos y plano genéricos inventados (nunca el mapa de E1M1 ni texturas del juego).

## Checklist
- [x] "Doom" abre la frase; un solo dato (el mundo es un plano: no se mira arriba y no hay cuartos encima de otros).
- [x] s 3-8: la misma toma; la mira rebota cada ~1.5 s. Sin año, estudio ni motor en letrero.
- [x] s 8-16: dentro del juego (escalera, elevador).
- [x] El porqué (es un mapa plano) llega en el s ~20.
- [x] Truco distinto a todos (ningún Short anterior sobre cómo está hecho el 3D de un juego; "Mario 3 nunca pasó de verdad" es una obra de teatro, otro truco). Distinto al de la Parte 1.
- [x] Categoría Secretos de desarrollo ≠ Parte 1 (Historia) y ≠ Winning Eleven (Conexión). Últimos 7 días con esta categoría: Zelda ladrón (castigo), GTA VI misión (rutas), RE puerta (carga disfrazada), Duck Hunt (2.º jugador): otros enfoques. No es "el juego te ayuda o te engaña" (es cómo está construido).

## Descripción
Pruébalo y verás que no se puede, y la razón está en cómo se hizo cada nivel. Segunda parte de la serie de Doom. Fuente: Wikipedia y Doom Wiki.
#Doom #Videojuegos #JuegosRetro #Curiosidades #Shorts

**Etiquetas:** doom, doom 1993, doom mirar arriba, doom no es 3d, doom 2.5d, motor de doom, juegos de pc retro, curiosidades gamer, datos curiosos videojuegos, juegos de los 90

## Fuentes (2 por dato, revisadas el 27 dic 2026)
- En Doom no se puede mirar arriba ni abajo de verdad (las paredes se dibujan verticales): Wikipedia, "Doom engine" https://en.wikipedia.org/wiki/Doom_engine · Doom Wiki, "Rendering engine" ("not possible to look up and down properly"; "Because all walls are drawn vertically, the player cannot properly look up or down") https://www.doomwiki.org/wiki/Rendering_engine
- Nunca hay un cuarto encima de otro: Wikipedia (los niveles son 2D vistos desde arriba, "room-over-room" no es posible) · Doom Wiki, "Room over room" ("one floor height and one ceiling height at any given location"; "Creating a room above another room is normally impossible") https://doomwiki.org/wiki/Room_over_room
- Cada nivel es un plano 2D del que sale el 3D: Wikipedia (el espacio 3D se proyecta desde un plano de dos dimensiones; por eso el mapa es fácil de mostrar) · Doom Wiki, "Rendering engine" (no es un motor 3D de verdad).
- Ojo: no decir "rampas" (Doom no tiene pisos inclinados, Wikipedia) ni "puentes" (se pueden fingir con trucos de mapa).

## Inspiración
- Regla 9 de outliers (algo que el jugador puede probar él mismo, "¿qué pasa si…?") y regla 10 (explicar cómo funciona lo que se ve, paso a paso, con fuentes en la descripción). Outlier del día: "el truco secreto de la pistola del nes" (Datos Gamer Tech, ~14×) explica cómo funciona por dentro algo que todos usaron de niños.

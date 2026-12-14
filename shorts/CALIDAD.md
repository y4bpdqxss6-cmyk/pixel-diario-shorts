# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-14** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 61 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 5, 6.5, 8, 10, 15, 20, 25 y el último, y tiras de cuadros cada 0.5 s en los tramos dudosos; volumen con `volumedetect`; duración con `ffprobe`. Curvas de retención de YouTube Analytics: 3 nuevas hoy (16 en total; Mario ladrillos, Zelda Kioto y la serie de Mario 3 todavía no tienen datos).

Revisados hoy: los **6 Shorts publicados desde la revisión anterior o que entran a contar con curva nueva**: Pokémon ballena (12 dic 8:33), Minecraft zombis con gripe (12 dic 21:55), Super Mario Bros. gente hecha ladrillo (13 dic 11:37), Zelda Breath of the Wild Kioto (13 dic 16:34) y **la primera serie: Mario 3 Parte 1 (14 dic 11:28) y Parte 2 (14 dic 16:29)**; más la curva final de Zelda Ocarina. Los 3 mejores (Space Invaders, Pac-Man fantasmas, Mario 64) y los 3 peores por % visto (Zelda nombre, Doom traición, Tetris creador) no cambiaron: su revisión de cuadros sigue igual que el 13 dic (resumen abajo).

## Dónde se va la gente (curvas de retención, 16 Shorts)

| Short | % visto | Caída más fuerte (después del s 3) | Qué pasa en pantalla y en la voz justo ahí |
|---|---|---|---|
| **Pokémon ballena (nuevo)** | 56 % | s 4–8, **−0.42** | "**Se llama Wailord**, y su ficha oficial lo dice clarito": se va la báscula del gancho (0 → 398 KG) y entran una etiqueta con el nombre y una ficha (LARGO 14.5 m · PESO 398 kg) con el 398 chico. La báscula no vuelve hasta el s ~14. |
| **Minecraft gripe (nuevo, prov.)** | 65 % | s 6–10, **−0.38** | "Las dos cosas las hizo **Daniel Rosenfeld**, el compositor del juego": etiqueta "DANIEL ROSENFELD" con un micrófono solo y luego "C418, EL COMPOSITOR" con un teclado. Justo lo que anticipó la revisión del 13 dic. |
| **Zelda Ocarina (final)** | 58 % | s 4–8, **−0.47** | "Nintendo armaba su primer Zelda en 3D, para el Nintendo 64": consola sola y cubo de alambre. |
| Mario 64 | 84 % | s 5–7, −0.22 | ★70 del gancho en el letrero del juego. |
| Mario 3 | 63 % | s 4–7, −0.25 | Sigue el teatro del gancho ("se levanta un telón rojo"). |
| Space Invaders | 128 % | s 4–6, −0.22 | Sigue el juego; el número cuenta. |
| Pac-Man 256 | 81 % | s 4–6, −0.14 | "NIVEL ???" → "256" gigante. |
| Mario reloj | 73 % | s 4–6, −0.15 | Pantalla del juego y flecha al reloj. |
| Pac-Man fantasmas | 84 % | s 24–29, −0.18 | Creador + año al final. |
| Mario cuaderno | 47 % | s 4–7, −0.40 | "Es 1985…". |
| Bowser buey | 56 % | s 4–8, −0.42 | "Es 1985, y Miyamoto dibuja…". |
| Doom traición | 43 % | s 4–6, −0.39 | "Es 1993." con mirilla sola. |
| Zelda nombre | 35 % | s 4–6, −0.46 | "Mediados de los ochenta…". |
| Tetris creador | 43 % | s 4–8, −0.60 | "Alexey Pajitnov… en Moscú". |
| Pokémon ataque al revés | 46 % | s 4–7, −0.51 (37 personas) | "**Se llama Foco Energía**…". |

**Lo que se repite (16 de 16 curvas):** la caída fuerte llega en el **s 4–8, cuando se va el texto del gancho**. Los **8** que ahí cambian a **contexto** (año, creador, consola **o el nombre del personaje/ataque con "Se llama…"**) caen en promedio **−0.44** y tienen **48 % visto** (sin contar Minecraft gripe, que es muy nuevo); los **5** que siguen con el **objeto del gancho cambiando** caen **−0.20** y tienen **86 % visto**. Nuevo hoy: **presentar el nombre ("Se llama Wailord", "Se llama Foco Energía") cuenta como contexto**: ballena pierde −0.42 aunque el dato del gancho (398 kg) siga en la ficha, porque la báscula grande se va y el 398 queda chico.

## Medidor de ritmo (61 .mp4)

- **30 PASAN y 31 NO PASAN; los 19 últimos PASAN** (desde el 6 dic). Hoy los dos de la serie pasaron al 1.er render (15 y 16 cambios, hueco 4.2 y 3.6 s); Mario ladrillos y Zelda Kioto necesitaron 2.º render. Las 6 notas anotan el medidor.
- Prueba de ritmo (73 Shorts con 48 h+): PASA 62.3 % visto (25) vs NO PASA 56.6 % (31) → 5.7 puntos; mismo motor desde el 29 nov: 61.5 % (14) vs 55.9 % (13) → 5.6 puntos. Por cambios: 10+ 62.1 %, 6–9 57.1 %, 0–5 55.2 % (6.9 puntos). En % que se queda, igual (44 % vs 43 %). **No llega a 10 puntos.** Ojo: los que PASAN traen menos subs (0.56 vs 1.13), pero es porque son los más recientes y el canal entero bajó en subs desde el 6 dic; no es efecto del ritmo.

## Shorts nuevos

**Pokémon ballena (12 dic, 33.9 s).** Cuadro 0 bien ("POKÉMON: BALLENA DE 398 KG" completo, buen contraste) y la báscula sube 0 → 398 KG en el s 0–2 (bien). **Del s 2 al s 3.5 la imagen queda igual.** **Problema principal: s 4–8** (ver tabla): "WAILORD" + ficha, el objeto grande del gancho desaparece. El conteo "0 → 5 ADULTOS ≈ 400 KG" del s 14–17 está muy bien hecho (el número cambia frente a ti), pero al entrar deja **un resto del "398 KG" anterior** detrás de la etiqueta (s 14). En el s ~11 hay un **golpe de luz que lava todo el cuadro** (pantalla blanca-gris) y en "como un globo" (s ~25) la escena es **gris clara con la etiqueta diminuta "COMO UN GLOBO"**: el remate se lee mal. Likes: 0.5 por cada 100 vistas (el más bajo del canal) aunque 53 % se queda. Volumen −16.7 / −1.5 dB.

**Minecraft zombis con gripe (12 dic, 29.9 s, prueba corta).** Gancho bien (termómetro entra en el s 1) pero **la misma imagen del s 1.5 al s 3.5**. Segunda sorpresa (araña → manguera) en el s 4–6, bien. **Problema: s 6–10 "DANIEL ROSENFELD" / "C418, EL COMPOSITOR"** con micrófono y teclado solos: ahí cae −0.38. Del s 10 al 20 casi no se ve el juego (pañuelos, taza, micrófono). Aun así va en 65 % visto y **2 subs** (provisional): el bucle corto funciona. Volumen −16.5 / −1.4.

**Super Mario Bros. gente hecha ladrillo (13 dic, 35 s).** Cuadro 0 bien. **Del s 0 al s 3.5 casi la misma imagen** (solo zoom). En el s 5 el bloque se rompe (bien, sigue el objeto). **s 6.5–9: la misma etiqueta "¿TEORÍA DE FANS?" en dos tomas seguidas, con la mitad de arriba vacía** y ladrillos sueltos en el piso. El manual dibujado (s 10) y "PIEDRA" con figuras de píxeles se leen bien. Bucle bien. Volumen −16.5 / −1.4.

**Zelda Breath of the Wild Kioto (13 dic, 31.5 s).** **Del s 1 al s 3.5 la misma imagen.** s 5–7 mapa ampliado borroso (ya anotado). **s 10–15: un edificio con "LA CIUDAD DE…" / "AQUÍ VIVE NINTENDO"** (contexto, sin juego) y el pin rojo del edificio queda detrás de la caja del subtítulo. El juego casi no aparece en todo el video. Arranque flojo: 844 vistas en ~26 h (Mario ladrillos 1,010 en ~31 h). Volumen −16.2 / −1.3.

**Mario 3 Parte 1 (14 dic, 26.5 s, serie).** Chip **"PARTE 1/2" visible arriba a la derecha en todos los cuadros** y "PARTE 2 HOY →" al final (bien). Cuadro 0 bien ("MARIO 3 FUERA DEL ESCENARIO", el plomero de píxeles sobre el bloque blanco). El héroe se hunde en el bloque en el s 1–3 (cambia, bien) pero se ve **semitransparente, como un resto de transición**, en el s 2–3 y otra vez en el s ~15 ("Ahora caminas" detrás de la reja): a propósito ("detrás del decorado"), pero a tamaño de celular parece un error. El s 3–8 sigue con el héroe y el cuarto escondido (bien, regla 7). Se muestra el juego casi todo el video. Volumen −16.6 / −1.4.

**Mario 3 Parte 2 (14 dic, 26.2 s, serie).** Chip **"PARTE 2/2" visible** en todos los cuadros (bien). El mejor s 3–8 de los nuevos: **la bota del gancho sigue en pantalla del s 0 al s 8** ("PINCHOS" → "SIN DAÑO"), igual que Mario 64. Del s 1 al s 3 casi la misma imagen. **s 10: "NIVEL 5-3" en una etiqueta diminuta** (el dato clave se lee mal); **s 15–20: la caja del subtítulo tapa los cuernos del enemigo y la parte de arriba de la bota**. Bucle bien (vuelve la bota sobre los pinchos y "NIVELES CON ZAPATO: 1"). Volumen −16.6 / −1.4.

## Problemas que se repiten

- **El gancho se congela del s ~1.5 al s 3.5 en los 6 nuevos:** algo pasa en el s 0–1.5 (báscula, termómetro, bloque, mapa, bota) y luego el texto y el objeto se quedan quietos hasta que entra la primera toma del cuerpo. El medidor no lo marca (el hueco es menor a 5.5 s), pero es justo antes de la caída del s 4–8.
- **El s 4–8 con contexto:** ballena (nombre + ficha) y Minecraft gripe (creador) en los nuevos; bien hecho en Mario 3 Parte 1 y Parte 2, y Mario ladrillos.
- **Etiqueta del dato diminuta o escena lavada:** ballena "COMO UN GLOBO" (s ~25), Parte 2 "NIVEL 5-3" (s 10). Resto de transición: ballena s 14 ("398 KG" detrás). Golpe de luz que lava todo: ballena s ~11.
- **Subtítulo encima del objeto:** Parte 2 s 15–20 (enemigo y bota), Zelda Kioto s 10–15 (pin).

## Qué tienen los mejores y les falta a los peores

- Los 5 con más % visto (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Mario 64 84 %) muestran el juego o el número del gancho casi todo el video y en el s 4–8 siguen con ese mismo objeto.
- Los 5 peores (Zelda nombre 35 %, bug con alas 39 %, Doom traición 43 %, Tetris creador 43 %, Los Sims 44 %) abren el cuerpo con año, creador o anécdota del estudio, y cambian a una escena sin juego.
- Volumen: todos parejos (−16.2 a −16.7 dB de media, pico −1.3 a −1.5 dB); la música no tapa la voz. Ningún video se ve pixelado sin querer (el pixel art de Mario 3 y Mario ladrillos es a propósito, juegos de NES).

## Qué mejorar (resumen; va a "Calidad: corregir en los próximos Shorts" de la guía)

1. En el s 3–8 nada de contexto, **ni "Se llama…"**: el objeto grande del gancho sigue en pantalla (ballena: la báscula se fue; gripe: creador). Ejemplo a copiar: Mario 3 Parte 2 (la bota del s 0 al s 8).
2. El gancho cambia otra vez en el s 2 y en el s 3 (los 6 nuevos se congelan del s 1.5 al 3.5).
3. Nada borroso ni semitransparente que parezca error (Zelda Kioto mapa estirado; Mario 3 Parte 1 héroe fantasma).
4. Muestra el juego en la mayoría de las tomas (Zelda Kioto edificio "AQUÍ VIVE NINTENDO"; Minecraft gripe s 10–20; Mario ladrillos s 6.5–9 con medio cuadro vacío).
5. Dato legible y transiciones limpias: etiqueta grande en el remate (ballena "COMO UN GLOBO", Parte 2 "NIVEL 5-3"), sin golpes de luz que laven todo y sin restos del número anterior (ballena s 11 y s 14).
6. La caja del subtítulo no tapa al objeto (Parte 2 s 15–20; Zelda Kioto pin).

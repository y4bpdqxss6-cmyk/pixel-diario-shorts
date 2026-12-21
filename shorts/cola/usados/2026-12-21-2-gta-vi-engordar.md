# Guion en cola — 2026-12-21 #2: GTA VI: ¿Qué pasa si comes demasiado? (Parte 2)

**Título:** GTA VI: ¿Qué pasa si comes demasiado? 🍔 (Parte 2) (49 caracteres; regla 21: única excepción a "nunca una pregunta")
Serie: gta-vi-lunes-21, parte 2 de 2
Truco: si comes mucha comida rápida tu personaje engorda, el gimnasio lo cambia y hasta dormir poco se le nota en la cara.
Enfoque: una función de un juego de hace 22 años regresa, y ahora el cuerpo del personaje guarda lo que hiciste.
Categoría: Historia u origen
Fórmula de gancho: **lo has hecho mal toda la vida** ("Si haces X, resultado sorprendente").
Prueba corta: no (21 dic es impar: 30-40 s).
Prueba GTA VI: sí (regla 19).
Prueba qué pasa si: sí (regla 21).
Render 3D: no (las tomas listas son portales).

**Primera línea (0-3 s, 9 palabras):** "GTA VI te engorda si comes demasiada comida rápida."
Para la voz: "Ge Te A seis"; "San Andreas" tal cual.

**Texto en pantalla del gancho:** COMES Y ENGORDAS (resalta "ENGORDAS"). 3 palabras.

## Guion con marcas de tiempo
Unas 88 palabras, ~34 s (voz es-419, velocidad 1.04-1.10). 11 tomas. Técnica: **normal** (juego de 2026). Chip "PARTE 2/2" toda la escena (fuera de la zona del gancho y de la mascota).

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "GTA VI te engorda si comes demasiada comida rápida." | Cuadro 0 = lo más fuerte: un `persona("ladron")` enorme (tam ~600, antifaz) frente a una torre de hamburguesas genéricas que se cae sobre la mesa (`escenario("tienda")`); ya está mordiendo y su silueta se ensancha a saltos (escala en x 1.0 → 1.15, con `resorte()`). Una barra "PESO" (`barra()`) sube. |
| 3-8 s | "Una hamburguesa, otra, otra más… y el cuerpo cambia." | La MISMA persona, mismo lugar y tamaño: cada hamburguesa que cae (`cae()`) la ensancha otro salto, con un "¡pop!" y la barra sube en rojo (`lleno_rojo=True`). Chip "+1 TALLA". |
| 8-12 s | "Pero también funciona al revés: vas al gimnasio…" | Sigue en el juego: `escenario("gimnasio")`, la misma persona levanta una pesa genérica; la barra "PESO" baja y aparece una segunda barra "MÚSCULO" que sube. |
| 12-16 s | "…baja el peso, y sale el músculo." | Corte de golpe (zoom 5 %): la persona sale más delgada y marcada, gesto "festeja"; destellos. Chip "SIN TRUCOS". |
| 16-21 s | "Y eso no es lo más raro: si casi no duermes, se te nota en la cara." | El cambio más fuerte: de noche (`escenario("ciudad")` oscuro), `celular()` con la hora corriendo; la persona con cara "cansado"/"mareado" y ojeras dibujadas, un reloj que pasa las horas. Glitch duda → sorpresa (mínimo 3.5 s). |
| 21-25 s | "Y las fiestas de varios días también te dejan marcado." | `escenario("discoteca")` con `("ritmo")`: la misma persona baila (`gesto="baila"`) y a cada golpe de luz se ve más cansada; un calendario pasa 3 hojas. Chip "3 DÍAS SEGUIDOS". |
| 25-31 s | "La idea no es nueva: viene de San Andreas, de 2004, y volvió." | `with bloques(F, t) as tq:` (la persona "de juego viejo" con pocas caras) junto a la persona de ahora, misma pose; las dos inflan las mejillas a la vez. Chip "22 AÑOS DESPUÉS". Glitch feliz. |
| 31-34 s | "Así que piénsalo dos veces antes de la comida rápida en GTA VI." | Regresa la torre de hamburguesas del cuadro 0 y la persona ensanchándose. |

**Final en bucle:** la última frase termina en "comida rápida en GTA VI" y el video vuelve a "GTA VI te engorda si comes demasiada comida rápida".
**Comentario fijado:** "¿Te perdiste la Parte 1? Está en el canal 👆"
**Video relacionado (para el aviso):** la Parte 1 (GTA VI te pide encontrar 62 AVES); pedirle a Dany que cambie el de la Parte 1 para que apunte a esta.

Base: protagonista → `persona("ladron")` (antifaz y playera a rayas; nunca la ropa, el pelo ni los tatuajes de Jason) · hamburguesas, pesa y barras → objetos genéricos sin marcas. Sin logos, letras ni tiendas del juego.
**Para el motor:** `persona()` no tiene "gordo/flaco": ensanchar con escala en x desde la base (y_suelo) y `resorte()`; si el director de arte agrega un parámetro de complexión, usarlo.

## Checklist
- [x] "GTA VI" abre la frase; un solo dato (el cuerpo cambia según lo que haces). Título de 49 caracteres con "(Parte 2)", formato de la regla 21.
- [x] s 3-8: la MISMA persona del mismo tamaño, le pasa algo nuevo desde el s 3 (se ensancha con cada hamburguesa). Sin año, lugar ni fuente.
- [x] s 8-16 dentro del juego (gimnasio).
- [x] El origen (San Andreas, 2004) llega después del s 25, en media frase.
- [x] Truco distinto a todos (ningún Short anterior es del peso o el cuerpo del personaje) y distinto al de la Parte 1 (aves con binoculares).
- [x] Categoría distinta a la Parte 1 (Conexión con el mundo real). No es "el juego te ayuda o te engaña".
- [x] NO decir que Lucía cambia menos que Jason (solo lo dice una fuente).

## Descripción
Lo que comes, lo que entrenas y lo que duermes se le nota a tu personaje. Segunda parte de la serie de GTA VI. #GTA6 #GTAVI #Videojuegos #SanAndreas #Shorts

**Etiquetas:** gta 6, gta vi, gta 6 engordar, gta 6 peso, gta 6 gimnasio, gta 6 san andreas, gta 6 que pasa si, gta 6 secretos, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 20 dic 2026)
- Comer de más engorda (comida rápida); el gimnasio baja el peso y marca el músculo: Kotaku, Zack Zwiezen, 26 ago 2026 https://kotaku.com/rockstar-confirms-gta-6-is-bringing-back-san-andreas-weight-system-2000728481 · Vandal, 26 ago 2026 https://vandal.elespanol.com/noticia-amp/2026237085/nuevas-imagenes-de-gta-6-rockstar-confirma-que-habra-sistema-de-cambio-fisico-para-jason-y-lucia/ (las dos citan la entrevista de Rockstar con Dazed).
- Dormir poco se nota en el aspecto: Kotaku ("not sleeping often… can change both characters' faces and bodies") · Vandal ("la falta de sueño tiene efectos visibles").
- Las fiestas de varios días ("benders") también cambian al personaje: Kotaku ("multi-day benders") · GamesRadar https://www.gamesradar.com/games/grand-theft-auto/gta-6-brings-back-a-fan-favorite-san-andreas-feature-youll-get-chubby-if-you-eat-a-lot/ ("sleepless benders will also take a toll"; también confirma comida, ejercicio y sueño).
- Descartado: "huir de la policía mucho rato" (solo lo dice Kotaku).
- Viene de San Andreas: Kotaku · Vandal. San Andreas salió en 2004 (dato general; Rockstar Newswire / cualquier ficha del juego).
- Con el juego ya publicado, un jugador llevó a Jason al peso máximo: Kotaku "18 details" (19 nov 2026) · Notebookcheck (no se usa en la voz).

## Inspiración
- Fórmula de la regla 21 ("[Juego]: ¿Qué pasa si…?") y regla 9 de outliers (algo que el jugador puede probar).
- Outliers del 20 dic: "Lucia's Prologue Gun Is Still There" (~6.1×), "MUNICIÓN INFINITA en GTA 6" (~5.3×): una acción normal del jugador con consecuencia escondida.
- Regla 7 de mis propios videos (el objeto del gancho no sale de la pantalla en el s 3-8).

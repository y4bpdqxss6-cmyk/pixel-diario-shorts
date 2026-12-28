**descartado (truco repetido: Donkey Kong iba a ser de Popeye, 22 nov — juego que iba a ser de una licencia famosa y terminó con personajes propios). 28 dic.**

# Guion en cola — 2026-12-28 #1 (lunes, serie, mañana): Doom casi fue un juego de ALIENS 👽 (Parte 1)

**Título:** Doom casi fue un juego de ALIENS 👽 (Parte 1) (44 caracteres)
Serie: doom-secretos, parte 1 de 2 (regla 12: lunes = serie; la Parte 2 sale esta noche).
Truco: un juego famoso iba a ser la adaptación oficial de una película famosa, con permiso de sus dueños, y el estudio lo dejó para poder inventar sus propios monstruos.
Enfoque: lo que casi fue un juego de la infancia (otra historia, otros monstruos) y la decisión que lo cambió.
Categoría: Historia u origen (el anterior, Zelda Link's Awakening ladrón, fue Secretos de desarrollo; la Parte 2 es Secretos de desarrollo).
Fórmula de gancho: **iba a ser otra cosa** (regla 3 de mis videos: la que más suscriptores da; en los últimos 4 Shorts no hubo ninguna).
Prueba qué pasa si: no (va en la Parte 2). Prueba GTA VI: no.
Experimento E2: sí — última frase abierta: "Y pensar que, por un permiso," → (bucle) "Doom casi fue el juego oficial de la película Aliens."
Experimento E3: sí — Doom (PC, 1993).
Experimento E4: sí — 75 palabras, ~27 s.
Técnica: píxeles (PC 1993 de sprites, como juego retro) con `motor.RETRO["on"] = True`; al menos 2 tomas con `mundo_pixel(...)` (lugar "espacio" o "cueva"; quien="robot" no: usa quien=None y encima `persona("soldado")`).
Render 3D: no (no hay toma lista de una base espacial ni de monstruos; revisar `listas/` por si se prepara `2026-12-28-1-doom-aliens.mp4`, estilo cubitos).

**Primera línea (0-3 s, 10 palabras):** "Doom casi fue el juego oficial de la película Aliens."
Voz (pronunciación): "Dum casi fue el juego oficial de la película Éilien."
**Texto en pantalla del gancho:** DOOM CASI FUE ALIENS (resalta "ALIENS"). 4 palabras.

## Guion con marcas de tiempo
75 palabras, ~27 s (voz es-419). 10 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Doom casi fue el juego oficial de la película Aliens." | Cuadro 0 = lo más fuerte: pasillo de base espacial en píxeles (`escenario("espacio")` o `mundo_pixel(lugar="espacio")`), un soldado genérico (`persona("soldado")`, casco y armadura de color propio, nunca casco verde ni visor naranja) apuntando con una linterna; al fondo una **silueta de criatura de cola larga** (`criatura(..., silueta=True, cola=True)`) que se acerca. Chip "PARTE 1/2" chico fuera del gancho. |
| 3-8 s | "Soldados contra monstruos, en una base lejana: así iba a ser." | LA MISMA toma y tamaño: entran 2 soldados más a los lados (cada ~1.5 s) y 3 siluetas con ojos que brillan al fondo; la linterna las va prendiendo una por una. Chip "PLAN A". Sin año, estudio ni película en letrero. |
| 8-13 s | "Los dueños de la película hasta estaban de acuerdo." | Dentro del juego: una `carpeta(texto="LICENCIA")` cae junto al soldado y se abre; `sello(F, ..., "APROBADO", p=0→1)` golpea. |
| 13-17 s | "Pero entonces el estudio se echó para atrás." | La carpeta se desarma en bloques (`desarma`); los soldados bajan las armas, cara de sorpresa. Glitch (1.ª aparición, "¿Qué?", duda → sorpresa). |
| 17-22 s | "Con una película encima, cada monstruo tenía que ser el de la película." | Las 3 siluetas se vuelven idénticas, en fila, con un candado de píxeles encima de cada una; chip "SIN CAMBIOS". |
| 22-25 s | "Y ellos querían inventar los suyos, sin pedir permiso." | Revelación (después del s 20): `cuaderno(dibujo=..., color=0→1)` con un boceto de criatura con cuernos que cobra color (criatura genérica inventada, `cuernos=True`, colmillos, color violeta). Glitch (2.ª aparición, "¡Mejor!", sorpresa → feliz). |
| 25-27 s | "Por eso, en vez de aliens, llegaron los demonios." | `camara(desde=2.2, hasta=1.0)`: la criatura con cuernos sale del cuaderno y aparece en el pasillo frente al soldado (`criatura(forma="frijol", cuernos=True, colmillos=True)`), con llamas de `poder(..., "fuego")` detrás. |
| 27-29 s | "Y pensar que, por un permiso," | Vuelve el cuadro 0 exacto (pasillo, soldado con linterna, silueta de cola larga), sin silencio al final; chip "PARTE 2 HOY →" en el último 1.5 s (el último cuadro sigue siendo el cuadro 0). |

**Final en bucle (E2):** "Y pensar que, por un permiso," → "Doom casi fue el juego oficial de la película Aliens."
**Comentario fijado:** "La Parte 2 sale hoy en la noche 👀 ¿qué crees que pasó?"
**Video relacionado (para el aviso):** el Short del canal con más vistas de los últimos 30 días ("Mario esconde una canción si no juegas 🎵"); no hay otro de Doom con muchas vistas (Doom traición, 29 nov).

Base: marine → `persona("soldado")` con casco y armadura en colores propios (sin casco verde ni visor naranja) · alien de la película → silueta genérica de criatura con cola (nunca la cabeza alargada ni la boca doble del xenomorfo) · demonio → `criatura()` inventada con cuernos (nunca el imp ni otro monstruo del juego).

## Checklist
- [x] "Doom" abre la frase; un solo dato (iba a ser el juego de Aliens y lo dejaron por libertad para inventar).
- [x] s 3-8: misma toma, le pasa algo nuevo cada ~1.5 s (llegan soldados, se prenden siluetas). Sin año, estudio, película ni fuente en letrero.
- [x] s 8-16: dentro del juego (carpeta y sello en el pasillo).
- [x] El porqué (querían inventar sus monstruos) llega en el s ~22.
- [x] Truco distinto a todos (Lara Croft "por miedo a Indiana Jones" es otro truco: cambiar un personaje para no parecerse; aquí se rechaza una licencia oficial que ya tenían de su lado. Fortnite zombis = cambió de género de juego).
- [x] Categoría Historia u origen ≠ Secretos de desarrollo (Zelda, el anterior) y ≠ la Parte 2. No es "el juego te ayuda o te engaña".

## Descripción
Antes de los demonios, el plan era otro, y casi nadie lo sabe. Parte 1 de 2. Fuente: Doom Wiki y Gamepressure.
#Doom #Videojuegos #JuegosRetro #Curiosidades #Shorts

**Etiquetas:** doom, doom 1993, doom aliens, doom iba a ser aliens, juegos de pc retro, id software, curiosidades gamer, datos curiosos videojuegos, juegos de los 90, secretos de doom

## Fuentes (2 por dato, revisadas el 27 dic 2026)
- id Software primero pensó hacer un juego con licencia de Aliens y hubo negociaciones con 20th Century Fox; se abandonó "para conservar más libertad creativa": Doom Wiki, "Development of Doom" https://www.doomwiki.org/wiki/Development_of_Doom · Gamepressure, "Doom could have been an adaptation of Alien" (los dueños de los derechos apoyaban la idea; se dejó por libertad creativa; iba a tomar la segunda película, la de los marines) https://www.gamepressure.com/editorials/aliens-metallica-and-gabe-newell-7-things-you-didnt-know-about-do/doom-could-have-been-an-adaptation-of-alien/zc264
- Los dueños estaban de acuerdo: Gamepressure ("the rights holders supported the idea") · Doom Wiki (había negociaciones con Fox). 
- En vez de aliens, demonios: Gamepressure (mezcla con Evil Dead) · Wikipedia, Doom (1993) (los enemigos son demonios del infierno).

## Inspiración
- Regla 3 de mis videos ("iba a ser otra cosa", la que más suscriptores da; no salió en los últimos 4). Regla 7 de outliers (un segundo nombre famoso fuera del juego en el título: la película). E3 (clásico de PC de los 90; Doom sacó 3.7 likes por 100 en el canal parecido). Regla 22 (adultos que lo jugaron de niños).

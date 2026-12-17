# Guía de ganchos y guiones de Pixel Diario

Versión práctica de la guía "Pixel Diario: guía de ganchos y guiones" (Claude Doc del 15 nov 2026, con fuentes y análisis completo). Úsala antes de escribir cualquier guion, título, descripción o texto en pantalla. El resumen de 11 reglas está en `CLAUDE.md` en la raíz del repo.

## Lo más importante

La mejor fórmula del canal ya existe: **un juego famoso con un secreto que el jugador no conocía.** Lo que falta es abrir cada Short con ese secreto en la primera frase y que nada salga sin título.

- **Nunca un título con fecha.** Tres Shorts salieron como "November 9, 2026" y "November 10, 2026" justo cuando las vistas cayeron de 4,552 a 840 al día.
- **El nombre famoso en los primeros 2 segundos** y una afirmación rara, no un "¿sabías que?".
- **La respuesta después del segundo 20** y un cierre que regrese al inicio, sin pedir suscripción.
- **Serie con nombre:** "El juego te ayuda en secreto", con la mascota del canal en cada video cuando el motor la tenga disponible.
- **Estudia outliers** antes de escribir (ver abajo).

### Qué funcionó y qué no en el canal (6-12 nov 2026)

- Funcionó: juegos famosos con un secreto (Mario Kart, Mario, Minecraft, Resident Evil) y títulos que son una afirmación rara ("El Creeper de Minecraft iba a ser un cerdo", "Si vas último en Mario Kart, el juego te ayuda").
- No funcionó: títulos con fecha; demasiado volumen (16 Shorts en 7 días, hasta 3 en un día, compitiendo entre sí); temas fuera de videojuegos (Oxford, Cleopatra, la webcam) que diluyen lo que el canal promete; pocos suscriptores por vista (unas 16,600 vistas dejaron 16 suscriptores), por eso hace falta una serie con nombre.

## Las 8 fórmulas de gancho

La primera frase dura 2-3 s (8-12 palabras). El texto en pantalla dice lo mismo en 3-5 palabras.

| Fórmula | Plantilla | Ejemplo | Texto en pantalla |
|---|---|---|---|
| El juego te engaña | "[Juego] te hace [algo] y no te das cuenta." | "Mario Kart hace trampa por ti y nunca lo notaste." | MARIO KART HACE TRAMPA |
| Iba a ser otra cosa | "[Personaje famoso] casi fue [algo absurdo]." | "Lara Croft iba a ser un hombre." | LARA CASI FUE HOMBRE |
| Error que se volvió genial | "[Cosa icónica] existe por un error." | "Lo más difícil de Space Invaders fue un error." | FUE UN ERROR |
| Comparación de tiempo imposible | "[A] es más vieja que [B]." | "Nintendo ya existía cuando Van Gogh seguía vivo." | NINTENDO > VAN GOGH |
| Número que no cuadra | "[Número raro] + consecuencia." | "El creador de Tetris no cobró nada durante más de 10 años." | 0 DÓLARES |
| Lo has hecho mal toda la vida | "Si [haces X], [resultado sorprendente]." | "Si te persigue el fantasma naranja, estás a salvo." | NO TE PERSIGUE |
| Objeto con historia | "Este [objeto] sobrevivió a [algo extremo]." | "Este Game Boy sobrevivió a un bombardeo y siguió prendiendo." | SOBREVIVIÓ UNA BOMBA |
| Secreto de diseño | "[Detalle] está ahí por una razón que nadie te dijo." | "Mario tiene bigote porque no le cabía la boca." | NO LE CABÍA LA BOCA |

### Reglas para que el gancho pegue

- **Algo que todos conocen en las primeras 3 palabras:** Mario, Minecraft, Pac-Man, PlayStation. El nombre famoso detiene el dedo.
- **Afirma, no preguntes:** "Mario Kart hace trampa por ti" pega más que "¿Sabías que Mario Kart...?".
- **No des la respuesta en el gancho:** di qué pasa, guarda el porqué.
- **Movimiento desde el cuadro 1:** la mascota reaccionando, un zoom o algo cayendo. Nunca un fondo quieto ni el logo.
- **Prueba sin sonido:** si los primeros 3 s en silencio no dicen de qué va, cambia el texto en pantalla.
- **Escribe 3 ganchos por video y quédate con el más corto y raro.**

## Plantilla de guion de 30 a 40 segundos

Un guion de 35 s narrado con ritmo natural tiene unas 85-100 palabras. Si pasa de 110, corta.

| Segundo | Parte | Qué se dice | Qué se ve |
|---|---|---|---|
| 0-3 | Gancho | La afirmación rara, con el nombre famoso al inicio. | El juego o personaje ya en pantalla, mascota sorprendida, texto de 3-5 palabras. |
| 3-6 | Prueba | Un detalle concreto que vuelve creíble el gancho: un año, un número, un nombre. | Zoom o cambio de escena. |
| 6-15 | Contexto mínimo | Solo lo necesario para entender. Dos frases máximo. | Una ilustración nueva cada 2-4 s. |
| 15-25 | Giro ("pero...") | El dato que nadie espera; lo mejor del video, cerca de dos tercios. | El cambio visual más fuerte del video. |
| 25-32 | Respuesta | El porqué que prometió el gancho, en una frase clara. | La mascota "entiende" o señala. |
| 32-38 | Cierre en bucle | Una frase que conecta con la primera, o una pregunta corta para comentar. | Regresa a la imagen del inicio para que el bucle no se note. |

**Frases puente:** "Pero aquí viene lo raro." "Y eso no es todo." "El problema era otro." "Y por eso..." Usa "pero... entonces..." en vez de "y además...".

### Checklist antes de producir

- [ ] La primera palabra no es "Hola", "Hoy" ni "¿Sabías que...?"
- [ ] El nombre famoso aparece en los primeros 2 segundos.
- [ ] Hay un solo dato principal.
- [ ] El porqué llega después del segundo 20.
- [ ] Algo cambia en pantalla cada 2-4 s.
- [ ] **Medido, no a ojo (obligatorio desde 2026-12-05):** escribe el guion con una toma nueva cada 3-4 s (unas 9-12 tomas para 35 s: escena nueva, objeto que entra, zoom fuerte o cambio de color; una animación pequeña dentro de la misma toma no cuenta). Después del render corre `bash /home/claude/pixel-diario-shorts/shorts/medir_ritmo.sh short.mp4`. Si dice NO PASA, parte en 2 o 3 tomas cada tramo que aparece en "HUECOS" y vuelve a renderizar (máximo 2 intentos; si sigue sin pasar, súbelo igual y anota el resultado). Copia la salida del medidor en las notas del Short. Por qué: Space Invaders (128 % visto) tiene 21 cambios en 38 s; los 9 Shorts del 1 al 5 de diciembre tienen de 2 a 12 cambios y huecos de hasta 25 s sin nada nuevo.
- [ ] **Sin texto repetido (Dany, 15 dic; no quitar):** el letrero de arriba de cada escena (`chip`) NUNCA repite las palabras que se están diciendo en ese momento, porque los subtítulos ya las ponen (ej. malo del 15 dic: letrero "NO ES UN RUMOR" + subtítulo "no es un rumor:"; "TE SUBES" + "Te subes y pisas"; "SE FILTRÓ" + "se filtró un dibujo"). El letrero da OTRO dato corto que complementa (un número, una fecha, una etiqueta: "1996", "NIVEL 5-3", "ARCHIVO SECRETO") o no se pone. Revisa hoja.jpg buscando palabras repetidas en pantalla antes del render final.
- [ ] El cuadro 0 ya se mueve (el medidor dice "PRIMER_SEGUNDO: se mueve").
- [ ] La última frase lleva de vuelta a la primera.
- [ ] No pide suscripción ni like.
- [ ] El título está escrito (nunca la fecha) y tiene menos de 50 caracteres.
- [ ] Cada dato del guion tiene una fuente anotada en las notas del Short.

## Reglas de título

El título repite la afirmación rara en menos de 50 caracteres y nunca la explica.

| Regla | Mal | Bien |
|---|---|---|
| Nunca la fecha ni el nombre del archivo | November 10, 2026 | Mario Kart hace trampa por ti 🏁 |
| Nombre famoso primero | El bug más famoso de la historia tenía alas | El primer "bug" registrado fue una polilla real 🦋 |
| Afirmación, no pregunta | ¿Sabías esto de Pac-Man? | Los fantasmas de Pac-Man NO te persiguen igual |
| Promete, no expliques | Mario tiene bigote porque era difícil dibujar la boca | Mario tiene bigote por culpa de los píxeles 🎮 |
| Una sola emoji, al final | 🎮🔥😱 Minecraft secreto 😱🔥 | El Creeper de Minecraft iba a ser un cerdo 🐷 |
| Una palabra en mayúsculas como máximo | LOS FANTASMAS NO TE PERSIGUEN | Los fantasmas de Pac-Man NO te persiguen igual |

Antes de entregar `publicar.txt`, confirma que la línea TÍTULO no está vacía y no es una fecha.

## Texto en pantalla, descripción y hashtags

- **Gancho:** 3-5 palabras grandes en el tercio central, distintas a las de la voz si se puede.
- **Subtítulos:** palabra por palabra o de 3-5 palabras por pantalla, blancos con borde negro, lejos de los botones de la derecha y del título de abajo.
- **Descripción:** 1-2 frases que amplían el gancho sin regalar todo el giro.
- **Hashtags:** 3-5: el juego, el personaje y uno del nicho (#videojuegos, #curiosidades), más #Shorts.

## Cierre en bucle y llamado a la acción

- La última frase regresa a la primera o a su imagen, para que el video se vuelva a ver solo.
- **Nunca "suscríbete" ni "dale like":** rompe el ritmo y la gente se va antes del bucle.
- Como mucho, una pregunta corta para comentar (también sirve como comentario fijado).

## Proporción de temas y serie fija

- **3 de cada 4 Shorts:** videojuegos famosos con un secreto. Historia, ciencia o tecnología general: máximo 1 de cada 4.
- **Serie fija "El juego te ayuda en secreto":** juegos que ayudan al jugador sin decirlo (Mario Kart y los objetos para el que va último, Resident Evil 4, BioShock, Left 4 Dead y similares). Usa el nombre de la serie en el texto del primer cuadro o en la descripción, siempre igual.
- **Calidad antes que cantidad:** dos buenos al día rinden más que tres parecidos. Nunca dos Shorts del mismo tema el mismo día.
- No juzgues un Short el primer día: muchos despegan días después.

## Series de 2 partes (regla de Dany, 12 dic; no quitar)

Por qué: las vistas se duplicaron pero los suscriptores casi no (9 → 16 por semana, ~1 por cada 1,350 vistas). La gente se suscribe cuando quiere ver lo que sigue.

- **Frecuencia:** 2 series por semana. La noche que toque (lunes y jueves, fecha de America/Matamoros del día en que se publican), los 2 guiones de la cola son la **Parte 1** (sale en la mañana) y la **Parte 2** (sale en la noche) del mismo juego o tema.
- **Cada parte se sostiene sola:** un dato distinto, completo, con su propio truco (regla del truco), su propio enfoque y una **categoría distinta** entre las dos partes (regla de variedad). Sigue el resto de la guía: gancho, 20-40 s y cierre en bucle.
- **Elige temas con dos secretos fuertes** del mismo juego famoso (franquicias top), y deja el más fuerte para la Parte 2.
- **Título:** el normal y al final " (Parte 1)" / " (Parte 2)", contando los 50 caracteres; la emoji va antes del paréntesis.
- **En pantalla:** chip pequeño "PARTE 1/2" (o 2/2) toda la escena, fuera de la zona del gancho y de la mascota. En el último segundo de la Parte 1, un chip "PARTE 2 HOY →" sin romper el bucle (la voz termina igual que siempre).
- **Comentario fijado:** Parte 1: "La Parte 2 sale hoy en la noche 👀 ¿qué crees que pasó?". Parte 2: "¿Te perdiste la Parte 1? Está en el canal 👆".
- **Descripción de la Parte 2:** menciona que es la segunda parte.
- Una serie no rompe la regla de "nunca dos Shorts del mismo tema el mismo día": es la excepción.
- En la nota y en el guion de cola de cada parte anota **"Serie: nombre-de-la-serie, parte N de 2"** para que el analista las compare con los Shorts sueltos.

## Shorts que responden comentarios (regla de Dany, 12 dic; no quitar)

- **Máximo 1 por semana**, el guion de la cola del **sábado** (mañana), y solo si hay un comentario bueno. Si no hay, ese día va un Short normal.
- **Cómo encontrarlo:** con Zapier (YouTube, tool_name `youtube_make_api_get_request`), GET `https://www.googleapis.com/youtube/v3/commentThreads` con querystring `part=snippet`, `allThreadsRelatedToChannelId=UChUARj8iytygW1C2QDv_e-g`, `maxResults=50`, `order=time`, `textFormat=plainText`. Descarta los del propio canal (authorChannelId = UChUARj8iytygW1C2QDv_e-g), insultos, burlas y spam. Sirven: una **pregunta** ("¿y el truco de…?"), una **corrección** ("de hecho no existe el Pokémon #1…") o una **anécdota** que abra un dato nuevo, de los últimos 14 días.
- **Verifica** lo que diga el comentario con 2 fuentes, como cualquier dato. Si el comentario tenía razón y nosotros no, dilo sin pena ("tenías razón, y es todavía más raro").
- **En pantalla, en el cuadro 0:** una burbuja de comentario con el texto (máximo ~12 palabras, recortado sin cambiar su sentido) y el letrero "UN SEGUIDOR PREGUNTÓ" / "UN SEGUIDOR NOS CORRIGIÓ". **Nunca** el nombre, la foto ni el usuario de quien comentó.
- Primera frase con el nombre famoso, como siempre ("Pokémon sí tiene un número 1… pero no es el que crees").
- **Comentario fijado:** "¡Gracias por la pregunta! ¿Qué secreto quieres que respondamos el próximo sábado? 👇".
- En la nota y en el guion anota **"Respuesta a comentario: id del comentario (videoId)"** para que el analista lo mida.
- Al publicar, avísale a Dany cuál comentario se respondió y en qué video estaba, por si quiere contestarle con el enlace al Short desde la app.

## Video relacionado (regla de Dany, 12 dic; no quitar)

YouTube no deja ponerlo por la API: lo pone Dany en la app en 20 segundos. En el aviso de cada Short nuevo, la tarea de producción agrega una línea **"Video relacionado: título (enlace)"** con el Short a enlazar: en una serie, la Parte 2 enlaza a la Parte 1 (y le pide a Dany que, al salir la Parte 2, cambie el de la Parte 1 para que apunte a la Parte 2); en un Short suelto, el Short del canal con más vistas del mismo juego o franquicia, y si no hay, el más visto de los últimos 30 días.

## Prueba de gancho y duración (Dany, 12 dic; dura hasta el 26 dic)

Por qué: solo 44 % de las vistas se quedan a ver (YouTube Analytics, 12 nov–11 dic) y en el video más visto (Mario 3) mucha gente se va entre el s 4 y el s 8, justo después del gancho.

1. **Lo más fuerte, en el cuadro 0:** la imagen y el número o hecho más raro del Short van desde el primer cuadro (ej. la báscula marcando 398 KG con la ballena encima), no una introducción ni un contexto. Esto NO cambia la regla 5: el **porqué** sigue llegando después del s 20; lo que se adelanta es el **qué**, lo más sorprendente.
2. **Segundos 3-8 sin contexto:** nada de "en 1996…", "este juego…" ni explicaciones. En ese tramo va una **segunda sorpresa** o una prueba visual del gancho ("y no es un error: está en la ficha oficial"), con cambio fuerte de imagen.
3. **Duración alternada para medir:** los días PARES (fecha del día en que sale, America/Matamoros) los dos Shorts duran **25-30 s** (70-80 palabras); los días impares siguen en 30-40 s. Las series y los Shorts de comentarios también siguen esta regla según su día.
4. En la nota de cada Short anota **"Prueba corta: sí/no"** y la duración final, para que el analista compare % que se queda, % visto y suscriptores entre los dos grupos. El 26 dic se decide con los datos qué duración se queda.

## Cada Short sirve también para el video largo (regla de Dany, 12 dic; no quitar)

Los Shorts se juntan después en videos largos horizontales de curiosidades (para las horas de video largo que pide la monetización). Por eso, en cada Short nuevo:
- En la nota del Short (shorts/notas/) agrega un bloque **"Video largo:"** con: **Juego:** nombre completo; **Secreto en 6-8 palabras** (para el panel lateral, ej. "Todo el juego es una obra de teatro"); **Puente de entrada:** una frase de 1-2 s que podría presentarlo después de otro Short sin decir cuál ("Y si eso te sorprendió, Pac-Man esconde algo peor:"); **Grupo:** franquicia o época (Nintendo, Pokémon, arcade, PlayStation, PC…).
- El Short tiene que entenderse solo, sin "como vimos ayer" ni "en el video anterior" (excepto las series, que lo dicen solo en el chip y el comentario fijado).
- Nada importante fuera de la franja central del cuadro (x 60-1020): en el video largo el Short va en un marco y las orillas pueden recortarse.
- Deja siempre en el repo el `guion.py`, `fuentes.md` y `publicar.txt` del Short (ya se hace): sirven para volver a armar o narrar en el video largo.

## Método de outliers (antes de escribir)

Un outlier es un Short con muchas más vistas que el promedio de su propio canal: ahí el gancho o el tema hicieron la diferencia, no el tamaño del canal.

1. Revisa 10-15 canales de Shorts de curiosidades de videojuegos, en español e inglés.
2. En cada canal, ordena por "Populares" y apunta los Shorts con **3 veces o más** las vistas típicas de ese canal.
3. Copia la primera frase, el texto en pantalla y la duración de cada uno.
4. Clasifícalos con las 8 fórmulas y repite las que más aparecen, **con temas propios: copia la estructura del gancho, no el tema.**
5. Haz lo mismo con los Shorts de Pixel Diario: el que duplique el promedio del canal merece una segunda parte esa misma semana.

Anota en las notas de cada Short qué outlier o fórmula inspiró el gancho.

## Errores a evitar

- Publicar con la fecha como título.
- Empezar con contexto ("En 1985, una empresa japonesa...").
- Dar la respuesta en los primeros 5 segundos.
- Meter dos o tres datos en un Short.
- Pantallas quietas más de 4 segundos.
- Voz robótica o plana.
- Cerrar con "suscríbete" o "dale like".
- Subir tres o más al día con temas parecidos.
- Mezclar demasiados temas fuera de videojuegos.

## Banco de guiones listos

Cada guion dura 30-38 s y sigue la plantilla. Los datos se revisaron en fuentes al escribir la guía (listadas al final); vuelve a confirmar cada dato antes de producir y anota la fuente en las notas. Marca aquí "publicado AAAA-MM-DD" cuando uses uno.

| # | Tema | Estado |
|---|---|---|
| 1 | Space Invaders | Tema ya publicado el 2026-11-12; no repetir pronto |
| 2 | Nintendo y Van Gogh | Disponible |
| 3 | Tetris | publicado 2026-11-15 |
| 4 | El Game Boy de la guerra | publicado 2026-11-15 |
| 5 | Lara Croft | publicado 2026-11-14 |
| 6 | Fantasmas de Pac-Man | Tema ya publicado el 2026-11-14; no repetir pronto |
| 7 | Creeper de Minecraft | Versión mejorada de un Short anterior; solo como segunda parte o remake |
| 8 | Bigote de Mario | Versión mejorada de un Short anterior; solo como segunda parte o remake |

### 1. Space Invaders
**Título:** Lo más difícil de Space Invaders fue un error 👾 · **Texto del gancho:** FUE UN ERROR · **Fórmula:** error que se volvió genial
- **0-3 s:** "Lo más difícil de Space Invaders nunca fue planeado." (Mascota esquivando un disparo.)
- **3-6 s:** "Es 1978 y Tomohiro Nishikado acaba de terminar su juego."
- **6-15 s:** "Los marcianos bajan despacio. Pero cada vez que destruyes uno, los demás se mueven un poco más rápido."
- **15-25 s:** "Pero nadie programó eso. La máquina era tan lenta que con 55 marcianos en pantalla apenas podía moverlos." (Zoom al chip sudando.)
- **25-32 s:** "Cuando quedaban menos, el procesador tenía menos trabajo y todo se aceleraba. A Nishikado le gustó y lo dejó así."
- **32-37 s:** "Así que el último marciano no es el más valiente. Es el único que la máquina por fin puede mover."

### 2. Nintendo y Van Gogh
**Título:** Nintendo es más vieja de lo que crees 🎴 · **Texto del gancho:** NINTENDO > VAN GOGH · **Fórmula:** comparación de tiempo imposible
- **0-3 s:** "Nintendo ya existía cuando Van Gogh seguía vivo." (Mascota con boina y pincel.)
- **3-6 s:** "Nintendo nació en septiembre de 1889 en Kioto. Van Gogh murió en julio de 1890."
- **6-15 s:** "Pero no hacía videojuegos. Fusajiro Yamauchi fabricaba cartas japonesas de papel llamadas hanafuda."
- **15-25 s:** "Y antes de Mario, Nintendo probó de todo: una empresa de taxis y hasta arroz instantáneo." (Mascota manejando un taxi.)
- **25-32 s:** "Las cartas la mantuvieron viva más de 80 años, hasta que llegaron las maquinitas."
- **32-37 s:** "Ah, y La noche estrellada de Van Gogh es del mismo año que Nintendo." (Cielo de La noche estrellada con un hongo de Mario.)
- Nota: las fechas de Van Gogh (muerte en julio de 1890, La noche estrellada en 1889) son de conocimiento general; confírmalas con una fuente antes de producir.

### 3. Tetris
**Título:** El creador de Tetris no cobró nada 🧱 · **Texto del gancho:** 0 DÓLARES · **Fórmula:** número que no cuadra
- **0-3 s:** "El creador de Tetris no cobró ni un dólar por más de 10 años." (Mascota con los bolsillos vacíos.)
- **3-6 s:** "Alexey Pajitnov lo programó en Moscú, en una computadora de la Academia de Ciencias."
- **6-15 s:** "Tetris salió de la Unión Soviética y se volvió un éxito en todo el mundo."
- **15-25 s:** "Pero el juego no era de él. Lo hizo en su trabajo, y en la Unión Soviética eso lo hacía del Estado." (Sello rojo de "PROPIEDAD DEL ESTADO" sobre una pieza.)
- **25-32 s:** "Recién a mediados de los 90 recuperó los derechos y fundó The Tetris Company. Ahí empezó a cobrar."
- **32-37 s:** "Y tú, ¿cuántas horas le regalaste a Tetris?"

### 4. El Game Boy de la guerra
**Título:** Este Game Boy sobrevivió a un bombardeo 💥 · **Texto del gancho:** SOBREVIVIÓ UNA BOMBA · **Fórmula:** objeto con historia
- **0-3 s:** "Este Game Boy sobrevivió a un bombardeo y siguió prendiendo." (Game Boy quemado echando humo.)
- **3-6 s:** "Era de un médico militar durante la Guerra del Golfo, entre 1990 y 1991."
- **6-15 s:** "El cuartel donde estaba fue bombardeado. El Game Boy quedó con el frente quemado y deformado."
- **15-25 s:** "Pero cuando lo encendieron... prendió." (Silencio de un segundo, luego el sonido de arranque.)
- **25-32 s:** "Nintendo lo puso en su tienda de Nueva York como prueba de lo resistente que era, y le dio uno nuevo al dueño."
- **32-37 s:** "Estuvo ahí hasta 2023. Y tu control nuevo no aguanta una caída del sillón."

### 5. Lara Croft
**Título:** Lara Croft iba a ser un hombre 🏺 · **Texto del gancho:** IBA A SER HOMBRE · **Fórmula:** iba a ser otra cosa
- **0-3 s:** "Lara Croft iba a ser un hombre." (Silueta de explorador que se transforma.)
- **3-6 s:** "En los 90, el estudio británico Core Design diseñaba un aventurero que exploraba tumbas."
- **6-15 s:** "El problema: se parecía demasiado a Indiana Jones." (Mascota con látigo, mirando nerviosa.)
- **15-25 s:** "Por miedo a una demanda, lo cambiaron por una mujer. Y su primer nombre no era Lara. Era Laura Cruz, una aventurera sudamericana."
- **25-32 s:** "Después se convirtió en Lara Croft, una aristócrata inglesa."
- **32-37 s:** "Así que una de las heroínas más famosas existe por miedo a Indiana Jones."

### 6. Los fantasmas de Pac-Man NO te persiguen igual
**Texto del gancho:** EL NARANJA ES TÍMIDO · **Fórmula:** lo has hecho mal toda la vida
- **0-3 s:** "Si te persigue el fantasma naranja, estás más a salvo de lo que crees."
- **3-6 s:** "Cada fantasma de Pac-Man tiene su propia forma de cazarte."
- **6-15 s:** "Blinky, el rojo, va directo a ti. Pinky, la rosa, apunta a donde vas a estar, unos pasos adelante."
- **15-25 s:** "Inky, el azul, usa la posición de Blinky para encerrarte. Pero Clyde, el naranja, te persigue... y cuando se acerca demasiado, se va a su esquina."
- **25-32 s:** "Toru Iwatani los hizo distintos para que no te siguieran en fila y el laberinto se sintiera vivo."
- **32-37 s:** "Así que el naranja no te odia. Solo es tímido. El rojo, ese sí."

### 7. El Creeper de Minecraft iba a ser un cerdo
**Texto del gancho:** UN ERROR DE CÓDIGO · **Fórmula:** error que se volvió genial (el gancho no revela que es un cerdo; lo revela el giro)
- **0-3 s:** "El monstruo más famoso de Minecraft nació de un error."
- **3-6 s:** "Notch, el creador de Minecraft, estaba programando un animal nuevo."
- **6-15 s:** "Escribió su forma directo en código, sin programa de dibujo. Tenía que ser un cerdo."
- **15-25 s:** "Pero confundió el alto con el largo. El cerdo salió parado, alto y flaco, con las patitas abajo." (El cerdo estirándose hacia arriba.)
- **25-32 s:** "Le gustó tanto que lo pintó de verde, le puso cara triste y lo hizo explotar."
- **32-37 s:** "Así que cada vez que oyes ese ssss... en el fondo es un cerdo enojado."

### 8. Mario tiene bigote por culpa de los píxeles
**Texto del gancho:** NO LE CABÍA LA BOCA · **Fórmula:** secreto de diseño (el bigote es solo el inicio; el giro muestra que todo Mario es un parche)
- **0-3 s:** "Mario tiene bigote porque no le cabía la boca."
- **3-6 s:** "En 1981, en Donkey Kong, Mario era apenas unos cuantos cuadritos de colores."
- **6-15 s:** "Con tan pocos píxeles, Shigeru Miyamoto no podía dibujar una boca que se entendiera. El bigote la tapaba."
- **15-25 s:** "Pero no fue lo único. La gorra está porque el pelo era difícil de animar. Y el overol, para que se notara cómo movía los brazos." (Mario armándose pieza por pieza.)
- **25-32 s:** "Cada parte del Mario que conoces fue una solución a la falta de píxeles."
- **32-37 s:** "Así que el bigote más famoso del mundo... es un parche."

### Fuentes de los guiones (revisadas al escribir la guía)
- Space Invaders: Red Hot Cyber, sobre la limitación del hardware que aceleraba a los marcianos.
- Nintendo: SuperJump Magazine, sobre los primeros años de Nintendo.
- Tetris: Wikipedia, artículo de Alexey Pajitnov.
- Game Boy de la guerra: Nintendo Life (julio de 2023), sobre el retiro del Game Boy de la Guerra del Golfo.
- Lara Croft: Shacknews, "25 things you probably didn't know about Tomb Raider".
- Pac-Man: ver las fuentes en `shorts/notas/2026-11-14-fantasmas.md`.

## Aprendizajes de mis propios videos

Lo que dicen los números de los Shorts de ESTE canal (YouTube Analytics; tabla en `shorts/METRICAS-POR-VIDEO.md`, calidad en `shorts/CALIDAD.md`). Solo entra una regla si la respaldan 4 videos o más con una diferencia clara (10 puntos de % visto o de % que se queda, o 30 % en vistas, likes o suscriptores). Máximo 10. La actualiza el analista automático.

**Lo que cambió con el último ajuste (17 dic):** la regla 7 se completa: **dejar el objeto del gancho en pantalla no basta si no le pasa nada nuevo** (Yoshi lo dejó y aun así cayó −0.44; Pikachu lo dejó y le cayeron rayos: −0.34). "No es un rumor" deja de ser punto de calidad: medido en 5 Shorts, no cambia el % visto. En calidad entra "un cambio grande antes del s 2.5" (los dos de Minecraft de hoy no tienen ninguno hasta el s 4.5).

1. **Elige una franquicia que un chico de 12–20 años reconoce al instante** (Mario, Pokémon, Minecraft, GTA, Sonic, Pac-Man, Fortnite, Resident Evil). Las sagas de nicho o adultas (Assassin's Creed, Metal Gear, The Last of Us, Max Payne, WoW, Metroid, Los Sims, Silent Hill, BioShock) sacan la mitad **y la gente las desliza desde el primer segundo**. — 2026-12-17 · 47 Shorts de franquicia conocida (las de la lista y las demás de Nintendo): ~1,329 vistas, 46 % se queda y 1.04 subs vs 9 de nicho: ~688 vistas (−48 %), **33 % se queda (−13 puntos)** y 0.67 subs (−36 %). Los tres más vistos: Mario 3 (3,439), Pac-Man 256 (2,911), Mario reloj (2,193).
2. **Lo que trae suscriptores es que se vuelva a ver (70 % visto o más).** Termina con la misma frase o imagen del inicio, sin nada después; el porqué tiene que cerrar justo antes del bucle. — 2026-12-17 · 11 Shorts con 70 %+ promedian 1.73 subs y 1,499 vistas vs 0.80 subs y 1,140 de los otros 69 (×2.2 en subs). Los 21 Shorts del 6–15 dic traen 0.55 subs por cada 1,000 vistas y 1.13 likes por cada 100, contra 0.87 y 1.56 de los 59 anteriores: hacen falta más bucles redondos.
3. **"Iba a ser otra cosa" es la fórmula que más suscriptores da.** Úsala al menos 1 de cada 4 Shorts, siempre con franquicia top, y sin abrir el cuerpo con el año, el creador o la consola (regla 7). — 2026-12-17 · 11 Shorts con 48 h+: 1.45 subs vs 0.84 del resto (+73 %). **Pikachu (15 dic), el primero que sale sin ese contexto en el s 4–8, cumple: 1,563 vistas, 65 % visto, 49 % se queda y 2 subs.** Los dos anteriores sí lo llevaban y trajeron 0 subs: Bowser ("Es 1985…", −0.42) y Zelda Ocarina (−0.47).
4. **"Error que se volvió genial" da vistas pero casi no da suscriptores.** Úsala poco (máximo 1 de cada 6) y solo si el error se VE en el juego (como MissingNo), no si es una anécdota del estudio. — 2026-12-17 · 7 Shorts: 1 suscriptor en total (0.14 por Short vs 1.00 del resto), con 68 % visto y ~1,143 vistas.
5. **No cuentes de dónde viene un nombre, la vida de un creador ni algo que construyeron los jugadores.** Esas historias se abandonan rápido; mejor un secreto del propio juego que el jugador puede ver en pantalla, con el juego visible desde el cuadro 0. — 2026-12-17 · Zelda nombre (35 % visto, **23 % se queda**, el peor del canal), bug con alas (39 %), Tetris creador (43 %), Los Sims casa quemada (44 %) y Minecraft dentro (46 %): promedio 42 % visto vs 61 % del resto. Los 5 con más % visto son secretos que se ven (Space Invaders, BioShock, Creeper, fantasmas, Mario 64).
6. **Para el secreto, prefiere "secreto de diseño" (cómo está hecho algo que ves en pantalla: el reloj, las nubes, el nivel 1-1, los cruces de Pac-Man) antes que "el juego te engaña".** La serie fija "El juego te ayuda en secreto" sigue (CLAUDE.md), pero en esos Shorts el truco tiene que verse en el juego y ser de franquicia top. — 2026-12-17 · "Secreto de diseño": 16 Shorts, ~1,314 vistas y 1.19 subs vs ~1,158 y 0.86 del resto (+13 % vistas, +38 % subs); entra Yoshi (1 sub). "El juego te engaña": 17 Shorts, ~1,028 vistas y 0.65 subs vs 1.00 del resto (−35 % subs). Son pocos suscriptores por Short (0 a 3): se revisa cada día.
7. **Del s 3 al s 8, el objeto grande del gancho NO sale de la pantalla, del mismo tamaño, Y le pasa algo nuevo que se entiende sin sonido (se rompe, cuenta, crece, le cae un rayo) desde el s 3–4, no hasta el s 6. Nada de cambiar a un escenario nuevo sin él, ni de año, década, lugar, creador, consola, "¿cuándo?", "Se llama…" o "lo dijo Nintendo".** En el s 4–8, cuando se va el texto del gancho, es donde más gente se va en casi todos los Shorts medidos. El nombre del personaje o del ataque, el año, el lugar, el creador y la fuente, si hacen falta, van después del s 15 y en media frase, sin nombres difíciles de pronunciar. — 2026-12-17 · 19 Shorts comparados. Los 10 que en el s 4–8 (gripe: s 6–10) quitan el objeto caen en promedio **−0.44** y tienen **52 % visto**: Tetris creador −0.60, Zelda Ocarina −0.47, Zelda nombre −0.46, Zelda Kioto −0.44, Mario 3 Parte 1 −0.43, ballena −0.42, Bowser −0.42, Mario cuaderno −0.40, Doom traición −0.39, Minecraft gripe −0.37. Los 9 que siguen con el objeto caen **−0.26** y tienen **74 % visto** (67 % sin Space Invaders): Pac-Man 256 −0.14, Mario reloj −0.15, Space Invaders −0.22, Mario 64 −0.22, Mario 3 −0.25, Mario ladrillos −0.28, Mario 3 Parte 2 −0.34, **Pikachu −0.34 (nuevo; la silueta crece y le caen rayos; 65 % visto)** y **Yoshi −0.44 (nuevo y primera excepción: la silla sigue ahí, pero el dinosaurio está quieto 2 s mientras la voz dice "no es un rumor, lo dijo Nintendo en una entrevista"; la grúa llega hasta el s 6; 56 % visto)**. Lo de "que le pase algo nuevo" se apoya en pocos casos: se sigue midiendo. Va en la misma dirección que la "Prueba de gancho y duración" de Dany; no la cambia.
8. **Entre las franquicias famosas, Minecraft más seguido y Zelda solo de vez en cuando** (Minecraft 1 por semana si hay un buen secreto; Zelda máximo 1 cada 2 semanas, y solo si el secreto se ve en el juego y el título no es de dónde nació algo). Si el guion de la cola ya es de Zelda, se usa igual; la regla es para elegir temas nuevos. — 2026-12-17 (sin videos nuevos con 48 h; la serie de Minecraft de hoy la pone a prueba el 19 dic) · Minecraft (con Creeper): 6 Shorts, **2.00 subs vs 0.84 del resto** y 48 % se queda; sin contar Creeper, que trajo 6, quedan 5 con 1.20 (+43 %). Zelda: 4 Shorts (nombre, ninjas, Ocarina, Kioto), **0 subs entre los cuatro**, **34 % se queda vs 45 %** y 51 % visto vs 61 %. Son pocos videos: se revisa cada vez que salga uno nuevo.

**Pruebas en curso (todavía no son reglas):**
- *Títulos con cifra* (pedida por Dany el 5 dic): 9 con 48 h+ vs 71 sin cifra: 1,165 vs 1,192 vistas (−2 %), 59 % vs 60 % visto, 0.78 vs 0.94 subs (−17 %), 47 % vs 44 % se queda. **Sin diferencia clara** (ni 30 % en vistas o subs ni 10 puntos). Ni se buscan ni se evitan.
- *Ritmo* (medidor): 32 que PASAN 61.7 % visto vs 31 que NO PASAN 56.7 % (5 puntos). Con el mismo motor (desde el 29 nov): 21 que PASAN 60.8 % vs 13 que NO PASAN 56.0 % (4.8 puntos). 15 cambios o más: 68 % vs 57 %, pero casi todo es por Space Invaders (128 %): sin él, 62 % vs 57 %. **No llega a 10: no es regla.** En suscriptores no ayuda (mismo motor: 0.67 por Short los que PASAN vs 1.31 los que NO), pero los que no pasan son todos del 29 nov–5 dic, cuando el canal entero ganaba más: no se puede separar el ritmo de la fecha. Pasar el medidor sigue obligatorio (checklist); no hace falta subir de 15–20 cambios.
- *Series de 2 partes* (pedida por Dany el 12 dic): 2 partes con 48 h (Mario 3): 0.43 subs por cada 1,000 vistas (1 sub) vs 0.56 de los 19 sueltos del 6–15 dic; 63 % visto vs 61 %; 1,212 vistas vs 1,248. La Parte 2 no supera a la Parte 1 (1,162 vs 1,262 vistas; 58 % vs 67 % visto; 1 sub vs 0). **Con 1 suscriptor no se puede concluir nada:** faltan 2 partes, la serie de Minecraft (17 dic), que cuenta el 19 dic.
- *Duración corta* (prueba de Dany, días pares, hasta el 26 dic): 3 Shorts con 48 h (Minecraft gripe y las 2 partes de Mario 3): 64 % visto, 48 % se queda y 1.00 subs vs 60 %, 44 % y 0.92 del resto. Sin diferencia clara; Mario canción (**1,897 vistas en ~31 h**) y Sonic Santa cuentan el 18 dic y completan los 4.
- *"Y no es un rumor / no es un error" en el s 3:* 5 Shorts (Mario ladrillos, Zelda Kioto, Mario 3 Parte 1, Yoshi, Pikachu): 58 % visto vs 60 % del resto, caída −0.39 vs −0.35 de los otros 14 medidos. **Sin diferencia: ni daña ni ayuda.** Deja de perseguirse; solo que no ocupe el lugar de algo que se ve (regla 7).
- *Shorts que responden comentarios* (sábados desde el 19 dic): se comparan cuando haya 3.
- Duración y hora: 30–40 s 60 % visto · más de 40 s 61 % (9); antes de las 14:00 1,251 vistas y 62 % visto vs tarde/noche 1,134 y 58 % (38 y 42 Shorts): sin diferencia clara.
- *Cerrada el 9 dic:* títulos con "tú/te" (no es efecto del título; no se vuelve a medir).

### Calidad: corregir en los próximos Shorts

Sale de mirar los cuadros y medir los videos (detalle en `shorts/CALIDAD.md`). Máximo 6.

**Ya corregido, mantenlo:** subtítulos de 3–6 palabras, grandes, sobre caja oscura; el nombre de la franquicia en el texto del gancho; bucle con la imagen del inicio; medidor en PASA (los 25 últimos); cada número en pantalla igual al de la voz; volumen parejo (−16.6 dB de media, pico −1.4 dB); chip "PARTE N/2" visible en toda la serie; sin golpes de luz; letreros que suman otro dato; frases de 14 palabras como máximo (los dos de hoy, 13 la más larga). **Ejemplos a copiar:** Pikachu (el rayo rompe la vitrina y la silueta crece), Mario canción (el mismo control gigante del s 0 al s 7) y **Minecraft Parte 2 (el bucle: vuelve el cerdo del gancho, pero ahora la etiqueta "?????" ya trae el nombre)**.

1. **En el s 3–8 el objeto del gancho sigue en pantalla, del mismo tamaño y bien iluminado, y hace algo nuevo desde el s 3–4 (regla 7).** — 2026-12-17 · Yoshi s 4–6: el mismo dinosaurio quieto con "NO ES RUMOR" y "LO DIJO NINTENDO"; la grúa entra hasta el s 6 (−0.44). Bien hecho: Pikachu s 5–7 (crece y le caen rayos, −0.34), Minecraft Parte 1 (lupa y cubos que se encienden).
2. **Un cambio grande antes del s 2.5: otro fondo, el objeto que se rompe, crece o se voltea.** Un rebote o un lápiz que dibuja un círculo no alcanza. — 2026-12-17 · En los dos Minecraft el medidor no ve ningún cambio grande hasta el s 4.5–4.6, y ese es el hueco más largo de cada Short; en la Parte 2 el cerdo solo se balancea del s 0 al s 3.5. Ejemplo bueno: Pikachu (hueco máximo 2.3 s en todo el video).
3. **El cuadro 0 enseña al personaje Y el objeto del que habla la primera frase, completos y grandes; una X o un sello va al lado, nunca encima.** — 2026-12-16 · Sonic Santa (un gorro; los zapatos salen hasta el s ~14) y Yoshi (la X cubre la silla). Los dos Minecraft del 17 dic lo hacen bien: cubos con el nombre y cerdo de cabeza con etiqueta.
4. **La caja del subtítulo no tapa la parte de arriba del dibujo: deja el punto más alto debajo de la caja, también mientras entra, gira o hace zoom.** Es el problema más repetido (7 de los últimos 8 Shorts). — 2026-12-17 · Minecraft Parte 1 s 17 (borde de la copa); Parte 2 s 12 (cordón de la etiqueta), s 20 (zapatos del programador) y s 24.5 (su cabeza, mientras gira). Antes, Sonic s 5, 15 y 20; Mario canción s 20 y 22.
5. **Nada pasa del 85 % del ancho (ni letrero, ni subtítulo, ni dibujo), las palabras no se pegan y el nombre del juego no se parte en dos subtítulos.** — 2026-12-17 · Minecraft Parte 1 s 4–5 y 12.5: los cubos llegan a un 2–3 % de la orilla; s 10 "la E cambiaron de lugar." y Parte 2 s 25 "que en el juego también." ocupan ~90 %; Parte 2 s 26.5 se lee "Por esoMinecraft" (la palabra resaltada crece y se come el espacio). Antes, Mario canción "Super Mario Land / 2".
6. **El giro llena la pantalla con un dibujo, no con un "?" sobre fondo liso.** — 2026-12-16 · Sonic Santa s 17.5–20 y Yoshi s ~17.5. Bien hecho el 17 dic: Minecraft Parte 2 s 17.5 (la etiqueta gigante que se voltea).

## Aprendizajes diarios de outliers

Solo reglas respaldadas por 3 outliers o más (ver `shorts/cola/OUTLIERS.md`). Máximo 12.

1. **Título como afirmación directa, nunca pregunta.** Los 3 outliers registrados son afirmaciones ("The Best Game From Every Studio", "Games With the Most Swearing", "An indie horror 'modern classic' with 12 Steam reviews"); los títulos en pregunta del mismo canal ("Should You Play…?") quedaron muy abajo de la mediana. Nota 2026-11-29: 9 de 17 outliers nuevos usan pregunta o "?!" en el título; dentro de la regla del canal, el contraste se logra con la afirmación (regla 2), no con signos de pregunta. Nota 2026-12-11: 4 de 8 outliers nuevos usan "¿por qué…?" / "why" (PixelCuantico ×2, Hecho A Propósito, LOLIK); la regla del canal sigue (afirmación), y lo que se copia de ellos es la explicación paso a paso (regla 10). — Actualizada 2026-12-11 · 3 outliers.
2. **Una palabra extrema o una contradicción en el título** (lo mejor / lo más / "clásico" con solo 12 reseñas): es lo que tienen en común los 3 outliers. En español: "nunca", "solo", "más que", o dos cosas que no deberían ir juntas ("PlayStation" + "Nintendo"). Reforzada con "vs", "Same/Different", "Does What X Don't", "overrated and here's why" (5 outliers del 29 nov). 14 dic: "Este Pokémon NUNCA debió existir" (~4.3×) y "Free Fire tuvo el TRIPLE de jugadores que Fortnite" (~21×, dos juegos famosos + cifra). — Actualizada 2026-12-14 · 10 outliers.
3. **Duración 30-40 s con un solo dato.** Los 3 primeros outliers duran 0:50–0:51 y los de 0:15 de esos canales quedaron abajo; en la tanda del 29 nov, 12 de 17 duran 40 s o menos. Dentro de la regla del canal (20-40 s), apunta a 30-40 s sin relleno. 30 nov: 10 de 13 duran 40 s o menos. 2 dic: 5 de 6. 9 dic: 8 de 12 duran 60 s o menos (5 entre 33 y 49 s). 10 dic: 9 de 12 duran 60 s o menos (5 de 35 s o menos). 16 dic: 9 de 11 duran 60 s o menos (4 de 33 s o menos). 17 dic: 13 de 16 (10 de 33 s o menos). — Actualizada 2026-12-17 · 69 outliers.
4. **El juego famoso en las primeras palabras, y mejor si está de moda esa semana.** 11 de 17 outliers del 29 nov abren con GTA 6 u Ocarina of Time justo en su semana de lanzamiento. Si un juego famoso está en las noticias, elige un secreto de ese juego (sin repetir truco). 30 nov: 12 de 13 abren con GTA 6. 2 dic: 5 de 6 nombran un juego o consola famosos en el título (GTA 6, Fortnite, GameCube). 9 dic: 11 de 12 (GTA 6 en 4; también Pokémon, Minecraft, PS2). 10 dic: 12 de 12; 6 son del remake de Ocarina of Time o de GTA 6. 12 dic: 13 de 13; GTA 6 en 7. 13 dic: 3 de 4 (GTA 6 en 3). 14 dic: 7 de 7 (GTA 6 en 2; también Far Cry, Fortnite/Free Fire, Pokémon, Doom, Mario 64). 15 dic: 1 de 2 (GTA 5 vs GTA 6). 16 dic: 10 de 11 (GTA 6 en 8; también Elden Ring y Nintendo). 17 dic: 14 de 16 (Mario en 6, Creeper en 3, GTA en 3). — Actualizada 2026-12-17 · 99 outliers.
5. **Promete un detalle escondido sin decir cuál en el título** ("tiene explicación", "ESTO", "el detalle que…"): 10 de 17 outliers del 29 nov. La respuesta va después del segundo 20, como pide la guía. 30 nov: 8 de 13 ("nos la coló", "este detalle", "this word"). 2 dic: 4 de 6 con frase cortada o puntos suspensivos ("When her brother got a GameCube..."); en el canal, la frase va completa y el misterio lo da lo que no se dice. 15 dic: 2 de 2 ("detalles ocultos", "hidden detail is wild"). 16 dic: 4 de 11 ("The WEIRDEST Easter Egg", "El secreto oscuro de Lucía"). — Actualizada 2026-12-16 · 28 outliers.
6. **En español, una palabra clave en MAYÚSCULAS y una emoji al final** (DETALLE, TRUCO, PASA): 8 de 8 outliers en español del 29 nov; ninguno en inglés. Respeta el límite de la guía: una sola palabra en mayúsculas. 30 nov: solo 4 de 8 en español (Hobby Consolas y 3DJuegos LATAM tuvieron outliers sin mayúsculas ni emoji): ayuda, pero no es obligatoria. — Actualizada 2026-11-30 · 12 outliers.
7. **Una referencia a algo o alguien famoso fuera del juego** (un futbolista, otra consola, un actor, el tráiler) suma un segundo nombre conocido al título: "La REFERENCIA a LEO MESSI en GTA 6", "La parodia de la PS5 en GTA VI", "el COCHE de PAUL WALKER", "ROCKSTAR nos la COLÓ con el TRÁILER", "¡EL GATO CON BOTAS EN FORTNITE!". Úsalo solo si es dato verificado y sin dibujar a la persona ni la marca. — Actualizada 2026-12-02 · 5 outliers.

8. **Nombra lo escondido con una palabra en el título: "secreto", "en secreto", "esconde" o "cuando no miras"** ("El secreto detrás de tus juegos favoritos 🤫✨", "Estos POKÉMON esconden SECRETOS…", "What Villagers Do When You're Not Watching"). Va junto con la regla 5: dice que hay algo escondido, no qué es. Respeta el límite de una palabra en mayúsculas. 10 dic: 8 de 12 ("El Secreto de Mario en Los Simpsons", "El nivel SECRETO de PvZ", "Details You Missed"). 12 dic: 9 de 13 ("El baile secreto…", "Túnel Secreto", "SECRET Cutscenes", "Secret Loot Spot"). 13 dic: 3 de 4 ("truco secreto", "El secreto mejor guardado", "Driving Secrets"). 14 dic: 5 de 7 ("el DETALLE OCULTO", "El ARSENAL PERDIDO", "Map Secrets You Missed", "Mario 64 Secrets You Probably Missed", "Secret Bulletproof Cars"). 15 dic: 2 de 2 con "detalle oculto"; en cambio, ninguna de más de 10 listas "X secretos que NO sabías" llegó a 3×: un solo secreto rinde más que una lista. 16 dic: 5 de 11 ("a Cloud Hiding a Whole World", "adentro había un secreto"); otras 7 listas de Minecraft, ninguna llegó a 3×. 17 dic: 6 de 16 ("La zona warp secreta", "Secret Cutscene", "Illegal Secret"). — Actualizada 2026-12-17 · 47 outliers.

9. **Si se puede, que el secreto sea algo que el jugador puede probar él mismo** (un código, un botón al prender la consola, volver a un lugar del juego): "Donkey Kong Country: ¿Qué pasa si escribes BARRAL?", "El GameCube tenía 3 sonidos de arranque (2 eran secretos)" (con Z apretado), "GTA 6 Most Insane Detail You Missed" (regresar por la pistola). Dilo con datos verificados y sin regalar el truco en el título; sigue siendo un solo dato por Short. 12 dic: 8 de 13 ("Si vas a esta cabaña…", "¿Qué pasa si agregas la C…?", "Nunca toques esta roca", "If You Fail the Prologue"). 13 dic: 2 de 4 ("Cómo conseguir GRATIS el coche…", "Driving Secrets"). 17 dic: 7 de 16 (zona warp, 1-Up del 1-2, rey disfrazado de Mario 3, no romper leyes en GTA 6). — Actualizada 2026-12-17 · 20 outliers.

10. **Explica cómo funciona lo que el jugador ve u oye, paso a paso, y pon las fuentes en la descripción** ("programamos un salto desde cero", "cada pieza arregla algo"): PixelCuantico salto (~12×) y Geometry Dash (~7×), Hecho A Propósito fortalezas (~10×) y Quantum Beta (~4×) arman el mecanismo pieza por pieza y cierran la descripción con "Fuentes:" y una pregunta. En el canal: un solo dato, cada paso es una toma nueva, y la descripción puede llevar una línea "Fuente: …" (sin regalar el giro). 12 dic: 5 de 13 traen fuentes o "recibos" en la descripción (Flamenco Forense, Onaga Sonic, El Curioso roca, TheWastedFacts, El Bug Curioso). — Actualizada 2026-12-12 · 9 outliers.

11. **Un personaje famosísimo + la forma rara con la que nació** ("El Creeper es un CERDO que salió mal", "El Creeper nació por un ERROR", "El Creeper de Minecraft nació de un ERROR"): di en qué se parecía o qué salió mal, en 8 palabras o menos, y guarda el cómo. Se copia la estructura con otro personaje (el Creeper ya lo tuvimos el 8 nov). Ojo: en este canal "error que se volvió genial" da vistas pero pocos suscriptores (regla 4 de mis propios videos); mejor contarlo como "iba a ser otra cosa". — Agregada 2026-12-17 · 3 outliers.

## Estilo de ilustración

Lo mantiene el director de arte automático (detalle y evidencia en `shorts/ESTILO-ILUSTRACION.md`). Máximo 8 reglas. Todo dibujo es original y genérico: nada de personajes, logos ni diseños reconocibles.

1. **Un objeto protagonista grande por escena: 40-80 % del ancho de la pantalla**, o un patrón que la cruce de borde a borde. Nunca íconos chicos flotando en el centro. — 2026-12-05 · Space Invaders (128 %, 55 marcianos de borde a borde) y Donkey Kong (74 %, vigas a todo el ancho) vs Zelda nombre (35 %) y Tetris creador (43 %), con objetos de ~20 % del ancho.
2. **Como máximo 3 elementos por escena** (protagonista + 1-2 de apoyo) y una sola idea que se entienda sin sonido. **Glitch, el compañero de la mascota (desde el 13 dic, elegido por Dany):** sale **1-2 veces por Short, en el giro ("pero...") o en la revelación**, nunca en el gancho del cuadro 0: `glitch(F, 870, 1330, tam=200, gesto="duda"|"sorpresa"|"feliz", t=t, lt=lt - t_inicio, texto="¿En serio?", k=back((lt - t_inicio) / 0.35))` (máx. 3 palabras en `texto`). Va arriba-derecha de la zona libre (x 820-900, y_suelo 1250-1350, sobre el suelo), sin tapar el texto de pantalla, los subtítulos, el protagonista ni la zona de la mascota (x 60–310, y 1300–1660); la mascota robot sigue contando el dato. "sorpresa" lo rompe en píxeles y se vuelve a armar: úsalo en el dato más raro. **Tiempo en pantalla (Dany, 15 dic; no quitar): cada aparición de Glitch dura mínimo 3.5 s** (entra con salto o armándose en píxeles en 0.4 s, hace su gesto completo, cambia a un segundo gesto y sale) y sale **2 veces por Short**; `tam=260-300` (más chico no se aprecia). Nunca lo metas y lo quites en menos de 3 s. **Desde el 15 dic (noche) el motor hace solo la entrada, el segundo gesto (o `gesto2="feliz"`) y la salida:** tú solo haz que su `lt` empiece al menos 3.5 s antes de que acabe la escena; si le quedan menos de 1.5 s no sale, y el render lo avisa. **Letreros (`chip`) y subtítulos:** el motor ya no dibuja un letrero que repita la voz y lista los repetidos al final del render ("AVISO"): cámbialos por OTRO dato (número, año, etiqueta) y renderiza otra vez. Los subtítulos los pone el motor (84 px, palabra clave en amarillo): no escribas `subs_grandes`; solo pon `SUB_Y = 640` y `motor.SUBS["claves"] = ["palabra"]` si quieres elegir la clave. — 2026-12-05 · Space Invaders y Fantasmas de Pac-Man (84 %): una idea por cuadro; 13 dic · `shorts/ilustracion/2026-12-13/` (Glitch en Mario ladrillos).
3. **Fondo con profundidad, nunca un color plano vacío:** cuadrícula en perspectiva, capas lejos/cerca, niebla o luz detrás del protagonista. Desde el 12 dic el motor pone solo un **suelo en perspectiva** en la parte de abajo libre (y > 1150), también en fondos de color, con el borde en el tono del fondo: **para aprovecharlo, apoya el protagonista con su base entre y 1150 y 1400** (que se pare sobre el suelo) y no llenes la parte de abajo con burbujas grandes ni decoración; arriba siguen los puntitos en zonas oscuras. **Desde el 15 dic, cada escena en un lugar distinto con una sola línea al principio:** `escenario(F, t, "bosque"|"tormenta"|"cueva"|"circuito"|"desierto"|"ciudad"|"oficina"|"espacio"|"submarino"|"castillo"|"arcade", x=0, piso=1330)` (capas con paralaje; `x=300*lt` si alguien camina; trae su suelo; protagonista con y_suelo = piso + 40 a 80; `circuito` = por dentro del cartucho o la consola, `oficina` = el equipo que hizo el juego; desde el 17 dic: `espacio` = planetas y suelo de luna, `submarino` = algas y peces, `castillo` = salón con antorchas, `arcade` = sala de maquinitas, para historias de los 80 y salas de juego). Usa 3-4 lugares distintos por Short y deja la cuadrícula neón para 1-2 escenas como mucho (`shorts/ilustracion/2026-12-15/muestrario.jpg`). No te apoyes en eso para la idea de la escena; dibuja tú el "lugar" del dato (dentro del cartucho, del chip, del mapa) cuando lo haya. — 2026-12-05/07 · Donkey Kong (74 %) con cuadrícula en perspectiva vs Zelda (35 %), Tetris creador (43 %) y Sims (44 %) con fondo plano y medio vacío; Pac-Man 256 (82 %) tenía ~40 % del cuadro vacío; 12 dic · Pokémon ballena tenía vacía la mitad de abajo en casi todas las escenas (`shorts/ilustracion/2026-12-12/antes-despues-resumen.jpg`).
4. **La técnica de dibujo sigue la época del juego (regla de Dany, 12 dic; no quitar).** Juego retro (arcade, Atari, NES, Game Boy, SNES, 8/16 bits): todo el dibujo de la escena en **pixel art** (bloques visibles, paleta corta de 4-16 colores, bordes de 1 píxel, sin degradados suaves, animación a saltos de 2-4 cuadros); **pon `motor.RETRO["on"] = True` justo después de `from motor import *`** (desde el 13 dic: toda la escena sale en píxeles de 8 px con colores reducidos, contorno de 1 píxel y animación a 12 dibujos por segundo; textos, chips, subtítulos, Glitch y la mascota siguen nítidos) y dibuja las figuras grandes (personas `tam` ≥ 400, objetos ≥ 300), porque en píxeles lo chico se vuelve mancha; `pixel=12` en `animal()` sigue sirviendo para un solo animal en una escena moderna. Desde el 15 dic todo lo de la escena sale con contorno limpio de 1 píxel y `criatura()` y `animal()` también son sprites: a lo que dibujes a mano ponle contorno oscuro de 9-12 px (más delgado se corta). Juego moderno (3D, 2000 en adelante): el estilo normal del canal (volumen, brillo, degradados). **Solo píxeles si el juego del que habla el Short es retro (Dany, 15 dic; no quitar):** retro = arcade, Atari, NES, SNES, Game Boy/Color, Master System, Genesis (8 y 16 bits). Nintendo 64, PlayStation 1 y todo lo posterior, y los juegos modernos de una saga vieja (Pokémon Go, Mario Odyssey, Zelda Breath of the Wild), van en estilo normal. Si el Short no es de un juego (historia, tecnología), estilo normal. Anota en la nota del Short "Técnica: píxeles (juego retro: …)" o "Técnica: normal". **La técnica imita cómo se ve la ÉPOCA del juego (Dany, 15 dic; no quitar):** 8 y 16 bits → píxeles (arriba); **Nintendo 64 / PlayStation 1 / Saturn (1995-2001) → "polígonos": figuras armadas con pocas caras planas (low-poly), cada cara de un color liso con sombreado plano, texturas borrosas y pocas, un poco de niebla al fondo, y animación algo rígida a 20 dibujos por segundo** (**ya existe desde el 15 dic:** pon `motor.POLIGONOS["on"] = True` justo después de `from motor import *`, usa `escenario()` en TODAS las escenas —si no, sale la cuadrícula neón— y figuras del motor grandes, `tam` ≥ 450; nunca junto con `RETRO`; `shorts/ilustracion/2026-12-15-noche/poligonos-lugares.jpg`); PS2/GameCube/Xbox en adelante y juegos modernos → estilo normal del canal; un juego con estilo propio muy marcado (cel-shading, papel, plastilina, acuarela) → imita esa técnica de dibujo. Se copia la técnica de la época, nunca los diseños, personajes, escenarios ni logos del juego. Anota "Técnica: polígonos (N64: …)" en la nota. Los textos, subtítulos y la mascota no cambian. Anota en las notas del Short qué técnica usaste. **Personajes en pixel art = sprites de juego de verdad (regla de Dany, 14 dic; no quitar):** cada personaje animado en píxeles debe verse como un sprite de un juego real y no como un dibujo amateur: colores planos y FIJOS (el mismo píxel no cambia de color de un cuadro a otro), contorno oscuro de 1 píxel alrededor de la silueta, cara con rasgos de 1-2 píxeles bien legibles, se mueve por píxeles enteros y se anima por cuadros (ciclo de caminar de 4 cuadros, a 8 dibujos por segundo), sin "respirar" ni deformarse en continuo. Desde el 14 dic `persona()` lo hace sola en las escenas con `motor.RETRO["on"] = True` y el motor apaga ahí la cámara viva (desde el 15 dic da solo un acercamiento de golpe del 5 % a media escena: deja los textos entre x 60 y 1020); por eso **en escenas RETRO no hagas zooms lentos y continuos sobre el personaje** (usa cortes o zooms de golpe), no lo escales ni lo aplastes poco a poco desde el guion (usa el `gesto`), no lo dibujes a mano ni con un mapa de bloques propio, y dale `tam` ≥ 380 para que la cara se lea. (`shorts/ilustracion/2026-12-14/sprite-antes-despues.jpg`)
   **Fondo oscuro + 2 colores de acento puros y saturados** (cian, amarillo, magenta, rojo, verde vivo). Evita crema, dorado sucio, café o verde oscuro como color principal, y que la figura tenga el mismo tono que el fondo. — 2026-12-05 · Space Invaders y Donkey Kong vs Zelda (crema y dorado apagados) y Doom traición (43 %, café sobre café).
5. **Una sola luz, arriba a la izquierda, y figuras que contrasten con su fondo:** dibuja cada objeto con degradado de claro (arriba-izquierda) a oscuro (abajo-derecha) y un brillo en el borde de arriba; si añades sombras propias, que caigan abajo a la derecha. Desde el 8 dic el motor pone solo la sombra proyectada y la luz de contorno a toda figura que sea **claramente más clara que lo que tiene alrededor** (cubos, carteles, letras de pizarrón, criaturas): por eso dibuja los protagonistas en colores claros/vivos sobre fondo más oscuro, y no en un tono parecido al fondo (así no reciben volumen). — 2026-12-05/08 · guías de ilustración (ESTILO-ILUSTRACION.md); prueba de Mario clases: cubo, hongo, bloques y letras del pizarrón ganan volumen; en Doom traición (café sobre café, 43 %) casi nada destacaba.
6. **Movimiento en todo momento, con física creíble:** el protagonista entra con rebote (`back()`), respira o se mueve un poco (zoom lento, giro o vaivén), y algo cambia cada 2-4 s. Nunca un cuadro quieto. Cuando algo cae, choca o pesa, usa las físicas del motor en vez de mover en línea recta: `dy, ax, ay = cae(lt, t0, alto)` (cae con gravedad, rebota, se aplasta: y = y_suelo − dy y escala ax, ay desde su base), `hunde(lt, t0, prof)` (báscula/suelo que se hunde con el golpe), `resorte(lt, t0)` (tambalea y se calma), `flota(t)` (vaivén en agua o aire). (12 dic · `shorts/ilustracion/2026-12-12/fisica-antes-despues.jpg`). **Desde el 14 dic:** los objetos del motor ya entran solos con rebote mientras `k` sube (pásales `k=entra(lt, t0)`); para lo que dibujes a mano usa `with aparece(F, lt, x, y, t0=…, modo="rebote"|"cae"|"gira"|"desliza"):` y dibuja adentro. **En el giro o la revelación (después del s 20) usa la cámara que revela:** `with camara(F, lt, desde=2.4, hasta=1.0, centro=(x_del_objeto, y_del_objeto), t0=…, dur=1.3):` y dibuja la escena completa adentro (empieza pegada al objeto y se abre para mostrar dónde estaba); al revés (`desde=1.0, hasta=2.2`) para acercarte a un detalle. (`shorts/ilustracion/2026-12-14/camara-entradas-prueba.jpg`) **Para "lo borraron / lo quitaron" (15 dic):** `with desarma(F, lt, t0=…, caja=(x0, y0, x1, y1)):` y dibuja adentro: se rompe en bloques que caen (`al_reves=True` = se arma). **Personaje dentro o encima de algo (15 dic):** `dentro(F, lambda f, x, y, tam: persona(f, "plomero", x, y, tam=tam, t=t, lt=lt, gesto="saluda"), "bota"|"barril"|"caja"|"carrito"|"tubo", x, y_suelo, tam=380-460, t=t, lt=lt, salto=lt)`; con `animal()` o `criatura()` usa `tam * 0.6` a `0.8` y `hundido=0.2`; `hundido=0` = de pie encima. Nunca encimes tú una persona sobre un objeto (`bota-dentro-antes-despues.jpg`). **Poner algo de cabeza (17 dic):** `with de_cabeza(F, lt, x, y_suelo, alto, t0=0.6, dur=0.5):` y adentro la figura en ese mismo (x, y_suelo), con `alto` ≈ su `tam`: da la vuelta en el aire, cae de cabeza, se aplasta y patalea; `lt=None` = ya está de cabeza desde el cuadro 0. No la voltees tú con escala negativa. **Sonidos:** el motor ya pone solo "pop" (entradas con `k`), "ding" (revelación después del s 20) y "glitch"; en `sfx()` pon solo los especiales. **Sonidos nuevos para `sfx()`:** `("trueno", t, 0.34)`, `("rompe", t, 0.3)`, `("magia", t, 0.2)`, `("tecla", t, 0.2)`, `("salto", t, 0.12)`. — 2026-12-05 · regla 7 de la guía; los peores (Zelda, Tetris creador) tienen objetos quietos casi toda la escena.
7. **Parecido en el CONCEPTO, nunca en el personaje (regla de Dany, 12 dic; no quitar).** Si el Short habla de un personaje, dibuja el arquetipo genérico en que se basa: plomero, caballero, explorador, soldado, ninja, científico, princesa, robot, fantasma, dragón, o el animal real (ver abajo). Así la escena se entiende sin copiar a nadie. Antes de dibujarlo, cambia al menos estas cosas respecto al personaje: **colores** (nunca su combinación; p. ej. plomero sin gorra roja + overol azul + camisa roja), **marcas** (ninguna letra, emblema ni logo en ropa o gorra), **rasgos firma** (bigote, peinado, orejas, cola, armas o accesorios que lo identifican) y **silueta** (otra forma de cuerpo y de cabeza). Lleva el oficio con objetos genéricos (caja de herramientas, llave inglesa, espada sencilla, mapa, lupa) y el estilo del canal. **Desde el 13 dic, nunca dibujes una persona a mano: usa** `persona(F, oficio, x, y_suelo, tam=420-620, cara="feliz", gesto="quieto", t=t, lt=lt, k=back(lt/0.35))` con `oficio` = `plomero caballero explorador soldado ninja cientifico piloto cocinero director rey vikingo civil zombi programador` (los 2 últimos, 17 dic: zombi de piel lila con vendas y ropa rota, `gesto="zombi"` = brazos al frente; programador con sudadera y audífonos, `gesto="teclea"`; cada uno con su ropa, sombrero y objeto genéricos), `gesto` = `quieto saluda apunta sorpresa piensa festeja sostiene` (cámbialo en el giro), `cara` = las 9 de criatura, `col=` para cambiar el color de la ropa, `piel="clara"|"media"|"morena"|"oscura"`, `camina=1` para que dé pasos. Para "gente" en general usa `civil` en 3 colores distintos (`col=hx("FF7A5C")`, …). Si el guion define su propia función `persona`, la suya manda: guarda la del motor antes (`_persona_motor = persona`). Si después de cambiar eso todavía "se ve como él", cámbialo más o usa solo objetos del oficio. **Criaturas basadas en un animal (Pokémon y similares; Dany, 15 dic; no quitar):** dibuja SIEMPRE el animal real con `animal(F, x, y, tipo=…)` en sus **colores naturales** (ratón gris o café, zorro naranja, tortuga verde, pájaro, lagartija…), nunca una `criatura()` genérica de otro color ni una silueta que no se entienda. El "poder" va aparte, como efecto (chispas, fuego, hojas alrededor), nunca pintado en el animal: `poder(F, x, y_centro, "chispas"|"fuego"|"agua"|"hojas", t, r=0.7*tam, capa="atras")` antes del animal y otra vez con `capa="frente"` después. Lo que NO se pone: el color y los rasgos firma del personaje (p. ej. para Pikachu: nada de amarillo, mejillas rojas, orejas con punta negra ni cola de rayo; sí un ratón gris rodeado de chispas). Si `animal()` no tiene ese tipo, usa el más cercano y anótalo en las notas para que la tarea del dibujo lo agregue. El nombre del juego va en el título y el texto de pantalla, no en el dibujo.
   **Si el tema habla de un animal (o de un personaje inspirado en un animal), dibuja el ANIMAL REAL con `animal(...)` del motor, nunca una criatura genérica ni el diseño del personaje del juego:** `animal(F, x, y_suelo, "ballena"|"pez"|"tortuga"|"pajaro"|"gato"|"perro"|"rana"|"serpiente"|"dragon"|"abeja"|"raton"|"ardilla"|"zorro"|"lagartija"|"murcielago"|"buho"|"cerdo"|"oveja"|"erizo"|"vaca"|"gallina"|"lobo"|"arana"|"calamar"|"conejo" (los 6 últimos, 17 dic; todos son el animal real, nunca uno de juego), tam=700-900 (ballena) / 400-560, cara="feliz", t=t, k=back(lt/0.4), chorro=0-1, voltea=False, pixel=0, camina=0)`; `camina=1` mueve las patas (con `escenario(x=300*lt)`; cerdo, oveja, vaca, gallina, lobo, araña, conejo); `tam` es el largo total, con cola. **Juego retro (8/16 bits, arcade, Game Boy, NES…): `pixel=12`** (el animal sale en píxeles); juego moderno: `pixel=0` y colores del mundo de ese juego en `col=` y el fondo, para que se sienta de ese juego sin copiar personajes. Nunca lo hagas parecido al personaje (ni sus colores, ni sus marcas, ni su silueta): solo el animal real con el diseño del canal (12 dic · Pokémon ballena: la gota con cola no se entendía como ballena; `shorts/ilustracion/2026-12-12/animal-antes-despues-resumen.jpg`). **Para criaturas inventadas que no son un animal real, usa `criatura(...)` del motor, nunca a mano:** `criatura(F, x, y_suelo, tam=440, col="coral", forma="bola", cara="feliz", t=t)`. Grande (`tam` 380-520 si es la protagonista; 240-300 si van 3 en fila), con la cara de la emoción del momento y cambiándola en el giro (`feliz` → `concentrado` → `confundido`/`sorpresa`/`triste`/`mareado`); entrada con `k=back(lt/0.4)`, `salto=` para brincar, `aura=` para brillar. Formas `bola`, `gota`, `frijol`, `nube`; extras `orejas=True` (redondas) o `cuernos=True`; colores `coral turquesa violeta cielo lima rosa naranja menta`. **Desde el 15 dic tiene brazos, piernas y gestos:** `gesto="saluda"|"apunta"|"sorpresa"|"miedo"|"festeja"|"piensa"|"enojo"|"esfuerzo"|"triste"` con `lt=lt` (si no lo pones, sale el de su cara), `camina=1`, `cola=True`, `manchas=True`, `colmillos=True`, `accesorio="corona"|"lentes"|"audifonos"`, y `silueta=True` para "el que nunca viste" (sombra negra con ojos que brillan); los brazos ocupan ~30 % más de ancho que `tam`. Ya trae contorno, volumen, brillo, sombra, parpadeo, respiración y ojos que miran. Siguen prohibidas las criaturas que recuerden a un personaje real (orejas largas en punta, cola de rayo, rayas o combinaciones de color de un personaje conocido). **Lo mismo con los objetos de siempre (desde el 11 dic): nunca dibujes a mano un cartucho, una consola, una moneda, un cofre o un trofeo; usa** `cartucho(F, x, y_suelo, tam=380-600, col="cielo", t=t, icono="estrella"|"rayo", etiqueta="64", col_etiqueta=…)`, `consola(F, x, y_suelo, tam=560-760, col="plata", t=t, mandos=0-4)`, `moneda(F, x, y_centro, r=100-240, t=t, giro=1 o 0, simbolo="estrella"|"1")`, `cofre(F, x, y_suelo, tam=420-600, t=t, abre=0→1)` y `trofeo(F, x, y_suelo, tam=300-460, t=t)`, todos con `k=back(lt/0.4)` para entrar. Ya traen contorno, volumen, brillo que pasa, sombra en el suelo y algo de movimiento (flota, gira, parpadea la luz). Colores: los de criatura + `oro plata rojo madera gris negro blanco`. También (13 dic): `reloj_arena(F, x, y_suelo, tam=260-360, t=t, avance=0→1)`, `templo(F, x, y_suelo, tam=360-480, col="rojo", pisos=2-3)` (templo de techos curvos genérico) y `pin(F, x, y_punta, tam=130-200, col="rojo", t=t, cae=lt)` (marcador de mapa que cae con rebote y deja una onda). También (14 dic): `bota(F, x, y_suelo, tam=300-500, col="lima", t=t, salto=lt)` (bota de lluvia genérica; `salto` la hace brincar con aplaste), `pinchos(F, x0, x1, y_suelo, alto=100-140, t=t, doblados=0→1, centro=x)` (fila de pinchos de metal que se doblan donde algo cae) y `planta_dientes(F, x, y_suelo, tam=380-520, col="menta", t=t)` (planta carnívora tipo atrapamoscas que abre y cierra; nunca en un tubo ni roja con manchas). También (15 dic): `arbol(F, x, y_suelo, tam=500-760, tipo="redondo"|"pino"|"palma", t=t)`, `roca(F, x, y_suelo, tam=300-420)`, `carpeta(F, x, y_suelo, tam=440-560, t=t, abre=0→1, texto="ARCHIVO")` (devuelve el punto de donde sale algo), `casilla(F, x, y_suelo, tam=290, col=…, t=t, num=1, brilla=0→1)` (vitrina de evolución: dibújala antes y encima la criatura con `tam` 140-185; tres caben en x 190, 530, 870 con y_suelo ≤ 1250 para no tapar a la mascota), `flecha(F, x, y, tam=80-140, rot=0, t=t)`, `barra(F, x, y, w, h, p=0→1, texto="MEMORIA", t=t, lleno_rojo=True)`, `rayo(F, x0, y0, x1, y1, p=0→1, semilla=int(t*10)%4)` y `balanza(F, x, y_eje, ang)` (devuelve dónde apoyar lo que va en cada plato). Para los Shorts del 16 dic (15 dic, noche): `control(F, x, y_centro, tam=560, t=t, telarana=0→1)`, `nota(F, x, y_centro, tam=300, t=t, doble=False)` (late sola), `portatil(F, x, y_suelo, tam=560, t=t, texto1="GAME", texto2="OVER")`, `partitura(F, x, y_centro, w=860, n=19, p=0→1, firma=0→1, t=t)` (melodía inventada), `cronometro(F, x, y_centro, r=240, seg=0→150, total=150, t=t)`, `gorro_navidad(F, x, y_suelo, tam=620, t=t, nieve=True, sacude=0→1)`, `cubeta(F, x, y_suelo, tam=300, col="rojo"|"blanco", vuelca=0→1, t=t)`, `vinilo(F, x, y_centro, r=300, t=t)` y `bota_moto(F, x, y_suelo, tam=420, t=t, correas=0→1)` (`shorts/ilustracion/2026-12-15-noche/muestrario.jpg`). Para el Short de Minecraft Parte 2 y parecidos (17 dic): `etiqueta(F, x, y_centro, tam=800-900, texto="DINNERBONE", p=0→1, t=t, clave=True, brilla=0→1)` (etiqueta de papel; `p` = letras ya tecleadas, la primera en rojo), `escritorio(F, x, y_suelo, tam=820-880, t=t, quien=lambda f, x, y, s: persona(f, "programador", x, y, tam=s, t=t, gesto="teclea"), volteado=0→1)` (persona sentada frente a la computadora; `volteado` la pone de cabeza) y `chat(F, x, y_centro=960, w=860, h=560, t=t, lt=lt, retrato=lambda f, x, y, s: persona(…), giro=0→1)` (ventana de chat con retrato que gira) (`shorts/ilustracion/2026-12-17/muestrario.jpg`). **Desde el 17 dic el motor encoge solo la toma si la parte de arriba de una figura del motor queda bajo los subtítulos** (nada se separa de nada y los letreros no cambian), pero deja tú el espacio: y_suelo − 1,2 × tam > y de la caja de subtítulos + 40. Lo dibujado a mano y los zooms hechos con `F.cam` NO se corrigen solos. Si necesitas otro objeto (espada, escudo, control portátil), dibújalo a mano pero con el mismo acabado: contorno oscuro del mismo tono, degradado claro arriba-izquierda → oscuro abajo-derecha, un brillo blanco ovalado arriba a la izquierda. — 2026-12-05/11 · Doom traición: lo que mejor se ve son los monstruos con cejas; pruebas del 10 dic (`shorts/ilustracion/2026-12-10/`: criaturas a mano = huevos planos con dos puntos por ojos) y del 11 dic (`shorts/ilustracion/2026-12-11/antes-despues-resumen.jpg`: el cartucho de Mario 64, el de Foco Energía y la consola de PlayStation hechos a mano se veían planos; 8 guiones dibujaban su propio cartucho).
8. **No compenses en el guion lo que ya hace el motor:** color más vivo, viñeta y tramado (5 dic); luces desenfocadas en las orillas y empuje de cámara en cada cambio de escena (6 dic); puntitos en las zonas oscuras vacías (7 dic) y suelo en perspectiva abajo (12 dic); sombra proyectada y luz de contorno en todas las figuras (8 dic). No pongas viñetas, capas oscuras ni partículas propias encima de eso, deja textos y etiquetas importantes dentro de la franja central (x 170-910), y si una escena necesita un fondo totalmente liso (p. ej. un "vacío" a propósito), apágalo: `motor.FONDO_LLENO["on"] = False` (solo el suelo: `motor.SUELO["on"] = False`; también `motor.ACABADO`, `motor.LUCES`, `motor.EMPUJE`, `motor.VOLUMEN`, `motor.VIDA`, `motor.CAMARA`, `motor.SUBS`, `motor.SONIDOS`, `motor.LETREROS`, `motor.GLITCH_VIDA`, `motor.AIRE`). Desde el 14 dic cada escena tiene **cámara viva** (empuje lento de 9 % hacia adentro o afuera, alternando): no le pongas a toda la escena otro zoom lento propio (sí zooms rápidos de golpe o `camara()` en la revelación) y deja los chips y textos de la escena por debajo de y 150, porque el empuje los sube un poco. Desde el 9 dic la mascota reacciona sola a cada gesto (inclina la cabeza en "duda", salta con las manos arriba en "wow"): si usas `usar_gestos(...)`, cambia de gesto en los giros del guion ("pero...", la revelación) para que su reacción caiga ahí, y no la dejes en un mismo gesto toda una escena larga. — 2026-12-05/09 · pruebas antes/después en `shorts/ilustracion/2026-12-05/` a `2026-12-09/`.

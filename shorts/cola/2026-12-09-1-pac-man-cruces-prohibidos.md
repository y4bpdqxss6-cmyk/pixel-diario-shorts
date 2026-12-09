# Guion en cola — 2026-12-09 #1: Pac-Man prohíbe a los fantasmas subir aquí

**Título:** Pac-Man prohíbe a los fantasmas subir aquí 👻 (43 caracteres)
Truco: en unos pocos cruces del laberinto los enemigos tienen prohibido girar hacia arriba, aunque te estén persiguiendo, y el jugador puede usarlos para escapar.
Enfoque: una regla escondida del mapa que les quita una dirección a los enemigos en lugares fijos.
Categoría: Secretos de desarrollo
Fórmula de gancho: **secreto de diseño** (un detalle del laberinto que siempre estuvo ahí). Cómo se aprovecha y cuándo se apaga la regla llega en el s ~20-30.

**Primera línea (0-3 s, 10 palabras):** "Pac-Man tiene cuatro lugares donde los fantasmas no pueden subir."
Para la voz: "Pac Man", "mil novecientos ochenta".

**Texto en pantalla del gancho:** PAC-MAN: AQUÍ NO SUBEN (resalta "NO")

## Guion con marcas de tiempo
Unas 90 palabras, ~35 s (voz es-419, velocidad 1.05-1.1). 11 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Pac-Man tiene cuatro lugares donde los fantasmas no pueden subir." | Laberinto genérico de neón (paredes cian) que cruza la pantalla de borde a borde, ya moviéndose; 4 cruces parpadean en rojo con una flecha hacia arriba tachada. Un bichito amarillo inventado (cubo con ojos, NO el círculo de Pac-Man) corre por un pasillo. Texto PAC-MAN: AQUÍ NO SUBEN. |
| 3-6 s | "Es 1980, y cada fantasma elige en cada cruce hacia dónde girar." | Sello "1980" que cae con rebote; después, zoom a un cruce con 4 flechas que se encienden una por una. Monstruito inventado (gota morada con cejas, NO los fantasmas originales). |
| 6-10 s | "Izquierda, derecha, abajo… o arriba." | Las 4 flechas grandes alrededor del monstruito; cada palabra ilumina una flecha (toma nueva en "arriba": zoom fuerte a la flecha de arriba). |
| 10-14 s | "Pero en cuatro cruces, arriba está prohibido." | El cambio más fuerte: el laberinto completo de golpe, fondo rojo, 4 señales de "prohibido" que caen en sus cruces; chip "SOLO 4 CRUCES". |
| 14-18 s | "El fantasma ve el pasillo libre hacia arriba… y sigue de largo." | El monstruito llega al cruce, mira arriba (cejas que suben), y pasa de largo hacia un lado; flecha de arriba en gris. |
| 18-21 s | "Aunque te esté persiguiendo." | El cubito amarillo sube por ese pasillo; el monstruito, enojado, se aleja por el otro lado. Chip "NI PERSIGUIÉNDOTE". |
| 21-25 s | "Y eso no es lo más raro: si subes por ahí, tiene que darle la vuelta." | Vista de arriba del laberinto: una línea punteada muestra la vuelta larga del monstruito alrededor de un bloque; reloj de arena chiquito. Chip "LA VUELTA LARGA". |
| 25-29 s | "Está en el código del juego, en los modos de persecución." | Pantalla de código genérica (líneas de colores, sin texto real) con una línea marcada en rojo; chip "REGLA ESCONDIDA". |
| 29-32 s | "Solo cuando se asustan, la regla se apaga." | Los monstruitos se ponen azules temblando y las señales de prohibido se desvanecen; chip "SE APAGA". |
| 32-36 s | "Por eso Pac-Man tiene cuatro lugares donde los fantasmas no pueden subir." | Regresa el laberinto del inicio con los 4 cruces rojos; texto PAC-MAN: AQUÍ NO SUBEN. |

**Final en bucle:** repite la primera frase con "Por eso".
**Pregunta para comentario fijado:** "¿Tú ya sabías dónde esconderte en Pac-Man? 👻"

## Checklist
- [x] "Pac-Man" es la primera palabra.
- [x] Un solo dato (los cruces donde los fantasmas no pueden girar hacia arriba); cómo se aprovecha llega en el s ~21-25.
- [x] Algo cambia cada 2-4 s (11 tomas); 2 pausas "…", ninguna en la primera frase.
- [x] Cierre en bucle; sin pedir suscripción.
- [x] Título sin fecha, <50 caracteres, afirmación, una emoji, ninguna palabra en mayúsculas.
- [x] Truco distinto a "Los fantasmas de Pac-Man NO te persiguen igual" (14 nov: cada fantasma tiene su forma de cazarte), Pac-Man nivel 256 (contador que rompe el nivel), Doom monstruos que se traicionan (regla de IA que los pone a pelear). Aquí es una regla del mapa, igual para los cuatro fantasmas.
- [x] Categoría distinta al Short anterior (Pokémon Go: Conexión con el mundo real).
- [x] No es "el juego te ayuda o te engaña en secreto" (es una restricción fija de los enemigos, no ayuda según cómo juegues); aun si se contara, no hay ninguno de esa serie en los últimos 7 días.
- [x] Nada de Pac-Man, los fantasmas originales, las frutas ni el logo: cubito amarillo inventado, gotas moradas con cejas, laberinto genérico de neón.

## Descripción
En el laberinto de Pac-Man hay cuatro cruces con una regla que casi nadie conoce. #PacMan #Videojuegos #Curiosidades #Retro #Shorts

**Etiquetas:** pac man, pac-man fantasmas, pac man secretos, pac man trucos, pac man 1980, laberinto pac man, juegos retro, curiosidades gamer, datos curiosos videojuegos, arcade

## Fuentes (2 por dato, revisadas el 8 dic 2026)
- Jamey Pittman, "The Pac-Man Dossier" (Game Developer, 2009): "The two red zones represent the areas where ghosts are forbidden to make upward turns." · "The red zone restrictions are enforced during both scatter and chase modes" · "in frightened mode the red zones are ignored temporarily, allowing the ghosts to turn upwards if they so choose" · las zonas "can be exploited to the player's advantage". https://www.gamedeveloper.com/design/the-pac-man-dossier
- ShortList, "Pac-Man's Danger Map": "four intersections … where the ghosts cannot turn upward in scatter and chase modes"; solo pueden subir ahí cuando están asustados. https://www.shortlist.com/news/pac-mans-danger-map
- Que los fantasmas deciden la dirección en cada cruce: The Pac-Man Dossier (sección de decisiones en intersecciones) y Today I Found Out, "How Do the Ghosts in PAC-MAN Decide Where to Go?" https://www.todayifoundout.com/?p=43455
- Año 1980: Pac-Man (Namco, 1980), en The Pac-Man Dossier y Today I Found Out.
- Ojo al producir: no decir dónde están los cruces exactos (las fuentes lo muestran solo en un mapa), ni por qué los programadores pusieron la regla (ninguna fuente lo dice). "Darle la vuelta" = el fantasma puede llegar a ese pasillo por el otro extremo (Dossier); no decir que ahí estás "a salvo para siempre".

## Inspiración
- Mis outliers: "Super Mario Bros. 3 nunca pasó de verdad" (3,439, el doble del promedio de 14 días: secreto de diseño que se ve en pantalla, franquicia top) y "Pac-Man tiene un nivel que no se puede pasar" (2,893: el laberinto se ve desde el cuadro 0). Variación: mismo tipo de gancho (secreto de diseño que el jugador tuvo enfrente), otro dato del laberinto.
- Reglas 4 y 5 de "Aprendizajes diarios de outliers" (juego famoso al inicio; "aquí" promete un detalle sin decir cuál). Regla 5 de "Aprendizajes de mis propios videos" (secreto que se ve: cómo se mueve un enemigo).

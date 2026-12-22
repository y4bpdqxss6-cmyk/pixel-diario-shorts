# Guion en cola — 2026-12-23 #2: Mario 3 iba a dejarte montar un CABALLO 🐴

**Título:** Mario 3 iba a dejarte montar un CABALLO 🐴 (41 caracteres; afirmación, una palabra en mayúsculas)
Truco: el compañero que montas en el juego siguiente empezó como un caballo que la consola anterior no pudo mover, y tuvo que esperar a la nueva consola convertido en dinosaurio.
Enfoque: un personaje famoso nació de una idea que la consola de su época no aguantó; se ve la idea (el dibujo), la espera y en qué se convirtió.
Categoría: Historia u origen
Fórmula de gancho: **iba a ser otra cosa** (regla 3 de mis propios videos: en los últimos 4 Shorts —62 aves, engordar, mapa, Duck Hunt— no hay ninguno de esta fórmula; en la semana GTA VI va en el Short que no es de GTA VI).
Prueba corta: no (23 dic es impar: 30-40 s, 85-100 palabras).
Prueba GTA VI: no (el de GTA VI del día es el #1).
Prueba qué pasa si: no (va en el #1).
Experimento E1: sí — "¿Lo jugaste en tu Nintendo?" (última línea de la descripción, comentario fijado y chip "¿LO JUGASTE?" en el último 1.5 s).
Experimento E2: sí — última frase abierta: "Por eso, antes de ser Yoshi," → (bucle) "Mario 3 iba a dejarte montar un caballo."
Render 3D: revisar `retro-cubitos` (mundo de cubitos): solo si muestra un mundo de día con un personaje corriendo que pase por el plomero de la toma 2D; si no encaja, 2D completo. Nunca la toma del pato (es de Duck Hunt).
Técnica: píxeles (juegos retro: NES y Super NES) — `motor.RETRO["on"] = True` y al menos 2 tomas con `mundo_pixel()`.

**Primera línea (0-3 s, 8 palabras):** "Mario 3 iba a dejarte montar un caballo."
Para la voz: "Mario tres", "Yóshi".

**Texto en pantalla del gancho:** MARIO A CABALLO (resalta "CABALLO"). 3 palabras.

## Guion con marcas de tiempo
Unas 86 palabras, ~34 s (voz es-419, velocidad 1.0). 10 tomas.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "Mario 3 iba a dejarte montar un caballo." | Cuadro 0 = lo más fuerte: `mundo_pixel(lugar="dia", quien=None)` y, encima, un `persona("plomero")` en píxeles (tam ≥ 420; gorro y overol de colores NO firma, sin bigote) montado en un caballo de píxeles café que galopa en su lugar (si `animal()` no tiene "caballo", que la tarea del dibujo lo agregue; mientras, el caballo es un sprite hecho con el mismo acabado: café, crin oscura, contorno de 1 píxel). Ya se mueve desde el cuadro 1. |
| 3-7 s | "Y ese caballo… es el abuelo de alguien que ya conoces." | El MISMO plomero y el MISMO caballo, mismo tamaño; al caballo le sale una sombra en el piso con otra forma (cola larga, lomo con picos chicos): la silueta de un dinosaurio que el que mira trata de adivinar. Chip "¿QUIÉN?". |
| 7-12 s | "Pero en Mario 3 no salió. Ni un caballo, ni nada que montar." | `with desarma(F, lt, …)`: el caballo se rompe en bloques que caen; el plomero cae de pie (`gesto="sorpresa"`) y se queda solo. Chip "0 MONTURAS". |
| 12-16 s | "Te tocó volar, nadar y saltar… pero siempre a pie." | `mundo_pixel(lugar="dia", quien="plomero", accion="salta")`: el plomero brinca de plataforma en plataforma; cada 1.3 s cambia la acción (salta → corre → salta). Chip "A PIE". |
| 16-20 s | "El problema no era la idea. Era la consola." | Una hoja de cuaderno (`carpeta()` o hoja dibujada) con el dibujo a lápiz del plomero a caballo; al lado, una `consola()` genérica gris que tiembla y echa humo (`resorte()`). Glitch "¿En serio?" (duda → sorpresa, mínimo 3.5 s). |
| 20-24 s | "La de entonces no daba para tanto." | Zoom de golpe a la consola: `barra(texto="MEMORIA", p=0→1, lleno_rojo=True)` que se llena hasta el rojo; el dibujo del caballo se queda pegado en la pared. |
| 24-29 s | "Tuvo que esperar a la siguiente. Y ahí, el caballo se volvió un dinosaurio." | Revelación con `camara()`: una `consola()` nueva, de otro color, se enciende; del dibujo del caballo sale, con `with aparece(… modo="gira")`, un `animal("lagartija", pixel=12)` grande (colores naturales, café/verde oliva, nunca el verde con silla roja del personaje) con cara de cocodrilo. Chip "PRIMER DIBUJO". |
| 29-33 s | "Primero, con cara de cocodrilo. Lo hicieron más tierno… y le pusieron Yoshi." | `mundo_pixel(lugar="dia", quien=None)` con la lagartija encima: con `resorte()` se le redondea la cara (de `cara="enojo"` a `"feliz"`) y el plomero se le sube encima (`dentro(… hundido=0)`). Glitch "feliz" (segunda aparición, mínimo 3.5 s si cabe). |
| 33-35 s | "Por eso, antes de ser Yoshi," | Regresa el cuadro 0 exacto (plomero a caballo, mismo lugar y tamaño), sin silencio al final; chip "¿LO JUGASTE?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Por eso, antes de ser Yoshi," → el video vuelve a "Mario 3 iba a dejarte montar un caballo".
**Comentario fijado:** "¿Lo jugaste en tu Nintendo?"
**Video relacionado (para el aviso):** Super Mario Bros. 3 nunca pasó de verdad 🎭 (https://www.youtube.com/watch?v=1usI0dUppgc), el Short de Mario 3 con más vistas del canal (o el que más tenga ese día).

Base: Mario → `persona("plomero")` (gorro y overol de colores no firma, sin bigote ni letra) · caballo → caballo real en píxeles, café (sprite del mismo acabado si `animal()` no lo tiene; anotarlo para la tarea del dibujo) · Yoshi → `animal("lagartija", pixel=12)` en colores naturales (dinosaurio/lagartija real; nunca el verde, la silla roja, las botas ni la nariz redonda del personaje) · consolas → `consola()` genéricas sin marca · dibujo → hoja de cuaderno a lápiz con un plomero a caballo genérico. Sin logos ni letras de los juegos.

## Checklist
- [x] "Mario 3" abre la frase; un solo dato (Yoshi empezó como el caballo que Mario 3 no pudo tener).
- [x] s 3-8: el mismo plomero y el mismo caballo, mismo tamaño; le pasa algo nuevo desde el s 3 (la sombra de otra forma). Sin año, creador, consola ni fuente.
- [x] El porqué (la consola no daba) llega cerca del s 20 y la revelación (Yoshi) después del s 24.
- [x] Truco distinto a todos: Bowser buey (11 dic) y Ms. Pac-Man patas (18 dic) son "el personaje era otro animal/forma"; aquí el truco es que la consola no aguantó la idea y tuvo que esperar a la siguiente (por eso el gancho es el caballo de Mario 3, no "Yoshi era otro animal"). Yoshi silla (15 dic) es otro dato.
- [x] Categoría Historia u origen: distinta a la del #1 (Conexión con el mundo real). No es "el juego te ayuda o te engaña".
- [x] Público de 25-44 años (regla 22): NES y Super NES.
- [x] No se dice que los trajes de mapache y rana salieron de esto (solo lo cuenta una fuente, Iwata Asks).

## Descripción
Una idea que la consola de entonces no pudo mover tuvo que esperar a la siguiente… y cambió de forma. Fuente: Iwata Asks (Nintendo), Siliconera e IGN.
¿Lo jugaste en tu Nintendo?
#Mario #Nintendo #Yoshi #Videojuegos #Shorts

**Etiquetas:** mario 3, super mario bros 3, yoshi, yoshi origen, mario a caballo, super mario world, nintendo nes, juegos retro, secretos de videojuegos, curiosidades gamer

## Fuentes (2 por dato, revisadas el 22 dic 2026)
- Mientras hacían Mario 3, Miyamoto había dibujado a Mario montando un caballo: Siliconera, 1 oct 2017 https://www.siliconera.com/yoshi-originally-crocodile-like-created-idea-mario-riding-horse/ (Takashi Tezuka) · Wikipedia "Yoshi" (cita IGN 2017, Corrigan) https://en.wikipedia.org/wiki/Yoshi · GamesRadar ("Mr Miyamoto wanted to have Mario ride a horse") https://gamesradar.com/making-of-super-mario-world-2-yoshis-island
- En Mario 3 no se pudo por los límites de la consola (Famicom/NES): Iwata Asks, New Super Mario Bros. Wii vol. 2, parte 7 (Nakago: "due to hardware limitations, we were unable to do it") https://nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-New-Super-Mario-Bros-Wii/Volume-2/7-Persistence-Led-To-Mario-Riding-A-Dinosaur/7-Persistence-Led-To-Mario-Riding-A-Dinosaur-233187.html · Wikipedia "Yoshi" (límites de la NES, cita IGN y Kawasaki 1991).
- Con la Super Famicom/Super NES, en Super Mario World, por fin montas un dinosaurio: Iwata Asks (misma parte) · Wikipedia "Yoshi".
- El primer diseño era demasiado reptil, "como un cocodrilo", y lo hicieron más tierno: Siliconera (Tezuka: "It was like a crocodile") · Wikipedia "Yoshi" (Hino, "too reptilian", "cuter"; cita IGN 2017).
- No se dice: que la idea venía desde el primer Super Mario Bros. (Wikipedia lo dice, Iwata Asks dice "desde Mario 3": se queda Mario 3); que el mapache y la rana salieron de esto (una sola fuente); el nombre de quien lo dibujó (no hace falta, regla 5).

## Inspiración
- Regla 3 de mis propios videos ("iba a ser otra cosa", la que más suscriptores da) y regla 11 de outliers (personaje famosísimo + la forma rara con la que nació).
- Outlier del 22 dic: Crónicas del cartucho "Era solo un DIBUJO de prueba 😳 #kirby" (~4.5×): el personaje famoso empezó como otra cosa y el título no explica cuál.

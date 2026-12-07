# Calidad de los Shorts — Pixel Diario

Revisión: **2026-12-07** (analista automático). Ritmo medido con `shorts/medir_ritmo.sh` en los 46 .mp4 de `shorts/` (tabla en `METRICAS-POR-VIDEO.md`). Cuadros en los s 0, 1, 2, 3, 5, 10, 15, 20, 25, 30 y el último; volumen con `volumedetect`; duración y tamaño con `ffprobe`.

Revisados hoy a fondo: los **2 Shorts publicados desde la revisión anterior** (Minecraft dentro, 7 dic 16:03; Pokémon color, 7 dic 11:17). Los 3 mejores por % visto con .mp4 (Space Invaders 128 %, Pac-Man fantasmas 84 %, Pac-Man 256 82 %) y los 3 peores (Zelda nombre 35 %, Doom traición 43 %, Tetris creador 43 %) se volvieron a mirar en los s 0, 10 y 20: no cambiaron y siguen como los anotó la revisión del 5–6 dic (resumen abajo).

## Ritmo (medidor)

- **Pasan 15 de 46.** Los **4 últimos Shorts pasan** (Pokémon número 1, Nintendo teléfono, Minecraft dentro 14 cambios / hueco 5.4 s, Pokémon color 13 cambios / hueco 4.9 s). Es la primera vez que hay 4 seguidos en PASA.
- Las notas de Minecraft dentro y Pokémon color traen la salida del medidor: **los dos fallaron el primer render y pasaron en el segundo** (como los del 6 dic). La tarea de producción está corriendo el medidor y partiendo tomas como pide la guía.
- Los 15 Shorts del motor nuevo del 29 nov al 5 dic siguen en NO PASA (Herobrine 0 cambios, Doom traición y Mew 1, Pokémon millón de manos hueco 25.5 s).

## Lo que ya está bien en los 2 Shorts nuevos

- **Gancho en el cuadro 0:** "MINECRAFT DENTRO DE MINECRAFT" (lima y blanco) y "POKÉMON: 1 DE CADA 8,192" (blanco y dorado), letra enorme, completo y con buen contraste. Franquicia en las primeras palabras.
- **Movimiento desde el cuadro 1:** zoom infinito del monitor de bloques (Minecraft); contador que sube de 909 a 8,192 en 2 s (Pokémon).
- **Bucle:** los dos terminan con la imagen y el texto del inicio (monitor infinito + "DENTRO DE SÍ MISMO"; huevo dorado + "8,192").
- **Tercio de abajo lleno en Pokémon color** (pasto, agua, cajas de días). Mejor que Pokémon número 1 y Pac-Man 256.
- **Subtítulos** de 3–6 palabras, 76 px, sobre caja oscura, sin tapar el objeto principal (el punto del 6 dic quedó arreglado en los dos).
- **Volumen:** −16.5 dB de media, pico −1.4 / −1.3 dB en los dos; la voz se oye por encima de la música. 1080×1920, 30 fps, nítidos. La mascota no tapa texto.
- **Sin personajes ni logos reconocibles:** huevo con cara, cubos lisos, sombra roja bajo el agua. Bien.

## Problemas encontrados

1. **Etiqueta y subtítulo dicen lo mismo al mismo tiempo.** Pokémon color: s 5 "ORO Y PLATA" + "Desde Oro y Plata,"; s 25 "SIEMPRE" + "Siempre."; s 30 "FUE REGALO" + "fue regalo.". Son dos textos grandes repitiendo una palabra: la etiqueta debería sumar un dato (una cifra, un lugar, un "antes/después"), no copiar la voz.
2. **Escena casi vacía en el centro del video.** Minecraft dentro, s 15: fondo rojo con un reloj chiquito al centro y un caracol en la esquina; el resto de la pantalla está vacío justo en el dato "un solo paso por segundo". También el s 5 ("AÑO 2022") deja el tercio de abajo vacío. Pokémon color lo hace mejor.
3. **Grupo de subtítulo que mezcla frases (queda).** Minecraft dentro, s 10: "redstone: tiene" junta el final de una idea con el inicio de la siguiente. Pasa cuando la palabra con ":" o "," queda sola al inicio de un grupo. Pokémon color ya corta bien en "." "?" "…".
4. **Subtítulo cortado a media idea.** Pokémon color: "juego te la pone a la" (s 20) y "puedes jugar años y no" (s 10): el grupo termina en una palabra de unión ("a la", "y no"). Se lee raro; mejor cortar antes ("el juego te la pone" / "a la fuerza").
5. **Pendientes que no se volvieron a ver en los Shorts nuevos:** transiciones con dos textos encimados (Pokémon número 1, s 25), número en pantalla distinto a la voz (Pac-Man fantasmas) y cifras largas sin redondear (Minecraft biblioteca 9,750,794). Los dos Shorts de hoy no los tienen.

## Guion y voz (leído en las notas)

- Pronunciación bien resuelta: "Máinkraft", "rédston", "Sámiuri", "Gáiarados", números escritos en letras. Sin errores de sílaba fuerte como el "Pokedéx" del 6 dic.
- Minecraft dentro, frase E (~20 palabras con "…" en medio) es la más larga de los dos guiones; la voz la dice de corrido. Mejor dos frases.
- Pokémon color: frases cortas y con giro ("Y eso no es lo más raro.", "Siempre."), ~95 palabras en 34.7 s: buen ritmo de voz.

## Qué tienen los mejores y les falta a los peores

- **Mejores por % visto** (Space Invaders 128 %, BioShock 109 %, Creeper 97 %, Pac-Man fantasmas 84 %, Pac-Man 256 82 %): un secreto que **se ve en el juego** desde el principio y un final que regresa a la primera imagen.
- **Peores** (Zelda nombre 35 %, bug con alas 39 %, Doom traición 43 %, Tetris creador 43 %, Los Sims 44 %): anécdota de un nombre o de un creador, nada que ver en pantalla; Doom traición con 1 solo cambio de imagen en 39 s y subtítulos chicos estilo viejo.
- Los Shorts nuevos ya tienen el "piso" de calidad (gancho, ritmo, subtítulos, bucle). Lo que todavía separa un Short de 1,100 vistas de uno de 3,000 es el tema: franquicia top + secreto que se ve.

## Qué mejorar (resumen para la guía)

1. La etiqueta grande nunca repite la palabra del subtítulo: que sume un dato.
2. Ninguna escena con el centro o el tercio de abajo vacío (Minecraft dentro s 15).
3. Cortar los grupos de subtítulo en cada signo y no empezar un grupo con la palabra que cierra la frase anterior.
4. No terminar un grupo de subtítulo en "a la", "y no", "de", "que".
5. Frases de voz de máximo ~15 palabras.

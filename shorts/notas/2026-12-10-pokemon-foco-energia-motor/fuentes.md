# Fuentes — Pokémon Rojo tiene un ataque al revés (2026-12-10, noche)

Tema: **de la cola** (`shorts/cola/2026-12-10-2-pokemon-rojo-ataque-al-reves.md`, el más antiguo y único), usado tal cual: título, primera línea, texto del gancho (POKÉMON: ATAQUE AL REVÉS, resalta "REVÉS"), guion con tiempos y tomas, cierre en bucle, descripción, hashtags, etiquetas y pregunta del comentario fijado. Adaptaciones del motor: pronunciación ("Pokemon", "Gueim Boi"); chips que suman un dato (UN MOVIMIENTO, PROMETE MÁS CRÍTICOS, GOLPE CRÍTICO, EL PLAN, CARGANDO…, NI UN CRÍTICO, NO ES TU SUERTE, ROJO, AZUL Y AMARILLO, BAJAN, NO SUBEN, EL PLAN ORIGINAL, UNA INSTRUCCIÓN AL REVÉS, CADA BATALLA, TU PROPIO EQUIPO, SIEMPRE AL REVÉS, ×4 → ÷4); subtítulos con cortes a mano; "Mañana sale otro secreto." en el comentario fijado.

**Fórmula de gancho:** lo has hecho mal toda la vida. El porqué (error en el código: ×4 que quedó ÷4) llega en el s ~20-24.
**Truco:** un movimiento que promete subir tus golpes críticos en realidad los divide entre cuatro, por un error en el código.
**Enfoque:** un movimiento que hace exactamente lo contrario de lo que dice.
**Categoría:** Secretos de desarrollo (el anterior, Super Mario Bros. reloj, fue Récords y números).
Es el único Short de "el juego te engaña en secreto" de los últimos 7 días (ninguno del 4 al 10 dic).

## Revisión de YouTube (Zapier, youtube_find_video, 50 últimos)
Funcionó. Ningún título sobre Foco Energía ni críticos. Cercanos: "Pokémon Rojo tenía un error que daba objetos" (MissingNo, 19 nov: error que te regala objetos; otro truco), "Doom te miente con tu barra de vida" (te ayuda a escondidas), "Assassin's Creed te miente con tu vida". Título no repetido.

## Regla del truco
Ningún "Truco:" anterior ni título publicado trata de un movimiento/acción que hace lo opuesto a lo que promete. MissingNo (error que da objetos), Mew 300 bytes, Pokémon color (probabilidad), Pokémon número 1 (lista secreta), Doom/Assassin's Creed (la vida te ayuda): distintos.

## Últimos 14 Shorts (enfoque)
Mario reloj (número en pantalla que no mide lo que crees) · Bowser buey (primer dibujo era otro animal) · Pac-Man cruces (regla escondida del mapa) · Pokémon Go pasos (efecto en el cuerpo) · Mario clases (nivel tutorial escondido) · Fortnite zombis (el juego original era otro) · Pokémon color (probabilidad rara) · Minecraft dentro (computadora de fans) · Pokémon número 1 (lista secreta del código) · Nintendo teléfono (ayuda antes de internet) · Tetris espacio (primer juego fuera de la Tierra) · Minecraft biblioteca (escondite de prensa) · Mario 3 (obra de teatro) · Pac-Man 256 (contador que rompe el nivel). Ninguno con "una acción que hace lo contrario de lo que dice".

## Ganchos (1 punto c/u: conocido · contradice · "tú" · ≤7 palabras · sin audio · imagen fuerte)
1. "Pokémon Rojo tiene un ataque que hace justo lo contrario." — 4/6. **Elegido (cola).**
2. "Pokémon Rojo tiene un ataque al revés." — 5/6 (título).
3. "Tu ataque favorito de Pokémon te sabotea." — 5/6.

## Datos y fuentes (cola: revisadas el 9 dic; reconfirmadas hoy con WebSearch/WebFetch)
| Dato | Fuentes |
|---|---|
| En los juegos de Game Boy de la 1.ª generación (Rojo, Azul, Amarillo), Foco Energía divide entre 4 la probabilidad de crítico en vez de multiplicarla | Bulbapedia, "Critical hit" ("due to a bug, the user is 1/4 as likely to land a critical hit") https://bulbapedia.bulbagarden.net/wiki/Critical_hit · WikiDex, "Centrar Energía/Foco Energía" ("funciona incorrectamente, pues reduce a 1/4 de lo habitual") https://www.wikidex.net/wiki/Centrar_Energ%C3%ADa/Foco_Energ%C3%ADa · Bulbapedia "Focus Energy" y Glitch City Wiki (en la cola) |
| Debía multiplicarlos por 4; el código hace un desplazamiento al revés (una instrucción) | Glitch City Wiki, "Focus Energy glitch" (srl en vez de sla) https://glitchcity.info/wiki/Focus_Energy_Glitch · Bulbapedia "Focus Energy" ("intended to multiply it by 4") |
| Un crítico pega más fuerte | Bulbapedia "Critical hit" · WikiDex "Golpe crítico" |
Nota de nombre: en España (y en los cartuchos en español de 1999) se llama **Foco Energía**; en Hispanoamérica hoy se dice **Centrar Energía** (WikiDex). Se deja "Foco Energía", como en el juego original en español. No se dice que Stadium lo arregla ni cuánto pega un crítico.

## Cambios visuales vs. el último video (Mario reloj)
Paleta "arena de batalla" (violeta profundo + magenta + lima) en vez de "reloj LED" negro/rojo; música "aventura" (antes "retro"); gancho: flecha gigante que gira de arriba a abajo sobre un cartucho rojo sin marca (antes contador de 7 segmentos); aro de duelo en perspectiva en el piso en vez de esfera de reloj; palabra actual del subtítulo en lima (antes cian). Todo genérico: cartucho sin logo, consola portátil sin marca, menú con opciones inventadas, código con barras de colores, criaturas de `criatura()`. Nada de Pokémon reales, Pokébola, tipografía ni logo.

## Checklist antes de producir
- [x] No empieza con "Hola", "Hoy" ni "¿Sabías que…?" · [x] "Pokémon" es la 1.ª palabra · [x] un solo dato · [x] el porqué después del s 20 · [x] algo cambia cada 2-4 s (medido abajo) · [x] cuadro 0 se mueve · [x] cierre en bucle · [x] sin pedir suscripción · [x] título escrito, 38 caracteres · [x] fuentes anotadas.

## Ritmo (medir_ritmo.sh)
```
DURACION: 33.8 s
CAMBIOS: 17
HUECO_MAX: 3.1 s
PRIMER_SEGUNDO: se mueve (12 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```
1.er render, PASA a la primera. ~95 palabras, 1 pausa "…".
Voz sintética (Kokoro es-419): no se pudo escuchar desde la sesión.

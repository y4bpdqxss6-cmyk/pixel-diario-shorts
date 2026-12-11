# 2026-12-11 (mañana) — Mario 64 pide 70 estrellas y se pasa con 0 ⭐

Origen: guion de la cola `shorts/cola/2026-12-11-1-mario-64-cero-estrellas.md` (pixel-diario-shorts), usado tal cual salvo lo indicado abajo.

- **Fórmula de gancho (de las 8):** número que no cuadra.
- **Truco:** el final del juego pide 70 estrellas, pero un salto largo hacia atrás acumula velocidad sin tope y atraviesa la escalera que te lo impide.
- **Enfoque:** el requisito que el juego te pone para llegar al final se puede saltar con un movimiento del propio personaje.
- **Categoría:** Comunidad y cultura (speedruns).
- Regla de variedad: el Short anterior (Pokémon Foco Energía, 10 dic noche) fue Secretos de desarrollo; ningún enfoque igual en los últimos 7 días (revisados los 50 títulos del canal vía Zapier, shorts/notas y temas.md). No es de "el juego te ayuda/engaña en secreto" (Foco Energía ya cubrió el cupo semanal).
- Revisión YouTube (Zapier, find_video, 50 títulos, 11 dic 08:20 ET): el tema y el título no están en el canal.

## Ganchos (puntaje de 6: conocido · contradice · "tú" · ≤ 7 palabras · sin audio · imagen fuerte)
1. "Super Mario 64 pide 70 estrellas, pero se termina con cero." — conocido, contradice, sin audio (MARIO 64: 0 ESTRELLAS), imagen fuerte (70 → 0), sin "tú", 10 palabras → 4/6. **Elegido** (es el de la cola; la guía pide 8-12 palabras y manda sobre el límite de 7).
2. "Mario 64 se pasa sin una estrella." — conocido, contradice, ≤ 7, sin audio, imagen → 5/6, pero pierde el número que no cuadra.
3. "Tus 70 estrellas de Mario 64 sobraban." — conocido, contradice, tú, ≤ 7, imagen → 5/6, pero suena a que el jugador hizo algo mal.

## Datos y fuentes (verificados el 11 dic 2026)
- Con menos de 70 estrellas la escalera final parece no acabarse; el propio juego avisa que hacen falta 70: Super Mario Wiki, "Endless stairs" (cita del mensaje del juego: "To open the door that leads to the 'endless' stairs, you need 70 Stars"; "Unless the player has at least 70 Power Stars... trying to climb this flight of stairs seemingly gains no ground") https://www.mariowiki.com/Endless_stairs · Errors Wiki, "Backwards Long Jump Trick" https://errors.fandom.com/wiki/Backwards_Long_Jump_Trick
- El salto largo hacia atrás no tiene tope de velocidad en la versión original de N64 y permite pasar la escalera sin las 70 estrellas (corregido en la versión Rumble Pak/Shindou, 3D All-Stars y DS): Super Mario Wiki "Endless stairs" · Errors Wiki "Backwards Long Jump Trick" ("Fixed by capping Mario's speed when moving backward")
- El juego se termina con 0 estrellas en menos de 7 minutos: Guinness World Records, "Fastest 0-star completion of Super Mario 64" (6 min 41 s, 2018) https://www.guinnessworldrecords.com/world-records/532486-fastest-0-star-completion-of-super-mario-64 · speedrun.com, "Kanno breaks the Super Mario 64 6:30 barrier" (categoría 0 Star, 6:29.950) https://speedrun.com/news/kw5dx4vn-kanno-breaks-the-super-mario-64-6-30-barrier · Kotaku (récord de 2015 sin estrellas).
- Cambio respecto a la cola: la línea 2 decía "La puerta de la escalera final lo dice clarito: setenta". Las fuentes ponen el aviso del 70 en el mensaje del juego y la escalera detrás de la última puerta grande, sin un "70" pintado en la puerta; se cambió a "El propio juego te avisa: para la escalera final, 70." y el dibujo es un cartel genérico con estrella y 70 (no una puerta).
- No se dice que el salto de espaldas SOLO baste para terminar el juego: se dice que con él se pasa la escalera.

## Variación visual respecto al último video (Pokémon Foco Energía)
- Paleta "castillo de noche" (azul marino + oro + cian; rojo solo en el giro) en vez de "arena de batalla" violeta/magenta/lima.
- Música "epico" (antes "aventura").
- Entrada del gancho: contador gigante "70" que tiembla y se derrumba a un "0" rojo en "cero" (antes flecha que gira).
- Palabra actual del subtítulo en oro (antes lima); estrellitas de cielo en el fondo en vez del aro de duelo.
- Todo genérico: estrella de 5 puntas sin cara, cartel y escalera de piedra genéricos, frasco, calendario, cronómetro, velocímetro, cartucho gris sin marca, criaturas de `criatura()`. Nada de Mario, la estrella con ojos, el castillo, la puerta, la tipografía ni el logo.

## Ritmo (medir_ritmo.sh, 1.er render)
```
DURACION: 38.6 s
CAMBIOS: 18
HUECO_MAX: 4.8 s
PRIMER_SEGUNDO: se mueve (11 cuadros con movimiento)
HUECOS_DE_MAS_DE_5_5S: ninguno
RESULTADO: PASA
```

## Checklist antes de producir
- [x] Primera palabra no es "Hola", "Hoy" ni "¿Sabías que...?" ("Super Mario 64").
- [x] Nombre famoso en los primeros 2 s.
- [x] Un solo dato (se llega al final sin las 70 estrellas).
- [x] El porqué (salto de espaldas) llega en el s 21.
- [x] Algo cambia cada 2-4 s (17 tomas; medidor PASA).
- [x] El cuadro 0 se mueve.
- [x] La última frase repite la primera (bucle con el 70 → 0).
- [x] Sin pedir suscripción ni like.
- [x] Título escrito, sin fecha, 44 caracteres.
- [x] Cada dato con fuente.
- Nota: la voz es sintética (Kokoro, es-419); no se pudo escuchar desde la sesión.

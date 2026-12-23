# Guion en cola — 2026-12-24 #2: GTA VI: ¿Qué pasa si ignoras la misión? 🚤 (Parte 2)

**Título:** GTA VI: ¿Qué pasa si ignoras la misión? 🚤 (Parte 2) (52 caracteres; regla 21: "¿Qué pasa si…?", máximo 60)
Serie: gta-vi-reglas-nuevas, parte 2 de 2 (la Parte 1 es `2026-12-24-1-gta-vi-robar-coches.md`)
Truco: si haces otra cosa de la que te pide la misión, no sale "misión fallida": la misión se acomoda, cambia el objetivo y hasta lo que dice el personaje.
Enfoque: cómo está hecha una misión por dentro: una ruta ideal y otras que también sirven, decidido a propósito por el estudio.
Categoría: Secretos de desarrollo
Fórmula de gancho: **secreto de diseño** (regla 6 de mis propios videos: cómo está hecho algo que vives en el juego).
Prueba corta: sí (24 dic es par: 25-30 s, 70-80 palabras).
Prueba GTA VI: sí (regla 19: la serie del jueves 24 es de GTA VI).
Prueba qué pasa si: sí (regla 21).
Experimento E1: sí — "¿Fallabas misiones en San Andreas?" (última línea de la descripción y chip "¿TE PASABA?" en el último 1.5 s). Comentario fijado de la Parte 2: "¿Te perdiste la Parte 1? Está en el canal 👆".
Experimento E2: sí — última frase abierta: "Y lo mejor: haz la prueba cuando" → (bucle) "GTA VI te pide perseguir a alguien en moto, y tú agarras una lancha."
Experimento E3: no (la serie del 24 es toda de GTA VI).
Render 3D: no (`portal-ladron` no muestra esto; no forzarla).
Técnica: normal (juego de 2026). Al menos 1 de cada 3 tomas de día (`mar`, `autopista_dia`, `playa_dia`).

**Primera línea (0-3 s, 13 palabras):** "GTA VI te pide perseguir a alguien en moto, y tú agarras una lancha."
Para la voz: "Ge Te A seis", "Rakstar".

**Texto en pantalla del gancho:** LANCHA EN VEZ DE MOTO (resalta "LANCHA"). 5 palabras.

## Guion con marcas de tiempo
Unas 70 palabras, ~27 s (voz es-419, velocidad 1.0). 9 tomas. Chip "PARTE 2/2" pequeño toda la escena.

| Tiempo | Voz | Qué se ve |
|---|---|---|
| 0-3 s | "GTA VI te pide perseguir a alguien en moto, y tú agarras una lancha." | Cuadro 0 = lo más fuerte: `escenario("mar")` de día; una `lancha()` grande (tam ≥ 700) con la `persona("ladron")` al volante saltando una ola; al fondo, en la orilla, una `moto()` estacionada y abandonada con una flecha de objetivo que parpadea sobre ella. Ya se mueve desde el cuadro 1. |
| 3-7 s | "En casi cualquier juego viejo, eso era: misión fallida." | La MISMA lancha, mismo tamaño; encima cae un letrero rojo genérico que dice "FALLASTE" (rebote con `cae()`) y se agrieta… pero no se queda: se rompe en bloques (`desarma`) y la lancha sigue. Chip "REINICIAR" tachado. |
| 7-10 s | "Pero aquí la misión no se rompe." | Zoom de golpe a un `celular()` en el tablero de la lancha: el objetivo escrito se borra letra por letra y se reescribe ("SÍGUELO POR EL MAR"). Glitch "¿En serio?" (duda → sorpresa, mínimo 3.5 s). |
| 10-14 s | "Cambia el objetivo, y hasta lo que dice el que persigues." | Plano general: el perseguido (`persona("civil")` en otra `lancha()`) voltea y le sale una burbuja de diálogo que cambia de "¡NO ME ALCANZAS EN MOTO!" a "¡¿EN LANCHA?!". Chip "DIÁLOGO NUEVO". |
| 14-19 s | "Lo explicó Rockstar: hay una ruta ideal, pero si no la sigues, igual puedes escapar." | `escenario("autopista_dia")` visto desde arriba como mapa: una línea punteada amarilla (la ruta ideal) y, de golpe, otras tres rutas que se pintan solas (calle, azotea, agua) y todas llegan a la misma meta (`pin()`). Chip "4 SALIDAS". |
| 19-23 s | "Lo hicieron a propósito, para abrir las misiones." | Revelación con `camara()`: se abre desde la meta y se ve todo el mapa con las rutas encendidas; un `escritorio()` con un `persona("programador")` que mueve las líneas. Glitch feliz (segunda aparición, mínimo 3.5 s). |
| 23-27 s | "Y lo mejor: haz la prueba cuando" | Regresa el cuadro 0 exacto (lancha saltando la ola, moto abandonada en la orilla), sin silencio al final; chip "¿TE PASABA?" arriba en el último 1.5 s. |

**Final en bucle (E2):** "Y lo mejor: haz la prueba cuando" → el video vuelve a "GTA VI te pide perseguir a alguien en moto, y tú agarras una lancha".
**Comentario fijado:** "¿Te perdiste la Parte 1? Está en el canal 👆"
**Video relacionado (para el aviso):** la Parte 1 (GTA VI hizo DIFÍCIL robar coches 🚗 (Parte 1)); y pedirle a Dany que cambie el de la Parte 1 para que apunte a esta.

Base: protagonista → `persona("ladron")` (antifaz y rayas genéricos; nunca la ropa, el pelo ni los tatuajes de los protagonistas) · perseguido → `persona("civil")` · lancha → `lancha()` genérica · moto → `moto()` genérica · celular → `celular()` sin marca · mapa → calles inventadas, sin el mapa del juego · equipo que lo hizo → `persona("programador")` en `escritorio()`. Sin logos ni letras del juego.

## Checklist
- [x] "GTA VI" abre la frase; un solo dato (la misión se acomoda a lo que haces).
- [x] s 3-8: la misma lancha, mismo tamaño; le pasa algo nuevo (cae el letrero de fallaste y se rompe). Sin año, creador ni fuente.
- [x] El porqué (Rockstar lo hizo a propósito) llega en el s ~15-23; corto, día par.
- [x] Truco distinto a todos (ningún Short anterior trata de misiones que se reescriben; Mario 64 sin estrellas es "saltarte lo que pide", no "la misión cambia") y distinto al de la Parte 1.
- [x] Categoría Secretos de desarrollo: distinta a la Parte 1 (Comparaciones). No es "el juego te ayuda o te engaña" (no te regala nada: te deja elegir otro camino).
- [x] La más fuerte de las dos va en la Parte 2 (regla de series).

## Descripción
La misión te dice cómo, pero no te obliga. Segunda parte de la serie de hoy. Fuente: Rockstar a IGN (vía GamesRadar) y la reseña de Kotaku.
¿Fallabas misiones en San Andreas?
#GTA6 #GTAVI #Videojuegos #Curiosidades #Shorts

**Etiquetas:** gta 6, gta vi, gta 6 misiones, gta 6 que pasa si, gta 6 mision fallida, gta 6 libertad, gta 6 secretos, rockstar, curiosidades gamer, datos curiosos videojuegos

## Fuentes (2 por dato, revisadas el 23 dic 2026)
- Si te piden perseguir en moto y usas una lancha, el juego ajusta el objetivo y las líneas del perseguido: Kotaku, reseña de GTA 6 https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842 · GamesRadar, 8 oct 2026 (Rob Nelson a IGN: misiones abiertas "where possible") https://www.gamesradar.com/games/grand-theft-auto/with-gta-6-missions-rockstar-has-made-a-very-conscious-effort-to-open-things-up/
- "Hay una ruta ideal, pero si no la sigues, igual puedes salir": GamesRadar (Nelson: "There is an optimal route that you're told to get out, but if you don't follow it, you can still get out") · Kotaku (el ejemplo de la lancha).
- Lo hicieron a propósito para abrir las misiones: GamesRadar ("a very conscious effort to open things up where possible") · Notebookcheck, "Rockstar aims to fix one of the biggest criticisms of its previous games" https://www.notebookcheck.net/GTA-6-Rockstar-aims-to-fix-one-of-the-biggest-criticisms-of-its-previous-games.1419163.0.html
- "En casi cualquier juego viejo, eso era misión fallida": 3DJuegos (en Red Dead Redemption 2, salirte un poco de la zona era volver a empezar) https://www.3djuegos.com/juegos/grand-theft-auto-vi/noticias/que-gta-6-va-a-tener-problema-red-dead-redemption-2-sus-misiones-porque-debe-ser-asi · Notebookcheck (la crítica a las misiones rígidas). No se dice "en todos".
- Descartado: que ninguna misión falla nunca (Nelson dice que algunos momentos de la historia sí son guiados); escenas secretas al fallar el prólogo (outlier de otro canal, ya anotado).

## Inspiración
- Outlier de hoy: LowPolyLore "The Insane Cyberpunk 2077 Detail 99% of Players Never Noticed" (~5.8×): el juego reescribe tu diario de misiones según lo que pasa.
- Regla 9 de outliers (algo que el jugador puede probar él mismo) y regla 6 de mis propios videos (secreto de diseño).

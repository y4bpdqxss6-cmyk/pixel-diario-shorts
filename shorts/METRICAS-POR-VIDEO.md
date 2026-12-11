# Métricas por video — Pixel Diario

Actualizado: **2026-12-11** (~18:45 ET) por el analista automático.

Fuentes: YouTube Analytics vía Zapier (`video_top`, 11 nov – 10 dic; los datos llegan hasta ~9 dic por la demora de YouTube) para % visto, segundos vistos, suscriptores y compartidos; YouTube Data API (11 dic, ~18:40 ET) para vistas y likes actuales de los 50 Shorts más recientes. Los Shorts publicados antes del 11 nov conservan los números de revisiones anteriores. Categoría/fórmula/truco salen de `shorts/notas/`; *(d)* = deducido del título (sin nota o sin ese dato). Ritmo = `bash shorts/medir_ritmo.sh` sobre el .mp4 de `shorts/` (— = no hay .mp4 en el repo; medidos hoy los 54). Hora de publicación en hora de Nueva York (ET).

- **muy nuevo** = menos de 48 h publicado: no cuenta para conclusiones.
- Pac-Man cruces y Pokémon Go acaban de pasar las 48 h: su % visto tiene ~1 día de Analytics y es provisional.
- "Cifra" = el título lleva una cantidad ("3,000 vueltas", "300 bytes", "un millón de manos", "70 estrellas"); el número de una saga (Mario 3, Mario 64, RE4) o un "número 1" no cuenta.

## Rankings (67 Shorts con 48 h o más, sin la webcam)

**Top 5 por vistas:** Super Mario Bros. 3 nunca pasó de verdad 🎭 **3,436** · Pac-Man tiene un nivel que no se puede pasar 👾 **2,905** · GTA existe gracias a policías locos 🚓 **1,727** · Mario tiene bigote por culpa de los píxeles 🎮 **1,684** · Nintendo te pasaba el nivel por teléfono 📞 **1,600**  
**5 peores:** Assassin's Creed te miente con tu vida ❤️ **291** · Metal Gear Solid espiaba tus partidas 💾 **452** · The Last of Us vuelve invisible a Ellie 👀 **487** · Los Sims nacieron de una casa quemada 🔥 **503** · World of Warcraft terminó en una revista médica 🦠 **630**

**Top 5 por likes (total):** Cleopatra vivió más cerca del iPhone que de las pirámides 🤯 **44** · Si mueres en Resident Evil 4, el juego se ablanda 🧟 **41** · BioShock nunca te pega el primer tiro 🎯 **34** · Super Mario Bros. 3 nunca pasó de verdad 🎭 **28** · Left 4 Dead te vigila mientras juegas 👁️ **28**  
**5 peores:** Assassin's Creed **5** · The Last of Us **5** · Zelda se llama así por la esposa de un autor 📚 **5** · Max Payne **6** · Los Sims **6**

**Top 5 por likes por cada 100 vistas:** Cleopatra **3.7** · Resident Evil 4 **2.8** · BioShock **2.7** · Street Fighter II **2.5** · Space Invaders (Tú hacías más rápidos a los marcianos) **2.4**  
**5 peores:** Zelda nombre **0.6** · Pokémon número 1 **0.7** · Mario 3 **0.8** · Pokémon Go pasos **0.8** · Max Payne **0.9**

**Top 5 por % visto:** Tú hacías más rápidos a los marcianos 👾 **128 %** · BioShock nunca te pega el primer tiro 🎯 **109 %** · El Creeper de Minecraft iba a ser un cerdo 🐷 **97 %** · Los fantasmas de Pac-Man NO te persiguen igual **84 %** · Pac-Man tiene un nivel que no se puede pasar 👾 **81 %**  
**5 peores:** Zelda se llama así por la esposa de un autor 📚 **35 %** · El bug más famoso de la historia tenía alas **39 %** · Tetris no le pagó nada a su creador 🧱 **43 %** · Doom tiene monstruos que se traicionan 👹 **43 %** · Los Sims nacieron de una casa quemada 🔥 **44 %**

**Entran a contar hoy:** Pac-Man prohíbe a los fantasmas subir aquí 👻 (1,175 · 64 % · 0 subs) y Pokémon Go sumó 144 mil millones de pasos 👟 (1,065 · 57 % · 0 subs), % visto provisional.

**Muy nuevos (no cuentan):** **Super Mario Bros. no cuenta segundos ⏱️ 1,793 en ~32 h (33 likes, 1.8 por cada 100)** · Bowser iba a ser un buey 🐂 1,006 en ~26 h (12 likes) · **Mario 64 pide 70 estrellas y se pasa con 0 ⭐ 1,059 en ~7 h (15 likes; salió 11:56, no 10:00)** · Pokémon Rojo tiene un ataque al revés 🔄 56 en ~2.5 h

## Tabla (ordenada por % visto; los muy nuevos al final)

| Publicado (ET) | Título | Categoría | Fórmula | Truco | Cifra | Dur. | Cambios | Hueco máx | Ritmo | Vistas | Likes | Likes/100 | % visto | Seg. vistos | Subs | Compart. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11-13 00:02 | Tú hacías más rápidos a los marcianos 👾 | Secretos de desarrollo *(d)* | error que se volvió genial *(d)* | Space Invaders acelera por la CPU | no | 39 s | 21 | 5.0 s | PASA | 1,054 | 25 | 2.4 | 128 % | 50 s | 0 | 0 |
| 11-09 21:20 | BioShock nunca te pega el primer tiro 🎯 | Secretos de desarrollo *(d)* | el juego te engaña *(d)* | enemigos fallan el primer disparo | no | 36 s | — | — | — | 1,281 | 34 | 2.7 | 109 % | 39 s | 2 | 0 |
| 11-08 21:14 | El Creeper de Minecraft iba a ser un cerdo 🐷 | Historia u origen *(d)* | iba a ser otra cosa *(d)* | Creeper fue un cerdo mal modelado | no | 45 s | — | — | — | 1,224 | 23 | 1.9 | 97 % | 43 s | 6 | 0 |
| 11-14 10:07 | Los fantasmas de Pac-Man NO te persiguen igual | Secretos de desarrollo *(d)* | secreto de diseño *(d)* | cada fantasma tiene su IA | no | 38 s | 12 | 4.2 s | NO PASA | 1,212 | 14 | 1.2 | 84 % | 31 s | 3 | 0 |
| 12-04 16:06 | Pac-Man tiene un nivel que no se puede pasar 👾 | Récords y números | número que no cuadra | contador de 255 rompe el nivel 256 | no | 40 s | 12 | 6.9 s | NO PASA | 2,905 | 25 | 0.9 | 81 % | 32 s | 2 | 1 |
| 11-22 12:05 | Donkey Kong iba a ser un juego de Popeye 🥫 | Historia u origen | iba a ser otra cosa | perdieron la licencia de Popeye | no | 33 s | 7 | 6.1 s | NO PASA | 1,033 | 14 | 1.4 | 74 % | 24 s | 1 | 0 |
| 11-18 10:11 | Mario tiene arbustos en el cielo ☁️ | Secretos de desarrollo | secreto de diseño | nubes y arbustos son el mismo sprite | no | 34 s | 10 | 7.5 s | NO PASA | 1,561 | 17 | 1.1 | 71 % | 24 s | 1 | 0 |
| 12-08 10:09 | Super Mario Bros. te da clases sin avisar 🍄 | Secretos de desarrollo | secreto de diseño | el nivel 1-1 es un tutorial escondido (bloques que te tiran el hongo) | no | 35 s | 12 | 4.5 s | PASA | 1,169 | 12 | 1.0 | 70 % | 24 s | 2 | 0 |
| 12-06 16:04 | Nintendo te pasaba el nivel por teléfono 📞 | Historia u origen | objeto con historia | línea de ayuda con consejeros y carpetas de mapas | no | 36 s | 10 | 5.2 s | PASA | 1,600 | 16 | 1.0 | 70 % | 25 s | 0 | 0 |
| 11-07 14:28 | Si vas último en Mario Kart, el juego te ayuda 🏁 | Secretos de desarrollo *(d)* | el juego te engaña *(d)* | objetos mejores al ir último | no | 42 s | — | — | — | 1,238 | 25 | 2.0 | 69 % | 29 s | 0 | 0 |
| 11-10 21:16 | November 10, 2026 | — *(d)* | (sin dato) *(d)* | (título con fecha) | no | 37 s | — | — | — | 998 | 16 | 1.6 | 67 % | 24 s | 0 | 0 |
| 11-22 23:05 | por qué GTA 5 ganó mil millones en 3 días #gta6 | Récords y números *(d)* | número que no cuadra *(d)* | mil millones en 3 días | sí | 32 s | — | — | — | 957 | 10 | 1.0 | 67 % | 21 s | 1 | 0 |
| 11-25 10:01 | Assassin's Creed te miente con tu vida ❤️ | Secretos de desarrollo | el juego te engaña | último pedazo de vida dura más | no | 32 s | 12 | 3.8 s | PASA | 291 | 5 | 1.7 | 66 % | 21 s | 1 | 0 |
| 11-06 13:36 | Cleopatra vivió más cerca del iPhone que de las pirámides 🤯 | Comparaciones *(d)* | comparación de tiempo imposible *(d)* | Cleopatra más cerca del iPhone | no | 44 s | — | — | — | 1,197 | 44 | 3.7 | 66 % | 28 s | 1 | 0 |
| 11-17 16:04 | Celeste te deja saltar en el aire 🍓 | Secretos de desarrollo | el juego te engaña | coyote time | no | 33 s | 8 | 5.2 s | PASA | 1,107 | 12 | 1.1 | 66 % | 21 s | 1 | 0 |
| 11-11 09:40 | El código Konami nació de perder 🎮 | Historia u origen *(d)* | error que se volvió genial *(d)* | truco creado porque el programador perdía | no | 40 s | — | — | — | 996 | 20 | 2.0 | 65 % | 25 s | 0 | 0 |
| 11-16 10:06 | Sonic gastó su memoria en una palabra 🎶 | Récords y números | número que no cuadra | 1/8 del cartucho en 'SEGA' | no | 37 s | 10 | 4.4 s | PASA | 965 | 14 | 1.5 | 65 % | 24 s | 1 | 0 |
| 11-06 11:35 | Los videojuegos te mienten (y es a tu favor) 🎯 | Secretos de desarrollo *(d)* | el juego te engaña *(d)* | trucos de ayuda ocultos | no | 43 s | — | — | — | 1,351 | 23 | 1.7 | 64 % | 27 s | 0 | 0 |
| 11-27 21:38 | Eggman casi fue el héroe de Sonic 🥚 | Historia u origen | iba a ser otra cosa | villano era candidato a protagonista | no | 32 s | 3 | 9.9 s | NO PASA | 1,072 | 18 | 1.7 | 64 % | 20 s | 3 | 0 |
| 12-09 10:09 | Pac-Man prohíbe a los fantasmas subir aquí 👻 | Secretos de desarrollo | secreto de diseño | en 4 cruces los fantasmas no pueden girar hacia arriba | no | 35 s | 9 | 5.0 s | PASA | 1,175 | 14 | 1.2 | 64 % | 22 s | 0 | 0 |
| 12-04 10:32 | Super Mario Bros. 3 nunca pasó de verdad 🎭 | Secretos de desarrollo | secreto de diseño | todo el juego es una obra de teatro | no | 34 s | 5 | 7.9 s | NO PASA | 3,436 | 28 | 0.8 | 63 % | 21 s | 2 | 1 |
| 11-23 15:45 | The Last of Us vuelve invisible a Ellie 👀 | Secretos de desarrollo | el juego te engaña | enemigos no ven a Ellie | no | 30 s | 9 | 5.8 s | NO PASA | 487 | 5 | 1.0 | 63 % | 18 s | 0 | 0 |
| 12-08 16:03 | Fortnite iba a ser un juego de zombis 🧟 | Historia u origen | iba a ser otra cosa | el modo famoso se armó en 2 meses con piezas del juego de zombis | no | 37 s | 15 | 4.2 s | PASA | 1,388 | 18 | 1.3 | 63 % | 23 s | 0 | 0 |
| 11-12 09:33 | Left 4 Dead mide tu estrés 🧟 | Secretos de desarrollo *(d)* | el juego te engaña *(d)* | Director IA mide tu estrés | no | 40 s | — | — | — | 1,092 | 23 | 2.1 | 62 % | 24 s | 1 | 0 |
| 11-19 10:11 | Pokémon Rojo tenía un error que daba objetos 🐟 | Secretos de desarrollo | error que se volvió genial | MissingNo duplica objetos | no | 36 s | 11 | 5.8 s | NO PASA | 1,475 | 25 | 1.7 | 61 % | 21 s | 1 | 0 |
| 11-20 10:10 | Street Fighter II no planeó sus combos 🥊 | Secretos de desarrollo | error que se volvió genial | combos nacieron de un bug | no | 35 s | 9 | 5.1 s | PASA | 1,040 | 26 | 2.5 | 61 % | 21 s | 0 | 0 |
| 11-30 10:16 | Mew se coló en Pokémon con solo 300 bytes 🧬 | Secretos de desarrollo | número que no cuadra | Mew cupo en 300 bytes sobrantes | sí | 34 s | 1 | 23.2 s | NO PASA | 1,179 | 14 | 1.2 | 60 % | 20 s | 2 | 0 |
| 11-20 16:05 | Left 4 Dead te vigila mientras juegas 👁️ | Secretos de desarrollo | el juego te engaña | el Director IA te observa | no | 31 s | 7 | 5.0 s | PASA | 1,404 | 28 | 2.0 | 60 % | 18 s | 1 | 0 |
| 11-25 22:15 | Minecraft es más grande que la Tierra 🌍 | Comparaciones | número que no cuadra | mapa ~7 veces la Tierra | no | 35 s | 9 | 5.3 s | NO PASA | 1,332 | 14 | 1.1 | 60 % | 20 s | 0 | 0 |
| 12-02 10:10 | World of Warcraft terminó en una revista médica 🦠 | Conexión con el mundo real | error que se volvió genial | plaga por error usada para estudiar epidemias | no | 39 s | 4 | 22.2 s | NO PASA | 630 | 9 | 1.4 | 60 % | 23 s | 0 | 0 |
| 12-06 10:05 | Pokémon tiene otro número 1 escondido 🔢 | Secretos de desarrollo | número que no cuadra | la lista interna empieza por Rhydon (#112) | no | 32 s | 12 | 4.6 s | PASA | 1,541 | 11 | 0.7 | 60 % | 19 s | 0 | 0 |
| 11-12 16:05 | Hubo mamuts después de las pirámides 🦣 | Comparaciones *(d)* | comparación de tiempo imposible *(d)* | mamuts vivían tras las pirámides | no | 40 s | 4 | 16.6 s | NO PASA | 1,022 | 13 | 1.3 | 59 % | 23 s | 1 | 0 |
| 11-21 16:03 | Silent Hill da miedo por una consola débil 🌫️ | Secretos de desarrollo | secreto de diseño | niebla para ocultar límites | no | 34 s | 8 | 5.6 s | NO PASA | 1,020 | 23 | 2.3 | 59 % | 19 s | 2 | 0 |
| 12-01 16:05 | Zelda aprendió a pelear viendo ninjas 🥷 | Secretos de desarrollo | iba a ser otra cosa | fijar enemigo nació de un show de ninjas | no | 31 s | 3 | 10.6 s | NO PASA | 1,175 | 17 | 1.4 | 59 % | 18 s | 0 | 0 |
| 12-07 11:17 | Pokémon tiene un color que casi nunca sale ✨ | Récords y números | número que no cuadra | shiny 1 de 8,192; Gyarados rojo forzado | no | 35 s | 13 | 4.9 s | PASA | 1,521 | 20 | 1.3 | 59 % | 20 s | 2 | 0 |
| 11-29 12:01 | Metroid te escondió quién era su héroe 🚀 | Historia u origen *(d)* | el juego te engaña *(d)* | la heroína se revela al final | no | 32 s | — | — | — | 822 | 11 | 1.3 | 58 % | 18 s | 0 | 0 |
| 12-05 10:09 | Tetris dio 3,000 vueltas a la Tierra 🚀 | Récords y números | número que no cuadra | un cartucho dio miles de vueltas en órbita | sí | 37 s | 5 | 10.5 s | NO PASA | 1,127 | 22 | 2.0 | 58 % | 21 s | 1 | 0 |
| 11-29 12:25 | Minecraft borra a alguien que nunca existió 👻 | Comunidad y cultura | el juego te engaña | borran en cada parche a Herobrine, que no existe | no | 37 s | 0 | 36.9 s | NO PASA | 1,441 | 20 | 1.4 | 58 % | 21 s | 1 | 0 |
| 11-16 16:03 | Este Game Boy sobrevivió a una guerra 🔥 | Historia u origen | objeto con historia | Game Boy quemado en el Golfo sigue prendiendo | no | 35 s | 11 | 4.6 s | NO PASA | 959 | 13 | 1.4 | 57 % | 19 s | 0 | 0 |
| 11-09 09:09 | November 9, 2026 | — *(d)* | (sin dato) *(d)* | (título con fecha) | no | 40 s | — | — | — | 1,217 | 16 | 1.3 | 57 % | 22 s | 2 | 1 |
| 11-08 13:59 | Mario tiene bigote por culpa de los píxeles 🎮 | Secretos de desarrollo *(d)* | secreto de diseño *(d)* | bigote por falta de píxeles | no | 45 s | — | — | — | 1,684 | 18 | 1.1 | 57 % | 25 s | 0 | 0 |
| 12-09 16:03 | Pokémon Go sumó 144 mil millones de pasos 👟 | Conexión con el mundo real | número que no cuadra | Pokémon Go hizo caminar a un país: miles de millones de pasos extra medidos con pulseras | sí | 37 s | 13 | 5.2 s | PASA | 1,065 | 9 | 0.8 | 57 % | 21 s | 0 | 0 |
| 11-19 16:04 | Metal Gear Solid espiaba tus partidas 💾 | Secretos de desarrollo | el juego te engaña | Psycho Mantis lee tu tarjeta | no | 33 s | 7 | 4.8 s | PASA | 452 | 8 | 1.8 | 55 % | 18 s | 0 | 0 |
| 11-16 16:31 | Crash Bandicoot 2 te ayuda si mueres 🧡 | Secretos de desarrollo | el juego te engaña | más fácil cada vez que mueres | no | 33 s | 10 | 5.1 s | PASA | 1,138 | 16 | 1.4 | 54 % | 17 s | 2 | 0 |
| 11-22 21:04 | Max Payne te ayuda si juegas mal 🎯 | Secretos de desarrollo | el juego te engaña | dificultad baja si juegas mal | no | 33 s | 10 | 7.3 s | NO PASA | 699 | 6 | 0.9 | 54 % | 17 s | 0 | 0 |
| 11-18 16:02 | Doom te miente con tu barra de vida ❤️ | Secretos de desarrollo | el juego te engaña | la barra de vida no dice la verdad | no | 29 s | 7 | 4.7 s | PASA | 1,080 | 23 | 2.1 | 52 % | 15 s | 0 | 0 |
| 11-08 21:11 | Si mueres en Resident Evil 4, el juego se ablanda 🧟 | Secretos de desarrollo *(d)* | el juego te engaña *(d)* | dificultad dinámica | no | 42 s | — | — | — | 1,481 | 41 | 2.8 | 52 % | 21 s | 0 | 0 |
| 11-07 15:50 | Si jugaste PlayStation, agradécele a Nintendo 🎮 | Historia u origen *(d)* | iba a ser otra cosa *(d)* | PlayStation nació de un proyecto con Nintendo | no | 49 s | — | — | — | 1,260 | 25 | 2.0 | 52 % | 25 s | 1 | 0 |
| 12-01 10:12 | Pong se descompuso por ganar DEMASIADO 🪙 | Historia u origen | error que se volvió genial | la máquina 'rota' estaba llena de monedas | no | 33 s | 6 | 10.2 s | NO PASA | 1,074 | 18 | 1.7 | 51 % | 16 s | 0 | 0 |
| 11-21 10:07 | GTA existe gracias a policías locos 🚓 | Secretos de desarrollo | error que se volvió genial | bug de policías agresivos creó el juego | no | 38 s | 9 | 5.8 s | NO PASA | 1,727 | 21 | 1.2 | 51 % | 19 s | 0 | 0 |
| 11-10 09:06 | November 10, 2026 | — *(d)* | (sin dato) *(d)* | (título con fecha) | no | 40 s | — | — | — | 1,017 | 23 | 2.3 | 51 % | 20 s | 1 | 0 |
| 11-26 12:54 | Fortnite te pone bots si juegas mal 🤖 | Secretos de desarrollo | el juego te engaña | bots si juegas mal | no | 34 s | 10 | 5.3 s | NO PASA | 1,029 | 9 | 0.9 | 50 % | 17 s | 1 | 0 |
| 12-05 16:02 | Minecraft esconde una biblioteca prohibida 📚 | Conexión con el mundo real | objeto con historia | biblioteca en Minecraft para leer noticias censuradas | no | 37 s | 4 | 12.2 s | NO PASA | 1,207 | 17 | 1.4 | 50 % | 18 s | 3 | 0 |
| 11-08 15:55 | Oxford es más vieja que el Imperio azteca 🏛️ | Comparaciones *(d)* | comparación de tiempo imposible *(d)* | Oxford antes que Tenochtitlan | no | 42 s | — | — | — | 1,209 | 22 | 1.8 | 50 % | 21 s | 1 | 0 |
| 12-03 16:04 | Atari tuvo un secreto que ni Atari conocía 🥚 | Historia u origen | objeto con historia | programador escondió su nombre: primer huevo de pascua | no | 40 s | 4 | 15.9 s | NO PASA | 1,015 | 12 | 1.2 | 50 % | 19 s | 2 | 0 |
| 11-22 21:11 | Mario Wii termina el nivel por ti 🍄 | Secretos de desarrollo | el juego te engaña | Super Guía juega por ti | no | 34 s | 8 | 6.2 s | NO PASA | 1,062 | 15 | 1.4 | 50 % | 16 s | 1 | 0 |
| 11-17 10:10 | Kirby iba a ser un dibujo temporal 🌸 | Historia u origen | iba a ser otra cosa | Kirby era un placeholder | no | 35 s | 8 | 5.7 s | NO PASA | 1,124 | 13 | 1.2 | 48 % | 16 s | 2 | 1 |
| 12-03 10:10 | Pokémon Rojo se pasó con un millón de manos 🎮 | Comunidad y cultura | número que no cuadra | el chat entero jugó a la vez | sí | 40 s | 3 | 25.5 s | NO PASA | 1,117 | 14 | 1.3 | 47 % | 18 s | 1 | 0 |
| 12-02 16:05 | Mario nació en una hoja de cuaderno 📝 | Secretos de desarrollo | secreto de diseño | niveles dibujados en papel cuadriculado | no | 35 s | 2 | 21.2 s | NO PASA | 1,599 | 19 | 1.2 | 47 % | 16 s | 2 | 0 |
| 11-15 16:04 | Lara Croft iba a ser un hombre 🏺 | Historia u origen | iba a ser otra cosa | protagonista iba a ser hombre | no | 35 s | 10 | 4.1 s | PASA | 1,036 | 24 | 2.3 | 46 % | 16 s | 1 | 0 |
| 12-07 16:03 | Minecraft corre dentro de Minecraft 🧱 | Comunidad y cultura | objeto con historia | computadora de redstone que corre Minecraft | no | 40 s | 14 | 5.4 s | PASA | 1,014 | 9 | 0.9 | 46 % | 18 s | 0 | 0 |
| 11-13 16:02 | Con 23 personas ya se repite un cumpleaños 🎂 | Récords y números *(d)* | número que no cuadra *(d)* | paradoja del cumpleaños | sí | 39 s | 10 | 5.9 s | NO PASA | 1,039 | 10 | 1.0 | 45 % | 17 s | 1 | 0 |
| 11-23 14:46 | Los Sims nacieron de una casa quemada 🔥 | Historia u origen | secreto de diseño | Will Wright perdió su casa en un incendio | no | 36 s | 9 | 6.6 s | NO PASA | 503 | 6 | 1.2 | 44 % | 16 s | 1 | 0 |
| 11-15 10:08 | Tetris no le pagó nada a su creador 🧱 | Historia u origen | número que no cuadra | 0 dólares: era del Estado soviético | no | 36 s | 10 | 4.6 s | PASA | 954 | 13 | 1.4 | 43 % | 15 s | 1 | 0 |
| 11-30 16:01 | Doom tiene monstruos que se traicionan 👹 | Secretos de desarrollo | secreto de diseño | monstruos heridos por otro lo atacan | no | 39 s | 1 | 32.1 s | NO PASA | 1,209 | 24 | 2.0 | 43 % | 16 s | 1 | 0 |
| 11-06 15:37 | El bug más famoso de la historia tenía alas | Historia u origen *(d)* | objeto con historia *(d)* | polilla en la computadora | no | 45 s | — | — | — | 1,147 | 27 | 2.4 | 39 % | 17 s | 1 | 2 |
| 11-09 15:41 | La primera webcam del mundo vigilaba una cafetera ☕️ | Historia u origen *(d)* | objeto con historia *(d)* | webcam de Cambridge | no | 48 s | — | — | — | 17 | 1 | 5.9 | 36 % | 17 s | 0 | 0 |
| 11-24 10:16 | Zelda se llama así por la esposa de un autor 📚 | Historia u origen | secreto de diseño | nombre por Zelda Fitzgerald | no | 38 s | 10 | 4.9 s | NO PASA | 817 | 5 | 0.6 | 35 % | 13 s | 0 | 0 |
| 12-10 10:09 | Super Mario Bros. no cuenta segundos ⏱️ **(muy nuevo)** | Récords y números | número que no cuadra | el reloj no mide segundos: cada número dura 0.4 s | no | 35 s | 16 | 4.9 s | PASA | 1,793 | 33 | 1.8 | — | — | — | — |
| 12-10 16:05 | Bowser iba a ser un buey 🐂 **(muy nuevo)** | Historia u origen | iba a ser otra cosa | el villano se dibujó primero como un buey de una película | no | 38 s | 17 | 4.3 s | PASA | 1,006 | 12 | 1.2 | — | — | — | — |
| 12-11 11:56 | Mario 64 pide 70 estrellas y se pasa con 0 ⭐ **(muy nuevo)** | Comunidad y cultura | número que no cuadra | el salto largo hacia atrás atraviesa la escalera de las 70 estrellas | sí | 39 s | 18 | 4.8 s | PASA | 1,059 | 15 | 1.4 | — | — | — | — |
| 12-11 16:14 | Pokémon Rojo tiene un ataque al revés 🔄 **(muy nuevo)** | Secretos de desarrollo | lo has hecho mal toda la vida | Foco Energía divide tus críticos entre 4 en vez de multiplicarlos | no | 34 s | 17 | 3.1 s | PASA | 56 | 0 | 0.0 | — | — | — | — |

Promedio del canal (67 Shorts con 48 h+, sin la webcam): **60 % visto**, **~1,186 vistas**, **1.49 likes por cada 100 vistas**, **0.96 suscriptores** por Short.

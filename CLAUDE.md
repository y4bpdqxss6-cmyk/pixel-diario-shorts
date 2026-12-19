# Pixel Diario: producción de Shorts

Este repo guarda la producción de los YouTube Shorts del canal Pixel Diario: cada video (`shorts/*.mp4`), sus notas y guion (`shorts/notas/`), las estadísticas (`shorts/ESTADISTICAS.md`) y el motor de respaldo (`shorts/notas/motor-respaldo/`).

## Antes de escribir cualquier guion, título o descripción

Sigue **[shorts/GUIA-GANCHOS.md](shorts/GUIA-GANCHOS.md)**. Ahí están las fórmulas de gancho, la plantilla segundo a segundo, las reglas de título y un banco de guiones listos. Estas reglas mandan sobre cualquier costumbre anterior del canal.

Resumen obligatorio (aplica aunque no abras la guía):

1. **Título:** nunca la fecha ni el nombre del archivo. Siempre una afirmación rara con un nombre famoso, de menos de 50 caracteres (ej. "Mario Kart hace trampa por ti 🏁").
2. **Primera frase** (2-3 s, 8-12 palabras): el nombre famoso en las primeras 3 palabras y una afirmación rara. Nada de "Hola", "Hoy", "¿Sabías que?", logo ni intro.
3. **Usa una de las 8 fórmulas:** el juego te engaña / iba a ser otra cosa / error que se volvió genial / comparación de tiempo imposible / número que no cuadra / lo has hecho mal toda la vida / objeto con historia / secreto de diseño.
4. **Texto en pantalla del gancho:** 3-5 palabras que se entiendan sin sonido.
5. **No des la respuesta en el gancho:** el porqué llega después del segundo 20.
6. **Giros** con "pero..." / "y eso no es lo más raro" cada 2-3 frases.
7. **Algo nuevo en pantalla cada 2-4 s;** movimiento desde el cuadro 1 (la mascota reaccionando o un zoom), nunca un fondo quieto. Se mide después del render con `bash /home/claude/pixel-diario-shorts/shorts/medir_ritmo.sh short.mp4`; si dice NO PASA, se parten las tomas largas y se renderiza otra vez (ver el checklist de la guía).
8. **Duración 20-40 s** (unas 85-100 palabras para 35 s; más de 110, corta). Un solo dato por Short.
9. **Cierre en bucle:** la última frase regresa a la primera. Nunca "suscríbete" ni "dale like"; como mucho una pregunta corta para comentar.
10. **3 de cada 4 Shorts sobre videojuegos famosos con un secreto;** serie fija "El juego te ayuda en secreto". Historia y otros temas, máximo 1 de cada 4.
11. **Antes de escribir, busca outliers:** Shorts del nicho con 3 veces o más las vistas normales de su canal; copia su estructura de gancho, no su tema.
12. **Series de 2 partes, 2 veces por semana** (lunes y jueves; mañana = Parte 1, noche = Parte 2): mismo juego, dato distinto en cada parte, "(Parte N)" en el título y chip en pantalla. Ver "Series de 2 partes" en la guía. Es la excepción a "nunca dos Shorts del mismo tema el mismo día".
13. **Sábado en la mañana: Short que responde un comentario** del público, si hay uno bueno (ver la guía). Nunca el nombre ni la foto de quien comentó.
14. **En el aviso de cada Short a Dany, agrega "Video relacionado: título (enlace)"** para que él lo enlace en la app (ver "Video relacionado" en la guía).
15. **Prueba hasta el 26 dic (ver "Prueba de gancho y duración" en la guía):** lo más fuerte en el cuadro 0, segundos 3-8 sin contexto (segunda sorpresa), y los días pares los Shorts duran 25-30 s. Anota "Prueba corta: sí/no" en la nota.
16. **Cada Short se piensa también para un video largo:** en su nota va el bloque "Video largo:" (juego, secreto en 6-8 palabras, frase puente de entrada, grupo), se entiende solo sin mencionar otros videos y no pone nada importante en las orillas. Ver la guía.
17. **Horario (Dany, 12 dic, con la gráfica de Studio "Cuándo están tus usuarios en YouTube"):** el público está más activo de 12 pm a 8 pm hora del Este, con el pico de 6 a 8 pm, y desde las 11 am los fines de semana. Las tareas corren a las 11:13 am (mañana) y 4:13 pm (noche) hora del Este para que Zapier publique cerca de las 11:30 am y 4:30 pm, justo antes de que suba la audiencia. Si se usa el respaldo de Metricool, programa a las 11:30 am (mañana) y 4:30 pm (noche) del MISMO día, hora del Este; esto manda sobre la línea HORA del paso 9 de las tareas.
18. **Todo personaje se dibuja por lo que ES (regla de Dany, 15 dic; no quitar):** antes de dibujar, identifica en qué se basa cada personaje que menciona el guion y dibuja eso, con diseño propio: animal → `animal()` del animal real en colores naturales (Pikachu → ratón, Charizard → dragón, Bowser → tortuga, Yoshi → lagartija/dinosaurio, Sonic → erizo, Kirby → bolita/criatura redonda); persona → `persona()` del oficio (Mario → plomero, Link → explorador con espada, Samus → soldado con armadura); objeto o máquina → el objeto real. Nunca una `criatura()` genérica que no se parezca al concepto, y nunca los colores y rasgos firma del personaje (regla 7 de "Estilo de ilustración"). Escribe en la nota del Short una línea "Base: personaje → lo que se dibujó" por cada personaje.
19. **Semana de prueba GTA VI (Dany, 18 dic; del 19 al 25 dic, fecha del día en que sale, America/Matamoros):** YouTube le recomendó a Dany hacer Shorts de GTA VI y es lo que más pega en los outliers. Cada día **un Short es de GTA VI**: el de la mañana, menos el sábado (la mañana es el Short que responde un comentario, así que GTA VI va en la noche); el lunes 21 y el jueves 24 la serie de 2 partes es de GTA VI (los dos Shorts). Esto es una excepción a la regla de variedad (paso 4c de las tareas) y a "un mismo juego no seguido" solo para GTA VI y solo esta semana; la regla del truco sí aplica (cada Short de GTA VI con un dato distinto). **Datos:** solo de fuentes confiables (Rockstar Newswire o la página oficial, y medios grandes: IGN, Eurogamer, GameSpot, Kotaku, Polygon, 3DJuegos, Vandal), dos fuentes por dato; nada de filtraciones, rumores, TikToks ni "teorías". Si un dato no tiene dos fuentes, no va. **Dibujo:** reglas 7 y 18 (personas por lo que son: pareja de ladrones, policía, conductor; ciudad tropical con palmeras genérica; nunca logos, letras ni diseños del juego). En la nota del Short anota "Prueba GTA VI: sí". Los guiones de la cola para esos días los escribe la tarea de la noche siguiendo esto.
20. **Tomas en 3D (Dany, 19 dic; no quitar):** el canal empieza a usar render 3D con personajes adultos, no infantiles. Antes de escribir `guion.py`, revisa si hay una toma 3D lista que muestre lo mismo que el guion (`noticias-bots/shorts/motor3d/tomas/listas/`) y colócala en el gancho o en la revelación. Transición de 2D a 3D solo cuando se vea bien y máximo una por Short. Nunca renderices en Blender durante la producción ni fuerces una toma que no encaja. Ver "Tomas en 3D" en la guía y `shorts/ESTILO-3D.md`. Anota "Render 3D: sí (toma, segundos) / no" en la nota.

Antes de programar la publicación, sigue también la sección "Aprendizajes de estadísticas" de [shorts/INSTRUCCIONES-SHORTS.md](shorts/INSTRUCCIONES-SHORTS.md) (horas, separación entre Shorts, títulos).

Antes de renderizar, pasa el checklist de la sección "Checklist antes de producir" de la guía, y anota en las notas del Short qué fórmula de gancho usaste.

Antes de elegir tema, si hay guiones en shorts/cola/, usa el más antiguo tal cual y luego muévelo a shorts/cola/usados/.

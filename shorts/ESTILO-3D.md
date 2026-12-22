# Estilo y seguimiento del 3D — Pixel Diario

Seguimiento propio del 3D, igual que `ESTILO-ILUSTRACION.md` para el dibujo 2D. Lo mantiene la tarea "Shorts — mejorar el modelado 3D" (lunes, miércoles y viernes, 8:57 pm hora del Este; aprobada por Dany el 19 dic). Motor: `noticias-bots/shorts/motor3d/` (Blender). Pedido de Dany, 19 dic 2026.

## Lo que pidió Dany (no quitar)

1. **Empezar a usar render 3D** y guardar lo que se use seguido, para solo colocarlo en los siguientes videos.
2. **El estilo depende del juego (19 dic, tarde):** *cubitos* para juegos de píxeles (8 y 16 bits); *realista* para GTA, Resident Evil, Mass Effect y parecidos; *animado* para juegos animados o para toda la familia, como los de Nintendo en 3D. Un solo estilo por Short.
   **En el estilo realista, nada infantil:** personas adultas con proporciones reales, ropa de tela y gestos discretos. Nada de ojos gigantes, cabezas enormes ni colores de juguete.
3. **Transición de 2D limpio a 3D**: se ve muy bien, pero **solo cuando se vea bien** (la toma 3D muestra lo mismo que la 2D). Nunca por costumbre ni más de una por Short.
4. El modelado 3D lleva **su propio seguimiento de mejoras**.

## Reglas que no se rompen

- Todo genérico e inventado: ningún personaje, logo, vehículo ni lugar de un juego, y nadie parecido a una persona real (las caras salen de una semilla). Siempre vestidos, siempre adultos.
- Solo material propio o CC0, con su licencia guardada en `motor3d/datos/`. No instalar programas externos nuevos sin que Dany lo apruebe: solo `bpy` (Blender) y Pillow.
- La mascota del canal sigue siendo el robotito con cabeza de monitor; en 3D va en metal pintado y vidrio.
- Un cambio en la biblioteca se prueba con las tomas que ya existen antes de guardarse.

## Catálogo (lo que ya se puede colocar)

| Qué | Cómo | Estado |
|---|---|---|
| Personas | `L.persona("ladron")`, `ladrona`, `civil`, `civila`, `detective`, `ejecutiva`, `plomero`, `programador` | 19 dic |
| Variantes | cualquier dato cambia: `L.persona("civil", edad=55, peso=.7, ropa="male_casualsuit05", semilla=77)` | 19 dic |
| Poses | `quieto camina corre salta flota agachado festeja apunta brazos_cruzados` | 19 dic (las 3 últimas sin revisar de cerca) |
| Caras | `sonrie habla sorpresa enojo miedo duda parpadea`, de 0 a 1 y combinables | 19 dic |
| Lugar | `L.calle_noche()`: avenida mojada, edificios, postes y palmeras | 19 dic |
| Objetos | `L.Portal()`, `L.Mascota()`, `L.poste()`, `L.palmera()` | 19 dic |
| Luz y cámara | `L.luces_cine()`, `L.camara(pos, mira, lente, foco, f)`, `L.brillo_final()` | 19 dic |
| **Cubitos: biblioteca** | `import cubitos as K` (`motor3d/cubitos.py`). `K.nueva()`, `K.plano_a_3d(m)` (0 plano de 8 bits → 1 plástico 3D) | 21 dic |
| Cubitos: mundo | `K.mundo_cubitos("noche"\|"dia", plataformas=[(x0, x1, alto)], cerros_, pinos_, nubes_)`; piezas sueltas `suelo plataforma cerros pinos nubes luna sol estrellas` | 21 dic |
| Cubitos: personajes | `K.Sprite("pato"\|"plomero"\|"explorador"\|"criatura"\|"dragon"\|"nave"\|"mira", pos, escala)`; `.muestra(i)` cambia de cuadro (el pato aletea con 0/1). Uno nuevo = un mapa de texto en `K.PERSONAJES` | 21 dic |
| Cubitos: cuarto de los 90 | `K.cuarto_90()` (duela, papel a rayas, ventana, tapete), `K.sillon(pos)`, `K.Tele(pos, rot, imagenes)` (la pantalla enseña cuadros de otra toma con `.muestra(i)`), `K.consola()`, `K.Control(pos, padre)` (`.luz(1)` ilumina la cruceta), `K.pistola_juguete()`, `K.cable(puntos)`, `K.librito()`, `K.flecha()`, paleta `"cuarto"` | 21 dic (noche) |
| Cubitos: personas | `K.PersonaCubitos(pos, piel, pelo, camisa, franja, pantalon, tenis, pelo_largo)` sentadas; `.cara('feliz'\|'seria'\|'enojo'\|'sorpresa')`, `.brazos(izq, der)` (x = -1.4 al frente, -2.6 arriba). Ojo: nunca camisa turquesa con pantalón azul (se parecería a un personaje famoso de cubos) | 21 dic (noche) |
| Cubitos: objetos | `K.MascotaCubitos()`, `K.moneda(x, y)`, `K.gema(x, y)`, `K.gelatina(x)`, `K.letrero("PUNTOS", color, grupo, x, y)` | 21 dic |
| Cubitos: luz y cámara | `K.luces(pal)`, `K.camara().pon(m, fx, fy, az, el, …)` (de frente y lejos = plano → en esquina y cerca), `K.hud_frente()`, `K.ajustes()`, `K.renderiza()` | 21 dic |

**Tomas ya renderizadas** (`motor3d/tomas/listas/`): `portal-ladron` (4.8 s: el portal se traga a una persona, la escupe y camina a la cámara), `retro-cubitos` (6 s: juego de 8 bits que se vuelve 3D; la favorita de Dany), `portal-animado` (5 s: la acción del portal con figura de juguete), `pato-esquiva` (cubitos, 4.5 s: un pato de 8 bits esquiva tres disparos de una mira —arriba, abajo y hacia un lado— y el mundo se vuelve 3D en cámara lenta; sirve para cualquier "algo vuela y lo persiguen" de un juego de píxeles).

| Estilo | Toma de ejemplo | Código | Qué tan listo está |
|---|---|---|---|
| Cubitos | `retro-cubitos`, `pato-esquiva`, Short completo de Duck Hunt (`2026-12-22-2-duck-hunt-segundo-control-a` … `-f`) | `cubitos.py` + `tomas/retro_cubitos.py`, `tomas/pato_esquiva.py`, `tomas/duckhunt_3d.py` | biblioteca de funciones, 2 mundos (noche y día) y cuarto de los 90, 7 personajes/objetos, personas sentadas + mascota |
| Realista | `portal-ladron` | `lib3d.py` + `tomas/portal_ladron.py` | 8 personas, calle, portal, mascota |
| Animado | `portal-animado` | `tomas/portal_animado.py` | un solo personaje (ladrón); falta pasarlo a funciones |

## Cómo se usan en un Short

```python
def esc_A(F, t, lt, e):                         # 2D normal y, en el s 1.2, se rompe en losetas y aparece el 3D
    losetas3d(F, "portal-ladron", lt, lambda f: escena_2d(f, t, lt), t, t0=1.2, dur=0.9)
def esc_B(F, t, lt, e):                         # solo la toma 3D, desde su segundo 2.4
    if not clip3d(F, "portal-ladron", lt + 2.4): escena_2d(F, t, lt)
```

El gancho, los letreros y los subtítulos van encima como siempre. La mascota 2D no sale en esos cuadros.

## Cómo se mide

En la nota de cada Short: "Render 3D: sí (toma, segundos) / no". Con 4 o más Shorts con 3D y más de 48 horas, comparar % que se queda, % visto y la caída del s 4 al 8 contra los que son solo 2D del mismo tipo de tema. Hasta entonces no hay conclusión.

**Estado al 21 dic:** 1 Short con 3D (GTA VI portal 2002, 19 dic). Faltan datos: se necesitan 4 con más de 48 horas.

## Mejoras pendientes (de más a menos impacto)

**Hecho el 21 dic:** el mundo de cubitos ya es una biblioteca (`cubitos.py`), ver el registro.

**Siguiente (no es prioridad marcada por Dany; va primero porque el animado es el más atrasado, con un solo personaje): estilo animado como funciones.** `persona_animada("plomero")`…: cuerpo, ojos y ropa de figura de juguete, con 6 a 8 oficios y 3 lugares de colores vivos, sin parecerse a ningún personaje.

1. **Manos:** quedan como garra en reposo; dedos relajados y pulgar natural.
2. **Caminar y correr:** el pie resbala un poco; falta que se apoye de verdad (cinemática inversa) y que el peso pase de una pierna a otra.
3. **Ropa del canal:** sudadera con capucha, chamarra de cuero y uniforme de policía genérico (hoy el ladrón lleva camisa).
4. **Piel y pelo:** poros, barba corta y brillo natural; el pelo son láminas y de cerca se nota.
5. **Más lugares:** playa de día, interior de tienda, oficina, azotea, cuarto de los 90 con consola.
6. **Objetos para GTA VI:** coche y moto genéricos, helicóptero, maletín, celular (existen en 2D, faltan en 3D).
7. **Cubitos, lo que sigue:** cuarto de los 90 con tele y consola genérica en cubitos (lo piden los guiones de clásicos con "lo jugabas en…"), personas sentadas en sillón, control y pistola de juguete genéricos, y un mundo de 16 bits (más colores y sombreado por cubito). Más animales en cubitos (perro, gato, pez, tortuga, ratón) para la regla 18.
8. **Animales en 3D.**
9. **Gorro:** pegarlo mejor a la cabeza por los lados.
10. **Velocidad:** 12 s por cuadro en el campo y 20-35 s en el cuarto; un Short completo en 3D tarda unas 4 horas. Probar menos muestras con buen filtro y quitar cubitos que no se ven (piso y paredes del cuarto son lo más pesado).
11. **Personas de cubitos:** caras más expresivas (enojo se lee poco de lado), manos y pies con más forma, y personas de pie que caminen.

## Registro de cambios

### 2026-12-21 (noche) — primer Short COMPLETO en 3D ✅ guardado
- **Qué:** Dany pidió que el Short de Duck Hunt (22 dic, #2) vaya completo en 3D con transición. Se hicieron 7 tomas de cubitos (`tomas/duckhunt_3d.py`, escenas A, B, C, D, E1, E2 y F; cerca de 27 s en total) y el guion de la cola dice cuál va en cada toma. Una sola transición: losetas de 2D a 3D en el s 1.2 del gancho.
- **Piezas nuevas:** cuarto de los 90 (piso, paredes, ventana, tapete), sillón, tele de bulbo cuya pantalla enseña cuadros de otra toma, consola, control con cruceta que se ilumina, pistola de juguete, cable, manual, flecha y personas sentadas de cubitos con 4 caras y brazos que se mueven.
- **Intentos:** (1) la primera pareja (camisa turquesa, pantalón azul, cabeza cuadrada) se parecía a un personaje famoso de un juego de cubos: cambiada a suéter vino con franja y pantalón caqui, y blusa morada con pantalón oscuro. (2) Los lentes parecían antifaz: quitados. (3) Con la tele y el sillón frente a frente no se pueden ver las dos caras a la vez: la cámara empieza en la pantalla y le da la vuelta a la tele hasta quedar detrás. (4) El manual visto desde arriba quedaba tapado por el sillón: ahora la cámara empieza baja, de frente.
- **Más intentos:** (5) la pantalla de la tele reflejaba la luz de la tele como una bola blanca y la cámara arrancaba detrás de la cabeza de una persona (cuadro negro): sin reflejo de esa luz y cámara más pegada a la pantalla; se volvieron a hacer los primeros 80 cuadros de B. (6) El festejo cruzaba los brazos sobre la cara (parecía llanto): ahora abre los brazos hacia afuera; E2 rehecha. (7) Las flechas de los lados se salían del cuadro en D: la cámara sigue al pato; la flecha izquierda todavía queda pegada a la orilla.
- **Velocidad:** el cuarto tarda 35 s por cuadro a 540 px con 10 muestras; las tomas del cuarto (B, C, E2, F) se hicieron a 486 px con 8 muestras (unos 20 s por cuadro) y se pasan a 1080 × 1920. Un Short completo en 3D son unas 4 horas de render en esta máquina.
- **Prueba:** cuadros de prueba de cada escena revisados a tamaño completo antes del render; vista previa de todo el Short en `ilustracion/2026-12-21-3d/vista-previa-short-completo.mp4`. Falta: probar las losetas del s 1.2 con el gancho 2D real (lo revisa la producción).
- La toma suelta del pato que se hizo antes en la noche se llama ahora `pato-esquiva` (sirve como toma general).

### 2026-12-21 — mundo de cubitos como biblioteca + toma del pato ✅ guardado
- **Qué:** la toma favorita (`retro_cubitos.py`) se partió en piezas reutilizables en `motor3d/cubitos.py`: mundo por mapa (`mundo_cubitos`, con paleta de noche y una nueva de **día**), `Sprite` para cualquier personaje dibujado como mapa de texto, mascota, monedas, gema, letreros, luces y la cámara que pasa de plana a 3D. `retro_cubitos.py` ahora solo coloca piezas (de 199 a 53 líneas).
- **Personajes nuevos en cubitos** (todos inventados): pato real (2 cuadros de aleteo), plomero (gorro naranja y overol gris verdoso, sin bigote ni colores famosos), explorador (sombrero de ala ancha y mochila, nada de túnica verde), criatura redonda turquesa (no rosa), dragón verde con alas moradas (no naranja), nave turquesa y amarilla, y mira de tiro genérica. Galería: `tomas/galeria_cubitos.py`.
- **Toma nueva:** `pato-esquiva` (`tomas/pato_esquiva.py`), hecha primero para el Short de Duck Hunt de mañana: plano de 8 bits → esquive en cámara lenta → 3D, con destellos y plumitas.
- **Por qué:** PRIORIDAD de Dany (19 dic) y el guion de Duck Hunt de mañana pedía una toma de cubitos con algo volando.
- **Intentos:** (1) la mira seguía al pato pegada y lo tapaba siempre en 3D; ahora apunta a donde estará el pato en cada disparo, se queda ahí un momento y luego salta al siguiente. (2) Con la cámara mirando al suelo, el pato quedaba cortado al acercarse a la cámara en el tercer esquive; la cámara ahora mira a la profundidad del pato. (3) El cuerpo gris salía casi blanco con el sol de día; oscurecido. (4) La cola negra salía verde por detrás (la "tapa" del ojo); el ojo tiene ahora su propia letra.
- **Prueba:** 5 cuadros de `retro-cubitos` con el código nuevo (plano, giro, 3D y confeti) idénticos píxel por píxel a los del código anterior (diferencia 0). Imagen: `ilustracion/2026-12-21-3d/antes-despues.jpg`.

### 2026-12-19 (tarde) — tres estilos según el juego ✅ guardado
- Dany decidió conservar los tres. La prueba animada quedó guardada como toma reutilizable.

### 2026-12-19 — primera versión ✅ guardado
- **Antes:** ladrón de esferas y cilindros, cabeza de un tercio del cuerpo, ojos de caricatura. **Ahora:** persona adulta con esqueleto de 163 huesos, ropa, piel y gestos (`ilustracion/2026-12-19-prueba-3d/personajes-antes-despues.jpg`).
- **Transición:** `losetas3d()` en `motor.py`. El cuadro 2D se queda idéntico hasta que se parte.
- **Intentos:** (1) hacer la transición dentro de Blender cambiaba los colores del cuadro 2D; ahora se hace en el motor 2D. (2) Los datos del cuerpo vienen como diferencias, no como valores: al leerlos mal salían una línea en la frente y hombros en pico. (3) El aro del portal salía blanco quemado; bajado a un tercio. (4) El pañuelo copiaba la boca abierta; ahora no sigue los gestos.
- **Prueba:** Pokémon número cero con el motor nuevo: 10 cuadros (incluidas transiciones) idénticos a los del motor anterior.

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
| Poses | `quieto camina corre salta flota agachado festeja apunta brazos_cruzados`, **`sentado` y `maneja`** (manos al volante) | 19 dic (las 3 de en medio sin revisar de cerca); sentado/maneja 23 dic |
| Caras | `sonrie habla sorpresa enojo miedo duda parpadea`, de 0 a 1 y combinables | 19 dic |
| Lugar | `L.calle_noche()`: avenida mojada, edificios, postes y palmeras | 19 dic |
| Lugar de día | `L.calle_dia()`: la misma avenida de día, asfalto seco, edificios color pastel de ciudad tropical, palmeras | 23 dic |
| **Coche** (realista) | `c = L.Coche(pos, giro, color)`: compacto genérico de 2 puertas, sin marca ni placas, con cabina por dentro (asientos, tablero, volante, llave). `c.rompe(t)` la ventana del conductor estalla en 64 pedazos (None = entera), `c.tablero(1)` foquito rojo, `c.anima(t, sacude)` el motor tose y tiembla. Quien maneja: `p = L.persona(...)`, `p.pose("maneja")`, girada -90° y con la cadera en (0.24, -0.38, 0.48) del coche (ver `tomas/coche_sin_arrancar.py`) | 23 dic |
| Objetos | `L.Portal()`, `L.Mascota()`, `L.poste()`, `L.palmera()` | 19 dic |
| Luz y cámara | `L.luces_cine()`, `L.camara(pos, mira, lente, foco, f)`, `L.brillo_final()` | 19 dic |
| **Cubitos: biblioteca** | `import cubitos as K` (`motor3d/cubitos.py`). `K.nueva()`, `K.plano_a_3d(m)` (0 plano de 8 bits → 1 plástico 3D) | 21 dic |
| Cubitos: mundo | `K.mundo_cubitos("noche"\|"dia", plataformas=[(x0, x1, alto)], cerros_, pinos_, nubes_)`; piezas sueltas `suelo plataforma cerros pinos nubes luna sol estrellas` | 21 dic |
| Cubitos: personajes | `K.Sprite("pato"\|"plomero"\|"explorador"\|"criatura"\|"dragon"\|"nave"\|"mira", pos, escala)`; `.muestra(i)` cambia de cuadro (el pato aletea con 0/1). Uno nuevo = un mapa de texto en `K.PERSONAJES` | 21 dic |
| Cubitos: cuarto de los 90 | `K.cuarto_90()` (duela, papel a rayas, ventana, tapete), `K.sillon(pos)`, `K.Tele(pos, rot, imagenes)` (la pantalla enseña cuadros de otra toma con `.muestra(i)`), `K.consola()`, `K.Control(pos, padre)` (`.luz(1)` ilumina la cruceta), `K.pistola_juguete()`, `K.cable(puntos)`, `K.librito()`, `K.flecha()`, paleta `"cuarto"` | 21 dic (noche) |
| Cubitos: personas | `K.PersonaCubitos(pos, piel, pelo, camisa, franja, pantalon, tenis, pelo_largo)` sentadas; `.cara('feliz'\|'seria'\|'enojo'\|'sorpresa')`, `.brazos(izq, der)` (x = -1.4 al frente, -2.6 arriba). Ojo: nunca camisa turquesa con pantalón azul (se parecería a un personaje famoso de cubos) | 21 dic (noche) |
| Cubitos: objetos | `K.MascotaCubitos()`, `K.moneda(x, y)`, `K.gema(x, y)`, `K.gelatina(x)`, `K.letrero("PUNTOS", color, grupo, x, y)` | 21 dic |
| Coche, más | `L.Coche(..., viejo=True)` pintura sin brillo; `c.sienta(p)` sienta a alguien al volante (tiembla con el coche); `c.luces(f)` faros y calaveras de ese coche; `c.seguro` (seguro de la puerta que sube) | 24 dic |
| **Mar, lancha y moto** (realista) | `M = L.mar()` mar con olas de verdad (`M.anima(t)`), `L.playa(y)` arena con palmeras, `la = L.Lancha(pos, franja)` (`la.sube(p)` de pie al timón, `la.pon(pos, cabeceo, alabeo)`), `L.Moto(pos, giro, color)`, `L.marcador(pos)` flecha de objetivo genérica | 24 dic |
| Utilidades | `L.tubo(puntos, r, mat)` cables y barandales; `L.hueso_mundo(p, "wrist.R")` para poner objetos en la mano | 24 dic |
| **Animado: biblioteca** | `import animado as A` (`motor3d/animado.py`, usa lib3d). `A.PersonaAnimada(oficio, pos, alto, semilla, piel=, pelo=)`: figura de juguete con cara grande, ojos con brillo, chapitas y ropa de su oficio. 10 oficios: `plomero explorador cocinera bombera policia cientifica granjero piloto ladron gamer` (uno nuevo = una línea en `A.OFICIOS`) | 23 dic |
| Animado: gestos y caras | `p.anima(t, gesto)`: `quieto saluda camina corre festeja sorpresa duda apunta asustado` (siempre respira y parpadea); `p.cara("feliz"\|"sorpresa"\|"duda"\|"enojo"\|"triste", k)` | 23 dic |
| **Animado: mascota del canal** | `m = A.MascotaAnimada(pos, alto)`: el robotito con cabeza de monitor en plástico de juguete (cuerpo morado, monitor lila, ojos cian que brillan, antena amarilla, manos y pies rosas). `m.anima(t, "quieto"\|"saluda"\|"festeja"\|"salta"\|"apunta"\|"sorpresa")`, `m.cara("feliz"\|"sorpresa"\|"duda")` | 25 dic |
| **Animado: animales (regla 18)** | `a = A.AnimalAnimado(especie, pos, alto)` en colores naturales: `raton` (gris, no amarillo), `tortuga` (caparazón liso café, sin picos), `erizo` (café, no azul), `lagartija` (verde olivo, 4 patas, sin silla), `dragon` (verde azulado con alitas moradas, no naranja), `bolita` (menta, no rosa). `a.anima(t, "quieto"\|"camina"\|"salta"\|"festeja"\|"sorpresa")`, `a.cara(...)`. Uno nuevo = una entrada en `A.ANIMALES` y su `_arma_<especie>`. Galería: `tomas/galeria_animales.py` | 25 dic |
| Animado: lugares y luz | `A.parque_dia()` (pasto, camino, cerros, árboles de bolita, nubes, flores), `A.calle_atardecer()` (la ciudad de juguete de `portal-animado`), `A.luces_estudio(centro)`. Galería: `tomas/galeria_animado.py` | 23 dic |
| **Cubitos: verduras y transformaciones** | `g, hojas = K.nabo(r, raiz=)` nabo real (blanco y morado, hojas que se agitan aparte). `K.cubitos_de(personaje, cuadro)` da los cubitos de un sprite; `X = K.Desarme(D, padre, semilla=, fuerza=, sube=)` y `X.pon(u)` (0 armado → 1 volando, de arriba abajo, girando): **A se deshace y se arma B** con `A.pon(k)` y `B.pon(1 - k)` en el mismo lugar. `K.Barrido(DA, DB)` repinta a un personaje de arriba abajo con una línea de luz (`.pon(u)`) | 25 dic |
| **Cubitos: personas de pie** | sprites nuevos en `K.PERSONAJES`: `plomero_jala` (0 agachado jalando, 1 cargando algo sobre la cabeza), `vecina` (brazos arriba, cargando) y `K.peleador(camisa, pantalon, piel, pelo, izquierda)` (0 guardia, 1 salto; sin cinta ni traje de karate). `K.espejo(filas)` voltea cualquier mapa | 25 dic |
| **Cubitos: desierto** | paleta `"desierto"` (arena, mesas rojizas, cielo cálido) para `K.mundo_cubitos("desierto", pinos_=())` + `K.cactus(lista)`. `mundo_cubitos(..., hondo=40)` tierra más honda (para cámaras bajas) y `tapa_cerros=True` (sin puntitos de cielo entre los cubitos de los cerros en el plano) | 25 dic |
| Cubitos: luz y cámara | `K.luces(pal)`, `K.camara().pon(m, fx, fy, az, el, …)` (de frente y lejos = plano → en esquina y cerca), `K.hud_frente()`, `K.ajustes()`, `K.renderiza()` | 21 dic |

**Tomas ya renderizadas** (`motor3d/tomas/listas/`): `portal-ladron` (4.8 s: el portal se traga a una persona, la escupe y camina a la cámara), `retro-cubitos` (6 s: juego de 8 bits que se vuelve 3D; la favorita de Dany), `portal-animado` (5 s: la acción del portal con figura de juguete), `pato-esquiva` (cubitos, 4.5 s: un pato de 8 bits esquiva tres disparos de una mira —arriba, abajo y hacia un lado— y el mundo se vuelve 3D en cámara lenta; sirve para cualquier "algo vuela y lo persiguen" de un juego de píxeles), `2026-12-24-1-gta-vi-robar-coches` (realista, 4 s, código `tomas/coche_sin_arrancar.py`: de día, la ventana de un coche genérico estalla hacia la cámara, adentro una persona gira la llave tres veces, el coche tiembla, el foco rojo parpadea y no arranca; ella voltea a la cámara. Sirve para cualquier "robar / prender un coche"). **Nuevas 25 dic (cubitos):** `2026-12-26-1-mario-2-otro-juego` (5 s, `tomas/nabo_jalon.py`: plano de 8 bits, un plomero jala un nabo enorme del pasto, sale disparado en cámara lenta, el mundo se vuelve 3D, lo atrapa sobre la cabeza y se transforma en otra persona con el mismo nabo; sirve para "arrancar / sacar algo del suelo" y para cualquier "este personaje en realidad era otro") y `2026-12-26-2-street-fighter-mismo-luchador` (4.5 s, `tomas/dos_iguales.py`: dos peleadores iguales en un desierto saltan a la vez, el mundo se vuelve 3D y a uno lo repintan de otro color; sirve para cualquier "dos iguales / versión de otro color / jugador 1 contra 2").

| Estilo | Toma de ejemplo | Código | Qué tan listo está |
|---|---|---|---|
| Cubitos | `retro-cubitos`, `pato-esquiva`, Short completo de Duck Hunt (`2026-12-22-2-duck-hunt-segundo-control-a` … `-f`), `2026-12-26-1-mario-2-otro-juego`, `2026-12-26-2-street-fighter-mismo-luchador` | `cubitos.py` + `tomas/retro_cubitos.py`, `tomas/pato_esquiva.py`, `tomas/duckhunt_3d.py`, `tomas/nabo_jalon.py`, `tomas/dos_iguales.py` | biblioteca de funciones, 3 mundos (noche, día y desierto) y cuarto de los 90, 10 personajes/objetos (con personas de pie), nabo, transformación (desarme) y repintado (barrido), personas sentadas + mascota |
| Realista | `portal-ladron`, `2026-12-24-1-gta-vi-robar-coches` | `lib3d.py` + `tomas/portal_ladron.py`, `tomas/coche_sin_arrancar.py` | 8 personas (de pie, caminando y sentadas al volante), calle de noche y de día, coche genérico, portal, mascota |
| Animado | `portal-animado`, galería de oficios, galería de animales | `animado.py` + `tomas/galeria_animado.py`, `tomas/galeria_animales.py` (`tomas/portal_animado.py` todavía tiene su propio código) | 10 oficios con 9 gestos y 5 caras, **la mascota del canal y 6 animales de juguete** (25 dic), 2 lugares (parque de día y calle al atardecer); todavía sin una toma real de un Short |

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

**Estado al 25 dic (noche):** 4 Shorts con "Render 3D: sí" en su nota (GTA VI portal 2002, 19 dic; Duck Hunt segundo control, 22 dic; GTA VI robar coches y GTA VI misión, 24 dic). Solo 2 tienen más de 48 horas (los del 24 llevan unas 30 horas), así que **todavía faltan datos**: la primera comparación se puede hacer a partir del 27 dic. Mientras, no hay conclusión.

**Estado al 23 dic:** 2 Shorts con "Render 3D: sí" en su nota (GTA VI portal 2002, 19 dic; Duck Hunt segundo control, 22 dic, que todavía no cumple 48 horas). Faltan datos: se necesitan 4 con más de 48 horas, así que todavía no hay comparación contra los de solo 2D.

## Mejoras pendientes (de más a menos impacto)

**Hecho el 25 dic:** el estilo animado ya tiene la mascota del canal y 6 animales de juguete (regla 18); cubitos tiene personas de pie, nabo, transformación, repintado y desierto. Ver el registro.

**Hecho el 23 dic:** el estilo animado ya es una biblioteca (`animado.py`, 10 oficios, 2 lugares) y el realista tiene coche genérico, ciudad de día y persona sentada al volante. Ver el registro.

1. **GTA VI, lo que piden los guiones:** lancha y mar de día (el guion del 24 #2 pedía una lancha saltando una ola), moto genérica, helicóptero, celular y maletín en 3D. El coche ya existe: falta abrir la puerta y que alguien se suba o se baje (el guion del 24 #1 lo pide en el s 20).
2. **Animado, lo que sigue:** una toma de verdad para un Short animado con la mascota y los animales (todavía solo hay galerías), pasar `portal_animado.py` a `animado.py`, y un tercer lugar: cuarto de juegos de los 90 o castillo genérico. Animales: más gestos (comer, dormir, correr de verdad con las patas) y caras más expresivas.
2b. **Cubitos, lo que piden los guiones de Mario 2 y Street Fighter II:** castillo de cubitos con pinchos y un esqueleto genérico (Mario 2 s 13-19), maquinita de arcade genérica con pantalla que enseña otra toma (como la `Tele`), pantalla de selección con cuadrícula de retratos, y cuaderno de bocetos que cobra color.
3. **Manos (realista):** quedan como garra en reposo; dedos relajados y pulgar natural (en el volante se nota poco, de cerca sí).
4. **Caminar y correr (realista):** el pie resbala un poco; falta que se apoye de verdad (cinemática inversa) y que el peso pase de una pierna a otra.
5. **Ropa del canal (realista):** sudadera con capucha, chamarra de cuero y uniforme de policía genérico (hoy el ladrón lleva camisa).
6. **Piel y pelo (realista):** poros, barba corta y brillo natural; el pelo son láminas y de cerca se nota.
7. **Más lugares realistas:** playa de día, interior de tienda, oficina, azotea.
8. **Cubitos, lo que sigue:** más animales en cubitos (perro, gato, pez, tortuga, ratón) para la regla 18; que las personas de pie caminen (2-3 cuadros de paso) y caras más expresivas; sombreado por cubito para que el "16 bits" se note distinto del "8 bits"; la línea de luz del repintado (`Barrido`) se ve como tabla blanca: hacerla más delgada y transparente.
9. **Coche, detalles:** humo del escape cuando tose (hoy solo tiembla y prende el foco), placas sin letras, rines de otro diseño y 2 o 3 carrocerías (sedán, camioneta, taxi genérico) con el mismo `L.Coche`.
10. **Gorro (realista):** pegarlo mejor a la cabeza por los lados.
11. **Velocidad:** 12-18 s por cuadro en la calle, 20-35 s en el cuarto de cubitos; un Short completo en 3D tarda unas 4 horas. Probar menos muestras con buen filtro y quitar lo que no se ve.

## Registro de cambios

### 2026-12-25 (noche) — dos tomas de cubitos para el 26 + mascota y animales en el estilo animado ✅ guardado
- **Tomas para mañana (las dos son de juegos de píxeles → cubitos):** `2026-12-26-1-mario-2-otro-juego` (5 s, gancho s 0-5 + bucle: el plomero jala el nabo, el mundo se vuelve 3D, lo atrapa y se transforma en otra persona con el mismo nabo) y `2026-12-26-2-street-fighter-mismo-luchador` (4.5 s, revelación s 20-24.5: dos peleadores iguales saltan, el mundo se vuelve 3D y a uno lo repintan de otro color). Las dos con corte directo, sin losetas: arrancan planas como el juego, así que el paso a 3D ocurre dentro de la toma. Cada guion de la cola tiene su sección "Toma 3D lista".
- **Piezas nuevas de cubitos:** `nabo()`, `cubitos_de()`, `Desarme` (un personaje se deshace en cubitos que vuelan girando y se arma otro: se mueven los vértices de una sola malla por color, así que es rápido), `Barrido` (repintar de arriba abajo con una línea de luz), sprites `plomero_jala` y `vecina`, `peleador()` con `espejo()`, paleta `"desierto"` y `cactus()`; `suelo/mundo_cubitos(hondo=)` y `cerros(tapa=)` / `mundo_cubitos(tapa_cerros=)`.
- **Mejora grande (animado, el más atrasado):** `MascotaAnimada` (el robotito del canal en plástico de juguete, con 6 gestos y 3 caras) y `AnimalAnimado` con 6 animales de la regla 18 en colores naturales (ratón, tortuga, erizo, lagartija, dragón, bolita), cada uno con 5 gestos. Galería: `tomas/galeria_animales.py`.
- **Intentos:** (1) en el plano de 8 bits se asomaba el nabo enterrado entre los cantos de los cubitos de la tierra (puntitos morados): tapa plana detrás del frente de tierra. (2) En los cerros se veían puntitos de cielo en el plano: capa interior corrida medio cubito (`tapa_cerros=True`). (3) Al bajar la cámara se veía el fondo hueco de la tierra (cielo azul abajo): tierra más honda (`hondo=40`). (4) El nabo y la persona quedaban detrás de la franja de subtítulos (30-37 % de la altura): cámara más abierta y más baja; el nabo empieza a ~37 % y la persona queda entre 50 y 75 %. (5) Animado: la tortuga quedaba tapada por el erizo y la lagartija vista de frente parecía araña: acomodo y la lagartija de lado. (6) El segundo peleador repintado con pantalón caqui se perdía contra la arena: pantalón morado. (7) La línea de luz del repintado salía como tabla blanca enorme: más delgada y del ancho del personaje (todavía se nota como tabla; queda en pendientes).
- **Prueba:** cuadros de prueba de las dos tomas a 360 y 540 px revisados a tamaño completo antes del render (nabo: 0, 0.9, 1.1, 1.4, 1.6, 2.3, 2.6, 3.4, 3.6, 4.6, 4.8 s; peleadores: 0, 0.8, 2.0, 2.9, 2.95, 3.3, 4.3, 4.4 s). Los cambios en `cubitos.py` y `animado.py` son funciones nuevas y parámetros con el valor de antes por defecto: `retro-cubitos` (0.5 y 3.2 s) y la galería animada salen **idénticas píxel por píxel** con la biblioteca de antes y la nueva (diferencia 0). Imagen: `ilustracion/2026-12-25-3d/antes-despues.jpg`; vista previa: `ilustracion/2026-12-25-3d/vista-previa.mp4`.
- **Tiempo:** nabo, 120 cuadros a 540 px con 12 muestras, unos 20 s por cuadro en 3D (~45 min, compartiendo la máquina con las pruebas); peleadores, 108 cuadros con 10 muestras (unos 15 s por cuadro, ~27 min). En total unos 67 min de render completo más las pruebas.
- **Lo que no quedó tan bien:** las personas de cubitos de pie son planas de 5 cubitos de grueso y no caminan (solo cambian de cuadro y brincan); en el estilo animado los animales todavía no salen en ninguna toma real; la tortuga y la lagartija son las más sencillas.

### 2026-12-24 (madrugada) — los dos Shorts del 24 COMPLETOS en 3D, pedido de Dany
- **Por qué:** Dany, al ver la toma suelta del coche: "Te pedí usar más 3D. Usar un pedazo de 3D se ve muy mal." Un pedazo de 4 s dentro de un Short 2D no es lo que quiere: cada Short con 3D va completo.
- **Qué:** robar coches (24 #1): 7 tomas realistas (A ya estaba + B cables con chispas, C cara, D fila de coches que prenden, E copiadora de llaves, F barrita de metal y seguro, G el que manejaba sale corriendo) en `tomas/gta_robar_coches.py`. La misión (24 #2): 5 tomas (A lancha saltando con moto y flecha en la playa, B lancha de cerca, C celular que reescribe el objetivo, D el perseguido voltea, E maqueta de la ciudad con 4 rutas y la persona que la diseña) en `tomas/gta_mision.py`. Cada guion de la cola tiene su tabla "tiempo → toma" y el código.
- **Piezas nuevas:** mar con olas (modificador Ocean de Blender, ya viene en bpy), playa, lancha, moto, flecha de objetivo, tubos, coche viejo, seguro, luces por coche, `sienta()`.
- **Intentos:** (1) la tira de metal no se veía contra el cielo: más oscura, más ancha y con mango rojo. (2) Las chispas casi no se veían: más grandes y con más luz. (3) El celular se veía por detrás y la cámara quedaba dentro del casco: cámara detrás del timón y pantalla volteada hacia ella. (4) El mar salía plano como espejo: olas más altas. (5) La cara de sorpresa abría demasiado la boca: al 62 %.
- **Tarea programada:** se intentó cambiar la tarea nocturna para que siempre haga los Shorts completos en 3D; el sistema lo bloqueó y se le pidió el OK a Dany.

### 2026-12-23 — coche genérico + estilo animado como biblioteca ✅ guardado
- **Toma para mañana:** `2026-12-24-1-gta-vi-robar-coches` (realista, 4 s) para el Short "GTA VI hizo DIFÍCIL robar coches (Parte 1)": la ventana estalla hacia la cámara, ella gira la llave 3 veces, el coche tiembla, el foco rojo parpadea, no arranca y voltea a la cámara. Va con corte directo (el coche 2D del guion no está en el mismo lugar de la pantalla, así que no hay losetas). La Parte 2 (lancha) no se hizo: no hay lancha ni mar en 3D y no cabía en la noche; queda como mejora 1.
- **Piezas nuevas (realista):** `L.Coche()` (coche compacto genérico con cabina por dentro, ventana que estalla, foco del tablero, temblor de motor), `L.calle_dia()` (ciudad tropical de día), poses `sentado` y `maneja`, `L.vidrio_mat()`.
- **Mejora grande (animado, el más atrasado):** `motor3d/animado.py` con `PersonaAnimada` en 10 oficios (antes había un solo ladrón metido en una toma), 9 gestos, 5 caras, `parque_dia()`, `calle_atardecer()` y `luces_estudio()`. Galería en `tomas/galeria_animado.py`.
- **Intentos:** (1) los pedazos de vidrio salían blancos como papel: más transparentes y con tinte azul claro. (2) Se veían los pies de la persona por debajo del coche: bajos oscuros en el coche y zapatos ocultos dentro. (3) Las manos quedaban en el aire, lejos del volante: se midió dónde quedan las muñecas con la pose `maneja` y se movió el volante a las manos (y se cerraron los brazos). (4) El pañuelo de `ladrona` parecía cubrebocas y tapaba la cara: en esta toma va sin pañuelo. (5) Animado: el casco de bombera tenía una cresta que salía como pico (acortada); la gorra de piloto y el gorro tapaban la cara (corte más alto); el antifaz como anillo tapaba los ojos (ahora son dos parches oscuros alrededor de los ojos con un puente). (6) El granjero salió con camisa roja y overol azul, que recuerda a un personaje famoso: cambiado a camisa azul cielo y overol café.
- **Prueba:** cuadros de prueba de la toma a 360 y 540 px revisados a tamaño completo antes del render (0.0, 0.4, 0.5, 1.3, 2.1, 2.9, 3.8, 3.9 s). Los cambios en `lib3d.py` son solo funciones nuevas y dos poses nuevas; se comprobó que `portal-ladron` sale igual con la biblioteca de antes y la nueva (2 cuadros, 0.5 y 3.5 s: diferencia media 0.3 de 255 después de quitar el grano de película, que cambia en cada corrida). Imagen: `ilustracion/2026-12-23-3d/antes-despues.jpg`; vista previa: `ilustracion/2026-12-23-3d/vista-previa.mp4`.
- **Tiempo:** unos 15-18 s por cuadro a 540 px con 12 muestras (la calle de día con el coche), 96 cuadros, unos 35 min de render.
- **Lo que no quedó tan bien:** las figuras nuevas de `animado.py` son más sencillas que el ladrón hecho a mano de `portal-animado` (menos detalle en la ropa y la cara); la mano que gira la llave casi no se ve; desde abajo del coche asoma una sombra gris de la pierna en algunos cuadros.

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

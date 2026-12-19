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
| Mundo retro de cubitos | `tomas/retro_cubitos.py` (de 8 bits plano a 3D; falta pasarlo a funciones) | 19 dic |

**Tomas ya renderizadas** (`motor3d/tomas/listas/`): `portal-ladron` (4.8 s: el portal se traga a una persona, la escupe y camina a la cámara), `retro-cubitos` (6 s: juego de 8 bits que se vuelve 3D; la favorita de Dany), `portal-animado` (5 s: la acción del portal con figura de juguete).

| Estilo | Toma de ejemplo | Código | Qué tan listo está |
|---|---|---|---|
| Cubitos | `retro-cubitos` | `tomas/retro_cubitos.py` | falta pasarlo a funciones |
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

## Mejoras pendientes (de más a menos impacto)

**PRIORIDAD (Dany, 19 dic): mundo de cubitos como funciones.** Es la animación que más le ha gustado ("se ve muy buena", "incluso mejor que las que has hecho"). Pasar `tomas/retro_cubitos.py` a piezas que se coloquen por mapa: `mundo_cubitos()` (suelo, plataformas, cerros, pinos, nubes), `sprite_cubitos(mapa, paleta)` para cualquier personaje u objeto, y el giro de cámara de plano a 3D. Conservar tal cual el inicio plano en píxeles, la cámara lenta a medio salto y el giro. Agregar 4-5 personajes propios (plomero, explorador, nave, criatura redonda, dragón).

1. **Manos:** quedan como garra en reposo; dedos relajados y pulgar natural.
2. **Caminar y correr:** el pie resbala un poco; falta que se apoye de verdad (cinemática inversa) y que el peso pase de una pierna a otra.
3. **Ropa del canal:** sudadera con capucha, chamarra de cuero y uniforme de policía genérico (hoy el ladrón lleva camisa).
4. **Piel y pelo:** poros, barba corta y brillo natural; el pelo son láminas y de cerca se nota.
5. **Más lugares:** playa de día, interior de tienda, oficina, azotea, cuarto de los 90 con consola.
6. **Objetos para GTA VI:** coche y moto genéricos, helicóptero, maletín, celular (existen en 2D, faltan en 3D).
7. **Estilo animado como funciones** (`persona_animada("plomero")`…): cuerpo, ojos y ropa de figura de juguete, con 6 a 8 oficios y 3 lugares de colores vivos, sin parecerse a ningún personaje.
8. **Animales en 3D.**
9. **Gorro:** pegarlo mejor a la cabeza por los lados.
10. **Velocidad:** 12 s por cuadro; probar menos muestras con buen filtro.

## Registro de cambios

### 2026-12-19 (tarde) — tres estilos según el juego ✅ guardado
- Dany decidió conservar los tres. La prueba animada quedó guardada como toma reutilizable.

### 2026-12-19 — primera versión ✅ guardado
- **Antes:** ladrón de esferas y cilindros, cabeza de un tercio del cuerpo, ojos de caricatura. **Ahora:** persona adulta con esqueleto de 163 huesos, ropa, piel y gestos (`ilustracion/2026-12-19-prueba-3d/personajes-antes-despues.jpg`).
- **Transición:** `losetas3d()` en `motor.py`. El cuadro 2D se queda idéntico hasta que se parte.
- **Intentos:** (1) hacer la transición dentro de Blender cambiaba los colores del cuadro 2D; ahora se hace en el motor 2D. (2) Los datos del cuerpo vienen como diferencias, no como valores: al leerlos mal salían una línea en la frente y hombros en pico. (3) El aro del portal salía blanco quemado; bajado a un tercio. (4) El pañuelo copiaba la boca abierta; ahora no sigue los gestos.
- **Prueba:** Pokémon número cero con el motor nuevo: 10 cuadros (incluidas transiciones) idénticos a los del motor anterior.

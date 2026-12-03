"""Short Pixel Diario 2026-12-03 (mañana) — Pokémon Rojo se pasó con un millón de manos.
Guion de la cola (shorts/cola/2026-12-03-1-pokemon-un-millon-de-manos.md). Nada de Pokémon, Pokébolas, Game Boy,
personajes ni el logo de Twitch: control genérico sin marca, manitas de colores, cartucho rojo genérico, burbujas de chat,
muñequito redondo inventado sobre una cuadrícula de pasto, urna y trofeo genéricos.
Paleta "pasto y chat": verde azulado oscuro + lima + magenta + celeste. Música "aventura". Fuentes en fuentes.md.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Pokémon Rojo lo terminaron más de un millón de personas juntas.", "Pokémon Rójo lo terminaron más de un millón de personas juntas.", 1.02),
 ("B", "Febrero de 2014. Un programador australiano conecta el juego al chat de un stream.", "Febrero de dos mil catorce. Un programador australiano conecta el juego al chat de un estrím.", 1.16),
 ("C", "Si alguien escribe arriba, el personaje sube. Si escribe A, aprieta A.", "Si alguien escribe arriba, el personaje sube. Si escribe A, aprieta A.", 1.08),
 ("D", "Pero escriben miles al mismo tiempo. Y el personaje casi no avanza.", "Pero escriben miles al mismo tiempo. Y el personaje casi no avanza.", 1.08),
 ("E", "Un solo borde los tuvo atorados horas… porque alguien siempre escribía abajo.", "Un solo borde los tuvo atorados horas... porque alguien siempre escribía abajo.", 1.08),
 ("F", "Entonces el chat se partió en dos: anarquía, donde cuenta cada mensaje, y democracia, donde se vota.", "Entonces el chat se partió en dos: anarquía, donde cuenta cada mensaje, y democracia, donde se vota.", 1.14),
 ("G", "Así, con más de 122 millones de mensajes, vencieron al campeón en 16 días.", "Así, con más de ciento veintidós millones de mensajes, vencieron al campeón en dieciséis días.", 1.14),
 ("H", "Un juego para una persona… y lo terminaron más de un millón de personas juntas.", "Un juego para una persona... y lo terminaron más de un millón de personas juntas.", 1.02),
]
preparar(SEG)
GANCHO["texto"] = "UN MILLÓN DE MANOS"
GANCHO["resalta"] = ["MILLÓN"]
GANCHO["col"] = hx("A8F04A")

FONDO1, FONDO2 = hx("06201F"), hx("0F4A43")
LIMA, MAG, CEL, PASTO, PASTO2, ROJO = hx("A8F04A"), hx("FF4FB8"), hx("6CC8FF"), hx("3FA650"), hx("2E8A40"), hx("E8423A")
MANOS = [hx("FFB86B"), hx("FF4FB8"), hx("6CC8FF"), hx("A8F04A"), hx("FFE14A"), hx("C9A2FF"), hx("FF7A5C")]

def fondo(F, t, osc=0.0, vel=1.0):
    c = F.c
    c.set_source(lgrad(0, 0, W, H, [(0, FONDO1), (0.5, FONDO2), (1, FONDO1)])); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # burbujitas de chat que suben en columnas (textura de fondo)
    rr = np.random.default_rng(2014)
    for i in range(34):
        x0, y0 = rr.uniform(-40, W), rr.uniform(0, H)
        w = rr.uniform(70, 150)
        py = (y0 - t * 40 * vel * (1 + i % 3)) % (H + 100) - 50
        col = (LIMA, MAG, CEL)[i % 3]
        c.set_source_rgba(*col[:3], 0.07); rrect(c, x0, py, w, 34, 14); c.fill()
        F.g.set_source_rgba(*col[:3], 0.06); rrect(F.g, x0, py, w, 34, 14); F.g.fill()
    if osc > 0:
        c.set_source_rgba(0, 0, 0, osc); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

def control(F, x, y, s, t=0.0, k=1.0, rot=0.0, press=0):
    """control genérico sin marca: cuerpo, cruceta y dos botones redondos"""
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -265, -125, 540, 270, 120); c.fill()
    c.set_source(lgrad(0, -140, 0, 140, [(0, hx("ECE8F2")), (1, hx("B9B3C8"))])); rrect(c, -280, -140, 560, 270, 120); c.fill()
    # cruceta
    c.set_source_rgba(0.15, 0.14, 0.2, 1); c.rectangle(-190, -28, 140, 56); c.fill(); c.rectangle(-148, -70, 56, 140); c.fill()
    # botones
    for i, (bx, by, col) in enumerate(((120, 25, MAG), (195, -35, CEL))):
        r = 38 if press % 2 != i or (t * 8) % 1 > 0.5 else 32
        c.set_source_rgba(*col[:3], 1); c.arc(bx, by, r, 0, 6.3); c.fill()
    c.set_source_rgba(0.4, 0.38, 0.48, 1); rrect(c, -30, 50, 50, 16, 8); c.fill(); rrect(c, 40, 50, 50, 16, 8); c.fill()
    c.restore()

def manita(F, x, y, ang, s, col, k=1.0):
    """manita con un dedo estirado, apuntando en la dirección ang"""
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * k, s * k)
    c.set_source_rgba(*col[:3], 1)
    rrect(c, -150, -42, 120, 84, 30); c.fill()           # puño
    rrect(c, -50, -16, 90, 32, 16); c.fill()             # dedo
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(-130, -42, 8, 84); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.arc(26, -4, 6, 0, 6.3); c.fill()
    c.restore()

def burbuja(F, x, y, txt, col, k=1.0, size=58):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    font(c, size); w = c.text_extents(txt).x_advance + size * 0.9; h = size * 1.5
    c.set_source_rgba(*col[:3], 1); rrect(c, -w / 2, -h / 2, w, h, h * 0.35); c.fill()
    c.move_to(-w / 2 + 30, h / 2 - 2); c.line_to(-w / 2 + 20, h / 2 + 26); c.line_to(-w / 2 + 62, h / 2 - 2); c.close_path(); c.fill()
    texto(c, txt, 0, 0, size, (0.05, 0.08, 0.1, 1))
    c.restore()

def cartucho_rojo(F, x, y, s, rot=0.0, k=1.0):
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -125, -140, 270, 310, 22); c.fill()
    c.set_source(lgrad(0, -160, 0, 160, [(0, ROJO), (1, hx("9A1F1A"))])); rrect(c, -140, -160, 280, 310, 22); c.fill()
    c.set_source_rgba(0.98, 0.95, 0.88, 1); rrect(c, -105, -110, 210, 150, 12); c.fill()
    for i, col in enumerate((LIMA, CEL)):
        c.set_source_rgba(*col[:3], 1); c.rectangle(-105, -80 + 46 * i, 210, 24); c.fill()
    c.set_source_rgba(0.2, 0.05, 0.05, 1); c.rectangle(-90, 120, 180, 22); c.fill()
    c.restore()

def pasto(F, ox, oy, cols, filas, B, t=0.0):
    c = F.c
    for j in range(filas):
        for i in range(cols):
            c.set_source_rgba(*(PASTO if (i + j) % 2 else PASTO2)[:3], 1); c.rectangle(ox + i * B, oy + j * B, B - 2, B - 2); c.fill()
            if (i * 7 + j * 3) % 5 == 0:
                c.set_source_rgba(*LIMA[:3], 0.6); c.set_line_width(4)
                bx, by = ox + i * B + B * 0.4, oy + j * B + B * 0.7
                c.move_to(bx, by); c.line_to(bx - 6, by - 16); c.move_to(bx + 8, by); c.line_to(bx + 12, by - 18); c.stroke()

def monito(F, x, y, s, rot=0.0, k=1.0, cara="o"):
    """muñequito redondo inventado (gorrito lima, cuerpo celeste)"""
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.3); c.save(); c.translate(0, 58); c.scale(40, 10); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(*CEL[:3], 1); rrect(c, -30, 0, 60, 56, 20); c.fill()
    c.set_source_rgba(*hx("F6D2B0")[:3], 1); c.arc(0, -22, 32, 0, 6.3); c.fill()
    c.set_source_rgba(*LIMA[:3], 1); c.arc(0, -30, 32, math.pi, 0); c.fill()
    c.set_source_rgba(0.1, 0.08, 0.12, 1)
    for ex in (-11, 11): c.arc(ex, -20, 4.5, 0, 6.3); c.fill()
    c.set_line_width(4)
    if cara == "feliz": c.arc(0, -12, 9, 0.3, math.pi - 0.3); c.stroke()
    else: c.arc(0, -6, 5, 0, 6.3); c.stroke()
    c.restore()

def flecha(F, x, y, ang, s, col, k=1.0):
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * k, s * k)
    c.move_to(-30, -14); c.line_to(6, -14); c.line_to(6, -32); c.line_to(38, 0); c.line_to(6, 32); c.line_to(6, 14); c.line_to(-30, 14); c.close_path()
    c.set_source_rgba(*col[:3], 1); c.fill()
    c.restore()

# ---------- escenas ----------
CX, CY = 600, 1070
def manos_alrededor(F, t, n, k0, cx=CX, cy=CY):
    for i in range(n):
        a = -math.pi * 0.95 + i * (1.9 * math.pi / max(1, n - 1)) if n > 1 else 0
        if 0.6 < (a % (2 * math.pi)) < 2.0 and i % 2 == 0: a += 0.5   # menos manos por abajo-izquierda (zona de la mascota)
        r = 330 + 30 * math.sin(t * 9 + i * 1.7)
        x, y = cx + r * math.cos(a) * 1.15, cy + r * math.sin(a) * 0.62
        if y < 870: y = 870 + (i % 3) * 20
        if x < 340 and y > 1180: continue
        manita(F, x, y, a + math.pi, 0.9, MANOS[i % len(MANOS)], k=back((k0 - 0.06 * i) / 0.3))

def esc_A(F, t, lt, e, final=False):
    fondo(F, t, vel=1.6)
    F.save(); F.cam(zoom=lerp(1.14, 1.0, ease(lt / 1.0)), cx=CX, cy=CY, dx=CX - W / 2, dy=CY - H / 2, rot=0.02 * math.sin(t * 2))
    control(F, CX, CY + 8 * math.sin(t * 4), 1.0, t=t, rot=0.05 * math.sin(t * 3), press=int(t * 7))
    n = 12 if not final else int(2 + 10 * ease((t - tw(7, "terminaron")) / 0.8)) if t >= tw(7, "terminaron") else 2
    manos_alrededor(F, t, n, lt * 3 if not final else 3)
    F.restore()
    if final:
        tj = tw(7, "persona")
        if t < tw(7, "terminaron"):
            chip(F, W / 2, 520, "1 JUGADOR", 96, col=CEL, k=back((t - ini(7)) / 0.3))
        else:
            chip(F, W / 2, 520, "UN MILLÓN DE MANOS", 76, col=LIMA, k=back((t - tw(7, "terminaron")) / 0.3))

def esc_B(F, t, lt, e):
    fondo(F, t, osc=0.1, vel=0.8)
    t14 = tw(1, "2014"); tpr = tw(1, "programador"); tch = tw(1, "chat")
    chip(F, W / 2, 470, "FEBRERO 2014", 100, col=LIMA, k=back((t - t14) / 0.3))
    F.save(); F.cam(zoom=lerp(1.0, 1.12, eio(lt / (e["fin"] - e["ini"]))), cx=600, cy=1050, dy=0)
    cartucho_rojo(F, 380, 1080, 0.85, rot=-0.08 + 0.04 * math.sin(t * 3), k=back((t - ini(1)) / 0.35))
    # cable hacia la burbuja de chat
    p = ease((t - tpr) / 0.9)
    if p > 0:
        c = F.c; c.set_source_rgba(*CEL[:3], 1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
        x0, y0, x1, y1 = 500, 1080, 820, 860
        c.move_to(x0, y0)
        xm, ym = lerp(x0, x1, p), lerp(y0, y1, p) + 120 * math.sin(math.pi * p)
        c.curve_to(lerp(x0, xm, 0.4), y0 + 160 * p, lerp(x0, xm, 0.7), ym + 60, xm, ym); c.stroke()
        F.g.set_source_rgba(*CEL[:3], 0.5); F.g.arc(xm, ym, 22, 0, 6.3); F.g.fill()
    kc = back((t - tch) / 0.35)
    if kc > 0:
        c = F.c; c.save(); c.translate(820, 860); c.scale(kc, kc)
        c.set_source_rgba(0.98, 0.98, 1, 1); rrect(c, -170, -120, 340, 240, 40); c.fill()
        c.move_to(-120, 118); c.line_to(-150, 180); c.line_to(-60, 118); c.close_path(); c.fill()
        for i in range(4):
            col = (MAG, CEL, LIMA, MAG)[i]
            yy = -72 + 48 * i; ww = 120 + 90 * ((i * 5 + int(t * 6)) % 3)
            c.set_source_rgba(*col[:3], 1); rrect(c, -140, yy - 14, ww, 28, 14); c.fill()
        c.restore()
    F.restore()
    kp = back((t - tpr) / 0.3)
    if kp > 0: chipb(F, 1740, "PROGRAMADOR AUSTRALIANO", 54, col=CEL, k=kp)

# cuadrícula de pasto para C y D
OX, OY, BB = 300, 820, 100
def esc_C(F, t, lt, e):
    fondo(F, t, vel=-0.8)
    tar = tw(2, "arriba"); tsu = tw(2, "sube"); ta = tw(2, "aprieta")
    F.save(); F.cam(zoom=lerp(1.08, 1.0, ease(lt / 1.2)), cx=600, cy=1050, dx=lerp(10, -10, lt / 4))
    pasto(F, OX, OY, 6, 5, BB, t)
    sube = ease((t - tsu) / 0.4)
    mx, my = OX + 2.5 * BB, OY + 3.5 * BB - BB * sube
    monito(F, mx, my - 20 + 6 * math.sin(t * 10), 1.1, k=back((t - ini(2)) / 0.35), cara="feliz" if t >= ta else "o")
    F.restore()
    kb = back((t - tar) / 0.3)
    if kb > 0 and t < ta - 0.3: burbuja(F, 760, 640, "arriba", LIMA, k=kb, size=64)
    if t >= ta - 0.3:
        burbuja(F, 760, 640, "A", MAG, k=back((t - ta + 0.3) / 0.3), size=90)
        chispa(F, mx, my - 60, (t - ta) / 0.5, col=MAG)
    chip(F, W / 2, 470, "EL CHAT JUEGA", 92, col=LIMA, k=back((t - ini(2)) / 0.3))

def esc_D(F, t, lt, e):
    fondo(F, t, vel=2.2)
    tmi = tw(3, "miles"); tav = tw(3, "avanza")
    dur = e["fin"] - e["ini"]
    F.save(); F.cam(zoom=lerp(1.0, 1.15, eio(lt / dur)), cx=600, cy=1050, rot=0.02 * math.sin(t * 7))
    pasto(F, OX, OY, 6, 5, BB, t)
    # el monito tiembla en su lugar: un pasito para cada lado
    j = int(t * 6) % 4
    dx, dy = ((BB * 0.25, 0), (0, BB * 0.25), (-BB * 0.25, 0), (0, -BB * 0.25))[j]
    mx, my = OX + 2.5 * BB + dx * ease((t - tmi) / 0.2), OY + 2.5 * BB + dy * ease((t - tmi) / 0.2)
    monito(F, mx, my, 1.1, rot=(0.6 if j % 2 else -0.6) * ease((t - tmi) / 0.2) * 0.4, cara="o")
    F.restore()
    # lluvia de flechas en todas direcciones
    if t >= tmi:
        rr = np.random.default_rng(int(t * 8))
        for i in range(int(8 + 22 * ease((t - tmi) / 1.0))):
            x, y = rr.uniform(340, 920), rr.uniform(650, 1290)
            flecha(F, x, y, rr.choice([0, math.pi / 2, math.pi, -math.pi / 2]), 0.9, MANOS[i % len(MANOS)], k=1.0)
    chip(F, W / 2, 470, "MILES A LA VEZ", 92, col=MAG, k=back((t - tmi) / 0.3))
    kv = back((t - tav) / 0.3)
    if kv > 0: chipb(F, 1740, "CASI NO AVANZA", 62, col=CEL, k=kv)

def esc_E(F, t, lt, e):
    fondo(F, t, osc=0.15, vel=0.6)
    tbo = tw(4, "borde"); tho = tw(4, "horas"); tab = tw(4, "abajo")
    c = F.c
    F.save(); F.cam(zoom=lerp(1.1, 1.0, ease(lt / 1.0)), cx=620, cy=1050)
    # escalón: pasto arriba, borde, pasto abajo
    pasto(F, 330, 780, 6, 2, 100)
    c.set_source_rgba(*hx("8A6B3E")[:3], 1); c.rectangle(330, 980, 598, 36); c.fill()   # borde de tierra
    c.set_source_rgba(*hx("5E4626")[:3], 1); c.rectangle(330, 1016, 598, 14); c.fill()
    pasto(F, 330, 1030, 6, 2, 100)
    kb = back((t - tbo) / 0.3)
    for cc, a in ((F.c, 0.9), (F.g, 0.8)):
        cc.set_source_rgba(*LIMA[:3], a * min(1, kb) * (0.6 + 0.4 * math.sin(t * 8))); cc.set_line_width(8); cc.rectangle(326, 976, 606, 58); cc.stroke()
    # el monito sube y vuelve a caer en bucle
    per = 1.1; f = ((t - ini(4)) % per) / per
    yy = lerp(1130, 900, eio(min(1, f / 0.6))) if f < 0.6 else lerp(900, 1130, ease((f - 0.6) / 0.4))
    monito(F, 630, yy, 1.1, rot=0.2 * math.sin(t * 6), cara="o")
    F.restore()
    # reloj que corre
    kr = back((t - tho) / 0.3)
    if kr > 0:
        c.save(); c.translate(830, 680); c.scale(kr, kr)
        c.set_source_rgba(0.98, 0.98, 1, 1); c.arc(0, 0, 78, 0, 6.3); c.fill()
        c.set_source_rgba(*MAG[:3], 1); c.set_line_width(8); c.arc(0, 0, 78, 0, 6.3); c.stroke()
        c.set_source_rgba(0.1, 0.1, 0.15, 1); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        a1 = t * 9; a2 = t * 0.9
        c.move_to(0, 0); c.line_to(60 * math.sin(a1), -60 * math.cos(a1)); c.stroke()
        c.move_to(0, 0); c.line_to(40 * math.sin(a2), -40 * math.cos(a2)); c.stroke()
        c.restore()
    if t >= tab - 0.2:
        for i in range(3):
            burbuja(F, 420 + 30 * i, 700 - 70 * i, "abajo", MAG, k=back((t - tab + 0.2 - 0.15 * i) / 0.3), size=54)
    chip(F, W / 2, 470, "HORAS ATORADOS" if t >= tho - 0.1 else "UN SOLO BORDE", 84, col=LIMA if t < tho - 0.1 else MAG,
         k=back((t - tbo) / 0.3) if t < tho - 0.1 else back((t - tho + 0.1) / 0.3))

def esc_F(F, t, lt, e):
    # el cambio más fuerte: la pantalla se parte en dos mitades
    tdo = tw(5, "dos"); tan = tw(5, "anarquía"); tde = tw(5, "democracia"); tvo = tw(5, "vota")
    fondo(F, t, osc=0.2)
    c = F.c
    L, M, R = 110, 560, 1010
    sp = ease((t - tdo) / 0.45) if t >= tdo else 0.0
    if sp < 1:
        # nube de burbujas del chat que se separa en dos
        for i in range(12):
            bx = 560 + (i % 4 - 1.5) * 150 + (-1 if i % 2 else 1) * 260 * sp
            by = 900 + (i // 4) * 130 + 10 * math.sin(t * 6 + i)
            burbuja(F, bx, by, ("↑", "A", "↓", "B", "←", "→")[i % 6], MANOS[i % len(MANOS)], k=back((t - ini(5) - 0.05 * i) / 0.3) * (1 - sp), size=50)
    if sp > 0:
        c.set_source(lgrad(0, 0, 0, H, [(0, hx("4A0F33")), (1, hx("2A0820"))])); c.rectangle(M - (M - L) * sp, 600, (M - L) * sp, 700); c.fill()
        c.set_source(lgrad(0, 0, 0, H, [(0, hx("0E3150")), (1, hx("081C30"))])); c.rectangle(M, 600, (R - M) * sp, 700); c.fill()
        for cc, a in ((F.c, 1), (F.g, 0.9)):
            cc.set_source_rgba(1, 1, 1, a); cc.rectangle(M - 5, 600, 10, 700 * sp); cc.fill()
    # mitad anarquía: flechas locas
    if t >= tan:
        ka = back((t - tan) / 0.35)
        rr = np.random.default_rng(int(t * 10))
        for i in range(16):
            x, y = rr.uniform(160, 510), rr.uniform(760, 1250)
            flecha(F, x, y, rr.uniform(0, 6.3), 0.8, MAG if i % 2 else hx("FFB86B"), k=ka)
        chip(F, 335, 680, "ANARQUÍA", 50, col=MAG, k=ka)
    # mitad democracia: urna y barras de votos
    if t >= tde:
        kd = back((t - tde) / 0.35)
        c.save(); c.translate(785, 1130); c.scale(kd * 0.85, kd * 0.85)
        c.set_source_rgba(0.92, 0.94, 1, 1); rrect(c, -120, -60, 240, 200, 16); c.fill()
        c.set_source_rgba(0.1, 0.12, 0.2, 1); c.rectangle(-70, -60, 140, 14); c.fill()
        c.set_source_rgba(*CEL[:3], 1); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-40, 40); c.line_to(-8, 80); c.line_to(50, 0); c.stroke()
        py = lerp(-200, -60, ((t * 1.6) % 1))
        c.set_source_rgba(1, 1, 1, 1); c.save(); c.translate(0, py); c.rotate(0.1); rrect(c, -40, -50, 80, 70, 6); c.fill(); c.restore()
        c.restore()
        for i in range(3):
            hgt = (60 + 70 * i) * ease((t - tvo - 0.12 * i) / 0.6) if t >= tvo else 14
            x = 680 + i * 80
            for cc, a in ((F.c, 1), (F.g, 0.6)):
                cc.set_source_rgba(*(CEL if i == 2 else hx("3A6E9A"))[:3], a); cc.rectangle(x, 960 - hgt, 50, hgt); cc.fill()
        chip(F, 780, 680, "DEMOCRACIA", 46, col=CEL, k=kd)
    if t < tan - 0.1:
        chip(F, W / 2, 470, "EL CHAT SE PARTE", 84, col=LIMA, k=back((t - ini(5)) / 0.3))
    if t >= tvo:
        chipb(F, 1740, "SE VOTA CADA PASO", 58, col=LIMA, k=back((t - tvo) / 0.3))

def esc_G(F, t, lt, e):
    fondo(F, t, vel=1.4)
    t122 = tw(6, "122"); tca = tw(6, "campeón"); t16 = tw(6, "16")
    c = F.c
    p = ease((t - ini(6)) / max(0.8, t122 + 0.6 - ini(6)))
    num = int(122000000 * p)
    chip(F, W / 2, 470, f"{num:,}", 96, col=LIMA, k=back((t - ini(6)) / 0.3))
    kmsg = ease((t - ini(6)) / 0.4)
    if kmsg > 0 and t < tca:
        texto(c, "MENSAJES", W / 2, 600, 54, (*CREAM[:3], kmsg), peso="Bold")
    # trofeo genérico
    kt = back((t - tca) / 0.4)
    if t >= tca:
        c.save(); c.translate(600, 1040 + 8 * math.sin(t * 4)); c.scale(kt, kt)
        for cc, a in ((F.c, 1), (F.g, 0.55)):
            cc.save()
            cc.set_source(lgrad(0, -200, 0, 200, [(0, (*hx("FFE58A")[:3], a)), (1, (*hx("D49A1A")[:3], a))]))
            cc.move_to(-130, -170); cc.line_to(130, -170); cc.curve_to(130, 20, 60, 60, 20, 70); cc.line_to(20, 130); cc.line_to(90, 150)
            cc.line_to(90, 190); cc.line_to(-90, 190); cc.line_to(-90, 150); cc.line_to(-20, 130); cc.line_to(-20, 70); cc.curve_to(-60, 60, -130, 20, -130, -170)
            cc.close_path(); cc.fill(); cc.restore()
        c.set_source_rgba(*hx("D49A1A")[:3], 1); c.set_line_width(18)
        c.arc(-130, -90, 60, math.pi * 0.5, math.pi * 1.5); c.stroke(); c.arc(130, -90, 60, -math.pi * 0.5, math.pi * 0.5); c.stroke()
        c.restore()
        destellos(F, 600, 1000, t, n=12, rad=280, k=kt, col=LIMA)
    else:
        # torre de burbujas que crece mientras corre el contador
        for i in range(int(3 + 11 * ease(lt / 2.0))):
            burbuja(F, 420 + (i % 3) * 190, 1320 - (i // 3) * 95, ("↑", "A", "←", "B", "→", "↓")[i % 6], MANOS[i % len(MANOS)], k=1, size=48)
    # calendario que pasa hojas
    k16 = back((t - t16) / 0.3)
    if k16 > 0:
        d = min(16, int(1 + 15 * ease((t - t16) / 0.9)))
        c.save(); c.translate(860, 1330); c.scale(k16, k16)
        c.set_source_rgba(0.98, 0.98, 1, 1); rrect(c, -90, -90, 180, 180, 16); c.fill()
        c.set_source_rgba(*MAG[:3], 1); rrect(c, -90, -90, 180, 50, 16); c.fill(); c.rectangle(-90, -60, 180, 20); c.fill()
        texto(c, str(d), 0, 30, 90, (0.1, 0.1, 0.15, 1))
        c.restore()
        chipb(F, 1740, "16 DÍAS", 62, col=MAG, k=k16)

def gesto_pkmn(t):
    if ini(0) <= t < ini(1) or tw(6, "campeón") <= t < ini(7): return "wow"
    if tw(3, "miles") <= t < ini(5): return "duda"
    return "feliz"
usar_gestos(gesto_pkmn)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("boom", 0.02, 0.16), ("pop", 0.3, 0.14, 900), ("ding", tw(0, "millón"), 0.2, 784),
            ("ding", tw(1, "2014"), 0.2, 1046), ("whoosh", tw(1, "programador"), 0.16), ("pop", tw(1, "chat"), 0.16, 1200),
            ("pop", tw(2, "arriba"), 0.14, 900), ("pew", tw(2, "sube"), 0.12), ("pop", tw(2, "aprieta"), 0.16, 1300),
            ("whoosh", tw(3, "miles"), 0.18), ("buzz", tw(3, "avanza"), 0.14),
            ("pop", tw(4, "borde"), 0.14, 600), ("buzz", tw(4, "horas"), 0.14), ("pop", tw(4, "abajo"), 0.16, 500),
            ("boom", tw(5, "dos"), 0.2), ("pew", tw(5, "anarquía"), 0.12), ("ding", tw(5, "democracia"), 0.2, 1318),
            ("pop", tw(6, "122"), 0.14, 900), ("ding", tw(6, "campeón"), 0.24, 1568), ("pop", tw(6, "16"), 0.14, 1100),
            ("whoosh", tw(7, "terminaron"), 0.18), ("ding", tw(7, "juntas"), 0.22, 784)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")

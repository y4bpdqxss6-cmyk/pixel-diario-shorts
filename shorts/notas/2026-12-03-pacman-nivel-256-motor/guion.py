"""Short Pixel Diario 2026-12-03 (noche) — Pac-Man tiene un nivel que nadie puede pasar.
Guion de la cola (shorts/cola/2026-12-03-2-pac-man-nivel-256.md). Nada del personaje Pac-Man, fantasmas, laberinto
original ni logo: laberinto de neón inventado (generado al azar), un orbe brillante redondo sin boca, basura de
letras y bloques, escalera, barra de progreso, corazones y un odómetro genéricos.
Paleta "pantalla CRT": azul tinta casi negro + cian + amarillo + rojo coral, con líneas de barrido. Música "misterio".
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Pac-Man tiene un nivel que nadie puede pasar.", "Pac Man tiene un nivel que nadie puede pasar.", 1.0),
 ("B", "Es el nivel 256. Para llegar, tienes que pasar 255 antes.", "Es el nivel doscientos cincuenta y seis. Para llegar, tienes que pasar doscientos cincuenta y cinco antes.", 1.18),
 ("C", "Y cuando por fin llegas… la mitad derecha de la pantalla se vuelve basura.", "Y cuando por fin llegas... la mitad derecha de la pantalla se vuelve basura.", 1.12),
 ("D", "Letras, números y colores al azar. Ahí las paredes ya no se ven.", "Letras, números y colores al azar. Ahí las paredes ya no se ven.", 1.14),
 ("E", "Pero lo feo no es el problema. Del lado roto casi no quedan puntitos.", "Pero lo feo no es el problema. Del lado roto casi no quedan puntitos.", 1.12),
 ("F", "Necesitas comer 244 para pasar, y no alcanzan. Ni usando todas tus vidas.", "Necesitas comer doscientos cuarenta y cuatro para pasar, y no alcanzan. Ni usando todas tus vidas.", 1.14),
 ("G", "¿La causa? El contador de niveles solo llegaba a 255. Al pasarse, vuelve a cero… y el juego se confunde.", "¿La causa? El contador de niveles solo llegaba a doscientos cincuenta y cinco. Al pasarse, vuelve a cero... y el juego se confunde.", 1.18),
 ("H", "Ni Namco lo planeó. Por eso Pac-Man tiene un nivel que nadie puede pasar.", "Ni Námco lo planeó. Por eso Pac Man tiene un nivel que nadie puede pasar.", 1.05),
]
preparar(SEG)
GANCHO["texto"] = "EL NIVEL IMPOSIBLE"
GANCHO["resalta"] = ["IMPOSIBLE"]
GANCHO["col"] = hx("FF5A6E")

TINTA1, TINTA2 = hx("04051A"), hx("0E1440")
CIAN, AMA, CORAL, MAGN, VERDE = hx("37E6FF"), hx("FFE14A"), hx("FF5A6E"), hx("E25BFF"), hx("5CFF9D")
GARB = [CIAN, AMA, CORAL, MAGN, VERDE, hx("FFFFFF"), hx("FF9A3C")]

def fondo(F, t, osc=0.0, vel=1.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, TINTA1), (0.55, TINTA2), (1, TINTA1)])); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # rejilla de perspectiva que avanza (piso de neón)
    c.set_line_width(2)
    for i in range(14):
        y = 1500 + ((i + t * 0.8 * vel) % 14) ** 1.6 * 9
        c.set_source_rgba(*CIAN[:3], 0.10); c.move_to(-100, y); c.line_to(W + 100, y); c.stroke()
    for i in range(-8, 9):
        c.set_source_rgba(*CIAN[:3], 0.08); c.move_to(W / 2 + i * 40, 1500); c.line_to(W / 2 + i * 260, H + 60); c.stroke()
    # puntitos flotando
    rr = np.random.default_rng(256)
    for i in range(40):
        x, y0 = rr.uniform(0, W), rr.uniform(0, H)
        y = (y0 + t * 25 * vel * (1 + i % 3)) % H
        F.g.set_source_rgba(*(AMA if i % 4 == 0 else CIAN)[:3], 0.25); F.g.arc(x, y, 3 + i % 3, 0, 6.3); F.g.fill()
    # líneas de barrido CRT
    for y in range(0, H, 6):
        c.set_source_rgba(0, 0, 0, 0.13); c.rectangle(0, y, W, 2); c.fill()
    if osc > 0:
        c.set_source_rgba(0, 0, 0, osc); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

# ---------- laberinto inventado (DFS con semilla fija) ----------
MC, MR, MB = 8, 5, 90
MOX, MOY = 600 - MC * MB / 2, 840
def _laberinto():
    rr = np.random.default_rng(1980)
    vis = set(); abiertos = set(); pila = [(0, 0)]; vis.add((0, 0))
    while pila:
        x, y = pila[-1]
        vec = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < MC and 0 <= y + dy < MR and (x + dx, y + dy) not in vis]
        if not vec: pila.pop(); continue
        n = vec[rr.integers(len(vec))]; vis.add(n); abiertos.add(frozenset(((x, y), n))); pila.append(n)
    # unas aberturas extra para que no sea un árbol
    for _ in range(7):
        x, y = rr.integers(MC - 1), rr.integers(MR)
        abiertos.add(frozenset(((x, y), (x + 1, y))))
    paredes = []
    for y in range(MR):
        for x in range(MC):
            if x + 1 < MC and frozenset(((x, y), (x + 1, y))) not in abiertos: paredes.append(((x + 1, y), (x + 1, y + 1)))
            if y + 1 < MR and frozenset(((x, y), (x, y + 1))) not in abiertos: paredes.append(((x, y + 1), (x + 1, y + 1)))
    paredes += [((0, 0), (MC, 0)), ((0, MR), (MC, MR)), ((0, 0), (0, MR)), ((MC, 0), (MC, MR))]
    return paredes, abiertos
PAREDES, ABIERTOS = _laberinto()
def _ruta():
    """recorrido (ida y vuelta por el árbol DFS) sólo por la mitad izquierda, siempre por pasillos abiertos"""
    out, vis = [], set()
    def dfs(p):
        vis.add(p); out.append(p)
        x, y = p
        for n in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
            if 0 <= n[0] < MC // 2 and 0 <= n[1] < MR and n not in vis and frozenset((p, n)) in ABIERTOS:
                dfs(n); out.append(p)
    dfs((0, 2))
    return out[:-1] if len(out) > 1 else out
RUTA = _ruta()

def cel(x, y): return MOX + (x + 0.5) * MB, MOY + (y + 0.5) * MB

def laberinto(F, t, roto=0.0, comidos=None, quedan_der=None, paredes_der=1.0, glitch_k=1.0, solo_izq=False):
    """roto 0..1: cuánto de la mitad derecha es basura"""
    c = F.c
    mid = MOX + MC * MB / 2
    # paredes
    for (a, b) in PAREDES:
        x0, y0 = MOX + a[0] * MB, MOY + a[1] * MB; x1, y1 = MOX + b[0] * MB, MOY + b[1] * MB
        der = min(x0, x1) >= mid - 1
        if der and (solo_izq or paredes_der <= 0.01): continue
        al = paredes_der if der else 1.0
        for cc, w, a2 in ((F.c, 9, 1.0), (F.g, 16, 0.7)):
            cc.set_source_rgba(*CIAN[:3], a2 * al); cc.set_line_width(w); cc.set_line_cap(cairo.LINE_CAP_ROUND)
            cc.move_to(x0, y0); cc.line_to(x1, y1); cc.stroke()
    # puntitos
    for y in range(MR):
        for x in range(MC):
            if comidos and (x, y) in comidos: continue
            if x >= MC // 2 and quedan_der is not None and (x * 7 + y * 3) % 10 >= quedan_der: continue
            px, py = cel(x, y)
            for cc, r, a2 in ((F.c, 7, 1), (F.g, 12, 0.6)):
                cc.set_source_rgba(*AMA[:3], a2); cc.arc(px, py, r, 0, 6.3); cc.fill()
    # basura en la mitad derecha
    if roto > 0:
        rr = np.random.default_rng(int(t * 12))
        n = int(MC // 2 * MR * 3 * roto)
        for i in range(n):
            gx = mid + rr.uniform(0, MC * MB / 2 - 30); gy = MOY + rr.uniform(0, MR * MB - 30)
            col = GARB[rr.integers(len(GARB))]
            if rr.random() < 0.5:
                c.set_source_rgba(*col[:3], 0.9 * glitch_k); c.rectangle(gx, gy, rr.uniform(14, 46), rr.uniform(10, 40)); c.fill()
            else:
                ch = "ABCDEFGHJKMNPRSTVXYZ0123456789#%&?"[rr.integers(34)]
                texto(c, ch, gx + 15, gy + 15, 38, (*col[:3], glitch_k), peso="Bold")

def orbe(F, x, y, s=1.0, k=1.0, t=0.0):
    """orbe brillante redondo (sin boca: no es el personaje)"""
    if k * s <= 0.01: return
    r = 30 * s * k * (1 + 0.06 * math.sin(t * 14))
    for cc, rr_, a in ((F.g, r * 1.8, 0.7), (F.c, r, 1.0)):
        cc.set_source(rgrad(x, y, 0, rr_, [(0, (1, 1, 0.9, a)), (0.5, (*AMA[:3], a)), (1, (*AMA[:3], 0))] if cc is F.g else
                            [(0, (1, 1, 0.92, 1)), (0.7, (*AMA[:3], 1)), (1, (*hx("E0A800")[:3], 1))]))
        cc.arc(x, y, rr_, 0, 6.3); cc.fill()

def pos_ruta(f):
    f = f % len(RUTA); i = int(f); p = f - i
    a, b = RUTA[i], RUTA[(i + 1) % len(RUTA)]
    (x0, y0), (x1, y1) = cel(*a), cel(*b)
    return lerp(x0, x1, p), lerp(y0, y1, p)

def estatica(F, x, y, w, h, t, a=0.35):
    c = F.c; rr = np.random.default_rng(int(t * 20))
    for i in range(60):
        yy = y + rr.uniform(0, h); c.set_source_rgba(1, 1, 1, a * rr.random()); c.rectangle(x, yy, w * rr.uniform(0.3, 1), rr.uniform(2, 6)); c.fill()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, vel=1.5)
    F.save(); F.cam(zoom=lerp(1.10, 1.0, ease(lt / 0.9)), cx=600, cy=1065, dy=1065 - H / 2, rot=0.012 * math.sin(t * 3))
    laberinto(F, t, roto=0.55 + 0.45 * (0.5 + 0.5 * math.sin(t * 9)), glitch_k=0.8, paredes_der=0.25)
    x, y = pos_ruta(t * 3.2)
    orbe(F, x, y, 1.0, k=1.0, t=t)
    F.restore()
    mid = MOX + MC * MB / 2
    if int(t * 7) % 3 == 0: estatica(F, mid, MOY, MC * MB / 2, MR * MB, t)
    if final:
        tn = tw(7, "nivel")
        if t < tw(7, "Por"):
            chip(F, W / 2, 520, "NI NAMCO LO SABÍA", 76, col=CIAN, k=back((t - ini(7)) / 0.3))
        else:
            chip(F, W / 2, 520, "EL NIVEL IMPOSIBLE", 80, col=CORAL, k=back((t - tw(7, "Por")) / 0.3))

def esc_B(F, t, lt, e):
    fondo(F, t, osc=0.1, vel=0.8)
    t256 = tw(1, "256"); tll = tw(1, "llegar"); t255 = tw(1, "255")
    c = F.c
    # número 256 que cae y rebota
    k = back((t - t256 + 0.1) / 0.4)
    yy = lerp(380, 600, ease((t - t256 + 0.1) / 0.35))
    if t >= t256 - 0.1 and t < tll:
        for cc, a in ((F.c, 1), (F.g, 0.8)):
            cc.save(); cc.translate(W / 2, yy); cc.scale(k, k)
            font(cc, 300); e2 = cc.text_extents("256"); cc.move_to(-e2.x_advance / 2, 110); cc.text_path("256")
            if cc is F.c:
                cc.set_source_rgba(0, 0, 0, 1); cc.set_line_width(26); cc.stroke_preserve()
            cc.set_source_rgba(*AMA[:3], a); cc.fill(); cc.restore()
    if t < t256 - 0.1:
        chip(F, W / 2, 520, "NIVEL ???", 100, col=AMA, k=back((t - ini(1)) / 0.3))
    # escalera de 255 escalones que la cámara sube
    p = ease((t - tll) / max(0.8, e["fin"] - tll)) if t >= tll else 0.0
    F.save(); F.cam(zoom=1.0, cx=600, cy=1050, dy=p * 700)
    for cc in F.both(): cc.save(); cc.rectangle(330, 640 - p * 700, 700, 650); cc.clip()
    for i in range(30 if (t < t256 - 0.1 or t >= tll) else 0):
        sx, sy = 340 + i * 30, 1280 - i * 50
        for cc, a in ((F.c, 1), (F.g, 0.5)):
            cc.set_source_rgba(*(CIAN if i % 5 else AMA)[:3], a); cc.rectangle(sx, sy, 120, 14); cc.fill()
    for cc in F.both(): cc.restore()
    F.restore()
    if t >= tll:
        n = min(255, int(1 + 254 * ease((t - tll) / max(0.6, t255 + 0.3 - tll))))
        chip(F, W / 2, 520, f"NIVEL {n}", 100, col=CIAN, k=back((t - tll) / 0.3))
        orbe(F, 760, 1050 + 10 * math.sin(t * 12), 1.1, k=1, t=t)
    if t >= t255:
        chipb(F, 1740, "255 NIVELES ANTES", 60, col=AMA, k=back((t - t255) / 0.3))

def esc_C(F, t, lt, e):
    fondo(F, t, vel=1.0)
    tll = tw(2, "llegas"); tmi = tw(2, "mitad"); tba = tw(2, "basura")
    roto = ease((t - tmi) / max(0.5, tba - tmi + 0.2)) if t >= tmi else 0.0
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / (e["fin"] - e["ini"]))), cx=600, cy=1065, rot=(0.03 * math.sin(t * 40) if t >= tba else 0))
    laberinto(F, t, roto=roto, paredes_der=1 - roto)
    x, y = cel(0, 2)
    orbe(F, x + 6 * math.sin(t * 5), y, 1.0, k=back((t - ini(2)) / 0.3), t=t)
    F.restore()
    if t >= tmi:
        mid = MOX + MC * MB / 2
        for cc, a in ((F.c, 0.9), (F.g, 0.9)):
            cc.set_source_rgba(1, 1, 1, a * roto); cc.rectangle(mid - 3, MOY - 20, 6, MR * MB + 40); cc.fill()
    chip(F, W / 2, 520, "¡LLEGASTE!" if t < tmi else "MEDIA PANTALLA ROTA", 96 if t < tmi else 76, col=VERDE if t < tmi else CORAL,
         k=back((t - ini(2)) / 0.3) if t < tmi else back((t - tmi) / 0.3))

def esc_D(F, t, lt, e):
    fondo(F, t, osc=0.1, vel=1.3)
    tle = tw(3, "Letras"); tpa = tw(3, "paredes")
    dur = e["fin"] - e["ini"]
    mid = MOX + MC * MB / 2
    F.save(); F.cam(zoom=lerp(1.0, 1.55, eio(lt / 1.2)), cx=lerp(600, mid + 190, eio(lt / 1.2)), cy=1065, dx=0)
    laberinto(F, t, roto=1.0, paredes_der=0.0)
    # el orbe choca contra paredes invisibles
    if t >= tpa - 0.3:
        f = ((t - tpa) * 2.2) % 1
        bx = mid + 120 + 70 * math.sin(f * math.pi) * (1 if int((t - tpa) * 2.2) % 2 else -1)
        by = MOY + 2.5 * MB
        orbe(F, bx, by, 1.0, t=t)
        if f < 0.15: chispa(F, bx, by, f / 0.15, col=CORAL)
    F.restore()
    chip(F, W / 2, 520, "LETRAS · NÚMEROS · COLORES", 58, col=AMA, k=back((t - tle) / 0.3)) if t < tpa - 0.3 else None
    if t >= tpa - 0.3:
        chip(F, W / 2, 520, "PAREDES INVISIBLES", 78, col=CIAN, k=back((t - tpa + 0.3) / 0.3))

def esc_E(F, t, lt, e):
    fondo(F, t, vel=0.7)
    tfe = tw(4, "feo"); tro = tw(4, "roto"); tpu = tw(4, "puntitos")
    quedan = 10 - int(9 * ease((t - tro) / max(0.6, tpu + 0.4 - tro))) if t >= tro else 10
    F.save(); F.cam(zoom=lerp(1.1, 1.0, ease(lt / 1.0)), cx=600, cy=1065)
    laberinto(F, t, roto=0.35 if t < tro else 0.6, paredes_der=0.15, glitch_k=0.45, quedan_der=quedan)
    F.restore()
    # los puntitos de la derecha "se apagan" con una chispa
    if t >= tro and quedan < 10:
        for y in range(MR):
            for x in range(MC // 2, MC):
                h = (x * 7 + y * 3) % 10
                if h == quedan:
                    px, py = cel(x, y); chispa(F, px, py, ((t - tro) * 3) % 1, col=AMA, n=8)
    if t < tro:
        chip(F, W / 2, 520, "LO FEO NO IMPORTA", 80, col=CIAN, k=back((t - tfe) / 0.3))
    else:
        chip(F, W / 2, 520, "CASI SIN PUNTITOS", 80, col=AMA, k=back((t - tro) / 0.3))

def corazon(F, x, y, s, col, k=1.0):
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.move_to(0, 30); c.curve_to(-70, -20, -40, -70, 0, -38); c.curve_to(40, -70, 70, -20, 0, 30); c.close_path()
    c.set_source_rgba(*col[:3], col[3] if len(col) > 3 else 1); c.fill(); c.restore()

def esc_F(F, t, lt, e):
    # el cambio visual más fuerte: barra gigante que se traba
    t244 = tw(5, "244"); tal = tw(5, "alcanzan"); tvi = tw(5, "vidas")
    fondo(F, t, osc=0.25, vel=2.0)
    c = F.c
    chip(F, W / 2, 520, "META: 244", 110, col=AMA, k=back((t - t244) / 0.3)) if t >= t244 - 0.1 else chip(F, W / 2, 520, "¿CUÁNTOS?", 100, col=CIAN, k=back((t - ini(5)) / 0.3))
    # barra
    x0, y0, w, h = 160, 860, 880, 120
    meta = 168 / 244
    p = meta * ease((t - t244) / max(0.6, tal - t244)) if t >= t244 else 0.0
    trabada = t >= tal
    c.set_source_rgba(1, 1, 1, 0.12); rrect(c, x0, y0, w, h, 30); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(5); rrect(c, x0, y0, w, h, 30); c.stroke()
    jit = 4 * math.sin(t * 60) if trabada else 0
    if p > 0:
        for cc, a in ((F.c, 1), (F.g, 0.7)):
            cc.set_source(lgrad(x0, 0, x0 + w, 0, [(0, (*AMA[:3], a)), (1, (*CORAL[:3], a))])); rrect(cc, x0 + 8 + jit, y0 + 8, (w - 16) * p, h - 16, 24); cc.fill()
    # línea de meta
    for cc, a in ((F.c, 1), (F.g, 0.8)):
        cc.set_source_rgba(*VERDE[:3], a); cc.rectangle(x0 + w - 14, y0 - 30, 10, h + 60); cc.fill()
    n = int(244 * p)
    texto(c, f"{n} / 244", W / 2, y0 + h + 90, 84, (*CREAM[:3], 1) if not trabada else (*CORAL[:3], 1))
    if trabada:
        # candado / tache sobre la barra
        kx = back((t - tal) / 0.3)
        c.save(); c.translate(x0 + 8 + (w - 16) * p + 50, y0 + h / 2); c.scale(kx, kx)
        c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-40, -40); c.line_to(40, 40); c.move_to(40, -40); c.line_to(-40, 40); c.stroke(); c.restore()
    # corazones (vidas) que se gastan
    if t >= tal:
        for i in range(5):
            gast = t >= tvi + 0.18 * i
            col = (*CORAL[:3], 0.25) if gast else CORAL
            corazon(F, 420 + i * 125, 1250 + (8 * math.sin(t * 8 + i) if not gast else 0), 1.1, col, k=back((t - tal - 0.06 * i) / 0.3))
    if t >= tvi:
        chipb(F, 1740, "NI CON TODAS TUS VIDAS", 58, col=CORAL, k=back((t - tvi) / 0.3))

def odometro(F, x, y, valor_f, s=1.0):
    """odómetro de 3 dígitos; valor_f puede ser fraccionario para que giren"""
    c = F.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.05, 0.06, 0.12, 1); rrect(c, -330, -150, 660, 300, 40); c.fill()
    c.set_source_rgba(*CIAN[:3], 0.8); c.set_line_width(6); rrect(c, -330, -150, 660, 300, 40); c.stroke()
    v = valor_f % 256
    for d in range(3):
        cx = -200 + d * 200
        c.save(); rrect(c, cx - 85, -120, 170, 240, 20); c.clip()
        c.set_source_rgba(0.96, 0.96, 1, 1); c.paint()
        div = 10 ** (2 - d)
        base = v / div
        dig = base % 10
        # sólo gira el dígito si las cifras de la derecha están por pasar
        frac = (v % div) / div if div > 1 else v % 1
        dig_i = int(dig) % 10
        off = 0.0
        if d == 2: off = v % 1
        elif (v % div) > div - 1: off = (v % 1)
        if valor_f % 256 >= 255 and valor_f % 256 < 256: off = valor_f % 1
        for j in (-1, 0, 1):
            nd = (dig_i + j) % 10
            if valor_f % 256 >= 255 and j == 1: nd = 0
            yy = (j - off) * 220
            texto(c, str(nd), cx, yy, 190, (0.08, 0.08, 0.14, 1))
        c.restore()
    c.restore()

def esc_G(F, t, lt, e):
    fondo(F, t, osc=0.1, vel=1.0)
    tca = tw(6, "causa"); tco = tw(6, "contador"); t255 = tw(6, "255"); tpa = tw(6, "pasarse"); tce = tw(6, "cero"); tcf = tw(6, "confunde")
    if t < tco:
        chip(F, W / 2, 520, "¿LA CAUSA?", 110, col=AMA, k=back((t - ini(6)) / 0.3))
    elif t < tpa:
        chip(F, W / 2, 520, "TOPE: 255", 110, col=CIAN, k=back((t - t255 + 0.2) / 0.3))
    else:
        chip(F, W / 2, 520, "VUELVE A CERO", 96, col=CORAL, k=back((t - tpa) / 0.3))
    # valor del odómetro
    if t < t255:
        v = 250 + 3 * ease((t - tco) / max(0.5, t255 - tco)) if t >= tco else 250
    elif t < tce:
        v = 253 + 2 * ease((t - t255) / max(0.4, tce - t255 - 0.2))
    else:
        v = 255 + min(1.0, ease((t - tce) / 0.35))
    sh = 10 * math.sin(t * 50) if tce <= t < tce + 0.6 else 0
    F.save(); F.cam(zoom=lerp(1.0, 1.08, eio(lt / (e["fin"] - e["ini"]))), cx=600, cy=1000, dx=sh)
    odometro(F, 600, 1000, v, 1.0)
    F.restore()
    if t >= tce:
        chispa(F, 600, 1000, (t - tce) / 0.7, col=CORAL, n=16)
        chispa(F, 600, 1000, (t - tce - 0.2) / 0.7, col=AMA, n=12)
    if t >= tcf - 0.2:
        # mini laberinto con media pantalla rota abajo, de recordatorio
        rr = np.random.default_rng(int(t * 12))
        for i in range(26):
            gx, gy = 600 + rr.uniform(0, 330), 1240 + rr.uniform(0, 160)
            F.c.set_source_rgba(*GARB[i % len(GARB)][:3], 0.9); F.c.rectangle(gx, gy, rr.uniform(12, 40), rr.uniform(10, 30)); F.c.fill()
        chipb(F, 1740, "EL JUEGO SE CONFUNDE", 58, col=MAGN, k=back((t - tcf + 0.2) / 0.3))

def gesto_pac(t):
    if ini(0) <= t < ini(1) or tw(2, "mitad") <= t < ini(3) or tw(6, "cero") <= t < ini(7): return "wow"
    if ini(4) <= t < ini(6) or ini(6) <= t < tw(6, "contador"): return "duda"
    return "feliz"
usar_gestos(gesto_pac)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("boom", 0.02, 0.16), ("buzz", 0.25, 0.1), ("ding", tw(0, "nadie"), 0.2, 659),
            ("boom", tw(1, "256"), 0.2), ("whoosh", tw(1, "llegar"), 0.16), ("ding", tw(1, "255"), 0.18, 988),
            ("ding", tw(2, "llegas"), 0.2, 1318), ("buzz", tw(2, "mitad"), 0.18), ("boom", tw(2, "basura"), 0.18),
            ("pop", tw(3, "Letras"), 0.14, 900), ("pop", tw(3, "números"), 0.14, 1100), ("pop", tw(3, "colores"), 0.14, 1300), ("buzz", tw(3, "paredes"), 0.14),
            ("whoosh", tw(4, "feo"), 0.14), ("pop", tw(4, "roto"), 0.14, 600), ("pop", tw(4, "puntitos"), 0.14, 500),
            ("ding", tw(5, "244"), 0.2, 784), ("buzz", tw(5, "alcanzan"), 0.2), ("pew", tw(5, "vidas"), 0.14),
            ("pop", tw(6, "causa"), 0.14, 900), ("ding", tw(6, "255"), 0.2, 1046), ("boom", tw(6, "cero"), 0.22), ("buzz", tw(6, "confunde"), 0.16),
            ("whoosh", tw(7, "Por"), 0.16), ("ding", tw(7, "pasar"), 0.22, 659)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")

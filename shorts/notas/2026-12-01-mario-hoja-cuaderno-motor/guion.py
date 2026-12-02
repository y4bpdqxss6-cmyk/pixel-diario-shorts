"""Short Pixel Diario 2026-12-01 (noche) — Mario nació en una hoja de cuaderno.
Guion de la cola (shorts/cola/2026-12-01-2-mario-hoja-de-cuaderno.md). Nada de Mario, bloques "?", tubos verdes, hongos
ni logos: solo una hoja de papel cuadriculado genérica, lápices genéricos, cuadritos de colores (tierra, ladrillo naranja,
monedas lisas, un bicho morado inventado), un monitor genérico, una pantalla genérica y un marco de museo.
Paleta "escritorio azul tinta": azul marino + papel crema + líneas azules + rojo de margen + amarillo lápiz.
Fuentes en fuentes.md. Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "Super Mario Bros. se diseñó con lápiz y una hoja de cuaderno.", "Súper Mario Bros se diseñó con lápiz y una hoja de cuaderno.", 0.98),
 ("B", "Es 1985, y sus niveles no nacieron en una computadora.", "Es mil novecientos ochenta y cinco, y sus niveles no nacieron en una computadora.", 1.1),
 ("C", "Nacieron en papel cuadriculado. Cada bloque y cada enemigo, dibujado a mano.", "Nacieron en papel cuadriculado. Cada bloque y cada enemigo, dibujado a mano.", 1.06),
 ("D", "Takashi Tezuka y Shigeru Miyamoto llenaban hoja tras hoja.", "Takashi Tezuka y Shiguéru Miyamoto llenaban hoja tras hoja.", 1.06),
 ("E", "Pero eso no es lo más raro.", "Pero eso no es lo más raro.", 1.02),
 ("F", "Esa hoja no era un boceto. Era el plano… y los programadores lo convertían en código.", "Esa hoja no era un boceto. Era el plano... y los programadores lo convertían en código.", 1.04),
 ("G", "En 2015, Nintendo mostró esas hojas. Todavía a lápiz.", "En dos mil quince, Nintendo mostró esas hojas. Todavía a lápiz.", 1.04),
 ("H", "Así que el nivel más famoso de la historia… empezó en una hoja de cuaderno.", "Así que el nivel más famoso de la historia... empezó en una hoja de cuaderno.", 1.0),
]
preparar(SEG)
GANCHO["texto"] = "HECHO CON LÁPIZ"
GANCHO["resalta"] = ["LÁPIZ"]
GANCHO["col"] = hx("FFC83D")

TINTA, PAPEL, LINEA, MARGEN, AMARILLO = hx("13213F"), hx("FFF6E2"), hx("7FA6E0"), hx("E5484D"), hx("FFC83D")
TIERRA, LADRILLO, ORO, BICHO, CIELO = hx("B5652E"), hx("E8843A"), hx("FFD049"), hx("8E5BD9"), hx("6EC6FF")

# ---------- el nivel genérico (columnas x filas de la cuadrícula) ----------
CW, RW = 20, 12
LAY = []
for cx in range(CW):
    if cx in (12, 13): continue
    LAY += [(cx, 10, "t"), (cx, 11, "t")]
LAY += [(cx, 6, "l") for cx in range(5, 10)] + [(7, 2, "l")]
LAY += [(10, 4, "m"), (11, 3, "m"), (14, 5, "m")]
LAY += [(8, 9, "b"), (15, 9, "b")]
for i, cx in enumerate(range(16, 20)):
    LAY += [(cx, 9 - j, "t") for j in range(i + 1)]
LAY.sort(key=lambda q: (q[0], -q[1]))
NL = len(LAY)
COL = {"t": TIERRA, "l": LADRILLO, "m": ORO, "b": BICHO}

def celda(c, x, y, s, tipo, modo="lapiz", a=1.0):
    """un cuadrito: modo lapiz (grafito sombreado) o color (bloque del juego, genérico)"""
    if modo == "lapiz":
        c.set_source_rgba(0.32, 0.33, 0.38, 0.85 * a)
        if tipo == "m":
            c.set_line_width(s * 0.09); c.arc(x + s / 2, y + s / 2, s * 0.32, 0, 6.3); c.stroke()
        elif tipo == "b":
            c.arc(x + s / 2, y + s * 0.6, s * 0.36, math.pi, 0); c.fill(); c.rectangle(x + s * 0.14, y + s * 0.6, s * 0.72, s * 0.28); c.fill()
        else:
            c.set_line_width(max(1.0, s * 0.05))
            for k in range(6):
                f = (k + 1) / 7
                c.move_to(x + s * f, y + s * 0.08); c.line_to(x + s * 0.08, y + s * f); c.stroke()
                c.move_to(x + s * 0.92, y + s * f); c.line_to(x + s * f, y + s * 0.92); c.stroke()
            c.rectangle(x + s * 0.06, y + s * 0.06, s * 0.88, s * 0.88); c.stroke()
        return
    col = COL[tipo]
    if tipo == "m":
        c.set_source_rgba(*hx("C98A1A")[:3], a); c.arc(x + s / 2, y + s / 2, s * 0.38, 0, 6.3); c.fill()
        c.set_source_rgba(*col[:3], a); c.arc(x + s / 2, y + s / 2, s * 0.28, 0, 6.3); c.fill()
    elif tipo == "b":
        c.set_source_rgba(*col[:3], a); c.arc(x + s / 2, y + s * 0.62, s * 0.4, math.pi, 0); c.fill()
        c.rectangle(x + s * 0.1, y + s * 0.6, s * 0.8, s * 0.3); c.fill()
        c.set_source_rgba(1, 1, 1, a)
        for ex in (0.36, 0.64): c.arc(x + s * ex, y + s * 0.55, s * 0.09, 0, 6.3); c.fill()
        c.set_source_rgba(0.1, 0.05, 0.2, a)
        for ex in (0.38, 0.66): c.arc(x + s * ex, y + s * 0.56, s * 0.04, 0, 6.3); c.fill()
    else:
        c.set_source_rgba(*col[:3], a); c.rectangle(x + 1, y + 1, s - 2, s - 2); c.fill()
        c.set_source_rgba(0, 0, 0, 0.25 * a); c.set_line_width(max(1.0, s * 0.06))
        if tipo == "l":
            c.move_to(x, y + s / 2); c.line_to(x + s, y + s / 2); c.stroke(); c.move_to(x + s / 2, y); c.line_to(x + s / 2, y + s / 2); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.18 * a); c.rectangle(x + 2, y + 2, s - 4, s * 0.16); c.fill()

def hoja(F, x, y, s, t, fill=1.0, rot=0.0, amarilla=0.0, color=0.0, k=1.0, salto=None):
    """hoja de papel cuadriculado centrada en (x,y); s = tamaño del cuadrito. fill = fracción del nivel dibujada.
    color = fracción de cuadritos que ya 'saltaron' a bloque de color. salto(i) -> desplazamiento vertical"""
    if k <= 0.01: return
    c = F.c; wv, hv = (CW + 2) * s, (RW + 2) * s
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.translate(-wv / 2, -hv / 2)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, 12, 18, wv, hv, 8); c.fill()
    pap = tuple(lerp(PAPEL[i], hx("E9D29A")[i], amarilla) for i in range(3))
    c.set_source_rgba(*pap, 1); rrect(c, 0, 0, wv, hv, 8); c.fill()
    c.set_source_rgba(*LINEA[:3], 0.55 - 0.25 * amarilla); c.set_line_width(1.6)
    for i in range(CW + 3): c.move_to(i * s, 0); c.line_to(i * s, hv); c.stroke()
    for j in range(RW + 3): c.move_to(0, j * s); c.line_to(wv, j * s); c.stroke()
    c.set_source_rgba(*MARGEN[:3], 0.7); c.set_line_width(3); c.move_to(s * 0.8, 0); c.line_to(s * 0.8, hv); c.stroke()
    n = int(NL * fill); nc = int(NL * color)
    for i, (cx, cy, tp) in enumerate(LAY[:n]):
        dy = salto(i) if salto else 0
        celda(c, (cx + 1) * s, (cy + 1) * s - dy, s, tp, "color" if i < nc else "lapiz")
    c.restore()
    # posición (en pantalla) del cuadrito que se está dibujando, para el lápiz
    i = max(0, min(NL - 1, n))
    cx, cy, _ = LAY[i]
    px, py = (cx + 1.5) * s - wv / 2, (cy + 1.5) * s - hv / 2
    ca, sa = math.cos(rot), math.sin(rot)
    return x + k * (px * ca - py * sa), y + k * (px * sa + py * ca)

def lapiz(F, x, y, s, ang, t, k=1.0):
    """lápiz genérico amarillo; (x,y) = la punta"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * k, s * k)
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(18, -8, 440, 46); c.fill()
    c.set_source_rgba(*hx("F2D2A0")[:3], 1); c.move_to(0, 0); c.line_to(70, -22); c.line_to(70, 22); c.close_path(); c.fill()
    c.set_source_rgba(0.2, 0.2, 0.22, 1); c.move_to(0, 0); c.line_to(22, -7); c.line_to(22, 7); c.close_path(); c.fill()
    c.set_source(lgrad(0, -22, 0, 22, [(0, hx("FFD95A")), (0.5, AMARILLO), (1, hx("D99A1E"))])); c.rectangle(70, -22, 330, 44); c.fill()
    c.set_source_rgba(0, 0, 0, 0.15); c.rectangle(70, -3, 330, 4); c.fill()
    c.set_source_rgba(0.75, 0.75, 0.78, 1); c.rectangle(400, -23, 34, 46); c.fill()
    c.set_source_rgba(*hx("FF8FA3")[:3], 1); rrect(c, 434, -22, 46, 44, 10); c.fill()
    c.restore()

def fondo(F, t, deriva=0.0, osc=0.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("0C1630")), (0.5, TINTA), (1, hx("0A1226"))])); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    # puntitos de tinta / estrellas de cuaderno que flotan
    rr = np.random.default_rng(1985)
    for i in range(70):
        x0, y0, sz, ph = rr.uniform(0, W), rr.uniform(0, H), rr.uniform(3, 8), rr.uniform(0, 6.3)
        px = (x0 + deriva + 15 * math.sin(t * 0.7 + ph)) % W; py = (y0 - t * 12 * (1 + i % 3)) % H
        F.c.set_source_rgba(*LINEA[:3], 0.25); F.c.rectangle(px, py, sz, sz); F.c.fill()
    for i in range(6):
        yy = 300 + i * 260 + 30 * math.sin(t * 0.5 + i)
        c.set_source_rgba(*LINEA[:3], 0.06); c.set_line_width(2); c.move_to(-50, yy); c.line_to(W + 50, yy); c.stroke()
    if osc > 0:
        c.set_source_rgba(0, 0, 0, osc); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

def monitor(F, x, y, s, t, x_roja=0.0, k=1.0, contenido=None):
    """monitor genérico sin marca (x,y = centro de la pantalla)"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.set_source_rgba(0.55, 0.55, 0.6, 1); c.rectangle(-60, 230, 120, 110); c.fill(); rrect(c, -180, 330, 360, 40, 14); c.fill()
    c.set_source(lgrad(0, -280, 0, 280, [(0, hx("D9D6CE")), (1, hx("A8A49A"))])); rrect(c, -380, -280, 760, 540, 40); c.fill()
    c.set_source_rgba(0.04, 0.06, 0.1, 1); rrect(c, -330, -235, 660, 440, 26); c.fill()
    c.restore()
    if contenido: contenido(F, x, y, s * k)
    if x_roja > 0:
        for cc, al in ((F.c, 1), (F.g, 0.8)):
            cc.save(); cc.translate(x, y); cc.scale(s * k, s * k)
            cc.set_source_rgba(*MARGEN[:3], al); cc.set_line_width(46); cc.set_line_cap(cairo.LINE_CAP_ROUND)
            p = ease(x_roja)
            cc.move_to(-180, -150); cc.line_to(-180 + 360 * min(1, p * 2), -150 + 300 * min(1, p * 2)); cc.stroke()
            if p > 0.5: cc.move_to(180, -150); cc.line_to(180 - 360 * (p - 0.5) * 2, -150 + 300 * (p - 0.5) * 2); cc.stroke()
            cc.restore()

def nivel_pantalla(F, x, y, s, n, a=1.0):
    """el nivel en píxeles (bloques de color) dentro de una pantalla genérica"""
    c = F.c; cel = 30 * s
    c.save(); c.translate(x - CW * cel / 2, y - RW * cel / 2 - 20 * s)
    c.set_source_rgba(*CIELO[:3], a); c.rectangle(0, 0, CW * cel, RW * cel); c.fill()
    for (cx, cy, tp) in LAY[:n]: celda(c, cx * cel, cy * cel, cel, tp, "color", a)
    c.restore()

# ---------- escenas ----------
HX, HY = W / 2, 1055
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, deriva=t * 20)
    dur = e["fin"] - e["ini"]
    ent = 1.0 if final else ease(lt / 0.5)
    rot = lerp(-0.35, -0.01, ent) + 0.01 * math.sin(t * 1.3)
    F.save(); F.cam(zoom=lerp(1.0, 1.03, eio(lt / dur)), cx=W / 2, cy=HY, dy=HY - H / 2)
    fill = lerp(0.05, 0.85, lt / max(1, dur)) if not final else min(1, 0.4 + lt / max(1, dur))
    px, py = hoja(F, HX, HY, 34, t, fill=fill, rot=rot, k=lerp(0.55, 1.0, ent))
    lapiz(F, px + 4 * math.sin(t * 25), py + 4 * math.cos(t * 31), 0.8, 0.6, t)
    F.restore()
    if final:
        kv = back((t - tw(7, "empezó")) / 0.35)
        if kv > 0: chip(F, W / 2, 560, "HECHO CON LÁPIZ", 78, col=AMARILLO, k=kv)

def esc_B(F, t, lt, e):
    fondo(F, t, deriva=-18 * lt, osc=0.1)
    dur = e["fin"] - e["ini"]
    tc = tw(1, "computadora")
    F.save(); F.cam(zoom=lerp(1.12, 1.0, ease(lt / 1.2)), dx=lerp(25, -25, eio(lt / dur)))
    monitor(F, W / 2, 1050, 0.95, t, x_roja=(t - tc) / 0.6, k=back((lt - 0.2) / 0.4))
    F.restore()
    chip(F, W / 2, 470, "1985", 130, col=AMARILLO, k=back(lt / 0.35))
    kn = back((t - tw(1, "no")) / 0.3)
    if kn > 0: chipb(F, 1720, "SIN COMPUTADORA", 54, col=MARGEN, k=kn)

def esc_C(F, t, lt, e):
    fondo(F, t, osc=0.05)
    tp = tw(2, "papel"); tb = tw(2, "bloque"); te = tw(2, "enemigo"); tm = tw(2, "mano")
    F.save(); F.cam(zoom=lerp(1.2, 1.38, ease(lt / 3.5)), cx=W / 2 + lerp(-40, 50, ease(lt / 4)), cy=HY, dy=900 - H / 2)
    col = ease((t - tb) / 2.0)
    def salto(i):
        ti = tb + 2.0 * i / NL
        return 18 * math.sin(math.pi * max(0, min(1, (t - ti) / 0.3)))
    hoja(F, HX, HY, 40, t, fill=1.0, rot=-0.03, color=col, salto=salto)
    F.restore()
    if t < tb: chip(F, W / 2, 420, "PAPEL CUADRICULADO", 66, col=LINEA, k=back((t - tp) / 0.3))
    elif t < tm: chip(F, W / 2, 420, "CADA BLOQUE", 84, col=LADRILLO, k=back((t - tb) / 0.3))
    else: chip(F, W / 2, 410, "A MANO", 110, col=AMARILLO, k=back((t - tm) / 0.3))
    ke = back((t - te) / 0.3)
    if ke > 0 and t < tm: chipb(F, 1720, "Y CADA ENEMIGO", 52, col=BICHO, k=ke)

def esc_D(F, t, lt, e):
    fondo(F, t, deriva=30 * lt)
    dur = e["fin"] - e["ini"]
    tt = tw(3, "Takashi"); ts = tw(3, "Shigeru"); th = tw(3, "hoja")
    F.save(); F.cam(zoom=lerp(1.0, 1.05, eio(lt / dur)), cy=HY, dy=1000 - H / 2)
    # pila de hojas que crece
    nh = int(min(5, 1 + 5 * ease((t - th) / 1.4)))
    for j in range(nh - 1, 0, -1):
        hoja(F, HX + 40 * j, HY - 30 * j, 36, t, fill=1.0, rot=0.05 * j - 0.1, k=0.9)
    p1 = hoja(F, HX, HY, 36, t, fill=lerp(0.2, 1.0, lt / max(1, dur)), rot=-0.05, k=0.95)
    F.restore()
    for i, (dx, ang) in enumerate(((-220, -0.9), (230, -2.3))):
        kk = back((t - (tt if i == 0 else ts)) / 0.35)
        xx = W / 2 + dx + 30 * math.sin(t * 4 + i); yy = 1080 + 40 * math.cos(t * 3.3 + i)
        lapiz(F, xx, yy, 0.8, ang, t, k=kk)
    k1 = back((t - tt) / 0.3)
    chip(F, W / 2, 440, "TAKASHI TEZUKA", 64, col=AMARILLO, k=k1)
    k2 = back((t - ts) / 0.3)
    if k2 > 0: chip(F, W / 2, 570, "SHIGERU MIYAMOTO", 60, col=hx("FF9A6B"), k=k2)
    kh = back((t - th) / 0.3)
    if kh > 0: chipb(F, 1720, "HOJA TRAS HOJA", 54, col=PAPEL, k=kh)

def esc_E(F, t, lt, e):
    fondo(F, t, osc=0.25)
    sac = 10 * math.sin(t * 45) * (1 - ease(lt / 1.2))
    F.save(); F.cam(zoom=lerp(1.2, 1.1, ease(lt / 1.2)), cy=HY, dy=980 - H / 2, dx=sac, rot=0.015 * math.sin(t * 30) * (1 - ease(lt / 1.2)))
    hoja(F, HX, HY, 36, t, fill=1.0, rot=-0.04)
    F.restore()
    chip(F, W / 2, 470, "PERO…", 120, col=AMARILLO, k=back(lt / 0.3))

def esc_F(F, t, lt, e):
    # el cambio más fuerte: los cuadritos salen volando de la hoja y arman el nivel en una pantalla
    fondo(F, t, deriva=-25 * lt)
    tb = tw(5, "boceto"); tpl = tw(5, "plano"); tpr = tw(5, "programadores"); tc = tw(5, "código")
    vuela = ease((t - tpr + 0.2) / 2.4)
    hs, hy, HXF = 30, 1320, 650
    hoja(F, HXF, hy, hs, t, fill=1.0, rot=0.0, k=1.0)
    sx, sy, ss = W / 2, 760, 0.82
    n_llegados = int(NL * vuela)
    monitor(F, sx, sy, ss, t, k=back(lt / 0.4), contenido=lambda F2, x, y, s: nivel_pantalla(F2, x, y, s, n_llegados))
    # cuadritos en el aire
    wv, hv = (CW + 2) * hs, (RW + 2) * hs; cel = 30 * ss
    for i, (cx, cy, tp) in enumerate(LAY):
        q = (vuela * NL - i) / 6
        if 0 < q < 1:
            q = ease(q)
            x0 = HXF - wv / 2 + (cx + 1) * hs; y0 = hy - hv / 2 + (cy + 1) * hs
            x1 = sx - CW * cel / 2 + cx * cel; y1 = sy - RW * cel / 2 - 20 * ss + cy * cel
            xx = lerp(x0, x1, q); yy = lerp(y0, y1, q) - 160 * math.sin(math.pi * q)
            if xx < 340 and yy > 1280: continue
            celda(F.c, xx, yy, lerp(hs, cel, q), tp, "color")
            F.g.set_source_rgba(*AMARILLO[:3], 0.35); F.g.arc(xx + 15, yy + 15, 18, 0, 6.3); F.g.fill()
    if t < tpl: chip(F, W / 2, 400, "NO ERA UN BOCETO", 66, col=PAPEL, k=back((t - tb) / 0.3))
    elif t < tc: chip(F, W / 2, 400, "ERA EL PLANO", 84, col=AMARILLO, k=back((t - tpl) / 0.3))
    else: chip(F, W / 2, 400, "PAPEL → CÓDIGO", 74, col=CIELO, k=back((t - tc) / 0.3))

def esc_G(F, t, lt, e):
    c = F.c; fondo(F, t, osc=0.35)
    dur = e["fin"] - e["ini"]
    tl = tw(6, "lápiz")
    # foco de museo
    F.g.set_source(rgrad(W / 2, 1050, 0, 620, [(0, (1, 0.9, 0.6, 0.25)), (1, (1, 0.85, 0.5, 0))])); F.g.arc(W / 2, 1050, 620, 0, 6.3); F.g.fill()
    F.save(); F.cam(zoom=lerp(1.0, 1.1, eio(lt / dur)), cy=990, dy=990 - H / 2)
    km = back((lt - 0.1) / 0.45) * 0.8
    if km > 0.01:
        c.save(); c.translate(W / 2, 990); c.scale(km, km)
        c.set_source(lgrad(-470, -350, 470, 350, [(0, hx("F5C451")), (0.5, hx("B8862B")), (1, hx("F0C060"))])); rrect(c, -470, -340, 940, 680, 16); c.fill()
        c.set_source_rgba(0.25, 0.15, 0.05, 1); c.rectangle(-430, -300, 860, 600); c.fill()
        c.restore()
        hoja(F, W / 2, 990, 36, t, fill=1.0, amarilla=0.85, k=km * 0.98)
    F.restore()
    chip(F, W / 2, 470, "2015", 130, col=AMARILLO, k=back(lt / 0.35))
    kl = back((t - tl) / 0.3)
    if kl > 0:
        lapiz(F, 780, 1500, 0.7, -2.6, t, k=kl)
        chipb(F, 1740, "TODAVÍA A LÁPIZ", 54, col=PAPEL, k=kl)

def gesto_hoja(t):
    if ini(4) <= t < ini(5) or tw(5, "programadores") <= t < ini(6) or tw(1, "computadora") <= t < ini(2): return "wow"
    if ini(5) <= t < tw(5, "plano"): return "duda"
    return "feliz"
usar_gestos(gesto_hoja)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("whoosh", 0.02, 0.18), ("pop", 0.3, 0.16, 900), ("ding", tw(0, "lápiz"), 0.2, 659),
            ("whoosh", tw(1, "Es"), 0.18), ("ding", tw(1, "1985"), 0.2, 1318), ("buzz", tw(1, "computadora"), 0.18),
            ("pop", tw(2, "papel"), 0.16, 1100), ("ding", tw(2, "bloque"), 0.18, 1568), ("pop", tw(2, "enemigo"), 0.16, 700), ("ding", tw(2, "mano"), 0.2, 2093),
            ("pop", tw(3, "Takashi"), 0.16, 1000), ("pop", tw(3, "Shigeru"), 0.16, 1200), ("whoosh", tw(3, "hoja"), 0.16),
            ("boom", ini(4) + 0.05, 0.16), ("whoosh", tw(5, "boceto"), 0.16), ("ding", tw(5, "plano"), 0.2, 1760),
            ("whoosh", tw(5, "programadores"), 0.2), ("pew", tw(5, "programadores") + 0.6, 0.12), ("ding", tw(5, "código"), 0.22, 2093),
            ("ding", tw(6, "2015"), 0.2, 1318), ("pop", tw(6, "lápiz"), 0.18, 900),
            ("ding", tw(7, "empezó"), 0.22, 659)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="aventura")

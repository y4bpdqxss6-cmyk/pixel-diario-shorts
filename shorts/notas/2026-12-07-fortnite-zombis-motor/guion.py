"""Short Pixel Diario 2026-12-07 (noche) — Fortnite iba a ser un juego de zombis.
Guion de la cola (shorts/cola/2026-12-07-2-fortnite-iba-a-ser-de-zombis.md). Nada de personajes, la llama, el autobús,
el pico ni logos del juego: tablas de colores, manos verdes de caricatura, isla genérica con puntitos, calendarios,
cronómetro, sellos y un martillo genérico.
Paleta "tormenta": morado profundo + verde ácido + naranja. Música "epico". Gancho: fuerte de tablas que se arma solo.
Subtítulos propios: 3-6 palabras, 76 px, en y 780 sobre caja oscura, palabra actual en verde.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *

SEG = [
 ("A", "Fortnite iba a ser un juego de construir fuertes contra zombis.", "Fórtnait iba a ser un juego de construir fuertes contra zombis.", 1.02),
 ("B", "Epic Games lo presentó en 2011: juntabas material y aguantabas oleadas.", "Épic Guéims lo presentó en dos mil once: juntabas material y aguantabas oleadas.", 1.08),
 ("C", "Pero tardó seis años en salir.", "Pero tardó seis años en salir.", 1.04),
 ("D", "Llegó en julio de 2017, y había que pagarlo.", "Llegó en julio de dos mil diecisiete, y había que pagarlo.", 1.08),
 ("E", "Y le fue más o menos.", "Y le fue más o menos.", 1.0),
 ("F", "Pero en el equipo vieron un modo que estaba de moda: cien jugadores, y solo gana uno.", "Pero en el equipo vieron un modo que estaba de moda: cien jugadores, y solo gana uno.", 1.08),
 ("G", "Tomaron las paredes y las armas del juego de zombis…", "Tomaron las paredes y las armas del juego de zombis...", 1.06),
 ("H", "y en solo dos meses armaron ese modo. Gratis.", "y en solo dos meses armaron ese modo. Gratis.", 1.04),
 ("I", "Salió en septiembre de 2017, dos meses después del original.", "Salió en septiembre de dos mil diecisiete, dos meses después del original.", 1.1),
 ("J", "Y se comió al juego.", "Y se comió al juego.", 1.0),
 ("K", "Porque Fortnite iba a ser un juego de construir fuertes contra zombis.", "Porque Fórtnait iba a ser un juego de construir fuertes contra zombis.", 1.02),
]
preparar(SEG)

# ---------- subtítulos: 3-6 palabras, grandes, sobre caja oscura; cortan en la puntuación y nunca en una palabra de unión ----------
SUB_Y, SUB_SIZE, SUB_MAXW = 780, 76, 900
UNION = {"a", "la", "el", "y", "de", "del", "que", "en", "un", "una", "las", "los", "al", "con", "ese", "se", "le", "lo", "no"}
_cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
def _lw(g): return re.sub(r"\W", "", g[-1][0]).lower()
for _s in voz:
    _ng, _cur = [], []
    for _p in _s["pal"]:
        font(_cx, SUB_SIZE, "Black")
        if _cur and (len(_cur) >= 6 or _cx.text_extents(" ".join(q[0] for q in _cur + [_p])).x_advance > SUB_MAXW):
            _ng.append(_cur); _cur = []
        _cur.append(_p)
        if _p[0][-1] in ".?…" or (_p[0][-1] in ",:" and len(_cur) >= 2):
            _ng.append(_cur); _cur = []
    if _cur:
        font(_cx, SUB_SIZE, "Black")
        if _ng and len(_cur) == 1 and len(_ng[-1]) < 6 and _ng[-1][-1][0][-1] not in ".?…,:" and _cx.text_extents(" ".join(q[0] for q in _ng[-1] + _cur)).x_advance <= SUB_MAXW: _ng[-1] += _cur
        else: _ng.append(_cur)
    for i in range(len(_ng) - 1):   # nada de terminar un grupo en "de", "y", "la"…
        while len(_ng[i]) > 1 and _lw(_ng[i]) in UNION and _ng[i][-1][0][-1] not in ".,:…?":
            _ng[i + 1].insert(0, _ng[i].pop())
    _s["grp"] = _ng

def subs_grandes(F, t):
    s = next((s for s in voz if s["ini"] <= t < s["fin"]), voz[-1])
    g = None
    for gg in s["grp"]:
        if gg[0][1] - 0.05 <= t: g = gg
    if g is None: g = s["grp"][0]
    c = F.c; font(c, SUB_SIZE, "Black")
    esp = c.text_extents("A A").x_advance - c.text_extents("AA").x_advance
    ws = [(p, c.text_extents(p[0]).x_advance) for p in g]
    tot = sum(w for _, w in ws) + esp * (len(ws) - 1)
    sc = min(1.0, 960 / max(1, tot + 68))
    k = ease((t - g[0][1] + 0.05) / 0.12)
    c.save(); c.translate(W / 2, SUB_Y); c.scale(sc * (0.92 + 0.08 * k), sc * (0.92 + 0.08 * k)); c.translate(-W / 2, -SUB_Y)
    rrect(c, W / 2 - tot / 2 - 34, SUB_Y - 62, tot + 68, 118, 26); c.set_source_rgba(0.04, 0.01, 0.08, 0.84); c.fill()
    x = W / 2 - tot / 2; y = SUB_Y + SUB_SIZE * 0.36
    dichas = [p for p, _ in ws if p[1] - 0.04 <= t] or [g[0]]
    for p, w in ws:
        actual = p is dichas[-1]
        col = (0.49, 1, 0.31, 1) if actual else (1, 1, 1, 1)
        c.move_to(x, y); c.text_path(p[0]); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(10)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col); c.fill()
        x += w + esp
    c.restore()
motor.subtitulos = subs_grandes

GANCHO["texto"] = "FORTNITE ERA DE ZOMBIS"
GANCHO["resalta"] = ["ZOMBIS"]
GANCHO["col"] = hx("7CFF4F")

# ---------- paleta ----------
M1, M2, M3 = hx("0C0620"), hx("26104C"), hx("3E1A72")
VERDE, VERDE2 = hx("7CFF4F"), hx("2E9E1C")
NAR, NAR2 = hx("FF9A2E"), hx("C2560C")
MAG = hx("FF4FB8")
CIAN = hx("47E6FF")
PLATA, PLATA2 = hx("E4E9F2"), hx("8D97AA")
TINTA = hx("1E1830")
ROJO = hx("FF4A4A")
CHIP_Y = 410

def camf(F, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0):
    F.cam(zoom=zoom, cx=cx, cy=cy, rot=rot, dx=cx - W / 2, dy=cy - H / 2)

def sombra(F, x, y, w, a=0.45):
    c = F.c; c.save(); c.translate(x, y); c.scale(w, w * 0.16)
    c.set_source(rgrad(0, 0, 0.1, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()

def mezcla(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

def flash(F, t, t0, col=(1, 0.96, 0.85), d=0.2):
    if t0 <= t < t0 + d:
        F.c.set_source_rgba(*col, 0.85 * (1 - (t - t0) / d)); F.c.rectangle(-900, -900, W + 1800, H + 1800); F.c.fill()

# ---------- fondos ----------
def fondo_tormenta(F, t, top=M1, mid=M2, suelo=M3, hor=1330, rayo=VERDE, lluvia=True):
    """cielo de tormenta con nubes que pasan, relámpagos cada tanto, colinas lejanas, lluvia y suelo"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, hor, [(0, top), (1, mid)])); c.rectangle(-900, -900, W + 1800, hor + 900); c.fill()
    tr = t * 0.45 + 0.55
    rel = max(0, 1 - (tr % 1) / 0.06) if (int(tr) % 2 == 0 and t > 1.6) else 0
    if rel > 0:
        F.g.set_source_rgba(*rayo[:3], 0.25 * rel); F.g.rectangle(-900, -900, W + 1800, hor + 900); F.g.fill()
    for i in range(6):   # nubes
        x = ((i * 260 + t * (20 + 6 * i)) % (W + 600)) - 300; y = 240 + (i % 3) * 120
        c.set_source_rgba(*mezcla(mid, (1, 1, 1, 1), 0.08)[:3], 0.55)
        for dx, r in ((-90, 70), (0, 100), (95, 75)): c.arc(x + dx, y, r, 0, 6.3); c.fill()
    c.set_source_rgba(*mezcla(top, (0, 0, 0, 1), 0.3)[:3], 1)   # colinas
    c.move_to(-200, hor)
    for x in range(-200, W + 240, 40): c.line_to(x, hor - 120 - 60 * math.sin(x / 160) - 40 * math.sin(x / 57))
    c.line_to(W + 240, hor); c.close_path(); c.fill()
    c.set_source(lgrad(0, hor, 0, H, [(0, suelo), (1, top)])); c.rectangle(-900, hor, W + 1800, H - hor + 900); c.fill()
    if lluvia:
        c.set_line_width(3)
        rr = np.random.default_rng(5)
        for i in range(90):
            x = (rr.uniform(-200, W + 200) + t * 260) % (W + 300) - 150; y = (rr.uniform(0, H) + t * 900) % H
            c.set_source_rgba(0.75, 0.8, 1, 0.16); c.move_to(x, y); c.line_to(x - 14, y + 46); c.stroke()

def fondo_rayos(F, t, col1, col2, rayos=VERDE, cy=1100):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, col1), (1, col2)])); c.rectangle(-900, -900, W + 1800, H + 1800); c.fill()
    F.g.save(); F.g.translate(W / 2, cy); F.g.rotate(-t * 0.35)
    for i in range(16):
        a = i * 2 * math.pi / 16; F.g.move_to(0, 0); F.g.arc(0, 0, 1500, a, a + 0.12); F.g.close_path()
        F.g.set_source_rgba(*rayos[:3], 0.08); F.g.fill()
    F.g.restore()
    rr = np.random.default_rng(8)
    for i in range(60):
        x = (rr.uniform(0, W) - t * 12 * (1 + i % 3)) % W; y = (rr.uniform(0, H) - t * 30) % H
        F.c.set_source_rgba(*rayos[:3], 0.1 + 0.06 * math.sin(t * 2 + i)); F.c.arc(x, y, 2 + i % 3, 0, 6.3); F.c.fill()

def fondo_mar(F, t, top=hx("06142E"), mid=hx("0E3A6A"), agua=hx("0F4C80"), hor=900):
    c = F.c
    c.set_source(lgrad(0, 0, 0, hor, [(0, top), (1, mid)])); c.rectangle(-900, -900, W + 1800, hor + 900); c.fill()
    c.set_source(lgrad(0, hor, 0, H, [(0, agua), (1, top)])); c.rectangle(-900, hor, W + 1800, H - hor + 900); c.fill()
    c.set_line_width(4)
    for j in range(16):
        yy = hor + (H - hor) * ((j + (t * 0.3) % 1) / 16) ** 1.5
        c.set_source_rgba(*CIAN[:3], 0.1 + 0.2 * (yy - hor) / (H - hor)); c.move_to(-100, yy)
        for x in range(-100, W + 120, 40): c.line_to(x, yy + 7 * math.sin(x / 70 + t * 2 + j))
        c.stroke()

# ---------- objetos ----------
def tabla(c, x, y, w, h, rot=0.0, col=NAR, col2=NAR2, a=1.0):
    """tabla de color con vetas y dos clavos"""
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(rot)
    c.push_group()
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, mezcla(col, (1, 1, 1, 1), 0.3)), (0.5, col), (1, col2)])); rrect(c, -w / 2, -h / 2, w, h, 8); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke()
    c.set_source_rgba(*col2[:3], 0.7); c.set_line_width(3)
    for k in (-0.2, 0.15):
        c.move_to(-w / 2 + 14, h * k); c.curve_to(-w / 6, h * k - 6, w / 6, h * k + 6, w / 2 - 14, h * k); c.stroke()
    for d in (-1, 1):
        c.set_source_rgba(*PLATA[:3], 1); c.arc(d * (w / 2 - 22), 0, 7, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def fuerte(F, x, y, s, t, arma=1.0, a=1.0, sacude=0.0):
    """fuerte genérico de tablas (pared frontal + techo) que se arma tabla por tabla según `arma` (0-1)"""
    if a <= 0.01: return
    c = F.c
    sombra(F, x, y + 30 * s, 330 * s, 0.55)
    piezas = []
    for i in range(5):   # pared horizontal, de abajo hacia arriba
        piezas.append(("h", 0, -60 - i * 78, 560, 70))
    for d in (-1, 1):    # postes
        piezas.append(("v", d * 300, -210, 60, 430))
    piezas.append(("t", -150, -470, 380, 62))   # techo
    piezas.append(("t2", 150, -470, 380, 62))
    n = len(piezas)
    for i, (tipo, px, py, w, h) in enumerate(piezas):
        k = (arma * n - i)
        if k <= 0: continue
        kk = min(1, k)
        caida = (1 - ease(kk)) * 420
        rot = {"t": -0.42, "t2": 0.42}.get(tipo, 0.0) + (1 - ease(kk)) * (0.6 if i % 2 else -0.6) + sacude * 0.04 * math.sin(t * 30 + i)
        ancho, alto = (w, h) if tipo != "v" else (w, h)
        c.save(); c.translate(x, y); c.scale(s, s)
        col, col2 = (NAR, NAR2) if tipo != "v" else (hx("FFC04A"), hx("C97F10"))
        tabla(c, px, py - caida, ancho, alto, rot, col, col2, a=a * min(1, kk * 3))
        c.restore()

def mano(c, x, y, s, t, fase=0.0, a=1.0):
    """mano verde de caricatura que sale del suelo (sin personaje): brazo, palma redonda y 4 dedos que se mueven"""
    if a <= 0.01 or s <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(0.18 * math.sin(t * 3 + fase)); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -260, 0, 60, [(0, hx("A6FF7A")), (0.5, VERDE), (1, VERDE2)]))
    rrect(c, -40, -150, 80, 220, 30); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
    for i, ang in enumerate((-0.55, -0.18, 0.18, 0.55)):
        fl = 0.25 * math.sin(t * 6 + fase + i)
        c.save(); c.translate(math.sin(ang) * 50, -190); c.rotate(ang + fl)
        c.set_source(lgrad(0, -110, 0, 0, [(0, hx("A6FF7A")), (1, VERDE)])); rrect(c, -17, -110, 34, 115, 17); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 1); c.set_line_width(6); c.stroke(); c.restore()
    c.arc(0, -180, 72, 0, 6.3); c.set_source(lgrad(0, -250, 0, -110, [(0, hx("A6FF7A")), (1, VERDE)])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.45); c.save(); c.translate(-28, -215); c.scale(16, 26); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(*VERDE2[:3], 0.8)
    for dx, dy, r in ((20, -160, 10), (-14, -120, 7), (8, -60, 9)): c.arc(dx, dy, r, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def manos(F, t, y, k, xs=(440, 615, 790, 960), s=0.72):
    for i, x in enumerate(xs):
        kk = back((k * len(xs) - i * 0.6) / 1.2) if k < 1 else 1.0
        if kk <= 0: continue
        sube = 70 * math.sin(t * 2.2 + i * 1.3)
        F.g.set_source_rgba(*VERDE[:3], 0.18 * min(1, kk)); F.g.arc(x, y - 120, 150 * s, 0, 6.3); F.g.fill()
        mano(F.c, x, y + (1 - min(1, kk)) * 300 - sube * 0.3, s * min(1.1, kk), t, fase=i * 1.7)
    # tierra que tapa la base de las manos
    c = F.c
    c.set_source(lgrad(0, y, 0, y + 160, [(0, hx("1A0E30")), (1, hx("0C0620"))])); c.rectangle(-900, y + 40, W + 1800, 400); c.fill()
    c.set_source_rgba(*VERDE[:3], 0.25); c.set_line_width(4); c.move_to(-100, y + 40)
    for x in range(-100, W + 120, 30): c.line_to(x, y + 40 + 8 * math.sin(x / 40))
    c.stroke()

def calendario(F, x, y, s, txt, col=NAR, rot=0.0, a=1.0, head="AÑO", size=170):
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    sombra(F, x, y + 210 * s, 200 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -190, 0, 190, [(0, hx("FFFFFF")), (1, hx("D4D8E6"))])); rrect(c, -170, -190, 340, 380, 22); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*col[:3], 1); rrect(c, -170, -190, 340, 110, 22); c.fill(); c.rectangle(-170, -110, 340, 30); c.fill()
    texto(c, head, 0, -135, 50, (1, 1, 1, 1))
    texto(c, txt, 0, 60, size, (*TINTA[:3], 1))
    for d in (-1, 1): c.set_source_rgba(*PLATA2[:3], 1); rrect(c, d * 90 - 12, -214, 24, 56, 12); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def oleadas(F, x, y, t, n_on, a=1.0):
    """tres barras de 'oleada' que se llenan"""
    c = F.c
    for i in range(3):
        k = max(0, min(1, n_on - i))
        yy = y + i * 120
        c.set_source_rgba(0, 0, 0, 0.55 * a); rrect(c, x - 330, yy - 42, 660, 84, 20); c.fill()
        c.set_source_rgba(*VERDE[:3], a); rrect(c, x - 320, yy - 32, 640 * ease(k), 64, 16); c.fill()
        c.set_source_rgba(1, 1, 1, 0.8 * a); c.set_line_width(4); rrect(c, x - 330, yy - 42, 660, 84, 20); c.stroke()
        texto(c, f"OLEADA {i + 1}", x, yy, 46, (1, 1, 1, a) if k < 0.5 else (*TINTA[:3], a))

def caja(F, x, y, s, t, rot=0.0, a=1.0, col=MAG, col2=hx("9E1C70"), txt="?"):
    """caja de juego genérica sin marca"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    sombra(F, x, y + 300 * s, 260 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.push_group()
    c.set_source(lgrad(0, -280, 0, 280, [(0, mezcla(col, (1, 1, 1, 1), 0.3)), (0.5, col), (1, col2)])); rrect(c, -200, -280, 400, 560, 20); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -160, -230, 320, 330, 16); c.fill()
    texto(c, txt, 0, -65, 200, (1, 1, 1, 1))
    c.set_source_rgba(1, 1, 1, 0.35); rrect(c, -180, -266, 300, 14, 7); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def precio(F, x, y, s, rot=0.0, a=1.0):
    """etiqueta de precio genérica con un signo $"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-200, -90); c.line_to(130, -90); c.line_to(210, 0); c.line_to(130, 90); c.line_to(-200, 90); c.close_path()
    c.set_source(lgrad(0, -90, 0, 90, [(0, hx("FFE27A")), (1, hx("E2A80F"))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.set_source_rgba(*TINTA[:3], 1); c.arc(140, 0, 16, 0, 6.3); c.fill()
    texto(c, "$ $ $", -40, 0, 84, (*TINTA[:3], 1))
    c.restore()

def termometro(F, x, y, s, nivel, t, a=1.0):
    c = F.c
    sombra(F, x, y + 330 * s, 160 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source(lgrad(-60, 0, 60, 0, [(0, hx("FFFFFF")), (1, hx("C8CEDC"))])); rrect(c, -60, -330, 120, 560, 60); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(8); c.stroke()
    c.arc(0, 260, 100, 0, 6.3); c.set_source(lgrad(0, 160, 0, 360, [(0, hx("FFFFFF")), (1, hx("C8CEDC"))])); c.fill_preserve(); c.stroke()
    c.set_source_rgba(*NAR[:3], 1); c.arc(0, 260, 70, 0, 6.3); c.fill()
    hh = 520 * nivel
    rrect(c, -30, 230 - hh, 60, hh + 30, 30); c.fill()
    for i in range(6):
        c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(5); c.move_to(60, 160 - i * 90); c.line_to(100, 160 - i * 90); c.stroke()
    c.restore()

def isla(F, x, y, s, t, a=1.0):
    """isla genérica: arena, pasto, árboles redondos y un río"""
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group()
    def blob(r):
        c.move_to(r, 0)
        for i in range(1, 61):
            an = i * 2 * math.pi / 60; rr = r * (1 + 0.08 * math.sin(an * 3) + 0.05 * math.sin(an * 7))
            c.line_to(math.cos(an) * rr, math.sin(an) * rr * 0.62)
        c.close_path()
    blob(470); c.set_source_rgba(1, 0.88, 0.55, 1); c.fill()
    blob(420); c.set_source(lgrad(0, -260, 0, 260, [(0, hx("6BE36A")), (1, hx("1F8E3A"))])); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
    c.set_source_rgba(0.3, 0.7, 1, 1); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-330, -60); c.curve_to(-150, 40, -60, -120, 120, -20); c.curve_to(220, 40, 280, 120, 360, 110); c.stroke()
    rr = np.random.default_rng(3)
    for i in range(18):
        tx, ty = rr.uniform(-350, 350), rr.uniform(-210, 210)
        if (tx / 420) ** 2 + (ty / 260) ** 2 > 0.8: continue
        c.set_source_rgba(0.05, 0.4, 0.15, 1); c.arc(tx, ty, 24, 0, 6.3); c.fill()
        c.set_source_rgba(0.3, 0.75, 0.35, 1); c.arc(tx - 5, ty - 6, 12, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def jugadores(F, x, y, s, t, vivos, n=100, corona_k=0.0):
    """100 puntitos de colores sobre la isla; se apagan hasta que queda `vivos`"""
    c = F.c
    cols = [VERDE, NAR, MAG, CIAN, hx("FFE14A"), PLATA]
    rr = np.random.default_rng(21)
    pts = []
    while len(pts) < n:
        px, py = rr.uniform(-380, 380), rr.uniform(-230, 230)
        if (px / 400) ** 2 + (py / 245) ** 2 < 0.9: pts.append((px, py))
    orden = rr.permutation(n)
    gan = int(orden[0])
    for i, (px, py) in enumerate(pts):
        rank = int(np.where(orden == i)[0][0])
        vivo = rank < vivos
        X, Y = x + px * s + 4 * math.sin(t * 3 + i), y + py * s + 3 * math.cos(t * 2.5 + i)
        if vivo:
            c.set_source_rgba(0, 0, 0, 1); c.arc(X, Y, 15 * s, 0, 6.3); c.fill()
            c.set_source_rgba(*cols[i % 6][:3], 1); c.arc(X, Y, 11 * s, 0, 6.3); c.fill()
        else:
            c.set_source_rgba(0.2, 0.2, 0.25, 0.5); c.arc(X, Y, 8 * s, 0, 6.3); c.fill()
    if vivos <= 1:
        px, py = pts[gan]; X, Y = x + px * s, y + py * s
        F.g.set_source(rgrad(X, Y, 5, 120, [(0, (1, 0.88, 0.3, 0.9)), (1, (1, 0.88, 0.3, 0))])); F.g.arc(X, Y, 120, 0, 6.3); F.g.fill()
        c.set_source_rgba(0, 0, 0, 1); c.arc(X, Y, 26, 0, 6.3); c.fill()
        c.set_source_rgba(1, 0.88, 0.3, 1); c.arc(X, Y, 20, 0, 6.3); c.fill()
        if corona_k > 0: corona(F, X, Y - 70, 0.8 * min(1.1, corona_k), min(1, corona_k))
    return pts

def martillo(F, x, y, s, rot=0.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source(lgrad(-22, 0, 22, 0, [(0, hx("FFC04A")), (1, hx("C97F10"))])); rrect(c, -22, -40, 44, 300, 18); c.fill_preserve()
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(7); c.stroke()
    c.set_source(lgrad(0, -110, 0, -20, [(0, PLATA), (1, PLATA2)])); rrect(c, -120, -110, 240, 90, 16); c.fill_preserve(); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.5); rrect(c, -105, -100, 200, 14, 7); c.fill()
    c.restore()

def cronometro(F, x, y, r, t, ang, txt, a=1.0):
    c = F.c
    sombra(F, x, y + r * 1.15, r, 0.5)
    c.save()
    c.set_source_rgba(*PLATA2[:3], 1); rrect(c, x - 40, y - r - 70, 80, 60, 12); c.fill()
    c.set_source(lgrad(x, y - r, x, y + r, [(0, hx("FFFFFF")), (1, hx("CBD2E2"))])); c.arc(x, y, r, 0, 6.3); c.fill_preserve()
    c.set_source_rgba(*NAR[:3], 1); c.set_line_width(r * 0.1); c.stroke()
    c.move_to(x, y); c.arc(x, y, r * 0.86, -math.pi / 2, -math.pi / 2 + ang); c.close_path(); c.set_source_rgba(*VERDE[:3], 0.55); c.fill()
    for i in range(12):
        an = i * math.pi / 6
        c.set_source_rgba(*TINTA[:3], 1); c.set_line_width(r * 0.03)
        c.move_to(x + math.cos(an) * r * 0.78, y + math.sin(an) * r * 0.78); c.line_to(x + math.cos(an) * r * 0.88, y + math.sin(an) * r * 0.88); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*ROJO[:3], 1); c.set_line_width(r * 0.05)
    c.move_to(x, y); c.line_to(x + math.sin(ang) * r * 0.8, y - math.cos(ang) * r * 0.8); c.stroke()
    c.set_source_rgba(*TINTA[:3], 1); c.arc(x, y, r * 0.07, 0, 6.3); c.fill()
    texto(c, txt, x, y + r * 0.42, int(r * 0.26), (*TINTA[:3], 1))
    c.restore()

def sello(F, x, y, s, txt, col=ROJO, rot=-0.2, a=1.0, size=150):
    if a <= 0.01 or s <= 0.01: return
    c = F.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    font(c, size); w = c.text_extents(txt).x_advance + 90
    c.set_source_rgba(0.05, 0.02, 0.1, 0.8 * a); rrect(c, -w / 2, -size * 0.8, w, size * 1.6, 26); c.fill()
    c.set_source_rgba(*col[:3], a); c.set_line_width(14); rrect(c, -w / 2, -size * 0.8, w, size * 1.6, 26); c.stroke()
    texto(c, txt, 0, 0, size, (*col[:3], a))
    c.restore()
    F.g.set_source_rgba(*col[:3], 0.2 * a); F.g.arc(x, y, 300 * s, 0, 6.3); F.g.fill()

# ---------- escenas ----------
def esc_A(F, t, lt, e, final=False):
    # nada en y 300–820 salvo el gancho: el fuerte que se arma solo y las manos verdes, abajo y moviéndose desde el fotograma 0
    t0 = ini(10) if final else 0.0
    fondo_tormenta(F, t, hor=1360)
    zA = lerp(1.15, 1.0, ease((t - t0) / 0.9)) + 0.012 * math.sin(t * 2.2)
    F.save(); camf(F, zoom=zA, cx=600, cy=1250)
    arma = min(1, 0.25 + (t - t0) / 1.6) if not final else min(1, 0.4 + (t - t0) / 1.2)
    fuerte(F, 620, 1360, 0.78, t, arma=arma, sacude=1.0 if (t - t0) > 1.2 else 0.0)
    manos(F, t, 1560, min(1, 0.4 + (t - t0) / 1.2))
    F.restore()
    if final:
        chip(F, W / 2, CHIP_Y, "EL ORIGINAL: 2011", 96, col=VERDE, k=back((t - tw(10, "Fortnite") + 0.1) / 0.3))

def esc_B(F, t, lt, e):
    t11 = tw(1, "2011"); tju = tw(1, "juntabas"); tag = tw(1, "aguantabas")
    if t < tju - 0.1:
        # toma 1: calendario 2011 que cae con rebote + destellos
        fondo_rayos(F, t, hx("140828"), hx("3A1466"), rayos=NAR, cy=1150)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt / 0.5)), cx=540, cy=1150)
        k = back((t - ini(1) - 0.05) / 0.45)
        calendario(F, 600, lerp(800, 1150, min(1, k)), 1.25 * min(1, max(0, k)), "2011", col=NAR, rot=-0.06, size=130)
        if k > 0.6: destellos(F, 600, 1150, t, n=12, rad=380, k=min(1, k), col=NAR)
        F.restore()
        chip(F, W / 2, CHIP_Y, "PRIMER TRÁILER", 96, col=NAR, k=back((t - ini(1)) / 0.3))
    elif t < tag - 0.1:
        # toma 2: tablas y un martillo que vuelan a una pila
        fondo_tormenta(F, t, top=hx("0A0A24"), mid=hx("1C2258"), suelo=hx("2A2E70"), hor=1400)
        flash(F, t, tju - 0.1)
        F.save(); camf(F, zoom=lerp(1.25, 1.0, ease((t - tju) / 0.4)), cx=600, cy=1200)
        for i in range(7):
            k = ease((t - tju - 0.12 * i) / 0.35)
            sx, sy = 1200 if i % 2 else -150, 500 + 90 * i
            ex, ey = 620 + (i % 2) * 30 - 15, 1360 - i * 62
            tabla(F.c, lerp(sx, ex, k), lerp(sy, ey, k) - 160 * math.sin(math.pi * k), 440, 58, rot=(1 - k) * 2.5 + 0.04 * (i % 3 - 1), a=min(1, k * 4))
        martillo(F, 860, 1080, 0.9, rot=0.5 + 0.3 * math.sin(t * 6), a=min(1, ease((t - tju) / 0.3)))
        F.restore()
        chip(F, W / 2, CHIP_Y, "RECOLECTA Y CONSTRUYE", 74, col=CIAN, k=back((t - tju) / 0.3))
    else:
        # toma 3: barras de oleadas que se llenan con manos verdes detrás
        fondo_tormenta(F, t, rayo=VERDE)
        flash(F, t, tag - 0.1, col=(0.7, 1, 0.6))
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease((t - tag) / 0.4)), cx=600, cy=1200)
        manos(F, t, 1600, 1.0, xs=(450, 660, 870), s=0.6)
        oleadas(F, 620, 1000, t, (t - tag) / 0.45)
        F.restore()
        chip(F, W / 2, CHIP_Y, "SOBREVIVE", 110, col=VERDE, k=back((t - tag) / 0.3))

def esc_C(F, t, lt, e):
    # calendario que vuela de 2011 a 2017
    tse = tw(2, "seis"); tsa = tw(2, "salir")
    fondo_rayos(F, t, hx("1A0610"), hx("4A0E2E"), rayos=MAG, cy=1150)
    F.save(); camf(F, zoom=lerp(1.25, 1.0, ease(lt / 0.4)) + 0.05 * eio(lt / 2), cx=600, cy=1150, rot=0.02 * math.sin(t * 2))
    p = ease((t - tse + 0.1) / max(0.4, tsa - tse + 0.3))
    year = 2011 + int(round(6 * p))
    for i in range(6):   # hojas que salen volando
        k = ease((p * 6 - i) / 1.0)
        if 0 < k < 1:
            calendario(F, 600 + 900 * k * (1 if i % 2 else -1), 1150 - 600 * k, 1.05, str(2011 + i), col=MAG, rot=3 * k * (1 if i % 2 else -1), a=1 - k, size=120)
    calendario(F, 600, 1150, 1.05 + 0.08 * math.sin(t * 4), str(year), col=MAG if year < 2017 else NAR, rot=0.03 * math.sin(t * 3), size=120)
    F.restore()
    flash(F, t, tsa - 0.05, col=(1, 0.8, 0.9), d=0.2)
    chip(F, W / 2, CHIP_Y, "2011 → 2017", 104, col=MAG, k=back((t - tse) / 0.3))

def esc_D(F, t, lt, e):
    tju = tw(3, "julio"); tpa = tw(3, "pagarlo")
    fondo_tormenta(F, t, top=hx("120A04"), mid=hx("3A2008"), suelo=hx("4E2A0A"), rayo=NAR, hor=1420)
    if t < tpa - 0.15:
        # toma 1: una caja sin marca que cae
        F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt / 0.5)), cx=560, cy=1150)
        k = back((t - ini(3)) / 0.45)
        caja(F, 600, lerp(800, 1200, min(1, k)), 0.8 * min(1, max(0.01, k)), t, rot=0.05 * math.sin(t * 2), col=VERDE, col2=VERDE2, txt="?")
        F.restore()
        chip(F, W / 2, CHIP_Y, "ACCESO ANTICIPADO", 82, col=NAR, k=back((t - tju) / 0.3))
    else:
        # toma 2: la etiqueta de precio cae encima
        flash(F, t, tpa - 0.15)
        F.save(); camf(F, zoom=lerp(1.3, 1.05, ease((t - tpa) / 0.4)), cx=600, cy=1200)
        caja(F, 600, 1200, 0.8, t, col=VERDE, col2=VERDE2, txt="?")
        k = back((t - tpa + 0.1) / 0.35)
        precio(F, 640, lerp(900, 1180, min(1, k)), 1.25 * min(1, max(0.01, k)), rot=-0.25)
        F.restore()
        chip(F, W / 2, CHIP_Y, "DE PAGO", 116, col=hx("FFE27A"), k=back((t - tpa) / 0.3))

def esc_E(F, t, lt, e):
    # "Y le fue más o menos.": termómetro que apenas sube, viento
    tma = tw(4, "más")
    fondo_rayos(F, t, hx("06101E"), hx("143050"), rayos=CIAN, cy=1150)
    F.save(); camf(F, zoom=lerp(1.3, 1.0, ease(lt / 0.4)), cx=600, cy=1150)
    niv = 0.12 + 0.18 * ease((t - tma) / 0.6) - (0.05 * ease((t - tma - 0.7) / 0.4) if t > tma + 0.7 else 0) + 0.01 * math.sin(t * 8)
    termometro(F, 600, 1130, 1.0, niv, t)
    c = F.c; c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(5):   # rayitas de viento
        xx = ((t * 500 + i * 260) % (W + 400)) - 200; yy = 900 + i * 110
        c.set_source_rgba(*CIAN[:3], 0.35); c.move_to(xx, yy); c.curve_to(xx + 80, yy - 20, xx + 160, yy + 20, xx + 240, yy); c.stroke()
    F.restore()
    flash(F, t, ini(4), col=(0.7, 0.85, 1), d=0.2)
    chip(F, W / 2, CHIP_Y, "NO DESPEGÓ", 104, col=CIAN, k=back((t - ini(4)) / 0.3))

def esc_F(F, t, lt, e):
    tmo = tw(5, "moda"); tci = tw(5, "cien"); tso = tw(5, "solo")
    fondo_mar(F, t)
    if t < tci - 0.1:
        # toma 1: la isla aparece desde arriba
        F.save(); camf(F, zoom=lerp(0.8, 1.0, ease(lt / 0.7)), cx=600, cy=1150, rot=0.03 * math.sin(t))
        isla(F, 640, 1060, 0.92 * back(lt / 0.5), t)
        F.restore()
        chip(F, W / 2, CHIP_Y, "BATTLE ROYALE", 100, col=CIAN, k=back((t - tmo) / 0.3))
    else:
        # toma 2: 100 puntitos que se apagan hasta que queda 1 con corona
        flash(F, t, tci - 0.1, col=(0.8, 0.95, 1))
        vivos = 100 if t < tso else max(1, int(round(100 * (1 - ease((t - tso) / max(0.5, voz[5]["fin"] - tso - 0.35))))))
        z = lerp(1.2, 1.0, ease((t - tci) / 0.4)) + (0.25 * ease((t - tso - 0.6) / 0.5) if vivos <= 3 else 0)
        F.save(); camf(F, zoom=z, cx=600, cy=1130)
        isla(F, 640, 1060, 0.92, t)
        jugadores(F, 640, 1060, 0.92, t, vivos, corona_k=back((t - tso - 0.8) / 0.3) if vivos <= 1 else 0)
        F.restore()
        if t >= tso: chip(F, W / 2, CHIP_Y, "ÚLTIMO EN PIE", 100, col=hx("FFE14A"), k=back((t - tso) / 0.3))
        else: chip(F, W / 2, CHIP_Y, "100 → 1", 120, col=VERDE, k=back((t - tci) / 0.3))

def esc_G(F, t, lt, e):
    # el cambio más fuerte: las piezas del fuerte se desarman y vuelan hacia la isla
    tpa = tw(6, "paredes"); tar = tw(6, "armas"); tzo = tw(6, "zombis")
    fondo_tormenta(F, t, top=hx("0A0620"), mid=hx("281050"), suelo=hx("123A5A"), hor=1450)
    F.save(); camf(F, zoom=lerp(1.4, 1.0, ease(lt / 0.4)), cx=600, cy=1150)
    vuela = ease((t - tpa) / 1.6) if t >= tpa else 0
    isla(F, 600, 1500, 0.55 + 0.25 * vuela, t, a=min(1, 0.2 + vuela))
    for i in range(9):
        k = ease((t - tpa - 0.15 * i) / 0.8) if t >= tpa else 0
        sx, sy = 600 + (i % 3 - 1) * 260, 950 + (i // 3) * 90
        ex, ey = 600 + (i % 3 - 1) * 120, 1480
        tabla(F.c, lerp(sx, ex, k), lerp(sy, ey, k) - 260 * math.sin(math.pi * k), 360 * (1 - 0.5 * k), 56 * (1 - 0.5 * k), rot=k * 4 * (1 if i % 2 else -1), a=1 - 0.6 * k)
    km = back((t - tar) / 0.4) if t >= tar - 0.05 else 0
    if km > 0:
        mk = ease((t - tar - 0.5) / 0.9)
        martillo(F, lerp(820, 640, mk), lerp(1000, 1440, mk), 0.9 * min(1, km) * (1 - 0.5 * mk), rot=0.4 + t * 6 * mk)
    F.restore()
    flash(F, t, ini(6), d=0.25); flash(F, t, tar, col=(1, 0.9, 0.6), d=0.18)
    if t >= tzo - 0.1: chip(F, W / 2, CHIP_Y, "MISMAS PIEZAS", 100, col=VERDE, k=back((t - tzo) / 0.3))
    else: chip(F, W / 2, CHIP_Y, "RECICLAJE", 110, col=NAR, k=back((t - tpa) / 0.3))

def esc_H(F, t, lt, e):
    tdo = tw(7, "dos"); tgr = tw(7, "Gratis")
    if t < tgr - 0.15:
        # toma 1: cronómetro que da la vuelta muy rápido
        fondo_rayos(F, t, hx("061A10"), hx("0E4A2A"), rayos=VERDE, cy=1150)
        F.save(); camf(F, zoom=lerp(1.2, 1.0, ease(lt / 0.4)) + 0.04 * eio(lt / 2), cx=600, cy=1150, rot=0.02 * math.sin(t * 3))
        ang = 2 * math.pi * ease((t - tdo) / max(0.5, tgr - tdo - 0.3)) if t >= tdo else 0.1
        cronometro(F, 600, 1150, 270, t, ang, "≈ 60 DÍAS")
        F.restore()
        chip(F, W / 2, CHIP_Y, "DE CERO A LISTO", 92, col=VERDE, k=back((t - tdo) / 0.3))
    else:
        # toma 2: sello $0 sobre la isla
        fondo_mar(F, t, top=hx("061A2E"), mid=hx("104A6A"), agua=hx("126080"))
        flash(F, t, tgr - 0.15, col=(1, 0.95, 0.7))
        F.save(); camf(F, zoom=lerp(1.3, 1.05, ease((t - tgr) / 0.4)), cx=600, cy=1150)
        isla(F, 640, 1100, 0.9, t)
        k = back((t - tgr + 0.05) / 0.3)
        sello(F, 600, 1120, lerp(2.2, 1.0, min(1, max(0, ease((t - tgr) / 0.25)))) * min(1, max(0.01, k * 2)), "$0", col=hx("FFE14A"), rot=-0.18, size=220, a=min(1, max(0, k * 3)))
        F.restore()
        chip(F, W / 2, CHIP_Y, "SIN PAGAR", 110, col=VERDE, k=back((t - tgr) / 0.3))

def esc_I(F, t, lt, e):
    # dos calendarios: JULIO y SEPTIEMBRE; el segundo empuja al primero fuera
    tse = tw(8, "septiembre"); tdo = tw(8, "dos"); tor = tw(8, "original")
    fondo_rayos(F, t, hx("140A26"), hx("2E1A5E"), rayos=CIAN, cy=1150)
    F.save(); camf(F, zoom=lerp(1.15, 1.0, ease(lt / 0.5)), cx=600, cy=1150)
    emp = ease((t - tdo) / 0.8) if t >= tdo else 0
    calendario(F, lerp(420, -400, emp), 1150, 0.95, "JUL", col=VERDE, rot=lerp(-0.06, -0.8, emp), head="2017", size=130, a=1 - 0.5 * emp)
    k = back((t - tse + 0.15) / 0.4)
    calendario(F, lerp(1300, lerp(790, 600, emp), min(1, k)), 1150, 0.95 * min(1.05, max(0.01, k)) * (1 + 0.15 * emp), "SEP", col=NAR, rot=0.06, head="2017", size=130)
    F.restore()
    flash(F, t, tdo, col=(0.8, 0.95, 1), d=0.2)
    chip(F, W / 2, CHIP_Y, "26 SEP 2017", 104, col=NAR, k=back((t - tse) / 0.3))

def esc_J(F, t, lt, e):
    # "Y se comió al juego.": la isla crece y se traga la caja del juego original
    tco = tw(9, "comió")
    fondo_mar(F, t, top=hx("12062A"), mid=hx("3A1060"), agua=hx("4A1A80"))
    F.save(); camf(F, zoom=lerp(1.3, 1.0, ease(lt / 0.35)) + (0.1 * ease((t - tco) / 0.3) if t >= tco else 0), cx=600, cy=1150)
    g = ease((t - tco + 0.1) / 0.6) if t >= tco - 0.1 else 0
    caja(F, lerp(820, 600, g), lerp(1050, 1180, g), 0.55 * (1 - g) + 0.01, t, rot=g * 3, col=VERDE, col2=VERDE2, txt="?", a=1 - g)
    isla(F, 650, 1100, 0.6 + 0.32 * g + 0.03 * math.sin(t * 8) * g, t)
    if g > 0.7: destellos(F, 600, 1150, t, n=14, rad=480, k=g, col=hx("FFE14A"))
    F.restore()
    flash(F, t, tco, col=(1, 0.9, 0.6), d=0.2)
    chip(F, W / 2, CHIP_Y, "EL MODO GANÓ", 100, col=hx("FFE14A"), k=back((t - tco) / 0.3))

def gesto_fortnite(t):
    if t < ini(1) or ini(4) <= t < ini(5) or tw(6, "paredes") <= t < ini(7) or ini(9) <= t < ini(10): return "wow"
    if ini(2) <= t < ini(3) or ini(4) <= t < ini(5) + 0.1: return "duda"
    return "feliz"
usar_gestos(gesto_fortnite)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G, "H": esc_H, "I": esc_I, "J": esc_J,
           "K": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    ev = [("boom", 0.02, 0.16), ("pop", 0.3, 0.1, 500), ("pop", 0.6, 0.1, 560), ("pop", 0.9, 0.1, 620), ("pop", 1.2, 0.1, 680)]
    ev += [("whoosh", ini(1), 0.14), ("boom", tw(1, "2011"), 0.16), ("whoosh", tw(1, "juntabas") - 0.1, 0.16)]
    ev += [("pop", tw(1, "juntabas") + 0.12 * i, 0.08, 500 + 60 * i) for i in range(7)]
    ev += [("whoosh", tw(1, "aguantabas") - 0.1, 0.14), ("ding", tw(1, "oleadas") + 0.2, 0.12, 1318),
           ("whoosh", ini(2), 0.14)] + [("pop", tw(2, "seis") + 0.12 * i, 0.08, 700 + 50 * i) for i in range(6)] + [
           ("ding", tw(2, "salir"), 0.14, 1568),
           ("whoosh", ini(3), 0.14), ("pop", ini(3) + 0.3, 0.12, 600), ("boom", tw(3, "pagarlo"), 0.18), ("ding", tw(3, "pagarlo") + 0.15, 0.12, 1975),
           ("buzz", tw(4, "más"), 0.1),
           ("whoosh", ini(5), 0.14), ("ding", tw(5, "moda"), 0.12, 1318), ("whoosh", tw(5, "cien") - 0.1, 0.16), ("pop", tw(5, "cien"), 0.1, 900),
           ("ding", tw(5, "solo") + 1.0, 0.18, 1975),
           ("boom", ini(6), 0.24), ("whoosh", tw(6, "paredes"), 0.18), ("whoosh", tw(6, "armas"), 0.16), ("pop", tw(6, "zombis"), 0.1, 700),
           ("whoosh", ini(7), 0.14), ("ding", tw(7, "dos") + 0.6, 0.12, 1568), ("boom", tw(7, "Gratis"), 0.22), ("ding", tw(7, "Gratis") + 0.1, 0.16, 1975),
           ("whoosh", tw(8, "septiembre") - 0.1, 0.16), ("whoosh", tw(8, "dos"), 0.18), ("pop", tw(8, "original"), 0.1, 800),
           ("boom", tw(9, "comió"), 0.24),
           ("whoosh", ini(10), 0.16), ("boom", tw(10, "Fortnite"), 0.14)]
    return ev

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="epico")

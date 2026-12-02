"""Short Pixel Diario 2026-12-02 (mañana) — World of Warcraft terminó en una revista médica.
Guion de la cola (shorts/cola/2026-12-02-1-world-of-warcraft-epidemia.md). Nada de logos, razas, personajes, jefes
ni mapas reconocibles de Warcraft, ni el logo de The Lancet: mapa de fantasía genérico, muñequitos redondos inventados,
una serpiente de papel genérica, una mascota-perrito redondo inventado y una revista médica en blanco con un virus.
Paleta "noche de plaga": verde petróleo oscuro + rojo plaga + verde tóxico. Fuentes en fuentes.md.
Ejecutar: python3 guion.py [--test]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from motor import *

SEG = [
 ("A", "World of Warcraft tuvo una epidemia que estudiaron científicos de verdad.", "Guórld of Guórcraft tuvo una epidemia que estudiaron científicos de verdad.", 1.06),
 ("B", "Septiembre de 2005. El juego estrena un jefe nuevo, Hakkar.", "Septiembre de dos mil cinco. El juego estrena un jefe nuevo, Jákar.", 1.12),
 ("C", "Su ataque, la Sangre Corrupta, te contagiaba y saltaba a los que estaban cerca.", "Su ataque, la Sangre Corrupta, te contagiaba y saltaba a los que estaban cerca.", 1.14),
 ("D", "Tenía que quedarse en esa mazmorra. Pero no se quedó.", "Tenía que quedarse en esa mazmorra. Pero no se quedó.", 1.1),
 ("E", "Llegó a las ciudades. Los personajes débiles caían en segundos.", "Llegó a las ciudades. Los personajes débiles caían en segundos.", 1.12),
 ("F", "¿El culpable? Las mascotas. Las guardaban infectadas… y las volvían a sacar en plena ciudad.", "¿El culpable? Las mascotas. Las guardaban infectadas... y las volvían a sacar en plena ciudad.", 1.1),
 ("G", "Y la gente actuó como en la vida real. Unos curaban, otros contagiaban a propósito.", "Y la gente actuó como en la vida real. Unos curaban, otros contagiaban a propósito.", 1.12),
 ("H", "En 2007 salió en The Lancet. Todo… por una epidemia en World of Warcraft.", "En dos mil siete salió en The Lánset. Todo... por una epidemia en Guórld of Guórcraft.", 1.04),
]
preparar(SEG)
GANCHO["texto"] = "EPIDEMIA EN WARCRAFT"
GANCHO["resalta"] = ["EPIDEMIA"]
GANCHO["col"] = hx("B6FF4A")

FONDO1, FONDO2 = hx("071715"), hx("0F2E2A")
PLAGA, TOXICO, TIERRA, PASTO, ROCA, AGUA = hx("FF3B4E"), hx("B6FF4A"), hx("6B5A3A"), hx("3E7A4A"), hx("8A8F9C"), hx("2A6F8F")
PIEL, CURA = hx("F2C9A0"), hx("4AFFA0")

def fondo(F, t, osc=0.0, deriva=0.0):
    c = F.c
    c.set_source(lgrad(0, 0, 0, H, [(0, FONDO1), (0.55, FONDO2), (1, FONDO1)])); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()
    rr = np.random.default_rng(2005)
    for i in range(55):   # esporas verdes que flotan
        x0, y0, sz, ph = rr.uniform(0, W), rr.uniform(0, H), rr.uniform(3, 9), rr.uniform(0, 6.3)
        px = (x0 + deriva + 20 * math.sin(t * 0.6 + ph)) % W; py = (y0 - t * 18 * (1 + i % 3)) % H
        for cc, a in ((F.c, 0.35), (F.g, 0.25)):
            cc.set_source_rgba(*TOXICO[:3], a); cc.arc(px, py, sz, 0, 6.3); cc.fill()
    if osc > 0:
        c.set_source_rgba(0, 0, 0, osc); c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

# ---------- mapa genérico de fantasía ----------
MW, MH = 820, 460
_rr = np.random.default_rng(7)
PUNTOS = [(_rr.uniform(-0.42, 0.42), _rr.uniform(-0.38, 0.38)) for _ in range(140)]
PUNTOS.sort(key=lambda p: (p[0] + 0.3) ** 2 + (p[1] - 0.1) ** 2)   # se esparce desde la cueva (izquierda)

def mapa(F, x, y, k, t, inf=0.0):
    if k <= 0.01: return

    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, 0.4); c.save(); c.translate(14, 22); c.scale(MW / 2, MH / 2); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.save(); c.scale(MW / 2, MH / 2); c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source(rgrad(0, 0, 0, MW / 2, [(0, PASTO), (0.8, hx("2F5E3A")), (1, TIERRA)])); c.fill()
    c.set_source_rgba(*AGUA[:3], 0.9); c.set_line_width(14)
    c.move_to(-300, -150); c.curve_to(-120, -60, 40, -140, 120, 40); c.curve_to(180, 160, 260, 120, 330, 170); c.stroke()
    for mx, my, ms in ((-240, -80, 70), (-180, -110, 55), (-280, -30, 50), (200, -120, 60), (250, -90, 48)):
        c.set_source_rgba(*ROCA[:3], 1); c.move_to(mx - ms, my + ms * 0.6); c.line_to(mx, my - ms * 0.8); c.line_to(mx + ms, my + ms * 0.6); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, 0.85); c.move_to(mx - ms * 0.3, my - ms * 0.35); c.line_to(mx, my - ms * 0.8); c.line_to(mx + ms * 0.3, my - ms * 0.35); c.close_path(); c.fill()
    # castillo genérico
    c.set_source_rgba(*hx("D8D2C2")[:3], 1)
    c.rectangle(40, 30, 120, 80); c.fill()
    for tx in (30, 90, 150): c.rectangle(tx, 0, 30, 110); c.fill()
    c.set_source_rgba(*hx("A33B3B")[:3], 1)
    for tx in (30, 90, 150): c.move_to(tx - 6, 2); c.line_to(tx + 15, -32); c.line_to(tx + 36, 2); c.close_path(); c.fill()
    # cueva (la mazmorra) a la izquierda
    c.set_source_rgba(0.08, 0.06, 0.06, 1); c.arc(-250, 120, 46, math.pi, 0); c.rectangle(-296, 120, 92, 24); c.fill()
    c.restore()
    n = int(len(PUNTOS) * inf)
    for i, (px, py) in enumerate(PUNTOS[:n]):
        xx, yy = x + px * MW * k * 1.05, y + py * MH * k * 1.05
        r = (7 + 3 * math.sin(t * 6 + i)) * k
        F.c.set_source_rgba(*PLAGA[:3], 1); F.c.arc(xx, yy, r, 0, 6.3); F.c.fill()
        F.g.set_source_rgba(*PLAGA[:3], 0.8); F.g.arc(xx, yy, r * 2.2, 0, 6.3); F.g.fill()

# ---------- muñequito genérico ----------
def muneco(F, x, y, s, col=hx("6FA8FF"), enf=0.0, cara="feliz", rot=0.0, k=1.0, a=1.0):
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    cc = tuple(lerp(col[i], PLAGA[i], enf) for i in range(3))
    c.set_source_rgba(0, 0, 0, 0.3 * a); c.save(); c.translate(0, 112); c.scale(60, 12); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(*cc, a); rrect(c, -46, 10, 92, 100, 30); c.fill()
    pc = tuple(lerp(PIEL[i], hx("B9E28A")[i], enf) for i in range(3))
    c.set_source_rgba(*pc, a); c.arc(0, -30, 44, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.08, 0.12, a)
    if cara == "x":
        c.set_line_width(6)
        for ex in (-16, 16):
            c.move_to(ex - 7, -38); c.line_to(ex + 7, -24); c.stroke(); c.move_to(ex + 7, -38); c.line_to(ex - 7, -24); c.stroke()
    else:
        for ex in (-16, 16): c.arc(ex, -34, 6, 0, 6.3); c.fill()
        c.set_line_width(5)
        if cara == "pillo":
            c.move_to(-26, -48); c.line_to(-8, -42); c.stroke(); c.move_to(26, -48); c.line_to(8, -42); c.stroke()
            c.arc(0, -18, 14, 0.1, math.pi - 0.6); c.stroke()
        elif cara == "triste":
            c.arc(0, -4, 12, math.pi + 0.4, -0.4); c.stroke()
        else:
            c.arc(0, -22, 13, 0.3, math.pi - 0.3); c.stroke()
    c.restore()

def gota(F, x, y, s, a=1.0):
    for cc, al in ((F.c, 1), (F.g, 0.8)):
        cc.save(); cc.translate(x, y); cc.scale(s, s)
        cc.move_to(0, -26); cc.curve_to(14, -6, 18, 4, 18, 10); cc.arc(0, 10, 18, 0, math.pi); cc.curve_to(-18, 4, -14, -6, 0, -26); cc.close_path()
        cc.set_source_rgba(*PLAGA[:3], al * a); cc.fill(); cc.restore()

def serpiente(F, x, y, s, t, k=1.0, rot=0.0):
    """serpiente alada de papel, genérica"""
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k)
    pts = [(-320 + 40 * i, 60 * math.sin(i * 0.7 - t * 4)) for i in range(17)]
    for i, (px, py) in enumerate(pts):
        r = 16 + 22 * math.sin(math.pi * i / 16) if i < 16 else 34
        c.set_source_rgba(*lerp(0.15, 0.3, i / 16) * np.ones(3), 1); c.set_source_rgba(0.35 + 0.02 * i, 0.12, 0.45 + 0.01 * i, 1)
        c.arc(px, py, r, 0, 6.3); c.fill()
    hx_, hy_ = pts[-1]
    for lado in (-1, 1):
        ab = 0.5 + 0.4 * math.sin(t * 7)
        c.set_source_rgba(*hx("C04BFF")[:3], 0.85)
        c.move_to(-40, pts[8][1]); c.line_to(-90, pts[8][1] + lado * 190 * ab); c.line_to(40, pts[8][1] + lado * 150 * ab); c.close_path(); c.fill()
    c.set_source_rgba(*TOXICO[:3], 1)
    for ey in (-12, 12): c.arc(hx_ + 12, hy_ + ey, 7, 0, 6.3); c.fill()
    c.restore()
    for ey in (-12, 12):
        F.g.save(); F.g.translate(x, y); F.g.rotate(rot); F.g.scale(s * k, s * k)
        F.g.set_source_rgba(*TOXICO[:3], 0.9); F.g.arc(hx_ + 12, hy_ + ey, 14, 0, 6.3); F.g.fill(); F.g.restore()

def perrito(F, x, y, s, t, enf=1.0, k=1.0):
    """mascota inventada: perrito redondo"""
    if k * s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y + 6 * math.sin(t * 8)); c.scale(s * k, s * k)
    col = tuple(lerp(hx("E9B871")[i], hx("E07A6A")[i], enf) for i in range(3))
    c.set_source_rgba(*col, 1); c.arc(0, 0, 70, 0, 6.3); c.fill()
    for ex in (-1, 1):
        c.save(); c.translate(ex * 55, -50); c.rotate(ex * 0.5); c.scale(22, 40); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(0.1, 0.07, 0.1, 1)
    for ex in (-24, 24): c.arc(ex, -10, 9, 0, 6.3); c.fill()
    c.arc(0, 14, 10, 0, 6.3); c.fill()
    c.set_source_rgba(*PLAGA[:3], enf)
    for (mx, my) in ((-40, 30), (38, 22), (10, 45)): c.arc(mx, my, 8, 0, 6.3); c.fill()
    c.restore()

def ciudad(F, x, y, k, t, inf=0.0):
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    rr = np.random.default_rng(11)
    xs = -480
    while xs < 480:
        w = rr.uniform(90, 150); h = rr.uniform(220, 460)
        c.set_source_rgba(*hx("1F4A44")[:3], 1); c.rectangle(xs, -h, w - 10, h); c.fill()
        c.move_to(xs - 10, -h); c.line_to(xs + (w - 10) / 2, -h - 70); c.line_to(xs + w, -h); c.close_path(); c.fill()
        for wy in range(int(-h + 30), -30, 60):
            for wx in (xs + 18, xs + w - 50):
                c.set_source_rgba(*hx("FFD98A")[:3], 0.7); c.rectangle(wx, wy, 22, 28); c.fill()
        xs += w
    c.set_source_rgba(*hx("2B3A36")[:3], 1); c.rectangle(-540, 0, 1080, 300); c.fill()
    c.restore()

# ---------- escenas ----------
MX, MY = 600, 1070
def esc_A(F, t, lt, e, final=False):
    fondo(F, t, deriva=t * 15)
    dur = e["fin"] - e["ini"]
    ent = 1.0 if final else ease(lt / 0.45)
    F.save(); F.cam(zoom=lerp(1.0, 1.05, eio(lt / dur)), cx=MX, cy=MY, dx=MX - W / 2, dy=MY - H / 2)
    inf = lerp(0.05, 0.6, lt / max(1, dur)) if not final else min(1.0, 0.5 + 0.6 * lt / max(1, dur))
    mapa(F, MX, MY, lerp(0.85, 1.0, ent), t, inf=inf)
    F.restore()
    if final:
        tr = tw(7, "salió")
        kr = ease((t - tr) / 0.6)
        if kr > 0:   # revista médica genérica que cae sobre el mapa
            c = F.c; yy = lerp(-400, 1000, kr); rot = lerp(0.6, -0.08, kr)
            c.save(); c.translate(560, yy); c.rotate(rot)
            c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-200, -250, 420, 540); c.fill()
            c.set_source_rgba(0.97, 0.97, 0.95, 1); c.rectangle(-210, -270, 420, 540); c.fill()
            c.set_source_rgba(*hx("C0392B")[:3], 1); c.rectangle(-210, -270, 420, 70); c.fill()
            c.set_source_rgba(0.75, 0.75, 0.78, 1)
            for ly in (170, 200, 230): c.rectangle(-170, ly, 340, 12); c.fill()
            c.translate(0, -20)
            c.set_source_rgba(*PLAGA[:3], 1); c.arc(0, 0, 90, 0, 6.3); c.fill()
            c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for i in range(10):
                an = i * 0.628; c.move_to(math.cos(an) * 90, math.sin(an) * 90); c.line_to(math.cos(an) * 130, math.sin(an) * 130); c.stroke()
                c.arc(math.cos(an) * 136, math.sin(an) * 136, 12, 0, 6.3); c.fill()
            c.restore()
            if kr >= 1: chispa(F, 560, 1000, (t - tr - 0.6) / 0.6, col=TOXICO)
        chip(F, W / 2, 420, "2007", 120, col=TOXICO, k=back((t - tw(7, "2007")) / 0.3))
        kv = back((t - tw(7, "epidemia")) / 0.35)
        if kv > 0: chip(F, W / 2, 570, "EPIDEMIA EN WARCRAFT", 66, col=PLAGA, k=kv)

def esc_B(F, t, lt, e):
    fondo(F, t, osc=0.1, deriva=-20 * lt)
    dur = e["fin"] - e["ini"]
    th = tw(1, "Hakkar"); tj = tw(1, "jefe")
    # hoja de calendario
    kc = back(lt / 0.35)
    c = F.c; c.save(); c.translate(W / 2, 560); c.scale(kc, kc); c.rotate(-0.05 + 0.02 * math.sin(t * 2))
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -210, -150, 440, 320, 24); c.fill()
    c.set_source_rgba(0.97, 0.95, 0.9, 1); rrect(c, -220, -160, 440, 320, 24); c.fill()
    c.set_source_rgba(*PLAGA[:3], 1); rrect(c, -220, -160, 440, 100, 24); c.fill(); c.rectangle(-220, -90, 440, 30); c.fill()
    texto(c, "SEP", 0, -110, 70, (1, 1, 1, 1))
    texto(c, "2005", 0, 50, 130, (0.1, 0.1, 0.12, 1))
    c.restore()
    F.save(); F.cam(zoom=lerp(1.1, 1.0, ease(lt / dur)), cy=1150, dy=1150 - H / 2)
    ks = ease((t - tj + 0.6) / 0.6)
    serpiente(F, lerp(1500, 480, ks), 1150, 1.2, t, k=1.0 if ks > 0 else 0, rot=lerp(0.8, -0.1, ks))
    F.restore()
    kj = back((t - tj) / 0.3)
    if kj > 0: chipb(F, 1740, "JEFE NUEVO", 60, col=TOXICO, k=kj)
    kh = back((t - th) / 0.3)
    if kh > 0: chip(F, W / 2, 880, "HAKKAR", 80, col=hx("D98BFF"), k=kh)

FILA = [(250, 1150), (430, 1060), (610, 1150), (790, 1060), (920, 1250)]
def esc_C(F, t, lt, e):
    fondo(F, t, osc=0.05)
    ts = tw(2, "Sangre"); tc = tw(2, "contagiaba"); tsa = tw(2, "saltaba")
    F.save(); F.cam(zoom=lerp(1.15, 1.0, ease(lt / 1.5)), cy=1100, dy=1100 - H / 2, dx=lerp(30, -30, ease(lt / 4)))
    for i, (x, y) in enumerate(FILA):
        ti = tc + (0 if i == 0 else (tsa - tc) * 0 + 0.45 * (i - 1) + (tsa - tc))
        enf = ease((t - ti) / 0.3)
        if x < 330 and y > 1240: continue
        muneco(F, x, y + 8 * math.sin(t * 5 + i), 0.9, col=(hx("6FA8FF"), hx("FFB35C"), hx("9B7BFF"), hx("5CD6C0"), hx("FF8FC7"))[i],
               enf=enf, cara="triste" if enf > 0.5 else "feliz")
        if i > 0:
            x0, y0 = FILA[i - 1]; p = (t - (ti - 0.45)) / 0.45
            if 0 < p < 1:
                gota(F, lerp(x0, x, p), lerp(y0, y, p) - 150 - 160 * math.sin(math.pi * p), 1.2)
    F.restore()
    if t < tc: chip(F, W / 2, 470, "SANGRE CORRUPTA", 76, col=PLAGA, k=back((t - ts) / 0.3))
    elif t < tsa: chip(F, W / 2, 470, "TE CONTAGIA", 86, col=PLAGA, k=back((t - tc) / 0.3))
    else: chip(F, W / 2, 470, "Y SALTA", 100, col=TOXICO, k=back((t - tsa) / 0.3))

def esc_D(F, t, lt, e):
    fondo(F, t, osc=0.2)
    tm = tw(3, "mazmorra"); tp = tw(3, "Pero")
    c = F.c
    F.save(); F.cam(zoom=lerp(1.0, 1.12, eio(lt / (e["fin"] - e["ini"]))), cy=1080, dy=1080 - H / 2)
    # cueva genérica
    c.set_source_rgba(*hx("3A3F48")[:3], 1); c.arc(W / 2, 1200, 380, math.pi, 0); c.rectangle(W / 2 - 380, 1200, 760, 120); c.fill()
    for i in range(9):
        an = math.pi + i * math.pi / 8
        c.set_source_rgba(*hx("50566A")[:3], 1); c.arc(W / 2 + math.cos(an) * 380, 1200 + math.sin(an) * 380, 50, 0, 6.3); c.fill()
    c.set_source_rgba(0.04, 0.03, 0.04, 1); c.arc(W / 2, 1200, 250, math.pi, 0); c.rectangle(W / 2 - 250, 1200, 500, 120); c.fill()
    # puerta que baja
    cierra = ease((t - tm) / 0.5)
    c.set_source_rgba(*hx("6B4A2B")[:3], 1); hgt = 370 * cierra
    c.rectangle(W / 2 - 250, 1310 - hgt, 500, hgt); c.fill()
    c.set_source_rgba(0, 0, 0, 0.3)
    for bx in range(-200, 250, 100): c.rectangle(W / 2 + bx, 1310 - hgt, 12, hgt); c.fill()
    # rejillas rojas dentro
    if cierra < 1:
        for i in range(6): gota(F, W / 2 - 150 + 60 * i, 1150 + 20 * math.sin(t * 5 + i), 0.9, a=1 - cierra)
    # gota que se escurre por debajo
    pg = (t - tp - 0.2) / 1.2
    if pg > 0:
        gota(F, W / 2 + lerp(0, 330, ease(min(1, pg))), 1320 + 6 * math.sin(t * 10), 1.4)
        chispa(F, W / 2 + 330, 1320, pg - 1, col=PLAGA)
    F.restore()
    if t < tp: chip(F, W / 2, 470, "SOLO EN LA MAZMORRA", 64, col=TOXICO, k=back((t - tw(3, "quedarse")) / 0.3))
    else: chip(F, W / 2, 470, "PERO NO", 110, col=PLAGA, k=back((t - tp) / 0.3))

def esc_E(F, t, lt, e):
    fondo(F, t, deriva=25 * lt)
    tc = tw(4, "ciudades"); td = tw(4, "débiles"); ts = tw(4, "segundos")
    F.save(); F.cam(zoom=lerp(1.25, 1.0, ease(lt / 1.6)), cy=1100, dy=1100 - H / 2)
    ciudad(F, W / 2, 1150, 1.0, t)
    rr = np.random.default_rng(3)
    inf = ease((t - tc) / 2.5)
    for i in range(60):
        if i / 60 > inf: break
        xx, yy = rr.uniform(130, 1000), rr.uniform(700, 1120)
        r = 9 + 3 * math.sin(t * 7 + i)
        F.c.set_source_rgba(*PLAGA[:3], 1); F.c.arc(xx, yy, r, 0, 6.3); F.c.fill()
        F.g.set_source_rgba(*PLAGA[:3], 0.8); F.g.arc(xx, yy, r * 2.2, 0, 6.3); F.g.fill()
    F.restore()
    for i, x in enumerate((420, 600, 780)):
        caida = ease((t - td - 0.25 * i) / 0.35)
        muneco(F, x, 1330, 0.75, col=(hx("FFB35C"), hx("9B7BFF"), hx("5CD6C0"))[i], enf=caida, cara="x" if caida > 0.5 else "feliz",
               rot=1.4 * caida * (1 if i % 2 else -1))
    chip(F, W / 2, 450, "EN LAS CIUDADES", 76, col=TOXICO, k=back((t - tc) / 0.3))
    kseg = back((t - ts) / 0.3)
    if kseg > 0: chipb(F, 1740, "EN SEGUNDOS", 60, col=PLAGA, k=kseg)

def esc_F(F, t, lt, e):
    # el cambio más fuerte: la mascota desaparece en un destello y reaparece en la plaza con una onda roja
    tcu = tw(5, "culpable"); tm = tw(5, "mascotas"); tg = tw(5, "guardaban"); tv = tw(5, "volvían"); tpl = tw(5, "plena")
    fondo(F, t, osc=0.15 if t < tv else 0.0)
    if t >= tv:
        ciudad(F, W / 2, 1180, 0.9, t)
    if t < tg:
        perrito(F, W / 2, 1050, 1.6, t, enf=0.6, k=back((t - tm) / 0.35) if t >= tm - 0.05 else 0)
        if t < tm:
            c = F.c; c.set_source_rgba(1, 1, 1, 0.12); c.arc(W / 2, 1050, 160, 0, 6.3); c.fill()
            texto(F.c, "?", W / 2, 1050, 260, (*TOXICO[:3], 1)); texto(F.g, "?", W / 2, 1050, 260, (*TOXICO[:3], 0.8))
    elif t < tv:
        enc = ease((t - tg) / 0.4)
        perrito(F, W / 2, 1050, 1.6 * (1 - enc), t, enf=1.0)
        destellos(F, W / 2, 1050, t, n=12, rad=220, k=1 - ease((t - tg - 0.4) / 0.8), col=TOXICO)
        c = F.c; c.set_source_rgba(*hx("FFFFFF")[:3], 0.06); rrect(c, W / 2 - 160, 1180, 320, 60, 20); c.fill()
        texto(c, "GUARDADA", W / 2, 1210, 40, (*CREAM[:3], 0.8 * enc))
    else:
        ap = back((t - tv) / 0.35)
        perrito(F, W / 2, 1120, 1.2, t, enf=1.0, k=ap)
        for j in range(3):
            p = ((t - tv - 0.15 - 0.35 * j) % 1.2) / 1.2 if t > tv + 0.15 + 0.35 * j else -1
            if p >= 0:
                for cc, w, a in ((F.c, 10, 0.9), (F.g, 26, 0.7)):
                    cc.set_source_rgba(*PLAGA[:3], a * (1 - p)); cc.set_line_width(w); cc.arc(W / 2, 1120, 120 + 520 * ease(p), 0, 6.3); cc.stroke()
        for i, x in enumerate((360, 840)):
            enf = ease((t - tv - 0.6 - 0.2 * i) / 0.3)
            muneco(F, x, 1180, 0.7, col=(hx("6FA8FF"), hx("FF8FC7"))[i], enf=enf, cara="triste" if enf > 0.5 else "feliz")
    if t < tm: chip(F, W / 2, 470, "¿EL CULPABLE?", 84, col=CREAM, k=back((t - tcu) / 0.3))
    elif t < tv: chip(F, W / 2, 470, "LAS MASCOTAS", 92, col=TOXICO, k=back((t - tm) / 0.3))
    else: chip(F, W / 2, 470, "EN PLENA CIUDAD", 76, col=PLAGA, k=back((t - tv) / 0.3))

def esc_G(F, t, lt, e):
    fondo(F, t, deriva=-15 * lt)
    tv = tw(6, "vida"); tc = tw(6, "curaban"); tco = tw(6, "contagiaban")
    c = F.c
    split = ease((t - tc + 0.1) / 0.4)
    if t < tc - 0.1:
        # todos en la plaza, como gente real
        F.save(); F.cam(zoom=lerp(1.0, 1.08, ease(lt / 2)), cy=1100, dy=1100 - H / 2)
        for i, x in enumerate((330, 500, 670, 840)):
            muneco(F, x, 1120 + 10 * math.sin(t * 4 + i), 0.8, col=(hx("6FA8FF"), hx("FFB35C"), hx("9B7BFF"), hx("5CD6C0"))[i])
        F.restore()
        chip(F, W / 2, 470, "COMO EN LA VIDA REAL", 62, col=CREAM, k=back((t - tv) / 0.3))
        return
    # pantalla partida
    c.set_source_rgba(*hx("0E3B2C")[:3], 0.9 * split); c.rectangle(0, 620, W / 2 - 6, 960); c.fill()
    c.set_source_rgba(*hx("3B0E16")[:3], 0.9 * split); c.rectangle(W / 2 + 6, 620, W / 2, 960); c.fill()
    # izquierda: curandero
    muneco(F, 300, 1050, 0.95, col=hx("F5F5F5"), k=split)
    for cc, a in ((F.c, 1), (F.g, 0.8)):
        cc.set_source_rgba(*CURA[:3], a * split); cc.rectangle(285, 1085, 30, 90); cc.fill(); cc.rectangle(255, 1115, 90, 30); cc.fill()
    for j in range(3):
        p = ((t * 0.9 + j / 3) % 1)
        for cc, w, a in ((F.c, 6, 0.8), (F.g, 16, 0.6)):
            cc.set_source_rgba(*CURA[:3], a * (1 - p) * split); cc.set_line_width(w); cc.arc(300, 1050, 80 + 150 * p, 0, 6.3); cc.stroke()
    # derecha: el pillo
    kco = ease((t - tco + 0.1) / 0.4)
    muneco(F, 780, 1050, 0.95, col=hx("7A3B9B"), cara="pillo", k=split)
    for i in range(5):
        p = ((t - tco) * 1.3 + i / 5) % 1 if t > tco else -1
        if p >= 0: gota(F, 780 + 260 * p - 120, 950 - 200 * math.sin(math.pi * p) + 60 * i - 120, 0.9, a=kco * (1 - p * 0.5))
    chip(F, 290, 760, "CURABAN", 64, col=CURA, k=back((t - tc) / 0.3))
    chip(F, 790, 760, "CONTAGIABAN", 58, col=PLAGA, k=back((t - tco) / 0.3))
    kp = back((t - tw(6, "propósito")) / 0.3)
    if kp > 0: chip(F, 790, 1300, "A PROPÓSITO", 50, col=PLAGA, k=kp)

def gesto_plaga(t):
    if ini(3) <= t < ini(4) or tw(5, "volvían") <= t < ini(6) or tw(4, "débiles") <= t < ini(5): return "wow"
    if ini(5) <= t < tw(5, "mascotas"): return "duda"
    return "feliz"
usar_gestos(gesto_plaga)

ESCENAS = {"A": esc_A, "B": esc_B, "C": esc_C, "D": esc_D, "E": esc_E, "F": esc_F, "G": esc_G,
           "H": lambda F, t, lt, e: esc_A(F, t, lt, e, final=True)}

def sfx():
    return [("boom", 0.02, 0.16), ("pop", 0.35, 0.14, 700), ("ding", tw(0, "epidemia"), 0.2, 523),
            ("whoosh", tw(1, "Septiembre"), 0.18), ("ding", tw(1, "2005"), 0.2, 1046), ("whoosh", tw(1, "jefe"), 0.2), ("buzz", tw(1, "Hakkar"), 0.16),
            ("pop", tw(2, "Sangre"), 0.16, 600), ("pop", tw(2, "contagiaba"), 0.16, 800), ("pew", tw(2, "saltaba"), 0.12), ("pew", tw(2, "cerca"), 0.12),
            ("boom", tw(3, "mazmorra"), 0.14), ("buzz", tw(3, "Pero"), 0.16), ("pop", tw(3, "quedó"), 0.16, 500),
            ("whoosh", tw(4, "Llegó"), 0.18), ("pop", tw(4, "débiles"), 0.14, 400), ("pop", tw(4, "segundos"), 0.16, 350),
            ("ding", tw(5, "mascotas"), 0.2, 1318), ("whoosh", tw(5, "guardaban"), 0.18), ("boom", tw(5, "volvían"), 0.2), ("ding", tw(5, "plena"), 0.18, 880),
            ("pop", tw(6, "curaban"), 0.16, 1200), ("buzz", tw(6, "contagiaban"), 0.16), ("pop", tw(6, "propósito"), 0.16, 500),
            ("whoosh", tw(7, "salió"), 0.2), ("boom", tw(7, "salió") + 0.6, 0.16), ("ding", tw(7, "epidemia"), 0.22, 523)]

if __name__ == "__main__":
    producir(ESCENAS, sfx, modo="misterio")

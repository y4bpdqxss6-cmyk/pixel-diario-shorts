"""Motor de Shorts animados (estilo explainer): voz Kokoro + escenas en cairo + subtítulos arriba + música/efectos.

Un video = un archivo shorts/videos/AAAA-MM-DD-tema/guion.py que:
  from motor import *
  SEG = [("A", "texto en pantalla", "texto para la voz"), ...]   # una línea de narración por elemento
  preparar(SEG)                         # genera/lee la voz y calcula tiempos; después ya sirve tw()
  def esc_A(F, t, lt, e): ...           # F = lienzo, t = tiempo global, lt = tiempo dentro de la escena
  ESCENAS = {"A": esc_A, ...}
  def sfx(): return [("pew", tw(0, "palabra"), 0.3), ...]   # efectos: whoosh pew pop ding buzz
  if __name__ == "__main__": producir(ESCENAS, sfx)
Uso:  python3 guion.py --test   (fotogramas de prueba en prueba/ + hoja.jpg)
      python3 guion.py          (short.mp4 en la carpeta del guion)
Ejemplo completo: videos/2026-11-06-cleopatra/guion.py
"""
import cairo, math, json, re, os, sys, subprocess
import numpy as np
from PIL import Image, ImageFilter

W, H, FPS = 1080, 1920, 30
GAP = 0.22
AQUI = os.getcwd()
voz, ESC, TOTAL = [], [], 0.0
_ESCENAS = {}
MARCA = "pixel"   # marca del canal (config/marcas.json); None = sin marca
_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_marca_cache = {}

def _marca():
    """logo pequeño del canal (PD de píxeles + nombre) para la esquina superior izquierda"""
    if "img" in _marca_cache: return _marca_cache["img"]
    sys.path.insert(0, os.path.join(_RAIZ, "plantillas"))
    import identidad
    from PIL import ImageDraw, ImageFont
    m = json.load(open(os.path.join(_RAIZ, "config", "marcas.json")))[MARCA]
    logo = identidad.logo_pixel(m, 0.18, con_texto=False)
    logo = logo.crop(logo.getchannel("A").point(lambda v: 255 if v > 30 else 0).getbbox())
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Black.otf", 34)
    nombre = m["nombre"]; tw_ = int(f.getlength(nombre))
    im = Image.new("RGBA", (logo.width + 16 + tw_ + 8, max(logo.height, 44) + 8), (0, 0, 0, 0))
    im.paste(logo, (0, (im.height - logo.height) // 2), logo)
    d = ImageDraw.Draw(im); y = im.height // 2
    d.text((logo.width + 18, y + 2), nombre, font=f, fill=(0, 0, 0, 140), anchor="lm")
    d.text((logo.width + 16, y), nombre, font=f, fill=(245, 246, 248, 235), anchor="lm")
    a = np.asarray(im).astype(np.float32); a[:, :, 3] *= 0.9
    _marca_cache["img"] = a; return a
KOKORO = os.path.expanduser("~/kokoro")
VOZ_ID, VOZ_VEL, VOZ_LANG = "em_alex", 1.10, "es-419"   # es-419 = pronunciación latina (sin "θ")
VOZ_VERSION = 2

def _modelo():
    os.makedirs(KOKORO, exist_ok=True)
    base = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        p = os.path.join(KOKORO, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
            subprocess.run(["curl", "-sSL", "-o", p, base + f], check=True)
    from kokoro_onnx import Kokoro
    return Kokoro(os.path.join(KOKORO, "kokoro-v1.0.onnx"), os.path.join(KOKORO, "voices-v1.0.bin"))

def _partes(texto):
    """corta una línea en frases; '…' o '...' marca una pausa de suspenso.
    Devuelve [(frase, pausa_despues)]"""
    t = texto.replace("...", "…")
    trozos = re.split(r"(…|(?<=[.?!:])\s+)", t)
    out, cur = [], ""
    for tr in trozos:
        if tr is None: continue
        if tr == "…":
            if cur.strip(): out.append([cur.strip() + ",", 0.40])
            cur = ""
        elif tr.strip() == "":
            if cur.strip():
                fin = cur.strip()[-1]
                out.append([cur.strip(), 0.34 if fin == "?" else 0.18 if fin == ":" else 0.24])
            cur = ""
        else:
            cur += tr
    if cur.strip(): out.append([cur.strip(), 0.0])
    if out: out[-1][1] = 0.0
    return out

def _sintetizar(k, texto, vel, semilla):
    """voz frase por frase: frases cortas un poco más lentas (para que peguen),
    las largas un poco más rápidas, variación leve para que no suene a metrónomo"""
    r = np.random.default_rng(semilla); audio = []; marcas = []; t = 0.0; sr = 24000
    for frase, pausa in _partes(texto):
        n = len(frase.split())
        v = vel * (0.93 if n <= 3 else 0.97 if n <= 6 else 1.03) * (1 + r.uniform(-0.025, 0.025))
        a, sr = k.create(frase, voice=VOZ_ID, speed=v, lang=VOZ_LANG)
        i = np.where(np.abs(a) > 0.01)[0]
        if len(i): a = a[max(0, i[0] - 240): i[-1] + 900]
        marcas.append([t, t + len(a) / sr]); t += len(a) / sr
        audio.append(a); audio.append(np.zeros(int(pausa * sr), np.float32)); t += pausa
    return np.concatenate(audio), sr, marcas

def _generar_voz(SEG):
    import soundfile as sf
    firma = json.dumps([VOZ_VERSION, VOZ_ID, VOZ_VEL, VOZ_LANG] + [s[2] for s in SEG], ensure_ascii=False)
    if os.path.exists("voz.json") and json.load(open("voz.json")).get("firma") == firma:
        return json.load(open("voz.json"))["segs"]
    k = _modelo(); meta = []
    for n, seg in enumerate(SEG):
        esc, pant, tts = seg[:3]; vel = seg[3] if len(seg) > 3 else VOZ_VEL
        a, sr, marcas = _sintetizar(k, tts, vel, n)
        sf.write(f"v{n:02d}.wav", a, sr)
        meta.append({"esc": esc, "texto": pant, "dur": len(a) / sr, "marcas": marcas})
    json.dump({"firma": firma, "segs": meta}, open("voz.json", "w"), ensure_ascii=False, indent=1)
    return meta

def preparar(SEG):
    """genera la voz (si cambió el texto) y calcula tiempos de escenas y palabras"""
    global voz, ESC, TOTAL
    voz[:] = _generar_voz(SEG); ESC[:] = []
    t = 0.0
    for s in voz:
        s["ini"] = t; s["fin"] = t + s["dur"] + GAP; t = s["fin"]
    TOTAL = t
    for s in voz: s["pal"] = palabras(s); s["grp"] = grupos(s["pal"])
    for i, s in enumerate(voz):
        if not ESC or ESC[-1]["id"] != s["esc"]: ESC.append({"id": s["esc"], "ini": s["ini"], "segs": []})
        ESC[-1]["fin"] = s["fin"]; ESC[-1]["segs"].append(i)
    print(f"duración {TOTAL:.1f} s, escenas:", [(e["id"], round(e["ini"], 1)) for e in ESC])

def _reparte(ws, t0, t1):
    peso = []
    for w in ws:
        p = len(re.sub(r"\W", "", w)) + 2
        if re.search(r"\d", w): p += 4
        peso.append(p)
    tot = sum(peso) or 1; out = []; tt = t0
    for w, p in zip(ws, peso):
        d = (t1 - t0) * p / tot; out.append([w, tt, tt + d]); tt += d
    return out

def palabras(s):
    """tiempo de cada palabra en pantalla: exacto por frase (marcas de la voz) y repartido dentro de la frase"""
    partes = [p for p, _ in _partes(s["texto"])]
    marcas = s.get("marcas") or []
    if marcas and len(partes) == len(marcas):
        out = []
        for p, (a, b) in zip(partes, marcas):
            out += _reparte(p.rstrip(",").split() if p.endswith(",") and "…" in s["texto"] else p.split(), s["ini"] + a + 0.03, s["ini"] + b)
        # recupera la puntuación original (… al final de la frase de suspenso)
        orig = s["texto"].split()
        if len(orig) == len(out):
            for o, w in zip(out, orig): o[0] = w
        return out
    return _reparte(s["texto"].split(), s["ini"] + 0.05, s["ini"] + s["dur"] - 0.05)

def tw(seg, palabra):
    """momento (s) en que se dice en la línea `seg` la primera palabra que empieza con `palabra`"""
    for w, a, b in voz[seg]["pal"]:
        if re.sub(r"\W", "", w).lower().startswith(palabra.lower()): return a
    raise KeyError(f"'{palabra}' no está en la línea {seg}: {voz[seg]['texto']}")

def ini(seg): return voz[seg]["ini"]

# ---------- utilidades ----------
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def back(x):
    x = max(0., min(1., x)); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x
def hx(h, a=1.0): h = h.lstrip("#"); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
GOLD, GOLD2, CREAM = hx("FFC94A"), hx("E89B2E"), hx("FFF3D6")
BLUE, RED, GREEN = hx("4F8BFF"), hx("FF4D5E"), hx("3BE38A")
WHITE = (1, 1, 1, 1)

class Fr:
    def __init__(s):
        s.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); s.c = cairo.Context(s.surf)
        s.gs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); s.g = cairo.Context(s.gs)
    def both(s): return (s.c, s.g)
    def cam(s, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0, dx=0, dy=0):
        for c in s.both():
            c.translate(W / 2 + dx, H / 2 + dy); c.rotate(rot); c.scale(zoom, zoom); c.translate(-cx, -cy)
    def save(s): [c.save() for c in s.both()]
    def restore(s): [c.restore() for c in s.both()]
    def imagen(s):
        a = np.ndarray((H, W, 4), np.uint8, s.surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
        g = Image.fromarray(np.ndarray((H, W, 4), np.uint8, s.gs.get_data())[:, :, [2, 1, 0]].copy())
        sm = g.resize((W // 4, H // 4), Image.BILINEAR)
        g1 = np.asarray(sm.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)).astype(np.float32)
        g2 = np.asarray(sm.filter(ImageFilter.GaussianBlur(22)).resize((W, H), Image.BILINEAR)).astype(np.float32)
        if VOLUMEN["on"] and not _MUNDO[0] and not RETRO["on"] and not POLIGONOS["on"] and not _C3D[0]: a = _volumen(a, _T[0])
        out = a + g1 * 1.1 + g2 * 0.9
        if ACABADO["on"] and not _C3D[0]: out = _acabado(out)
        return np.clip(out, 0, 255).astype(np.uint8)

# ---------- volumen con una sola luz (8 dic 2026, director de arte) ----------
# Todas las figuras de la escena quedan iluminadas por la misma luz, arriba a la izquierda:
#  · sombra proyectada suave abajo a la derecha de cada figura (asienta los objetos en el suelo y los separa
#    del fondo; se difumina al alejarse), solo sobre lo que está más oscuro que la figura
#  · luz de contorno fina en el borde de arriba-izquierda de cada figura y una sombra interior leve en el de
#    abajo-derecha: las formas planas se ven con volumen
# Detecta las figuras por contraste con su alrededor (no hay que llamar nada desde el guion). Se calcula sobre el
# dibujo sin el resplandor neón, antes del acabado, el logo y los subtítulos. No sale durante el gancho (cuadro 0
# idéntico); entra suave en 0.6 s después.
# Para apagarlo en un guion: import motor; motor.VOLUMEN["on"] = False   (o bajar VOLUMEN["fuerza"])
_MUNDO = [0]                                              # tamaño del píxel si la toma usa mundo_pixel() (20 dic); 0 = no
_C3D = [False]                                             # True mientras el cuadro es un render 3D: no lleva los efectos del dibujo 2D (19 dic)
VOLUMEN = {"on": True, "fuerza": 1.0, "sombra": 0.50, "borde": 0.34, "interior": 0.14}
_vol = {}
_T = [0.0]   # tiempo del cuadro que se está dibujando (lo pone frame())
def _corre(m, dx, dy):
    """desplaza un mapa (alto, ancho) dx, dy píxeles rellenando con 0"""
    o = np.zeros_like(m); h, w = m.shape
    o[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = m[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]
    return o
def _rango(m, r, op):
    """máximo/mínimo en un cuadrado de (2r+1) px, separable (rápido)"""
    p = np.pad(m, r, mode="edge"); h, w = m.shape
    o = p[:, r:r + w].copy()
    for d in range(-r, r + 1): o = op(o, p[:, r + d:r + d + w])
    q = o[r:r + h].copy()
    for d in range(-r, r + 1): q = op(q, o[r + d:r + d + h])
    return q
def _volumen(a, t):
    k = VOLUMEN["fuerza"]
    if GANCHO["on"]:
        k *= ease((t - _gancho_fin()) / 0.6)
    if k <= 0.01: return a
    hw, hh = W // 2, H // 2
    lum = Image.fromarray(np.clip(a @ np.array([0.299, 0.587, 0.114], np.float32), 0, 255).astype(np.uint8))
    L = np.asarray(lum.resize((hw, hh), Image.BILINEAR)).astype(np.float32)
    # fondo local: lo más oscuro alrededor (~100 px de radio), suavizado
    bg = lum.resize((W // 8, H // 8), Image.BOX).filter(ImageFilter.MinFilter(25)).filter(ImageFilter.GaussianBlur(4))
    bg = np.asarray(bg.resize((hw, hh), Image.BILINEAR)).astype(np.float32)
    B = np.clip((L - bg - 30.0) / 45.0, 0, 1) ** 2               # 1 = figura que resalta mucho sobre su fondo
    def blur(m, r): return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
    # cierre: rellena huecos chicos (pupilas, contornos negros, letras) para que la luz siga solo la silueta
    B = _rango(_rango(B, 5, np.maximum), 5, np.minimum)
    S = 0.65 * blur(_corre(B, 7, 9), 5) + 0.35 * blur(_corre(B, 14, 18), 11)   # sombra: más difusa al alejarse
    LB = 0.65 * blur(_corre(B * L / 255, 7, 9), 5) + 0.35 * blur(_corre(B * L / 255, 14, 18), 11)
    S = S * np.clip((LB * 255 / np.maximum(S, 0.02) - L - 14) / 30, 0, 1)      # 17 dic: la sombra solo cae sobre algo más oscuro que la figura que la hace
    con = np.clip((_rango(L, 5, np.maximum) - _rango(L, 5, np.minimum) - 16) / 26, 0, 1)   # y la luz de contorno, solo en bordes reales
    sombra = np.clip(S - B, 0, 1) * VOLUMEN["sombra"]
    Bs = blur(B, 1.2)
    borde = np.clip(Bs - _corre(Bs, 3, 4), 0, 1)                 # borde de arriba-izquierda (de cara a la luz)
    inter = np.clip(Bs - _corre(Bs, -4, -5), 0, 1)               # borde de abajo-derecha, por dentro
    dentro = np.clip(_corre(np.asarray(Image.fromarray((B * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))).astype(np.float32) / 255, 0, 0), 0, 1)
    borde = blur(borde, 1.0) * dentro * con * VOLUMEN["borde"]; inter = blur(inter, 2.0) * dentro * con * VOLUMEN["interior"]   # solo por dentro de la figura
    if "masc" not in _vol: _vol["masc"] = _fl_prep()["masc"]   # la mascota queda como está (su zona, borde suave)
    osc = np.clip(sombra + inter, 0, 0.8) * k * _vol["masc"]; luz = borde * k * _vol["masc"]
    osc = np.asarray(Image.fromarray((osc * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)[:, :, None] / 255
    luz = np.asarray(Image.fromarray((luz * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)[:, :, None] / 255
    out = a * (1 - osc)
    return out + (255 - out) * luz

# ---------- acabado de imagen (5 dic 2026, director de arte) ----------
# Se aplica a todas las escenas antes del logo y los subtítulos (que quedan intactos):
#  · color un poco más vivo (sube más la saturación de los colores apagados que la de los ya vivos)
#  · viñeta suave: oscurece las esquinas para llevar la vista al centro y dar profundidad a fondos planos
#  · tramado fijo muy leve (±1 nivel) que quita las "bandas" de los degradados oscuros
# Para apagarlo en un guion: import motor; motor.ACABADO["on"] = False
ACABADO = {"on": True, "sat": 0.24, "vin": 0.34}
_acab_cache = {}
def _acabado(out):
    if "vin" not in _acab_cache:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W * 0.5) / (W * 0.62)) ** 2 + ((yy - H * 0.48) / (H * 0.62)) ** 2)
        s = np.clip((r - 0.55) / 0.6, 0, 1); s = s * s * (3 - 2 * s)
        _acab_cache["vin"] = (1 - ACABADO["vin"] * s)[:, :, None].astype(np.float32)
        _acab_cache["dit"] = np.random.default_rng(7).uniform(-1.0, 1.0, (H, W, 1)).astype(np.float32)
    lum = out @ np.array([0.299, 0.587, 0.114], np.float32)
    mx, mn = out.max(axis=2), out.min(axis=2)
    sat = (mx - mn) / (mx + 1.0)                                  # 0 gris … 1 color puro
    k = 1 + ACABADO["sat"] * (1 - sat) * np.clip(mx / 60.0, 0, 1)  # no ensucia los negros
    out = lum[:, :, None] + (out - lum[:, :, None]) * k[:, :, None]
    return out * _acab_cache["vin"] + _acab_cache["dit"]

# ---------- luces de primer plano + empuje de cámara (6 dic 2026, director de arte) ----------
# LUCES: partículas de luz desenfocadas (bokeh) que suben despacio por las ORILLAS del cuadro, con paralaje
#   (las grandes van más rápido y más borrosas, como si estuvieran cerca de la cámara). Dan profundidad y
#   movimiento constante a cualquier fondo. Toman el color de la escena (su tono más vivo), así no desentonan.
#   No salen durante el gancho (el cuadro 0 queda igual), ni en el centro (texto) ni en la zona de la mascota.
#   Para apagarlas en un guion: import motor; motor.LUCES["on"] = False   (o bajar LUCES["fuerza"])
# EMPUJE: en el cambio de escena (0.3 s) la escena nueva entra con un pequeño zoom (1.06 → 1.0) y la anterior
#   se aleja (1.0 → 1.04) mientras se funden. El zoom se ancla en la mascota, que no se mueve. Apagar: motor.EMPUJE["on"] = False
LUCES = {"on": True, "fuerza": 1.0, "n": 16}
EMPUJE = {"on": True, "entra": 0.06, "sale": 0.04}
_luz_rng = np.random.default_rng(11)
_LUCES = []
for _k in range(40):
    _lado = _k % 2
    _LUCES.append({
        "x": (_luz_rng.uniform(-30, 150) if _lado == 0 else _luz_rng.uniform(930, W + 30)),
        "y0": _luz_rng.uniform(0, H), "z": _luz_rng.uniform(0, 1), "fase": _luz_rng.uniform(0, 6.28),
        "cal": _luz_rng.uniform(0, 1)})
_luz_spr = {}
def _sprite_luz(r):
    if r not in _luz_spr:
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32)
        d = np.sqrt(xx * xx + yy * yy) / r
        disco = np.clip((1 - d) / 0.18, 0, 1) ** 1.2 * 0.6            # disco de borde suave
        aro = np.exp(-((d - 0.88) / 0.07) ** 2) * 0.4 * (d < 1.05)    # borde un poco más claro (bokeh de lente)
        halo = np.exp(-(d / 0.9) ** 2) * 0.25                          # resplandor
        _luz_spr[r] = np.clip(disco + aro + halo, 0, 1)[:, :, None].astype(np.float32)
    return _luz_spr[r]
def _tono_escena(img):
    p = img[::24, ::24].reshape(-1, 3).astype(np.float32)
    mx, mn = p.max(1), p.min(1); s = (mx - mn) * (mx > 60)
    sel = p[np.argsort(s)[-max(8, len(p) // 25):]]
    r, g, b = sel[:, 0], sel[:, 1], sel[:, 2]                     # tono (hue) de cada píxel vivo, en 12 grupos
    hue = (np.degrees(np.arctan2(math.sqrt(3) * (g - b), 2 * r - g - b)) % 360 // 30).astype(int)
    top = sel[hue == np.bincount(hue, minlength=12).argmax()].mean(0)   # solo el tono vivo más abundante
    top = top / max(1.0, top.max()) * 255
    return 0.7 * top + 0.3 * np.array([255, 245, 225], np.float32)   # tono más vivo de la escena, aclarado
def _luces(img, t):
    if not LUCES["on"]: return img
    k = 1.0
    if GANCHO["on"]:
        k = ease((t - _gancho_fin()) / 0.6)
        if k <= 0: return img
    out = img.astype(np.float32); tono = _tono_escena(img)
    for p in _LUCES[:LUCES["n"]]:
        z = p["z"]; r = int(7 + 12 * z) if p["cal"] < 0.45 else int(30 + 42 * z)   # chispas chicas y bolas grandes
        y = (p["y0"] - t * (18 + 55 * z)) % (H + 2 * r) - r
        x = p["x"] + 22 * math.sin(t * 0.5 + p["fase"])
        if 60 - r < x < 310 + r and 1300 - r < y < 1660 + r: continue      # zona libre de la mascota
        a = ((0.75 if r < 20 else 0.32 + 0.12 * (1 - z)) * (0.55 + 0.45 * math.sin(t * 1.3 + p["fase"]) ** 2)
             * k * LUCES["fuerza"])
        col = np.minimum(255, tono * (0.9 + 0.25 * p["cal"]))
        spr = _sprite_luz(r); x0, y0 = int(x) - r, int(y) - r
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + 2 * r + 1), min(H, y0 + 2 * r + 1)
        if xa >= xb or ya >= yb: continue
        s = spr[ya - y0:yb - y0, xa - x0:xb - x0]
        reg = out[ya:yb, xa:xb]
        out[ya:yb, xa:xb] = 255 - (255 - reg) * (1 - np.clip(s * a, 0, 1) * col / 255)   # mezcla "pantalla": suma luz
    return np.clip(out, 0, 255).astype(np.uint8)
# ---------- fondo de pantalla llena automático (7 dic 2026, director de arte) ----------
# Cuando una escena deja mucho fondo oscuro vacío (más de ~1/3 del cuadro), el motor rellena SOLO esas zonas
# vacías con un patrón genérico en el tono de la escena: abajo, un suelo de baldosas neón en perspectiva que
# avanza despacio hacia la cámara (con línea de horizonte brillante); arriba, una matriz fina de puntitos que
# titilan. El patrón se queda a ~40 px de cualquier objeto (los objetos quedan sobre una zona más oscura que
# los hace resaltar), no sale durante el gancho (el cuadro 0 queda igual), ni en la zona de la mascota, y se
# apaga solo en escenas que ya tienen fondo lleno. Va antes del logo, las luces y los subtítulos.
# Para apagarlo en un guion: import motor; motor.FONDO_LLENO["on"] = False   (o bajar FONDO_LLENO["fuerza"])
FONDO_LLENO = {"on": True, "fuerza": 1.0, "horizonte": 1150, "vacio_min": 0.28}
_fl = {}
def _fl_prep():
    if _fl: return _fl
    hw, hh = W // 2, H // 2
    ys, xs = np.mgrid[0:hh, 0:hw].astype(np.float32) * 2 + 1
    HZ = FONDO_LLENO["horizonte"]; dy = np.maximum(ys - HZ, 1.0); piso = ys > HZ
    CU, CV = 4.3, 5400.0                                     # baldosas de ~180 x 110 px abajo del todo
    u = (xs - W / 2) * CU / dy
    fu = u - np.floor(u); du = np.minimum(fu, 1 - fu) * dy / CU          # distancia en px a la línea vertical
    _fl["lin_u"] = (np.exp(-(du / 2.0) ** 2) + 0.35 * np.exp(-(du / 9.0) ** 2)) * piso
    _fl["v0"] = CV / dy; _fl["pxv"] = dy * dy / CV; _fl["iu"] = np.floor(u).astype(np.int64)
    _fl["niebla"] = (np.clip((ys - HZ) / 300.0, 0, 1) ** 1.3 * piso).astype(np.float32)
    _fl["piso"] = piso; _fl["ys"], _fl["xs"] = ys, xs
    _fl["horiz"] = np.exp(-((ys - HZ) / 26.0) ** 2) * 0.30 * np.exp(-((xs - W / 2) / 520.0) ** 2)
    # matriz de puntitos (arriba del horizonte), cada uno titila con su propia fase
    S = 42.0; gx, gy = np.round(xs / S), np.round(ys / S)
    dd = np.sqrt((xs - gx * S) ** 2 + (ys - gy * S) ** 2)
    _fl["punto"] = (np.clip((4.2 - dd) / 2.0, 0, 1) + 0.25 * np.exp(-(dd / 7.0) ** 2)) * (~piso)
    _fl["fase"] = ((gx * 12.9898 + gy * 78.233) * 43758.5453 % 6.2832).astype(np.float32)
    _fl["arriba"] = np.clip((ys - 300) / 260.0, 0.25, 1) * np.clip((HZ - 40 - ys) / 160.0, 0, 1)
    m = np.ones((hh, hw), np.float32)                        # zona libre de la mascota (con borde suave)
    m[1270 // 2:1690 // 2, 30 // 2:340 // 2] = 0
    _fl["masc"] = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))) / 255.0
    return _fl
def _fondo_lleno(img, t):
    if not FONDO_LLENO["on"]: return img
    k = 1.0
    if GANCHO["on"]:
        k = ease((t - _gancho_fin()) / 0.6)
        if k <= 0: return img
    P = _fl_prep(); hw, hh = W // 2, H // 2
    # 1) dónde está vacío: brillo bajo, lejos (~40 px) de cualquier cosa dibujada
    lum = Image.fromarray(img.max(axis=2)).resize((W // 8, H // 8), Image.BOX)   # promedio: borra motas sueltas
    dil = np.asarray(lum.filter(ImageFilter.MaxFilter(11))).astype(np.float32)
    bg = np.asarray(lum.filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
    vac = np.clip((22.0 - (dil - bg)) / 10.0, 0, 1) * np.clip((85.0 - dil) / 20.0, 0, 1)   # liso y oscuro
    f = float(vac.mean())                                    # cuánto del cuadro está vacío
    vac = vac * np.clip((65.0 - bg) / 25.0, 0.35, 1)         # más suave si la escena ya tiene su propio fondo de color
    vm = FONDO_LLENO["vacio_min"]
    s = eio((f - vm) / 0.15) * k * FONDO_LLENO["fuerza"]
    if s <= 0.01: return img
    vac = np.asarray(Image.fromarray((vac * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
                     .resize((hw, hh), Image.BILINEAR)).astype(np.float32) / 255.0
    # 2) el patrón: suelo de baldosas que avanza + puntitos que titilan
    v = P["v0"] + t * 0.55
    fv = v - np.floor(v); dv = np.minimum(fv, 1 - fv) * P["pxv"]
    lin_v = (np.exp(-(dv / 2.0) ** 2) + 0.35 * np.exp(-(dv / 9.0) ** 2)) * P["piso"]
    h = ((P["iu"] * 73856093) ^ (np.floor(v).astype(np.int64) * 19349663)) % 7
    baldosa = (h == 0) * 0.10 + (h == 1) * 0.05
    piso = (np.maximum(P["lin_u"], lin_v) * 0.55 + baldosa * P["piso"]) * P["niebla"] + P["horiz"]
    if SUELO["on"]: piso = piso * 0                          # el suelo de abajo lo dibuja _suelo() (12 dic)
    puntos = P["punto"] * (0.10 + 0.12 * np.sin(t * 1.7 + P["fase"]) ** 2) * P["arriba"]
    pat = (piso + puntos) * vac * P["masc"] * s
    pat = np.asarray(Image.fromarray(np.clip(pat * 255, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR))
    a = pat.astype(np.float32)[:, :, None] / 255.0
    col = _tono_escena(img) / 255.0
    out = img.astype(np.float32)
    out = 255 - (255 - out) * (1 - np.clip(a * col, 0, 1))        # mezcla "pantalla": solo suma luz
    return np.clip(out, 0, 255).astype(np.uint8)

# ---------- suelo visible (12 dic 2026, director de arte) ----------
# Pedido de Dany (12 dic): "la mitad de abajo sigue vacía". El relleno del 7 dic casi nunca salía en escenas con
# fondo de color (agua, degradados): exigía fondo oscuro y liso en 1/3 del cuadro, y las burbujas o rayos de luz lo
# cortaban. _suelo() mira solo la parte de abajo (bajo el horizonte, y 1150): si está lisa (sin objetos; las motas
# chicas no cuentan), dibuja ahí un suelo de verdad en perspectiva: oscurece el plano del piso para que se lea
# como "suelo" distinto del cielo, baldosas con borde neón bien visible que avanzan hacia la cámara, unas más
# claras que otras, línea de horizonte brillante y una mancha de luz al centro donde se para el protagonista.
# Sigue a ~30 px de cualquier objeto (quedan sobre un hueco que los hace resaltar), fuera de la zona de la mascota,
# no sale en el gancho (cuadro 0 idéntico) y entra en 0,6 s. Toma el tono vivo de la escena.
# Apagar en un guion: motor.SUELO["on"] = False  (o SUELO["fuerza"] = 0.5; SUELO["oscuro"] cuánto oscurece el piso)
SUELO = {"on": True, "fuerza": 1.0, "oscuro": 0.34, "lineas": 1.0, "min": 0.30}
def _suelo(img, t):
    if not (SUELO["on"] and FONDO_LLENO["on"]): return img
    k = 1.0
    if GANCHO["on"]:
        k = ease((t - _gancho_fin()) / 0.6)
        if k <= 0: return img
    P = _fl_prep(); hw, hh = W // 2, H // 2; HZ = FONDO_LLENO["horizonte"]
    # 1) dónde está libre: bloques de 16 px, poco contraste respecto a su alrededor y no muy claro (no tapa tarjetas)
    lum = Image.fromarray(img.max(axis=2)).resize((W // 16, H // 16), Image.BOX)
    dil = np.asarray(lum.filter(ImageFilter.MaxFilter(5))).astype(np.float32)
    bg = np.asarray(lum.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
    lib = np.clip((40.0 - (dil - bg)) / 15.0, 0, 1) * np.clip((190.0 - dil) / 40.0, 0, 1)
    abajo = lib[(HZ + 60) // 16:, 22:]                       # parte de abajo, sin la columna de la mascota
    s = eio((float(abajo.mean()) - SUELO["min"]) / 0.2) * k * SUELO["fuerza"]
    if s <= 0.01: return img
    lib = np.asarray(Image.fromarray((lib * 255).astype(np.uint8)).resize((hw, hh), Image.BILINEAR)
                     .filter(ImageFilter.GaussianBlur(9))).astype(np.float32) / 255.0
    m = lib * P["piso"] * P["masc"] * s
    # 2) el piso: más oscuro (se lee como plano), con luz al centro donde se para el protagonista
    ys, xs = P["ys"], P["xs"]
    rampa = np.clip((ys - HZ + 20) / 220.0, 0, 1); rampa = rampa * rampa * (3 - 2 * rampa)
    foco = np.exp(-(((xs - W / 2) / 430.0) ** 2 + ((ys - (HZ + 170)) / 120.0) ** 2))
    osc = 1 - SUELO["oscuro"] * rampa * (1 - 0.75 * foco) * m
    # 3) baldosas con borde neón que avanzan
    v = P["v0"] + t * 0.55
    fv = v - np.floor(v); dv = np.minimum(fv, 1 - fv) * P["pxv"]
    lin_v = (np.exp(-(dv / 2.2) ** 2) + 0.45 * np.exp(-(dv / 10.0) ** 2)) * P["piso"]
    h = ((P["iu"] * 73856093) ^ (np.floor(v).astype(np.int64) * 19349663)) % 7
    baldosa = (h == 0) * 0.16 + (h == 1) * 0.08
    cerca = 0.45 + 0.55 * np.clip((ys - HZ) / 500.0, 0, 1)      # más fuerte cerca de la cámara
    lin = (np.maximum(P["lin_u"], lin_v) * 0.75 * cerca + baldosa) * np.clip((ys - HZ) / 160.0, 0, 1) ** 1.1
    luz = (lin * SUELO["lineas"] + 0.16 * foco + P["horiz"] * 1.8) * m
    osc = np.asarray(Image.fromarray(np.clip(osc * 255, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255.0
    luz = np.asarray(Image.fromarray(np.clip(luz * 255, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255.0
    fondo = img[HZ + 120::12, 340::12].reshape(-1, 3).astype(np.float32).mean(0)   # color del fondo de abajo
    col = fondo / max(1.0, fondo.max())
    col = 0.6 * (col - col.min()) / max(1e-3, 1 - col.min()) + 0.4  # borde neón: el mismo tono del fondo, vivo y claro
    out = img.astype(np.float32) * osc[:, :, None]
    out = 255 - (255 - out) * (1 - np.clip(luz[:, :, None] * col, 0, 1))   # "pantalla": las líneas solo suman luz
    return np.clip(out, 0, 255).astype(np.uint8)

_ANCLA_ZOOM = (185, 1480)   # centro de la mascota: el zoom de la transición la deja quieta en su zona
def _zoom_img(img, z, ancla=_ANCLA_ZOOM):
    if abs(z - 1) < 1e-3: return img
    w, h = int(round(W / z)), int(round(H / z))
    x0, y0 = int(round(ancla[0] - ancla[0] / z)), int(round(ancla[1] - ancla[1] / z))
    return np.asarray(Image.fromarray(img[y0:y0 + h, x0:x0 + w]).resize((W, H), Image.BILINEAR))

def font(c, size, peso="Black"):
    c.select_font_face("Inter Display " + peso if peso != "Regular" else "Inter Display",
                       cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
_NITIDO = [None]   # (contexto de la escena, contexto aparte) mientras se dibuja una escena RETRO: el texto sale nítido
def texto(c, s, x, y, size, col, peso="Black", ancla="c"):
    if _NITIDO[0] is not None and c is _NITIDO[0][0]:
        o = _NITIDO[0][1]; o.set_matrix(c.get_matrix()); c = o
    font(c, size, peso); e = c.text_extents(s)
    ox = {"c": -e.x_advance / 2, "l": 0, "r": -e.x_advance}[ancla]
    c.move_to(x + ox, y + size * 0.36); c.set_source_rgba(*col); c.show_text(s)
    return e.x_advance
def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def lgrad(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *col)
    return g
def rgrad(x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, col in stops: g.add_color_stop_rgba(o, *col)
    return g

# ---------- fondos ----------
rng = np.random.default_rng(3)
ESTRELLAS = [(rng.uniform(-400, W + 400), rng.uniform(-300, 900), rng.uniform(1, 3), rng.uniform(0, 6)) for _ in range(140)]
def cielo_noche(F, t, horizonte=1000, luna=True):
    c = F.c
    c.set_source(lgrad(0, -400, 0, horizonte, [(0, hx("0B0A26")), (0.55, hx("2A1E5C")), (0.85, hx("6B3F7A")), (1, hx("E0925A"))]))
    c.rectangle(-2000, -2000, W + 4000, horizonte + 2000); c.fill()
    for x, y, r, ph in ESTRELLAS:
        if y < horizonte - 150:
            a = 0.35 + 0.35 * math.sin(t * 1.7 + ph)
            c.set_source_rgba(1, 1, 1, a); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    if luna:
        for cc, k in ((c, 1), (F.g, 0.5)):
            cc.set_source_rgba(1, 0.97, 0.88, k); cc.arc(820, 180, 62, 0, 2 * math.pi); cc.fill()
        c.set_source_rgba(0.85, 0.82, 0.75, 0.5); c.arc(800, 170, 14, 0, 6.3); c.fill(); c.arc(845, 200, 9, 0, 6.3); c.fill()
    # suelo con niebla
    c.set_source(lgrad(0, horizonte, 0, H + 600, [(0, hx("8A5A4E")), (0.25, hx("4A3346")), (1, hx("1A1424"))]))
    c.rectangle(-2000, horizonte, W + 4000, H + 3000); c.fill()
    c.set_source(lgrad(0, horizonte - 60, 0, horizonte + 260, [(0, hx("FFC98A", 0)), (0.4, hx("FFC98A", 0.35)), (1, hx("FFC98A", 0))]))
    c.rectangle(-2000, horizonte - 60, W + 4000, 320); c.fill()
    F.g.set_source(lgrad(0, horizonte - 40, 0, horizonte + 80, [(0, hx("FF9A4A", 0)), (0.5, hx("FF9A4A", 0.35)), (1, hx("FF9A4A", 0))]))
    F.g.rectangle(-2000, horizonte - 40, W + 4000, 120); F.g.fill()

def cuarto(F, t):
    """cuarto de pruebas azul grisáceo con piso de losetas en perspectiva"""
    c = F.c
    c.set_source(lgrad(0, 0, 0, 1250, [(0, hx("1E2638")), (1, hx("39445E"))])); c.rectangle(-500, -500, W + 1000, 1750); c.fill()
    c.set_source(rgrad(420, 700, 50, 700, [(0, hx("5A6A8E", 0.5)), (1, hx("5A6A8E", 0))])); c.rectangle(-500, -500, W + 1000, 1750); c.fill()
    c.set_source(lgrad(0, 1250, 0, H, [(0, hx("2B3348")), (1, hx("161B28"))])); c.rectangle(-500, 1250, W + 1000, H); c.fill()
    c.set_source_rgba(0.05, 0.07, 0.12, 0.9); c.set_line_width(3)
    for k in range(-14, 15):
        c.move_to(W / 2 + k * 60, 1250); c.line_to(W / 2 + k * 260, H + 200); c.stroke()
    y = 1250; d = 22
    while y < H + 200:
        c.move_to(-500, y); c.line_to(W + 500, y); c.stroke(); y += d; d *= 1.32

def fondo_neuronal(F, t):
    c = F.c
    c.set_source(rgrad(W / 2, H * 0.45, 50, 1300, [(0, hx("3A2466")), (0.6, hx("1A1238")), (1, hx("0A0818"))]))
    c.rectangle(-500, -500, W + 1000, H + 1000); c.fill()

# ---------- objetos ----------
def diana(F, x, y, r, brillo=1.0):
    c = F.c
    c.set_source_rgba(0.25, 0.16, 0.10, 1); c.rectangle(x - r * 0.08, y, r * 0.16, r * 2.2); c.fill()  # poste
    cols = [hx("C8462F"), CREAM, hx("C8462F"), CREAM, hx("C8462F")]
    for k, col in enumerate(cols):
        rr = r * (1 - k * 0.19)
        c.set_source(rgrad(x - rr * 0.3, y - rr * 0.3, rr * 0.1, rr * 1.2, [(0, tuple(min(1, v * 1.15) for v in col[:3]) + (1,)), (1, tuple(v * 0.7 for v in col[:3]) + (1,))]))
        c.arc(x, y, rr, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*GOLD); c.set_line_width(r * 0.06); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    F.g.set_source_rgba(1, 0.75, 0.3, 0.55 * brillo); F.g.set_line_width(r * 0.08); F.g.arc(x, y, r, 0, 2 * math.pi); F.g.stroke()

def chip(F, x, y, s, size=110, col=GOLD, fondo=hx("120E22", 0.88), k=1.0, glow=1.0):
    if k <= 0.01: return
    if _letrero_repetido(s, y, size): return                 # candado (15 dic): el letrero no repite los subtítulos
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    font(c, size); w = c.text_extents(s).x_advance + size * 0.7; h = size * 1.35
    rrect(c, -w / 2, -h / 2, w, h, size * 0.3); c.set_source_rgba(*fondo); c.fill_preserve()
    if RETRO["on"] and _NITIDO[0] is not None and c is _NITIDO[0][0] and RETRO.get("limpio", True):   # marco de 1 píxel exacto, centrado en la rejilla (15 dic)
        c.new_path(); n = _retro_px(); aj = lambda v: (math.floor(v / n) + 0.5) * n
        (xa, ya), (xb, yb) = c.user_to_device(-w / 2, -h / 2), c.user_to_device(w / 2, h / 2); m = c.get_matrix(); c.identity_matrix()
        xa, ya, xb, yb = aj(xa), aj(ya), aj(xb), aj(yb); rrect(c, xa, ya, xb - xa, yb - ya, size * 0.3 * k)
        c.set_source_rgba(col[0] * 0.75, col[1] * 0.75, col[2] * 0.75, 1); c.set_line_width(n); c.stroke(); c.set_matrix(m)
    else: c.set_source_rgba(col[0], col[1], col[2], 0.6); c.set_line_width(4); c.stroke()
    texto(c, s, 0, 0, size, col); c.restore()
    if glow:
        g = F.g; g.save(); g.translate(x, y); g.scale(k, k); texto(g, s, 0, 0, size, (col[0], col[1], col[2], 0.7 * glow)); g.restore()

def escudo(F, x, y, s, col, num=None, a=1.0, rot=0.0):
    if s <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def ruta(cc):
        cc.move_to(0, -100); cc.curve_to(50, -80, 80, -88, 90, -90); cc.curve_to(92, 10, 60, 70, 0, 110)
        cc.curve_to(-60, 70, -92, 10, -90, -90); cc.curve_to(-80, -88, -50, -80, 0, -100); cc.close_path()
    ruta(c); c.set_source(lgrad(-90, -100, 90, 110, [(0, tuple(min(1, v * 1.3) for v in col[:3]) + (a,)), (1, tuple(v * 0.55 for v in col[:3]) + (a,))])); c.fill_preserve()
    c.set_source_rgba(*GOLD[:3], a); c.set_line_width(9); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.18 * a); c.move_to(-70, -78); c.curve_to(-60, 0, -30, 50, 0, 80); c.line_to(0, -92); c.close_path(); c.fill()
    if num is not None: texto(c, str(num), 0, 0, 92, (1, 1, 1, a))
    c.restore()

def cara_enojada(F, x, y, r, k):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source(rgrad(-r * 0.3, -r * 0.3, r * 0.1, r * 1.1, [(0, hx("FF8A5C")), (1, hx("D8342E"))])); c.arc(0, 0, r, 0, 6.3); c.fill()
    c.set_source_rgba(0.15, 0.04, 0.04, 1); c.set_line_width(r * 0.1); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-r * 0.55, -r * 0.38); c.line_to(-r * 0.15, -r * 0.18); c.stroke(); c.move_to(r * 0.55, -r * 0.38); c.line_to(r * 0.15, -r * 0.18); c.stroke()
    c.arc(-r * 0.32, 0, r * 0.1, 0, 6.3); c.fill(); c.arc(r * 0.32, 0, r * 0.1, 0, 6.3); c.fill()
    c.arc(0, r * 0.62, r * 0.32, math.pi * 1.15, math.pi * 1.85); c.stroke()
    c.restore()
    F.g.set_source_rgba(1, 0.3, 0.2, 0.35 * k); F.g.arc(x, y, r * 1.05, 0, 6.3); F.g.fill()

def corona(F, x, y, s, k):
    if k <= 0.01: return
    for cc, a in ((F.c, 1), (F.g, 0.6)):
        cc.save(); cc.translate(x, y); cc.scale(s * k, s * k)
        cc.move_to(-100, 50); cc.line_to(-110, -60); cc.line_to(-50, -5); cc.line_to(0, -80); cc.line_to(50, -5); cc.line_to(110, -60); cc.line_to(100, 50); cc.close_path()
        if cc is F.c: cc.set_source(lgrad(0, -80, 0, 50, [(0, hx("FFE58A")), (1, hx("E89B2E"))]))
        else: cc.set_source_rgba(1, 0.8, 0.3, a)
        cc.fill(); cc.restore()

def destellos(F, x, y, t, n=10, rad=200, k=1.0, col=GOLD):
    if k <= 0: return
    for i in range(n):
        ang = i * 2 * math.pi / n + t * 0.8; rr = rad * (0.6 + 0.4 * math.sin(t * 3 + i))
        px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr; s = (6 + 6 * math.sin(t * 5 + i * 2)) * k
        for cc, a in ((F.c, 0.9), (F.g, 1)):
            cc.set_source_rgba(col[0], col[1], col[2], a * k)
            cc.move_to(px, py - s * 2); cc.line_to(px + s * 0.5, py); cc.line_to(px, py + s * 2); cc.line_to(px - s * 0.5, py); cc.close_path(); cc.fill()
            cc.move_to(px - s * 2, py); cc.line_to(px, py + s * 0.5); cc.line_to(px + s * 2, py); cc.line_to(px, py - s * 0.5); cc.close_path(); cc.fill()

def trazo(F, x0, y0, x1, y1, p, col=CREAM):
    """bala de luz que viaja de (x0,y0) a (x1,y1); p en 0..1"""
    if p <= 0 or p >= 1.15: return
    h = min(1, p); tail = max(0, h - 0.22)
    xa, ya, xb, yb = lerp(x0, x1, tail), lerp(y0, y1, tail), lerp(x0, x1, h), lerp(y0, y1, h)
    for cc, w, a in ((F.c, 10, 1), (F.g, 26, 0.9)):
        cc.set_source(lgrad(xa, ya, xb, yb, [(0, (col[0], col[1], col[2], 0)), (1, (col[0], col[1], col[2], a))]))
        cc.set_line_width(w); cc.set_line_cap(cairo.LINE_CAP_ROUND); cc.move_to(xa, ya); cc.line_to(xb, yb); cc.stroke()

def chispa(F, x, y, p, col=GOLD, n=12):
    if p <= 0 or p >= 1: return
    for i in range(n):
        ang = i * 2 * math.pi / n + 0.3; r0 = 20 + 160 * ease(p); r1 = r0 + 50 * (1 - p)
        for cc, w in ((F.c, 5), (F.g, 12)):
            cc.set_source_rgba(col[0], col[1], col[2], 1 - p); cc.set_line_width(w)
            cc.move_to(x + math.cos(ang) * r0, y + math.sin(ang) * r0); cc.line_to(x + math.cos(ang) * r1, y + math.sin(ang) * r1); cc.stroke()

def campo_dianas(F, t, horizonte=1000):
    """filas de dianitas hacia el horizonte (profundidad)"""
    c = F.c
    for fila in range(9, 0, -1):
        z = fila / 9.0; y = horizonte + 30 + (1 - z) ** 1.6 * 700; s = 0.12 + (1 - z) ** 1.5 * 0.9
        sep = 260 * s + 40
        for k in range(-10, 11):
            x = W / 2 + k * sep * 1.6
            if abs(k) < 1 and fila < 4: continue
            r = 60 * s
            c.set_source_rgba(0.35, 0.22, 0.14, 1); c.rectangle(x - r * 0.08, y, r * 0.16, r * 1.6); c.fill()
            c.set_source_rgba(0.75, 0.3, 0.2, 1); c.arc(x, y, r, 0, 6.3); c.fill()
            c.set_source_rgba(1, 0.95, 0.85, 1); c.arc(x, y, r * 0.62, 0, 6.3); c.fill()
            c.set_source_rgba(0.75, 0.3, 0.2, 1); c.arc(x, y, r * 0.3, 0, 6.3); c.fill()
            if (k + fila) % 5 == 0:
                F.g.set_source_rgba(1, 0.8, 0.4, 0.35 * (0.6 + 0.4 * math.sin(t * 2 + k))); F.g.arc(x, y, r * 1.2, 0, 6.3); F.g.fill()
    # niebla delante de las filas
    c.set_source(lgrad(0, horizonte, 0, horizonte + 700, [(0, hx("D89A70", 0.0)), (0.5, hx("D89A70", 0.18)), (1, hx("2A1E30", 0.0))]))
    c.rectangle(-2000, horizonte, W + 4000, 700); c.fill()

def carta(F, x, y, ok, k):
    if k <= 0.01: return
    c = F.c; c.save(); c.translate(x, y + (1 - k) * 80); c.scale(lerp(0.6, 1, k), lerp(0.6, 1, k))
    col = GREEN if ok else RED
    rrect(c, -95, -125, 190, 250, 26); c.set_source(lgrad(0, -125, 0, 125, [(0, hx("2D2550", k)), (1, hx("16122C", k))])); c.fill_preserve()
    c.set_source_rgba(col[0], col[1], col[2], k); c.set_line_width(7); c.stroke()
    c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok: c.move_to(-45, 0); c.line_to(-12, 35); c.line_to(50, -40)
    else: c.move_to(-40, -40); c.line_to(40, 40); c.move_to(40, -40); c.line_to(-40, 40)
    c.stroke(); c.restore()
    F.g.set_source_rgba(col[0], col[1], col[2], 0.45 * k); rrect(F.g, x - 95, y - 125, 190, 250, 26); F.g.set_line_width(14); F.g.stroke()

def balanza(F, x, y, ang, k=1.0):
    c = F.c
    c.set_source(lgrad(x - 30, 0, x + 30, 0, [(0, hx("B9832E")), (0.5, hx("FFD772")), (1, hx("B9832E"))]))
    c.rectangle(x - 18, y, 36, 520); c.fill(); rrect(c, x - 170, y + 500, 340, 50, 20); c.fill()
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source(lgrad(0, -15, 0, 15, [(0, hx("FFE08A")), (1, hx("C88A2E"))])); rrect(c, -400, -16, 800, 32, 16); c.fill()
    c.restore()
    for lado in (-1, 1):
        px = x + math.cos(ang) * 380 * lado; py = y + math.sin(ang) * 380 * lado
        c.set_source_rgba(1, 0.85, 0.45, 0.8); c.set_line_width(4)
        c.move_to(px, py); c.line_to(px - 120, py + 220); c.move_to(px, py); c.line_to(px + 120, py + 220); c.stroke()
        c.set_source(lgrad(0, py + 210, 0, py + 270, [(0, hx("FFD772")), (1, hx("B07A28"))]))
        c.move_to(px - 150, py + 220); c.curve_to(px - 120, py + 290, px + 120, py + 290, px + 150, py + 220); c.close_path(); c.fill()
    c.set_source_rgba(*GOLD); c.arc(x, y, 30, 0, 6.3); c.fill()
    F.g.set_source_rgba(1, 0.8, 0.3, 0.5); F.g.arc(x, y, 34, 0, 6.3); F.g.fill()
    return [(x + math.cos(ang) * 380 * l, y + math.sin(ang) * 380 * l + 220) for l in (-1, 1)]

def mira(F, x, y, r, col=CREAM, a=1.0, giro=0.0):
    for cc, w, aa in ((F.c, 8, a), (F.g, 16, 0.6 * a)):
        cc.set_source_rgba(col[0], col[1], col[2], aa); cc.set_line_width(w)
        cc.arc(x, y, r, 0, 6.3); cc.stroke()
        for k in range(4):
            an = giro + k * math.pi / 2
            cc.move_to(x + math.cos(an) * r * 0.55, y + math.sin(an) * r * 0.55); cc.line_to(x + math.cos(an) * r * 1.3, y + math.sin(an) * r * 1.3); cc.stroke()
        cc.arc(x, y, 8, 0, 6.3); cc.fill()

def alien_blanco(F, x, y, s, golpe=0.0):
    """silueta de blanco de práctica (genérica, de cartón)"""
    c = F.c; c.save(); c.translate(x + golpe * 20 * math.sin(golpe * 40), y); c.scale(s, s)
    c.set_source(lgrad(0, -260, 0, 260, [(0, hx("B9C3D6")), (1, hx("6F7C96"))]))
    c.arc(0, -170, 70, 0, 6.3); c.fill()
    c.move_to(-130, 260); c.curve_to(-130, -40, -90, -80, 0, -80); c.curve_to(90, -80, 130, -40, 130, 260); c.close_path(); c.fill()
    c.set_source_rgba(0.85, 0.3, 0.3, 1); c.set_line_width(8); c.arc(0, 40, 60, 0, 6.3); c.stroke(); c.arc(0, 40, 20, 0, 6.3); c.fill()
    c.restore()

# ---------- criatura original con volumen (10 dic 2026, director de arte) ----------
# Para cualquier personaje, monstruo o "criatura" de un guion, en vez de dibujarla a mano:
#   criatura(F, x, y, tam=440, col="coral", forma="bola", cara="feliz", t=t)
# (x, y) = punto en el suelo entre sus pies; tam = ancho del cuerpo en px (mejor 380-520: grande).
# Viene con: contorno limpio del mismo tono (no negro), degradado de luz de arriba a la izquierda, panza más clara,
# luz de borde, brillo de vidrio, sombra en el suelo, ojos grandes con dos reflejos, parpadeo, respiración
# (aplastar y estirar) y ojos que miran. Todo es ORIGINAL y genérico: no imitar personajes reales (nada de orejas
# largas en punta con puntas negras, ni cola de rayo, ni rayas o colores de un personaje conocido).
# formas: "bola" (esfera con patitas), "gota", "frijol" (alto), "nube" (borde de nube)
# cara:   "feliz", "contento" (ojos cerrados ^ ^), "neutral", "sorpresa", "enojo", "triste", "confundido",
#         "concentrado" (ojos apretados, gotita de esfuerzo), "mareado" (espirales)
# col:    nombre de CRIATURA_COLORES o una tupla hx("…")
# otros:  orejas=True (dos bolitas redondas arriba), cuernos=True (dos cuernitos romos), mira=-1…1 (pupilas),
#         k = escala de entrada (0→1, p. ej. back(lt/0.4)), a = opacidad, aura = 0…1 halo de luz de su color,
#         salto = 0…1 (se eleva y se estira; la sombra se achica), semilla (cambia el ritmo del parpadeo)
CRIATURA_COLORES = {
    "coral": hx("FF6B6B"), "turquesa": hx("2EE6C5"), "violeta": hx("9B6BFF"), "cielo": hx("4FB8FF"),
    "lima": hx("9BEA4A"), "rosa": hx("FF7AC8"), "naranja": hx("FF9A3D"), "menta": hx("6FF2A8"),
}

def _mezcla(c1, c2, f): return tuple(c1[i] + (c2[i] - c1[i]) * f for i in range(3))

def _cr_partes(forma, orejas, cuernos):
    """partes del cuerpo en unidades (ancho del cuerpo = 2, suelo en y = 1): ('e', cx, cy, rx, ry) o ('p', fn)"""
    if forma == "gota":
        def p(c):
            c.move_to(0, -1.35); c.curve_to(0.35, -0.95, 1.0, -0.35, 1.0, 0.22)
            c.curve_to(1.0, 0.72, 0.56, 1.0, 0, 1.0); c.curve_to(-0.56, 1.0, -1.0, 0.72, -1.0, 0.22)
            c.curve_to(-1.0, -0.35, -0.35, -0.95, 0, -1.35); c.close_path()
        P = [("p", p)]; top = -1.35
    elif forma == "frijol":
        def p(c):
            c.new_sub_path(); c.arc(0, -0.55, 0.82, math.pi, 0); c.curve_to(0.82, 0.2, 1.0, 0.45, 1.0, 0.62)
            c.curve_to(1.0, 0.9, 0.6, 1.0, 0, 1.0); c.curve_to(-0.6, 1.0, -1.0, 0.9, -1.0, 0.62)
            c.curve_to(-1.0, 0.45, -0.82, 0.2, -0.82, -0.55); c.close_path()
        P = [("p", p)]; top = -1.37
    elif forma == "nube":
        P = [("e", 0, 0.12, 0.88, 0.88), ("e", -0.62, 0.38, 0.42, 0.42), ("e", 0.62, 0.38, 0.42, 0.42),
             ("e", -0.42, -0.42, 0.42, 0.42), ("e", 0.42, -0.42, 0.42, 0.42), ("e", 0, -0.62, 0.42, 0.42),
             ("e", 0, 0.6, 0.8, 0.4)]; top = -1.04
    else:  # bola
        P = [("e", 0, 0.08, 1.0, 0.92)]; top = -0.84
    if orejas: P += [("e", -0.58, top + 0.12, 0.27, 0.27), ("e", 0.58, top + 0.12, 0.27, 0.27)]
    return P, top

def _cr_traza(c, parte):
    if parte[0] == "e":
        _, cx, cy, rx, ry = parte; c.save(); c.translate(cx, cy); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    else: parte[1](c)

_PIXEL = [False]
def _cr_ojo(c, x, y, r, mira, parp, iris, cara, lado):
    if _PLG[0] and c.get_tolerance() > 0.6:
        tl = c.get_tolerance(); c.set_tolerance(0.5); _cr_ojo(c, x, y, r, mira, parp, iris, cara, lado); c.set_tolerance(tl); return
    if _PIXEL[0]: r *= (1.1 if abs(c.user_to_device_distance(r, 0)[0]) > 3.4 else 1.4) if _SPRITE[0] else 1.35; parp = 1.0 if parp > 0.5 else 0.1   # en píxeles: ojos más grandes y parpadeo seco
    if cara in ("contento",):
        c.set_line_width(r * 0.32); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*iris[:3], 1)
        c.arc(x, y + r * 0.25, r * 0.7, math.pi * 1.15, math.pi * 1.85); c.stroke(); return
    if cara == "concentrado":
        c.set_line_width(r * 0.3); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*iris[:3], 1)
        c.move_to(x - lado * r * 0.75, y - r * 0.35); c.line_to(x + lado * r * 0.55, y); c.line_to(x - lado * r * 0.75, y + r * 0.35); c.stroke(); return
    if cara == "mareado":
        c.set_line_width(r * 0.16); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(1, 1, 1, 1); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*iris[:3], 1); c.move_to(x, y)
        for i in range(1, 40): an = i * 0.42 * lado; rr = r * 0.8 * i / 40; c.line_to(x + math.cos(an) * rr, y + math.sin(an) * rr)
        c.stroke(); return
    if _SPRITE[0]:                                             # ojo de sprite: blanco, pupila y brillo planos (15 dic)
        c.save(); c.translate(x, y); c.scale(1, 1.0 if parp > 0.5 else 0.12)
        c.arc(0, 0, r * 1.12, 0, 6.3); c.set_source_rgba(*iris[:3], 1); c.fill(); c.arc(0, 0, r * 0.92, 0, 6.3); c.set_source_rgba(1, 1, 1, 1); c.fill()
        pr = r * (0.40 if cara == "sorpresa" else 0.60); px = mira * r * 0.28
        c.arc(px, r * 0.05, pr, 0, 6.3); c.set_source_rgba(*iris[:3], 1); c.fill()
        c.rectangle(px - pr * 0.75, -pr * 0.75, pr * 0.75, pr * 0.75); c.set_source_rgba(1, 1, 1, 1); c.fill(); c.restore(); return
    c.save(); c.translate(x, y); c.scale(1, max(0.08, parp))
    # blanco del ojo con sombra arriba (párpado) y contorno
    c.arc(0, 0, r, 0, 2 * math.pi)
    c.set_source(rgrad(0, r * 0.35, r * 0.2, r * 1.15, [(0, (1, 1, 1, 1)), (0.75, (0.96, 0.97, 1, 1)), (1, (0.78, 0.8, 0.9, 1))])); c.fill_preserve()
    c.set_source_rgba(*iris[:3], 0.9); c.set_line_width(r * 0.1); c.stroke()
    pr = r * (0.42 if cara == "sorpresa" else 0.62)
    px, py = mira * r * 0.3, r * 0.06
    c.arc(px, py, pr, 0, 2 * math.pi)
    c.set_source(rgrad(px - pr * 0.3, py - pr * 0.3, 0, pr * 1.2, [(0, (*_mezcla(iris, (1, 1, 1), 0.25), 1)), (1, (*iris[:3], 1))])); c.fill()
    c.set_source_rgba(1, 1, 1, 0.95); c.arc(px - pr * 0.38, py - pr * 0.4, pr * 0.34, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.arc(px + pr * 0.36, py + pr * 0.36, pr * 0.15, 0, 2 * math.pi); c.fill()
    c.restore()

def criatura(F, x, y, tam=440, col="coral", forma="bola", cara="feliz", t=0.0, mira=None, k=1.0, a=1.0,
             orejas=False, cuernos=False, aura=0.0, salto=0.0, semilla=0, gesto=None, lt=None, camina=0.0,
             colmillos=False, cola=False, manchas=False, accesorio=None, silueta=False, brazos=True):
    """criatura original con volumen, brazos, piernas y gestos (15 dic); ver el comentario de arriba y el bloque del 15 dic.
    En escenas RETRO sale como SPRITE de juego, igual que persona()."""
    if k <= 0.01 or a <= 0.01: return
    if RETRO["on"] and _NITIDO[0] is not None and RETRO.get("sprite", True) and not _SPRITE[0]:
        if aura > 0:
            cc_ = (CRIATURA_COLORES.get(col, CRIATURA_COLORES["coral"]) if isinstance(col, str) else col)[:3]
            F.g.set_source(rgrad(x, y - tam * 0.5, 0, tam, [(0, (*cc_, 0.32 * aura * a)), (1, (*cc_, 0))])); F.g.arc(x, y - tam * 0.5, tam, 0, 6.3); F.g.fill()
        return _sprite(F, lambda f, tq, lq, kq: criatura(f, x, y, tam, col, forma, cara, tq, mira, kq, 1.0, orejas, cuernos, 0.0, salto, semilla,
                       gesto, lq, camina, colmillos, cola, manchas, accesorio, silueta, brazos),
                       x, y, ("cr", str(col), accesorio, bool(silueta), bool(cuernos)), t, lt, k, a, sombra=(tam * 0.5 * (1 - 0.3 * salto), tam * 0.09),
                       extra={"corona": [hx("FFC23A"), hx("FFE08A"), hx("B5761E")], "audifonos": [hx("FF598C"), hx("FFA0BE")], "lentes": [hx("80E6FF")]}.get(accesorio, []) + ([hx("FFF6E0"), hx("D9C29A")] if cuernos else []))
    if col == "rosa" and forma == "bola": forma = "frijol"      # rosa + redonda recuerda a un personaje conocido: nunca juntas
    base = CRIATURA_COLORES.get(col, CRIATURA_COLORES["coral"]) if isinstance(col, str) else col
    base = base[:3]
    luz = _mezcla(base, (1, 1, 1), 0.5); osc = tuple(v * 0.52 for v in base)
    linea = tuple(v * 0.3 for v in _mezcla(base, (0.25, 0.1, 0.35), 0.35)); iris = (0.09, 0.07, 0.16)
    s = tam / 2 * k
    fase = semilla * 1.37
    resp = math.sin(2 * math.pi * (t / 1.7) + fase)
    sx_, sy_ = 1 + 0.035 * resp - 0.06 * salto, 1 - 0.035 * resp + 0.1 * salto
    alto = salto * tam * 0.45
    tb = (t + fase) % 3.4; parp = 1.0 - (1 - abs(tb - 0.07) / 0.07) if tb < 0.14 else 1.0
    if mira is None: mira = 0.35 * math.sin(t * 0.7 + fase)
    P, top = _cr_partes(forma, orejas, cuernos)
    c = F.c
    if _SPRITE[0]: sx_ = sy_ = 1.0; mira = round(mira * 2) / 2                     # un sprite no se deforma
    gesto = gesto or _CR_GESTO.get(cara, "quieto"); g_in = 1.0 if lt is None else ease(lt / 0.25)
    if gesto == "festeja" and salto == 0: alto = abs(math.sin((t if lt is None else lt) * 5.5)) * tam * 0.12
    if gesto == "miedo": x += tam * 0.012 * math.sin(t * 40)
    PL = 0.24; s *= 0.94                                       # alto de las piernas
    # sombra en el suelo (no se estira con el cuerpo; se achica al saltar)
    sh = (1 - 0.45 * salto) * a * (0 if _SPRITE[0] else 1)
    c.save(); c.translate(x, y + s * 0.02); c.scale(s * 1.05 * (1 - 0.3 * salto), s * 0.2 * (1 - 0.3 * salto))
    c.set_source(rgrad(0, 0, 0, 1, [(0, (0.02, 0.0, 0.06, 0.55 * sh)), (0.6, (0.02, 0.0, 0.06, 0.3 * sh)), (1, (0.02, 0.0, 0.06, 0))]))
    c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()
    if aura > 0:
        F.g.set_source(rgrad(x, y - s - alto, 0, s * 1.9, [(0, (*base, 0.32 * aura * a)), (1, (*base, 0))]))
        F.g.arc(x, y - s - alto, s * 1.9, 0, 2 * math.pi); F.g.fill()
    c.save(); c.translate(x, y - alto); c.scale(s * sx_, s * sy_); c.translate(0, -1)
    c.push_group()
    lw = 0.085
    if forma == "bola" and not (orejas or cuernos or accesorio):   # dos antenitas: la bola tiene silueta propia (no recuerda a nadie)
        m_ = 0.05 * math.sin(t * 3 + fase)
        for sd in (-1, 1):
            c.save(); c.translate(0, -PL); _cr_pincel(c, lambda q: (q.move_to(sd * 0.24, -0.72), q.curve_to(sd * 0.26, -1.0, sd * 0.34, -1.08, sd * 0.42 + m_, -1.14)), 0.07, base, luz, osc, linea, lw * 0.8)
            c.arc(sd * 0.42 + m_, -1.16, 0.115, 0, 2 * math.pi); c.set_source_rgba(*linea, 1); c.set_line_width(0.001 if _PLG[0] else lw * 1.6); c.stroke_preserve(); c.set_source_rgba(*luz, 1); c.fill(); c.restore()
    if cola: _cr_cola(c, base, luz, osc, linea, lw, t, PL, camina)
    _cr_piernas(c, base, luz, osc, linea, lw, t, PL, camina, salto)
    c.translate(0, -PL)
    # cuernitos romos color hueso, curvos hacia afuera, detrás del cuerpo
    if cuernos:
        for sd in (-1, 1):
            bx = sd * 0.4; by = top + 0.2
            c.move_to(bx - sd * 0.14, by); c.curve_to(bx - sd * 0.1, by - 0.3, bx + sd * 0.1, by - 0.5, bx + sd * 0.34, by - 0.52)
            c.curve_to(bx + sd * 0.26, by - 0.36, bx + sd * 0.2, by - 0.18, bx + sd * 0.2, by + 0.04); c.close_path()
            c.set_source_rgba(*linea, 1); c.set_line_width(lw * 1.6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
            c.set_source(lgrad(bx, by - 0.5, bx, by, [(0, hx("FFF6E0")), (1, hx("D9C29A"))])); c.fill()
    # contorno (trazo grueso de cada parte, luego el relleno encima = contorno de la silueta unida)
    c.set_source_rgba(*linea, 1); c.set_line_width(lw * 2); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if _PLG[0]:
        for pt in P: _facetas(c, lambda q, pt=pt: _cr_traza(q, pt), base)
    else:
        for pt in P: _cr_traza(c, pt); c.stroke()
        cuerpo = rgrad(-0.38, -0.5, 0.05, 1.75, [(0, (*luz, 1)), (0.42, (*base, 1)), (1, (*osc, 1))])
        for pt in P: _cr_traza(c, pt); c.set_source(cuerpo); c.fill()
    # todo lo de adentro queda recortado a la silueta
    c.save()
    for pt in P: _cr_traza(c, pt)
    c.clip()
    if manchas:
        for mx_, my_, mr in ((-0.72, -0.5, 0.2), (0.62, -0.62, 0.26), (0.88, -0.1, 0.16), (-0.9, 0.12, 0.13), (0.2, top + 0.14, 0.15)):
            c.arc(mx_, my_, mr, 0, 2 * math.pi); c.set_source_rgba(*_mezcla(osc, (0.35, 0.1, 0.5), 0.3), 0.75); c.fill()
    c.save(); c.translate(0, 0.5); c.scale(0.6, 0.42); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()   # panza más clara
    c.set_source_rgba(*_mezcla(base, (1, 0.97, 0.9), 0.55), 0.55); c.fill()
    c.push_group()                                                     # luz de borde arriba-izquierda
    c.set_source_rgba(*_mezcla(base, (1, 1, 1), 0.75), 0.0 if _PLG[0] else 0.75)
    for pt in P: _cr_traza(c, pt); c.fill()
    c.set_operator(cairo.OPERATOR_CLEAR); c.translate(0.07, 0.08)
    for pt in P: _cr_traza(c, pt); c.fill()
    c.pop_group_to_source(); c.paint()
    c.set_source(lgrad(-0.6, -0.9, 0.8, 1.0, [(0, (0, 0, 0, 0)), (0.6, (0, 0, 0, 0)), (1, (*linea, 0.35))])); c.paint()  # sombra abajo-derecha
    c.restore()
    # brillo de vidrio
    c.save(); c.translate(-0.48, top + 0.42 if forma != "gota" else -0.45); c.rotate(-0.6); c.scale(0.2, 0.1)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7); c.fill(); c.restore()
    c.arc(-0.24, (top + 0.3) if forma != "gota" else -0.68, 0.045, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    # cara
    ey = -0.06; ex = 0.36; r = 0.25 * (1.15 if cara == "sorpresa" else 1.0)
    if cara == "confundido":
        _cr_ojo(c, -ex, ey, r * 1.1, mira, parp, iris, "neutral", -1); _cr_ojo(c, ex, ey + 0.02, r * 0.82, mira, parp, iris, "neutral", 1)
    else:
        _cr_ojo(c, -ex, ey, r, mira, parp, iris, cara, -1); _cr_ojo(c, ex, ey, r, mira, parp, iris, cara, 1)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*iris, 1); c.set_line_width(0.075)
    cejas = {"enojo": (-0.06, 0.09), "concentrado": (-0.04, 0.06), "triste": (0.07, -0.08), "sorpresa": (-0.07, -0.07)}
    if cara in cejas:
        yo, yi = cejas[cara]; yb = ey - r - 0.12
        for sd in (-1, 1):
            c.move_to(sd * (ex + 0.2), yb + yo); c.line_to(sd * (ex - 0.16), yb + yi); c.stroke()
    elif cara == "confundido":
        c.move_to(-ex - 0.2, ey - r * 1.1 - 0.2); c.line_to(-ex + 0.16, ey - r * 1.1 - 0.3); c.stroke()
        c.move_to(ex - 0.16, ey - r - 0.08); c.line_to(ex + 0.2, ey - r - 0.08); c.stroke()
    my = 0.36
    if cara in ("feliz", "contento"):
        c.move_to(-0.22, my - 0.02); c.curve_to(-0.12, my + 0.2, 0.12, my + 0.2, 0.22, my - 0.02); c.close_path()
        c.set_source_rgba(0.28, 0.06, 0.12, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.set_line_width(0.05); c.stroke()
        c.save(); c.move_to(-0.22, my - 0.02); c.curve_to(-0.12, my + 0.2, 0.12, my + 0.2, 0.22, my - 0.02); c.clip()
        c.arc(0, my + 0.2, 0.12, 0, 2 * math.pi); c.set_source_rgba(1, 0.45, 0.5, 1); c.fill(); c.restore()
    elif cara == "sorpresa":
        c.save(); c.translate(0, my + 0.05); c.scale(0.1, 0.13); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.28, 0.06, 0.12, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.set_line_width(0.05); c.stroke()
    elif cara in ("enojo", "triste"):
        c.move_to(-0.16, my + 0.12); c.curve_to(-0.08, my - 0.02, 0.08, my - 0.02, 0.16, my + 0.12); c.stroke()
    elif cara == "confundido" or cara == "mareado":
        c.move_to(-0.18, my + 0.06)
        for i in range(1, 13): xx = -0.18 + 0.36 * i / 12; c.line_to(xx, my + 0.06 + 0.035 * math.sin(i * 1.6))
        c.stroke()
    elif cara == "concentrado":
        c.move_to(-0.1, my + 0.06); c.line_to(0.1, my + 0.06); c.stroke()
    else:
        c.move_to(-0.12, my + 0.06); c.curve_to(-0.05, my + 0.11, 0.05, my + 0.11, 0.12, my + 0.06); c.stroke()
    if cara in ("feliz", "contento", "sorpresa", "neutral"):   # mejillas
        for sd in (-1, 1):
            c.save(); c.translate(sd * 0.6, 0.22); c.scale(0.14, 0.08); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(1, 0.5, 0.62, 0.45); c.fill()
    if cara in ("concentrado", "triste"):                       # gotita
        dx, dy = (0.78, -0.55) if cara == "concentrado" else (-ex - 0.05, ey + r + 0.1 + 0.15 * ((t * 0.8) % 1))
        c.move_to(dx, dy - 0.14); c.curve_to(dx + 0.09, dy - 0.02, dx + 0.08, dy + 0.07, dx, dy + 0.07)
        c.curve_to(dx - 0.08, dy + 0.07, dx - 0.09, dy - 0.02, dx, dy - 0.14); c.close_path()
        c.set_source_rgba(0.6, 0.88, 1, 0.95); c.fill_preserve(); c.set_source_rgba(0.2, 0.4, 0.7, 1); c.set_line_width(0.03); c.stroke()
    if colmillos:
        for sd in (-1, 1):
            yb = my + (0.04 if cara in ("feliz", "contento") else 0.08)
            c.move_to(sd * 0.21, yb); c.line_to(sd * 0.09, yb + 0.02); c.line_to(sd * 0.15, yb + 0.2); c.close_path()
            c.set_source_rgba(*iris, 1); c.set_line_width(0.06); c.stroke_preserve(); c.set_source_rgba(1, 1, 0.96, 1); c.fill()
    if accesorio: _cr_accesorio(c, accesorio, top, lw, t)
    if brazos: _cr_brazos(c, gesto, g_in, base, luz, osc, linea, lw, t, t if lt is None else lt, camina, forma)
    if silueta:
        pat = c.pop_group(); rim = _mezcla(base, (1, 1, 1), 0.25)
        for i in range(12):
            an = i * math.pi / 6; c.save(); c.translate(0.05 * math.cos(an), 0.05 * math.sin(an)); c.set_source_rgba(*rim, a); c.mask(pat); c.restore()
        c.set_source_rgba(0.035, 0.02, 0.09, a); c.mask(pat)
        for sd in (-1, 1):                                      # dos ojos que brillan en lo oscuro
            h = 0.02 + 0.13 * (parp if parp > 0.5 else 0)
            c.move_to(sd * 0.56, -0.2 - h * 0.5); c.curve_to(sd * 0.4, -0.12 + h, sd * 0.28, -0.04 + h, sd * 0.16, -0.02)
            c.curve_to(sd * 0.28, -0.1, sd * 0.4, -0.16, sd * 0.56, -0.2 - h * 0.5); c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill()
    else: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()

# ---------- objetos listos con acabado (11 dic 2026, director de arte) ----------
# Objetos genéricos y originales con el mismo acabado que criatura(): contorno limpio del mismo tono, degradado con
# la luz de arriba a la izquierda, luz de borde, sombra interior abajo-derecha, brillo de vidrio, sombra en el suelo,
# entrada con k (p. ej. back(lt/0.4)) y un poco de vida (brillo que pasa, flotar, girar, parpadear).
# NINGUNO copia un objeto de marca: nada de logos, formas exactas de cartuchos/consolas reales ni monedas de un juego.
#   cartucho(F, x, y_suelo, tam=380, col="cielo", t, etiqueta=None, icono="estrella", k, a, flota=0.6)
#   consola(F, x, y_suelo, tam=620, col="violeta", t, mandos=2, k, a)          mandos 0-4, con cable a cada puerto
#   moneda(F, x, y_centro, r=120, t, giro=1.0, k, a, simbolo="estrella")        giro 0 = de frente; simbolo "estrella"/"1"/texto corto
#   cofre(F, x, y_suelo, tam=520, t, abre=0.0, k, a)                            abre 0→1: la tapa sube y sale luz dorada
#   trofeo(F, x, y_suelo, tam=420, col="oro", t, k, a, flota=0.0)
# tam = ancho aproximado en px. col = nombre de OBJETO_COLORES / CRIATURA_COLORES o una tupla hx("…").
# Regla de la guía: el objeto protagonista va GRANDE (tam 380-700), uno o dos por escena.
OBJETO_COLORES = dict(CRIATURA_COLORES, oro=hx("FFC23A"), plata=hx("B8C4E0"), rojo=hx("FF4D5E"), madera=hx("C8662A"),
                      gris=hx("8E9AB8"), negro=hx("3A3F5C"), blanco=hx("E9EEFA"))

def _ob_col(col, defecto="cielo"):
    if isinstance(col, str): col = OBJETO_COLORES.get(col, OBJETO_COLORES[defecto])
    return tuple(col[:3])

def _ob_tonos(base):
    luz = _mezcla(base, (1, 1, 1), 0.5); osc = tuple(v * 0.5 for v in base)
    linea = tuple(v * 0.28 for v in _mezcla(base, (0.25, 0.1, 0.35), 0.35))
    return luz, osc, linea

def _ob_sombra(c, x, y, rx, ry, a=1.0):
    if _SIN_SOMBRA[0]: return
    c.save(); c.translate(x, y); c.scale(max(1e-3, rx), max(1e-3, ry))
    c.set_source(rgrad(0, 0, 0, 1, [(0, (0.02, 0.0, 0.06, 0.55 * a)), (0.6, (0.02, 0.0, 0.06, 0.28 * a)), (1, (0.02, 0.0, 0.06, 0))]))
    c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()

def _pieza(c, traza, base, caja, lw=0.06, brillo=True, contorno=True, luz_borde=0.7):
    """rellena la forma 'traza' (función que arma el camino) con el acabado: contorno, degradado, luz y sombra de borde, brillo"""
    base = tuple(base[:3]); luz, osc, linea = _ob_tonos(base)
    x0, y0, x1, y1 = caja
    if _PLG[0]: return _facetas(c, traza, base)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    if contorno:
        c.new_path(); traza(c); c.set_source_rgba(*linea, 1); c.set_line_width(lw * 2); c.stroke()
    c.new_path(); traza(c)
    c.set_source(lgrad(x0, y0, x1, y1, [(0, (*luz, 1)), (0.45, (*base, 1)), (1, (*osc, 1))])); c.fill()
    c.save(); c.new_path(); traza(c); c.clip()
    for col, al, dx, dy in (((*_mezcla(base, (1, 1, 1), 0.75),), luz_borde, lw * 0.9, lw * 1.0), (linea, 0.45, -lw * 1.1, -lw * 1.2)):
        c.push_group(); c.set_source_rgba(*col, al); c.new_path(); traza(c); c.fill()
        c.set_operator(cairo.OPERATOR_CLEAR); c.translate(dx, dy); c.new_path(); traza(c); c.fill()
        c.pop_group_to_source(); c.paint()
    if brillo:
        w, h = x1 - x0, y1 - y0
        c.save(); c.translate(x0 + w * 0.24, y0 + h * 0.17); c.rotate(-0.55); c.scale(w * 0.13, h * 0.05)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.55); c.fill(); c.restore()
        c.arc(x0 + w * 0.41, y0 + h * 0.11, min(w, h) * 0.025, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.restore()
    c.new_path()

def _estrella_camino(c, x, y, r, rot=0.0, ri=0.45):
    for i in range(10):
        rr = r if i % 2 == 0 else r * ri
        an = -math.pi / 2 + rot + i * math.pi / 5
        (c.move_to if i == 0 else c.line_to)(x + rr * math.cos(an), y + rr * math.sin(an))
    c.close_path()

def _ob_brillo_pasa(c, caja, t, periodo=2.6, fase=0.0, al=0.42):
    """franja de luz diagonal que cruza la pieza de vez en cuando (hay que llamarla con el clip ya puesto)"""
    x0, y0, x1, y1 = caja; w = x1 - x0
    u = ((t + fase) % periodo) / 0.8
    if u >= 1: return
    xc = lerp(x0 - w * 0.6, x1 + w * 0.6, eio(u))
    c.save(); c.translate(xc, (y0 + y1) / 2); c.rotate(0.45)
    c.rectangle(-w * 0.09, -(y1 - y0) * 1.5, w * 0.18, (y1 - y0) * 3)
    c.set_source(lgrad(-w * 0.09, 0, w * 0.09, 0, [(0, (1, 1, 1, 0)), (0.5, (1, 1, 1, al)), (1, (1, 1, 1, 0))])); c.fill()
    c.restore()

def _ob_inicio(F, x, y, s, k, a, alto=0.0):
    sx, sy, rot = _entrada(k)   # entrada con rebote mientras k < 1 (14 dic); con k = 1, igual que antes
    c = F.c; c.save(); c.translate(x, y - alto); c.rotate(rot); c.scale(s * sx, s * sy); c.push_group(); return c

def _ob_fin(c, a):
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def cartucho(F, x, y, tam=380, col="cielo", t=0.0, etiqueta=None, icono="estrella", k=1.0, a=1.0, flota=0.6, col_etiqueta=None):
    """cartucho de juego genérico (sin forma ni logo de ninguna marca): ranuras arriba, etiqueta brillante, contactos dorados"""
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "cielo"); s = tam / 2
    lab = _ob_col(col_etiqueta, "oro") if col_etiqueta else _mezcla(base, (1, 1, 1), 0.2)
    bob = (0.5 + 0.5 * math.sin(t * 2.1)) * flota
    alto = bob * tam * 0.06
    _ob_sombra(F.c, x, y, s * 0.95 * k * (1 - 0.15 * bob), s * 0.16 * k * (1 - 0.15 * bob), a * (1 - 0.3 * bob))
    c = _ob_inicio(F, x, y, s, k, a, alto + tam * 0.03)
    luz, osc, linea = _ob_tonos(base)
    # contactos dorados (asoman por abajo, detrás del cuerpo)
    c.rectangle(-0.66, -0.2, 1.32, 0.2); c.set_source_rgba(*_ob_tonos(OBJETO_COLORES["oro"][:3])[2], 1); c.fill()
    for i in range(12):
        px = -0.6 + i * 0.109
        rrect(c, px, -0.18, 0.07, 0.17, 0.02); c.set_source(lgrad(0, -0.18, 0, 0, [(0, hx("FFE8A0")), (1, hx("D99A1E"))])); c.fill()
    def cuerpo(cc):
        r = 0.16
        cc.move_to(-1 + r, -2.35); cc.line_to(1 - r, -2.35); cc.arc(1 - r, -2.35 + r, r, -math.pi / 2, 0)
        cc.line_to(1, -0.42); cc.line_to(0.8, -0.16); cc.line_to(-0.8, -0.16); cc.line_to(-1, -0.42)
        cc.line_to(-1, -2.35 + r); cc.arc(-1 + r, -2.35 + r, r, math.pi, 1.5 * math.pi); cc.close_path()
    _pieza(c, cuerpo, base, (-1, -2.35, 1, -0.16), lw=0.06)
    # ranuras de agarre arriba
    for i in range(4):
        yy = -2.18 + i * 0.075
        c.set_source_rgba(*linea, 0.75); c.set_line_width(0.028); c.move_to(-0.62, yy); c.line_to(0.62, yy); c.stroke()
        c.set_source_rgba(*_mezcla(base, (1, 1, 1), 0.6), 0.6); c.set_line_width(0.018); c.move_to(-0.62, yy + 0.028); c.line_to(0.62, yy + 0.028); c.stroke()
    # etiqueta hundida con su propio brillo
    def eti(cc): rrect(cc, -0.78, -1.86, 1.56, 1.32, 0.12)
    c.new_path(); rrect(c, -0.81, -1.89, 1.62, 1.38, 0.14); c.set_source_rgba(*linea, 0.85); c.fill()
    lluz, losc, _ = _ob_tonos(lab)
    c.new_path(); eti(c); c.set_source(lgrad(-0.78, -1.86, 0.78, -0.54, [(0, (*lluz, 1)), (0.5, (*lab, 1)), (1, (*losc, 1))])); c.fill()
    c.save(); c.new_path(); eti(c); c.clip()
    c.set_source(rgrad(0, -1.2, 0.05, 0.9, [(0, (1, 1, 1, 0.35)), (1, (1, 1, 1, 0))])); c.paint()
    if icono == "estrella" and not etiqueta:
        c.new_path(); _estrella_camino(c, 0, -1.2, 0.46, rot=0.12 * math.sin(t * 1.7))
        c.set_source_rgba(0.1, 0.06, 0.16, 1); c.set_line_width(0.07); c.stroke_preserve()
        c.set_source(lgrad(-0.4, -1.6, 0.4, -0.8, [(0, hx("FFF3B0")), (1, hx("F0A818"))])); c.fill()
    elif icono == "rayo" and not etiqueta:
        c.new_path(); c.move_to(0.1, -1.72); c.line_to(-0.3, -1.12); c.line_to(-0.02, -1.12); c.line_to(-0.14, -0.68); c.line_to(0.32, -1.3)
        c.line_to(0.04, -1.3); c.close_path(); c.set_source_rgba(0.1, 0.06, 0.16, 1); c.set_line_width(0.07); c.stroke_preserve()
        c.set_source(lgrad(-0.3, -1.7, 0.3, -0.7, [(0, hx("FFF3B0")), (1, hx("F0A818"))])); c.fill()
    if etiqueta:
        font(c, 0.42); e = c.text_extents(etiqueta); sz = 0.42 * min(1.0, 1.3 / max(1e-3, e.x_advance))
        font(c, sz); e = c.text_extents(etiqueta)
        c.move_to(-e.x_advance / 2, -1.2 + sz * 0.36); c.text_path(etiqueta)
        c.set_source_rgba(0.1, 0.06, 0.16, 1); c.set_line_width(sz * 0.14); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    _ob_brillo_pasa(c, (-0.78, -1.86, 0.78, -0.54), t, fase=0.3)
    c.restore(); c.new_path()
    # flecha de "inserta aquí" en relieve abajo
    c.move_to(-0.12, -0.36); c.line_to(0.12, -0.36); c.line_to(0, -0.24); c.close_path(); c.set_source_rgba(*linea, 0.7); c.fill()
    _ob_fin(c, a)

def _mando(c, x, y, s, base, t, fase=0.0):
    """mando genérico (forma de frijol con cruz y dos botones)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    def cuerpo(cc):
        cc.move_to(-0.7, -0.35); cc.curve_to(-0.35, -0.5, 0.35, -0.5, 0.7, -0.35)
        cc.curve_to(1.05, -0.2, 1.1, 0.35, 0.82, 0.42); cc.curve_to(0.6, 0.48, 0.45, 0.2, 0.25, 0.18)
        cc.line_to(-0.25, 0.18); cc.curve_to(-0.45, 0.2, -0.6, 0.48, -0.82, 0.42); cc.curve_to(-1.1, 0.35, -1.05, -0.2, -0.7, -0.35); cc.close_path()
    _pieza(c, cuerpo, base, (-1.05, -0.5, 1.05, 0.45), lw=0.07, brillo=False)
    c.set_source_rgba(0.12, 0.1, 0.2, 1)
    c.rectangle(-0.62, -0.13, 0.32, 0.1); c.fill(); c.rectangle(-0.51, -0.24, 0.1, 0.32); c.fill()
    pres = 0.5 + 0.5 * math.sin(t * 6 + fase)
    for (bx, by, bc) in ((0.42, -0.04, hx("FF4D5E")), (0.62, -0.18, hx("3BE38A"))):
        c.arc(bx, by + 0.015 * pres, 0.085, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.06, 0.16, 1); c.set_line_width(0.04); c.stroke_preserve()
        c.set_source(rgrad(bx - 0.03, by - 0.03, 0, 0.1, [(0, (*_mezcla(bc, (1, 1, 1), 0.5), 1)), (1, (*bc[:3], 1))])); c.fill()
    c.restore(); c.new_path()

def consola(F, x, y, tam=620, col="violeta", t=0.0, mandos=2, k=1.0, a=1.0):
    """consola genérica en 2.5D (cara de arriba más clara), ranura, luz de encendido, rejillas y mandos con cable"""
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "violeta"); s = tam / 2; mandos = max(0, min(4, int(mandos)))
    _ob_sombra(F.c, x, y, s * 1.05 * k, s * 0.17 * k, a)
    c = _ob_inicio(F, x, y, s, k, a)
    luz, osc, linea = _ob_tonos(base)
    def frente(cc): rrect(cc, -1, -0.78, 2, 0.78, 0.1)
    def tapa(cc):
        cc.move_to(-1, -0.74); cc.line_to(1, -0.74); cc.line_to(0.86, -1.08); cc.line_to(-0.86, -1.08); cc.close_path()
    _pieza(c, tapa, _mezcla(base, (1, 1, 1), 0.28), (-1, -1.08, 1, -0.74), lw=0.05, brillo=False)
    _pieza(c, frente, base, (-1, -0.78, 1, 0), lw=0.05, brillo=False)
    # ranura en la tapa
    c.new_path(); c.move_to(-0.42, -0.86); c.line_to(0.42, -0.86); c.line_to(0.36, -0.97); c.line_to(-0.36, -0.97); c.close_path()
    c.set_source_rgba(0.04, 0.03, 0.08, 1); c.fill()
    c.set_source_rgba(*_mezcla(base, (1, 1, 1), 0.7), 0.8); c.set_line_width(0.02); c.move_to(-0.42, -0.855); c.line_to(0.42, -0.855); c.stroke()
    # franja oscura del frente con puertos
    rrect(c, -0.9, -0.36, 1.8, 0.24, 0.06); c.set_source_rgba(*linea, 0.55); c.fill()
    puertos = [(-0.66 + i * 0.44) for i in range(4)][:max(mandos, 2) if mandos else 2]
    if mandos: puertos = [lerp(-0.6, 0.6, i / max(1, mandos - 1)) if mandos > 1 else 0 for i in range(mandos)]
    for px in puertos:
        rrect(c, px - 0.09, -0.3, 0.18, 0.12, 0.03); c.set_source_rgba(0.04, 0.03, 0.08, 1); c.fill()
    # botones y luz de encendido
    for i, bx in enumerate((-0.82, -0.62)):
        rrect(c, bx, -0.62, 0.15, 0.1, 0.04); c.set_source(lgrad(0, -0.62, 0, -0.52, [(0, (*luz, 1)), (1, (*osc, 1))])); c.fill_preserve()
        c.set_source_rgba(*linea, 1); c.set_line_width(0.02); c.stroke()
    led = 0.6 + 0.4 * math.sin(t * 3.2)
    c.arc(-0.34, -0.57, 0.04, 0, 2 * math.pi); c.set_source_rgba(1, 0.25 + 0.3 * led, 0.3, 1); c.fill()
    # rejillas de ventilación
    for i in range(5):
        xx = 0.45 + i * 0.09
        rrect(c, xx, -0.66, 0.045, 0.2, 0.02); c.set_source_rgba(*linea, 0.8); c.fill()
    # brillo largo en el borde de la tapa
    c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(0.025); c.move_to(-0.8, -1.05); c.line_to(0.2, -1.05); c.stroke()
    # mandos con cable
    for i, px in enumerate(puertos[:mandos]):
        mx = lerp(-1.05, 1.05, i / max(1, mandos - 1)) if mandos > 1 else 0.85
        my = 0.3 + 0.05 * (i % 2)
        c.set_source_rgba(0.06, 0.05, 0.12, 1); c.set_line_width(0.035); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(px, -0.2); c.curve_to(px, 0.1, mx, -0.1, mx, my - 0.15); c.stroke()
        _ob_sombra(c, mx, my + 0.16, 0.36, 0.06, 0.8)
        _mando(c, mx, my, 0.34, _mezcla(base, (0.55, 0.6, 0.75), 0.45), t, fase=i * 1.7)
    _ob_fin(c, a)
    if mandos:   # resplandor de la luz de encendido
        F.g.set_source_rgba(1, 0.3, 0.35, 0.5 * led * a); F.g.arc(x - 0.34 * s * k, y - 0.57 * s * k, 0.09 * s * k, 0, 2 * math.pi); F.g.fill()

def moneda(F, x, y, r=120, t=0.0, giro=1.0, k=1.0, a=1.0, simbolo="estrella", col="oro"):
    """moneda genérica que gira (se ve el canto), con aro y símbolo en relieve"""
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "oro"); luz, osc, linea = _ob_tonos(base)
    ang = t * 3.4 * giro
    sx = math.cos(ang) if giro else 1.0
    ax = max(0.1, abs(sx))
    c = F.c; c.save(); c.translate(x, y); c.scale(r * k, r * k); c.push_group()
    # canto (grosor) hacia el lado contrario de la cara
    if giro:
        ed = 0.16 * math.sin(ang)
        c.save(); c.translate(ed, 0); c.scale(ax, 1); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*osc, 1); c.fill()
        c.rectangle(min(0, ed), -1, abs(ed), 2); c.set_source_rgba(*osc, 1); c.fill()
    def cara(cc): cc.save(); cc.scale(ax, 1); cc.arc(0, 0, 1, 0, 2 * math.pi); cc.restore()
    _pieza(c, cara, base, (-ax, -1, ax, 1), lw=0.07)
    c.save(); c.scale(ax, 1)
    c.arc(0, 0, 0.74, 0, 2 * math.pi); c.set_source_rgba(*linea, 0.55); c.set_line_width(0.06); c.stroke()
    c.arc(0.02, 0.025, 0.74, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(0.03); c.stroke()
    if simbolo == "estrella":
        _estrella_camino(c, -0.03, -0.035, 0.48); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
        _estrella_camino(c, 0, 0, 0.48); c.set_source(lgrad(-0.4, -0.5, 0.4, 0.5, [(0, (*osc, 1)), (1, (*tuple(v * 0.75 for v in base), 1))])); c.fill()
    elif simbolo:
        font(c, 0.9); e = c.text_extents(simbolo); sz = 0.9 * min(1, 1.0 / max(1e-3, e.x_advance)); font(c, sz); e = c.text_extents(simbolo)
        for dx, col_ in ((-0.03, (1, 1, 1, 0.6)), (0, (*osc, 1))):
            c.move_to(-e.x_advance / 2 + dx, sz * 0.36 + dx); c.text_path(simbolo); c.set_source_rgba(*col_); c.fill()
    c.save(); c.arc(0, 0, 1, 0, 2 * math.pi); c.clip(); _ob_brillo_pasa(c, (-1, -1, 1, 1), t, periodo=1.9, al=0.5); c.restore()
    c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    if giro and abs(sx) > 0.96:   # destello cuando queda de frente
        g = F.g; g.set_source_rgba(*base, 0.55 * a); g.arc(x, y, r * k * 1.05, 0, 2 * math.pi); g.fill()

def cofre(F, x, y, tam=520, t=0.0, abre=0.0, k=1.0, a=1.0, col="madera"):
    """cofre genérico de madera con herrajes dorados; abre 0→1 levanta la tapa y deja salir luz y monedas"""
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "madera"); oro = OBJETO_COLORES["oro"][:3]; s = tam / 2
    abre = max(0.0, min(1.0, abre))
    _ob_sombra(F.c, x, y, s * 1.05 * k, s * 0.17 * k, a)
    if abre > 0:
        g = F.g; g.save(); g.translate(x, y - 0.95 * s * k)
        for i in range(9):
            an = -math.pi / 2 + (i - 4) * 0.2 + 0.04 * math.sin(t * 2 + i)
            g.move_to(0, 0); g.line_to(math.cos(an - 0.05) * s * 1.5, math.sin(an - 0.05) * s * 1.5); g.line_to(math.cos(an + 0.05) * s * 1.5, math.sin(an + 0.05) * s * 1.5)
            g.close_path(); g.set_source_rgba(1, 0.82, 0.35, 0.35 * abre * a); g.fill()
        g.restore()
    c = _ob_inicio(F, x, y, s, k, a)
    luz, osc, linea = _ob_tonos(base)
    # boca abierta: interior oscuro con brillo dorado y monedas
    if abre > 0:
        c.new_path(); rrect(c, -0.92, -1.12, 1.84, 0.3, 0.06); c.set_source_rgba(0.08, 0.03, 0.02, 1); c.fill()
        c.set_source(rgrad(0, -0.9, 0.05, 0.9, [(0, (1, 0.9, 0.5, 0.95 * abre)), (1, (1, 0.7, 0.2, 0))])); c.rectangle(-0.92, -1.12, 1.84, 0.3); c.fill()
        for i in range(7):
            cx_ = -0.66 + i * 0.22; cy_ = -0.9 - 0.06 * math.sin(i * 1.7)
            c.save(); c.translate(cx_, cy_); c.scale(0.13, 0.08); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*linea, 1); c.set_line_width(0.02); c.stroke_preserve(); c.set_source_rgba(*_mezcla(oro, (1, 1, 1), 0.35), 1); c.fill()
    def caja(cc): rrect(cc, -1, -0.95, 2, 0.95, 0.07)
    _pieza(c, caja, base, (-1, -0.95, 1, 0), lw=0.055, brillo=False)
    # vetas de la madera
    for yy in (-0.68, -0.4, -0.15):
        c.set_source_rgba(*linea, 0.35); c.set_line_width(0.02); c.move_to(-0.95, yy); c.curve_to(-0.3, yy - 0.03, 0.3, yy + 0.03, 0.95, yy); c.stroke()
    for bx in (-0.66, 0.66):   # flejes dorados
        b = bx
        _pieza(c, lambda cc, b=b: cc.rectangle(b - 0.09, -0.95, 0.18, 0.95), oro, (b - 0.09, -0.95, b + 0.09, 0), lw=0.035, brillo=False)
        for ry in (-0.8, -0.15):
            c.arc(b, ry, 0.03, 0, 2 * math.pi); c.set_source_rgba(*_ob_tonos(oro)[2], 1); c.fill()
    # tapa (arco); al abrir sube y se aplana (se ve de canto)
    c.save()
    c.translate(0, -0.95 - abre * 0.42); c.scale(1, 1 - 0.6 * abre)
    def tapa(cc):
        cc.move_to(-1, 0); cc.line_to(-1, -0.32); cc.curve_to(-1, -0.72, 1, -0.72, 1, -0.32); cc.line_to(1, 0); cc.close_path()
    _pieza(c, tapa, _mezcla(base, (1, 1, 1), 0.08), (-1, -0.62, 1, 0), lw=0.055)
    for bx in (-0.66, 0.66):
        b = bx
        def fleje(cc, b=b):
            cc.move_to(b - 0.09, 0); cc.line_to(b - 0.09, -0.5 + abs(b) * 0.2); cc.line_to(b + 0.09, -0.52 + abs(b) * 0.2); cc.line_to(b + 0.09, 0); cc.close_path()
        _pieza(c, fleje, oro, (b - 0.09, -0.55, b + 0.09, 0), lw=0.035, brillo=False)
    c.restore()
    # cerradura
    if abre < 0.5:
        def cerr(cc): rrect(cc, -0.17, -1.08, 0.34, 0.36, 0.06)
        _pieza(c, cerr, oro, (-0.17, -1.08, 0.17, -0.72), lw=0.035, brillo=False)
        c.arc(0, -0.93, 0.045, 0, 2 * math.pi); c.set_source_rgba(0.08, 0.04, 0.02, 1); c.fill()
        c.move_to(-0.025, -0.92); c.line_to(0.025, -0.92); c.line_to(0.04, -0.8); c.line_to(-0.04, -0.8); c.close_path(); c.fill()
    _ob_fin(c, a)

def trofeo(F, x, y, tam=420, col="oro", t=0.0, k=1.0, a=1.0, flota=0.0):
    """trofeo genérico: copa con asas, estrella en relieve, base de dos pisos y destellos"""
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "oro"); s = tam / 2
    bob = (0.5 + 0.5 * math.sin(t * 2.0)) * flota; alto = bob * tam * 0.05
    _ob_sombra(F.c, x, y, s * 0.8 * k, s * 0.14 * k, a)
    c = _ob_inicio(F, x, y, s, k, a, alto)
    luz, osc, linea = _ob_tonos(base)
    # asas (detrás de la copa)
    for sd in (-1, 1):
        c.new_path(); c.save(); c.translate(sd * 0.72, -2.15); c.scale(0.38, 0.42); c.arc(0, 0, 1, -math.pi / 2, math.pi / 2) if sd > 0 else c.arc_negative(0, 0, 1, -math.pi / 2, math.pi / 2); c.restore()
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(*linea, 1); c.set_line_width(0.26); c.stroke_preserve()
        c.set_source_rgba(*base, 1); c.set_line_width(0.14); c.stroke_preserve()
        c.set_source_rgba(*_mezcla(base, (1, 1, 1), 0.55), 0.8); c.set_line_width(0.04); c.stroke()
    def copa(cc):
        cc.move_to(-0.82, -2.75); cc.line_to(0.82, -2.75); cc.curve_to(0.82, -1.95, 0.5, -1.55, 0.14, -1.45)
        cc.line_to(0.14, -1.0); cc.line_to(-0.14, -1.0); cc.line_to(-0.14, -1.45); cc.curve_to(-0.5, -1.55, -0.82, -1.95, -0.82, -2.75); cc.close_path()
    _pieza(c, copa, base, (-0.82, -2.75, 0.82, -1.0), lw=0.06)
    c.save(); c.translate(0, -2.75); c.scale(0.82, 0.12); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*osc, 1); c.fill_preserve(); c.set_source_rgba(*linea, 1); c.set_line_width(0.04); c.stroke()
    _estrella_camino(c, 0.025, -2.13, 0.3); c.set_source_rgba(*linea, 0.55); c.fill()
    _estrella_camino(c, 0, -2.16, 0.3); c.set_source(lgrad(-0.3, -2.45, 0.3, -1.9, [(0, (*_mezcla(base, (1, 1, 1), 0.7), 1)), (1, (*base, 1))])); c.fill()
    c.save(); c.new_path(); copa(c); c.clip(); _ob_brillo_pasa(c, (-0.82, -2.75, 0.82, -1.0), t, periodo=2.4, al=0.5); c.restore()
    c.new_path()
    _pieza(c, lambda cc: rrect(cc, -0.45, -1.05, 0.9, 0.22, 0.05), base, (-0.45, -1.05, 0.45, -0.83), lw=0.045, brillo=False)
    oscuro = (0.2, 0.12, 0.28)
    _pieza(c, lambda cc: rrect(cc, -0.72, -0.85, 1.44, 0.85, 0.08), oscuro, (-0.72, -0.85, 0.72, 0), lw=0.05, brillo=False)
    rrect(c, -0.42, -0.58, 0.84, 0.3, 0.04); c.set_source(lgrad(0, -0.58, 0, -0.28, [(0, (*luz, 1)), (1, (*osc, 1))])); c.fill()
    _ob_fin(c, a)
    destellos(F, x, y - 2.0 * s * k - alto, t, n=6, rad=s * 1.25 * k, k=0.8 * a * k, col=(*_mezcla(base, (1, 1, 1), 0.5), 1))

# ---------- animales originales bien dibujados (12 dic 2026, director de arte) ----------
# Pedido de Dany (12 dic): "las criaturas no ayudan a reconocer el tema" (una gota verde con cola para una ballena).
# Cuando el tema habla de un animal (ballena, pez, tortuga…), dibuja el ANIMAL REAL en estilo caricatura del canal,
# nunca el diseño de un personaje de juego ni algo que se le parezca:
#   animal(F, x, y_suelo, tipo="ballena", tam=760, col=None, cara="feliz", t=t, k=1, a=1, mira=None, nada=1.0,
#          chorro=0.0, voltea=False, pixel=0)
# pixel=10-16: versión en píxeles para juegos RETRO (paleta corta, borde de 1 píxel, sin suavizado). Para juegos
# nuevos, déjalo en 0 y usa colores del mundo del juego (col=…) para que se sienta de ese juego, sin copiar personajes.
# tipo: "ballena", "pez", "tortuga" (de perfil); "pajaro", "gato", "perro", "rana" (de frente, sentados). tam = largo en px (mejor 600-900 la ballena, 380-560 pez y tortuga).
# cara: "feliz", "contento", "neutral", "sorpresa", "enojo", "triste", "confundido", "concentrado", "mareado".
# nada 0…1: flota y se mece (cola/aletas se mueven); chorro 0…1: chorrito de agua de la ballena;
# voltea=True: mira a la derecha (por defecto mira a la izquierda). (x, y_suelo): punto del suelo bajo el animal.
# Mismo acabado que criatura() y los objetos: contorno del mismo tono, degradado con luz arriba-izquierda, panza clara,
# luz de borde, brillo, sombra en el suelo, ojo grande con reflejos que parpadea y mira.
ANIMAL_COLORES = {"ballena": hx("3F7BF0"), "pez": hx("FF8A3D"), "tortuga": hx("3FCF7A"),
                  "serpiente": hx("5CC44A"), "dragon": hx("2FB8A0"), "abeja": hx("FFC23A")}

def _an_ceja_boca(c, ex, ey, r, cara, iris, mx, my, mw, lado=-1):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*iris, 1); c.set_line_width(r * 0.32)
    ce = {"enojo": (0.25, -0.25), "concentrado": (0.2, -0.15), "triste": (-0.25, 0.25), "sorpresa": (-0.2, -0.2),
          "confundido": (-0.35, -0.1)}
    if cara in ce:
        a0, a1 = ce[cara]; yb = ey - r * 1.55
        c.move_to(ex + lado * r * 0.9, yb + a0 * r); c.line_to(ex - lado * r * 0.8, yb + a1 * r); c.stroke()
    c.set_line_width(r * 0.26)
    if cara in ("feliz", "contento"):
        c.move_to(mx, my); c.curve_to(mx - lado * mw * 0.35, my + mw * 0.45, mx - lado * mw * 0.8, my + mw * 0.45, mx - lado * mw, my + mw * 0.05)
        c.stroke()
    elif cara == "sorpresa":
        c.save(); c.translate(mx - lado * mw * 0.45, my + mw * 0.15); c.scale(mw * 0.2, mw * 0.26); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgba(0.28, 0.06, 0.12, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.stroke()
    elif cara in ("triste", "enojo"):
        c.move_to(mx, my + mw * 0.25); c.curve_to(mx - lado * mw * 0.35, my - mw * 0.05, mx - lado * mw * 0.7, my - mw * 0.05, mx - lado * mw, my + mw * 0.25); c.stroke()
    elif cara in ("confundido", "mareado"):
        c.move_to(mx, my + mw * 0.1)
        for i in range(1, 11): c.line_to(mx - lado * mw * i / 10, my + mw * 0.1 + mw * 0.08 * math.sin(i * 1.7))
        c.stroke()
    else:
        c.move_to(mx, my); c.curve_to(mx - lado * mw * 0.4, my + mw * 0.15, mx - lado * mw * 0.7, my + mw * 0.15, mx - lado * mw, my); c.stroke()

def animal(F, x, y, tipo="ballena", tam=760, col=None, cara="feliz", t=0.0, k=1.0, a=1.0, mira=None, nada=1.0,
           chorro=0.0, voltea=False, semilla=0, pixel=0, camina=0.0):
    if k <= 0.01 or a <= 0.01: return
    if camina and not _PATAS[0]:                             # patas que caminan y cuerpo que se mece (17 dic)
        _PATAS[0], _PATAS[1] = camina, t
        try: return animal(F, x, y - 0.035 * tam * camina * abs(math.sin(t * 10)), tipo, tam, col, cara, t, k, a, mira, nada, chorro, voltea, semilla, pixel)
        finally: _PATAS[0] = 0.0
    if RETRO["on"] and _NITIDO[0] is not None and RETRO.get("sprite", True) and not _SPRITE[0]:    # escena RETRO: sprite de juego (15 dic)
        return _sprite(F, lambda f, tq, lq, kq: animal(f, x, y, tipo, tam, col, cara, tq, kq, 1.0, mira, nada, chorro, voltea, semilla, 0),
                       x, y, ("an", tipo, str(col)), t, None, k, a, sombra=(tam * 0.42, tam * 0.045), extra=_an_extra(tipo, col))
    base = _ob_col(col if col is not None else ANIMAL_COLORES.get(tipo, ANIMAL_COLORES["ballena"]))
    luz, osc, linea = _ob_tonos(base)
    iris = (0.09, 0.07, 0.16)
    panza = _mezcla(base, (1, 0.97, 0.88), 0.72)
    fase = semilla * 1.3
    tb = (t + fase) % 3.6; parp = 1.0 - (1 - abs(tb - 0.07) / 0.07) if tb < 0.14 else 1.0
    if mira is None: mira = -0.5 + 0.3 * math.sin(t * 0.7 + fase)
    s = tam / {"ballena": 2.55, "pez": 2.1, "tortuga": 2.3, "lagartija": 2.4, "murcielago": 2.7, "erizo": 2.1, "zorro": 2.1}.get(tipo, 2.0)   # tam = largo total (de frente: ancho)
    x = x + ({"ballena": -0.24, "pez": -0.08, "tortuga": 0.08}.get(tipo, 0) * s * k) * (-1 if voltea else 1)
    flot = nada * (0.05 * math.sin(t * 1.9 + fase))
    alto_c = {"ballena": 0.62, "pez": 0.75, "tortuga": 0.56}.get(tipo, 1.0)
    if tipo in _AN_NUEVOS and tipo != "murcielago": flot = 0.0
    if tipo in ("pajaro", "gato", "perro", "rana", "serpiente", "dragon", "abeja"): flot = 0.0 if tipo not in ("pajaro", "abeja", "dragon") else flot
    c = F.c
    # sombra en el suelo (se achica cuando sube)
    if not _SPRITE[0]: c.save(); _ob_sombra(c, x, y, s * 0.85 * k * (1 - flot), s * 0.09 * k, a * 0.9); c.restore()
    if pixel and pixel >= 2:                                 # estilo píxel (juegos retro): se dibuja chico y se agranda
        n = int(pixel); m0 = c.get_matrix()
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // n + 2, H // n + 2); cc = cairo.Context(surf)
        cc.scale(1 / n, 1 / n); cc.transform(m0)
        cc.translate(x, y - s * (alto_c + flot) * k); cc.scale(s * k, s * k)
        if voltea: cc.scale(-1, 1)
        _px_antes = _PIXEL[0]; _PIXEL[0] = True
        try: _an_dibuja(cc, tipo, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, chorro, fase)
        finally: _PIXEL[0] = _px_antes
        surf.flush(); d = np.ndarray((surf.get_height(), surf.get_stride() // 4, 4), np.uint8, surf.get_data())
        al = d[:, :, 3].astype(np.float32); op = al >= 110
        rgb = d[:, :, :3].astype(np.float32) * 255 / np.maximum(al, 1)[:, :, None]
        pal = [linea, osc, base, luz, panza, _mezcla(base, panza, 0.5), (1, 1, 1), iris] + ([(0.72, 0.92, 1)] if chorro > 0.01 else [])
        if tipo == "tortuga": cap = _mezcla(_ob_col("naranja"), (0.55, 0.3, 0.1), 0.35); pal += [cap, _ob_tonos(cap)[0], _ob_tonos(cap)[2], _mezcla(base, (1, 1, 0.6), 0.25)]
        if tipo == "pajaro": pal += [_ob_col("naranja"), _mezcla(base, (0.6, 0.3, 0), 0.25)]
        if tipo in ("gato", "perro"): pal += [_ob_col("negro")]
        if tipo == "serpiente": pal += [(0.9, 0.15, 0.3)]
        if tipo == "dragon": pal += [hx("FFF0C8")[:3], _mezcla(base, (0.35, 0.1, 0.5), 0.35), _mezcla(base, (1, 0.6, 0.3), 0.45)]
        if tipo == "abeja": pal += [hx("2E2440")[:3], (0.85, 0.95, 1)]
        pal += [hx(v) for v in _AN_PALETA.get(tipo, ())]
        pal = np.array([[v * 255 for v in col_[:3]] for col_ in pal], np.float32)   # paleta corta de colores del animal (RGB)
        bgr = rgb[:, :, ::-1]
        idx = ((bgr[:, :, None, :] - pal[None, None, :, :]) ** 2).sum(-1).argmin(-1)
        rgb = pal[idx][:, :, ::-1]                             # cada píxel toma el color más cercano de la paleta
        borde = (~op) & (np.roll(op, 1, 0) | np.roll(op, -1, 0) | np.roll(op, 1, 1) | np.roll(op, -1, 1))
        out = np.zeros_like(d)
        out[op, :3] = np.clip(rgb[op], 0, 255).astype(np.uint8); out[op, 3] = 255
        out[borde, 0], out[borde, 1], out[borde, 2], out[borde, 3] = int(linea[2] * 200), int(linea[1] * 200), int(linea[0] * 200), 255
        d[:] = out; surf.mark_dirty()
        c.save(); c.identity_matrix(); c.scale(n, n); c.set_source_surface(surf, 0, 0)
        c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint_with_alpha(a); c.restore()
        return
    c.save(); c.translate(x, y - s * (alto_c + flot) * k); c.scale(s * k, s * k)
    if voltea: c.scale(-1, 1)
    c.push_group()
    _an_dibuja(c, tipo, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, chorro, fase)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def _an_dibuja(c, tipo, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, chorro, fase):
    if tipo in _AN_NUEVOS: _AN_NUEVOS[tipo](c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    elif tipo == "pez": _an_pez(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    elif tipo == "pajaro": _an_pajaro(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    elif tipo in ("gato", "perro"): _an_gato_perro(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase, tipo == "perro")
    elif tipo == "serpiente": _an_serpiente(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    elif tipo == "dragon": _an_dragon(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    elif tipo == "abeja": _an_abeja(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    elif tipo == "rana": _an_rana(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    elif tipo == "tortuga": _an_tortuga(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase)
    else: _an_ballena(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, chorro, fase)

def _an_ballena(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, chorro, fase):
    sw = nada * math.sin(t * 2.4 + fase)                       # vaivén de la cola
    def cuerpo(c):
        c.move_to(-1.0, 0.02)
        c.curve_to(-1.02, -0.38, -0.62, -0.56, -0.18, -0.55)
        c.curve_to(0.25, -0.54, 0.6, -0.36, 0.86, -0.16 - 0.03 * sw)
        c.curve_to(0.95, -0.1 - 0.04 * sw, 1.02, -0.07 - 0.05 * sw, 1.08, -0.04 - 0.06 * sw)
        c.curve_to(1.0, -0.02 - 0.05 * sw, 0.95, 0.0, 0.9, 0.03)
        c.curve_to(0.8, 0.08, 0.6, 0.28, 0.2, 0.37)
        c.curve_to(-0.2, 0.45, -0.7, 0.42, -0.9, 0.3)
        c.curve_to(-0.98, 0.22, -1.0, 0.14, -1.0, 0.02); c.close_path()
    def cola(c):
        c.save(); c.translate(1.0, -0.05 - 0.06 * sw); c.rotate(-0.25 + 0.22 * sw)
        c.move_to(-0.16, 0.0)
        c.curve_to(0.08, -0.1, 0.16, -0.3, 0.14, -0.46)
        c.curve_to(0.3, -0.42, 0.42, -0.3, 0.44, -0.18)
        c.curve_to(0.34, -0.12, 0.26, -0.04, 0.22, 0.02)
        c.curve_to(0.3, 0.06, 0.42, 0.16, 0.46, 0.3)
        c.curve_to(0.3, 0.32, 0.12, 0.22, 0.05, 0.1)
        c.curve_to(0.0, 0.1, -0.08, 0.08, -0.16, 0.06); c.close_path(); c.restore()
    def aleta_lejos(c):
        c.move_to(-0.2, 0.3); c.curve_to(-0.1, 0.5, 0.05, 0.6, 0.12, 0.58); c.curve_to(0.06, 0.45, 0.0, 0.36, -0.04, 0.3); c.close_path()
    def dorsal(c):
        c.move_to(0.42, -0.42); c.curve_to(0.5, -0.54, 0.56, -0.58, 0.62, -0.58); c.curve_to(0.6, -0.48, 0.6, -0.4, 0.64, -0.33); c.close_path()
    ang = 0.25 * math.sin(t * 2.4 + fase + 0.8) * nada
    def aleta(c):
        c.save(); c.translate(-0.38, 0.26); c.rotate(0.15 + ang)
        c.move_to(-0.08, -0.04); c.curve_to(-0.06, 0.1, 0.08, 0.26, 0.3, 0.34)
        c.curve_to(0.4, 0.37, 0.45, 0.3, 0.4, 0.24)
        c.curve_to(0.3, 0.12, 0.2, 0.0, 0.12, -0.07); c.close_path(); c.restore()
    caja = (-1.0, -0.56, 1.04, 0.45)
    # piezas de atrás (más oscuras)
    _pieza(c, aleta_lejos, _mezcla(base, (0, 0, 0.05), 0.35), (-0.2, 0.3, 0.12, 0.6), lw=0.03, brillo=False)
    _pieza(c, dorsal, base, (0.42, -0.58, 0.64, -0.33), lw=0.03, brillo=False)
    _pieza(c, cola, base, (0.95, -0.5, 1.5, 0.35), lw=0.035, brillo=False)
    _pieza(c, cuerpo, base, caja, lw=0.035, brillo=False)
    # panza clara con surcos, recortada al cuerpo
    c.save(); c.new_path(); cuerpo(c); c.clip()
    c.move_to(-1.05, 0.08); c.curve_to(-0.7, 0.2, -0.2, 0.22, 0.3, 0.16); c.curve_to(0.6, 0.12, 0.8, 0.02, 0.95, -0.04)
    c.line_to(1.1, 0.6); c.line_to(-1.1, 0.6); c.close_path()
    c.set_source(lgrad(0, 0.08, 0, 0.45, [(0, (*panza, 1)), (1, (*_mezcla(panza, base, 0.35), 1))])); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(0.022)
    for i in range(5):
        yy = 0.17 + i * 0.05
        c.move_to(-0.9 + i * 0.03, yy); c.curve_to(-0.6, yy + 0.04, -0.2, yy + 0.04, 0.15 - i * 0.04, yy - 0.01)
        c.set_source_rgba(*_mezcla(panza, base, 0.55), 1); c.stroke()
    # manchitas claras en el lomo
    for (px, py, pr) in ((0.05, -0.42, 0.035), (0.18, -0.36, 0.025), (-0.05, -0.33, 0.02), (0.3, -0.3, 0.03), (0.42, -0.22, 0.02)):
        c.arc(px, py, pr, 0, 6.3); c.set_source_rgba(*luz, 0.55); c.fill()
    c.restore()
    # brillo grande del lomo
    c.save(); c.translate(-0.45, -0.38); c.rotate(-0.25); c.scale(0.32, 0.06); c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    c.arc(-0.1, -0.47, 0.022, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    # aleta pectoral (delante)
    _pieza(c, aleta, _mezcla(base, (0, 0, 0.1), 0.15), (-0.45, 0.2, 0.1, 0.7), lw=0.03, brillo=False)
    # ojo, ceja, boca, mejilla
    ex, ey, r = -0.62, -0.1, 0.11
    _cr_ojo(c, ex, ey, r, mira, parp, iris, cara, -1)
    _an_ceja_boca(c, ex, ey, r, cara, iris, -0.98, 0.1, 0.42 if cara in ("feliz", "contento") else 0.3)
    if cara in ("feliz", "contento", "sorpresa", "neutral"):
        c.save(); c.translate(-0.5, 0.1); c.scale(0.1, 0.05); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgba(1, 0.45, 0.6, 0.45); c.fill()
    # orificio y chorrito
    c.save(); c.translate(-0.3, -0.545); c.scale(0.05, 0.015); c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source_rgba(*linea, 0.9); c.fill()
    if chorro > 0.01:
        for i in range(9):
            u = (t * 1.3 + i / 9) % 1; lado = (i % 3 - 1)
            px = -0.3 + lado * 0.22 * u * chorro; py = -0.57 - 0.55 * math.sin(u * math.pi * 0.95) * chorro
            rr = 0.045 * (1 - 0.55 * u) * (0.6 + 0.4 * chorro)
            c.arc(px, py, rr, 0, 6.3); c.set_source_rgba(0.72, 0.92, 1, 0.9 * (1 - u * 0.6)); c.fill()
            c.arc(px - rr * 0.3, py - rr * 0.3, rr * 0.35, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9 * (1 - u)); c.fill()

def _an_pez(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    sw = nada * math.sin(t * 4.0 + fase)
    def cuerpo(c):
        c.move_to(-0.95, 0.0)
        c.curve_to(-0.9, -0.42, -0.3, -0.62, 0.2, -0.5)
        c.curve_to(0.5, -0.4, 0.66, -0.2, 0.72, 0.0)
        c.curve_to(0.66, 0.2, 0.5, 0.4, 0.2, 0.48)
        c.curve_to(-0.3, 0.6, -0.9, 0.42, -0.95, 0.0); c.close_path()
    def cola(c):
        c.save(); c.translate(0.66, 0); c.rotate(0.2 * sw)
        c.move_to(0, 0); c.curve_to(0.15, -0.15, 0.3, -0.42, 0.42, -0.5); c.curve_to(0.36, -0.2, 0.36, 0.2, 0.42, 0.5)
        c.curve_to(0.3, 0.42, 0.15, 0.15, 0, 0); c.close_path(); c.restore()
    def dorsal(c):
        c.move_to(-0.35, -0.52); c.curve_to(-0.2, -0.85, 0.15, -0.8, 0.35, -0.42); c.close_path()
    def ventral(c):
        c.move_to(0.0, 0.5); c.curve_to(0.08, 0.72, 0.25, 0.7, 0.32, 0.4); c.close_path()
    def lateral(c):
        c.save(); c.translate(-0.25, 0.12); c.rotate(0.3 + 0.3 * sw)
        c.move_to(0, 0); c.curve_to(0.15, -0.08, 0.32, -0.02, 0.36, 0.08); c.curve_to(0.25, 0.14, 0.1, 0.12, 0, 0); c.close_path(); c.restore()
    oscf = _mezcla(base, (0.6, 0.1, 0.1), 0.25)
    _pieza(c, dorsal, oscf, (-0.35, -0.85, 0.35, -0.42), lw=0.03, brillo=False)
    _pieza(c, ventral, oscf, (0, 0.4, 0.32, 0.72), lw=0.03, brillo=False)
    _pieza(c, cola, oscf, (0.66, -0.5, 1.1, 0.5), lw=0.03, brillo=False)
    _pieza(c, cuerpo, base, (-0.95, -0.6, 0.72, 0.55), lw=0.035, brillo=False)
    c.save(); c.new_path(); cuerpo(c); c.clip()
    c.rectangle(-1, 0.12, 2, 0.6); c.set_source(lgrad(0, 0.1, 0, 0.5, [(0, (*panza, 0.0)), (0.3, (*panza, 0.9)), (1, (*panza, 1))])); c.fill()
    c.set_line_width(0.02)
    for i in range(4):
        for j in range(3):
            cx_, cy_ = -0.15 + i * 0.18, -0.28 + j * 0.2 + (i % 2) * 0.1
            c.arc(cx_, cy_, 0.09, math.pi * 0.35, math.pi * 1.65); c.set_source_rgba(*luz, 0.45); c.stroke()
    c.move_to(-0.42, -0.45); c.curve_to(-0.32, -0.15, -0.32, 0.15, -0.42, 0.42); c.set_source_rgba(*linea, 0.5); c.set_line_width(0.03); c.stroke()
    c.restore()
    c.save(); c.translate(-0.4, -0.38); c.rotate(-0.4); c.scale(0.22, 0.05); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    _pieza(c, lateral, oscf, (-0.25, -0.1, 0.12, 0.2), lw=0.025, brillo=False)
    ex, ey, r = -0.6, -0.12, 0.14
    _cr_ojo(c, ex, ey, r, mira, parp, iris, cara, -1)
    _an_ceja_boca(c, ex, ey, r, cara, iris, -0.93, 0.08, 0.2)

def _an_tortuga(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    paso = nada * math.sin(t * 3.0 + fase)
    piel = _mezcla(base, (1, 1, 0.6), 0.25)
    capa = _ob_col("naranja"); capa = _mezcla(capa, (0.55, 0.3, 0.1), 0.35)
    def pata(px, d):
        def f(c):
            c.save(); c.translate(px + 0.05 * d, 0.32); c.move_to(-0.1, 0); c.line_to(0.1, 0); c.curve_to(0.12, 0.18, 0.12, 0.26, 0.06, 0.3)
            c.line_to(-0.08, 0.3); c.curve_to(-0.13, 0.22, -0.12, 0.12, -0.1, 0); c.close_path(); c.restore()
        return f
    for px, d in ((-0.38, paso), (0.45, -paso)):
        _pieza(c, pata(px + 0.08, -d), _mezcla(piel, (0, 0, 0), 0.25), (px - 0.1, 0.3, px + 0.2, 0.62), lw=0.03, brillo=False)
    def cola(c):
        c.move_to(0.78, 0.18); c.curve_to(0.92, 0.18, 1.0, 0.24, 1.04, 0.3); c.curve_to(0.94, 0.3, 0.84, 0.3, 0.76, 0.3); c.close_path()
    _pieza(c, cola, piel, (0.76, 0.18, 1.04, 0.3), lw=0.025, brillo=False)
    hy = -0.05 + 0.03 * paso
    def cabeza(c):
        c.move_to(-0.55, 0.22); c.curve_to(-0.7, 0.05, -0.75, hy - 0.05, -0.9, hy - 0.12)
        c.curve_to(-1.12, hy - 0.2, -1.2, hy + 0.1, -1.08, hy + 0.2)
        c.curve_to(-0.95, hy + 0.28, -0.75, 0.32, -0.55, 0.32); c.close_path()
    _pieza(c, cabeza, piel, (-1.2, hy - 0.22, -0.55, 0.32), lw=0.03, brillo=False)
    for px, d in ((-0.5, -paso), (0.35, paso)):
        _pieza(c, pata(px, d), piel, (px - 0.12, 0.3, px + 0.15, 0.62), lw=0.03, brillo=False)
    def borde(c):
        c.move_to(-0.82, 0.32); c.curve_to(-0.8, 0.24, 0.8, 0.24, 0.82, 0.32); c.curve_to(0.8, 0.42, -0.8, 0.42, -0.82, 0.32); c.close_path()
    _pieza(c, borde, _mezcla(capa, (1, 0.9, 0.6), 0.35), (-0.82, 0.24, 0.82, 0.42), lw=0.03, brillo=False)
    def concha(c):
        c.move_to(-0.8, 0.3); c.curve_to(-0.8, -0.35, -0.4, -0.62, 0.0, -0.62)
        c.curve_to(0.4, -0.62, 0.8, -0.35, 0.8, 0.3); c.close_path()
    _pieza(c, concha, capa, (-0.8, -0.62, 0.8, 0.3), lw=0.035, brillo=False)
    c.save(); c.new_path(); concha(c); c.clip()
    plac = [(0, -0.3, 0.2), (-0.42, -0.1, 0.17), (0.42, -0.1, 0.17), (-0.2, 0.15, 0.15), (0.2, 0.15, 0.15), (-0.62, 0.2, 0.12), (0.62, 0.2, 0.12)]
    for px, py, pr in plac:
        c.new_path()
        for i in range(6):
            an = i * math.pi / 3 + math.pi / 6; (c.move_to if i == 0 else c.line_to)(px + pr * math.cos(an), py + pr * 0.85 * math.sin(an))
        c.close_path()
        c.set_source(lgrad(px - pr, py - pr, px + pr, py + pr, [(0, (*_mezcla(capa, (1, 0.95, 0.7), 0.45), 1)), (1, (*capa, 1))])); c.fill_preserve()
        c.set_source_rgba(*_ob_tonos(capa)[2], 0.8); c.set_line_width(0.025); c.stroke()
    c.restore()
    c.save(); c.translate(-0.3, -0.42); c.rotate(-0.5); c.scale(0.22, 0.06); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    ex, ey, r = -0.9, hy - 0.02, 0.09
    _cr_ojo(c, ex, ey, r, mira, parp, iris, cara, -1)
    _an_ceja_boca(c, ex, ey, r, cara, iris, -1.12, hy + 0.13, 0.2)


# --- más animales (12 dic, tarde): de frente, sentados. Mismo acabado. ---
ANIMAL_COLORES.update({"pajaro": hx("FFC23A"), "gato": hx("FF9A3D"), "perro": hx("C8894E"), "rana": hx("6FD84A")})

def _an_ojos(c, ex, ey, r, mira, parp, iris, cara):
    _cr_ojo(c, -ex, ey, r, mira, parp, iris, cara, -1); _cr_ojo(c, ex, ey, r, mira, parp, iris, cara, 1)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*iris, 1); c.set_line_width(r * 0.3)
    ce = {"enojo": (-0.3, 0.3), "concentrado": (-0.2, 0.2), "triste": (0.3, -0.3), "sorpresa": (-0.3, -0.3)}
    if cara in ce:
        o, i_ = ce[cara]; yb = ey - r * 1.6
        for sd in (-1, 1): c.move_to(sd * (ex + r * 0.9), yb + o * r); c.line_to(sd * (ex - r * 0.6), yb + i_ * r); c.stroke()

def _an_boca_frente(c, my, w, cara, iris):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*iris, 1); c.set_line_width(w * 0.18)
    if cara in ("feliz", "contento"):
        c.move_to(-w, my); c.curve_to(-w * 0.8, my + w * 0.7, -w * 0.1, my + w * 0.7, 0, my + w * 0.1)
        c.curve_to(w * 0.1, my + w * 0.7, w * 0.8, my + w * 0.7, w, my); c.stroke()
    elif cara == "sorpresa":
        c.save(); c.translate(0, my + w * 0.4); c.scale(w * 0.35, w * 0.45); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgba(0.28, 0.06, 0.12, 1); c.fill()
    elif cara in ("triste", "enojo"):
        c.move_to(-w * 0.7, my + w * 0.5); c.curve_to(-w * 0.3, my, w * 0.3, my, w * 0.7, my + w * 0.5); c.stroke()
    else:
        c.move_to(-w * 0.7, my + w * 0.2); c.curve_to(-w * 0.2, my + w * 0.4, w * 0.2, my + w * 0.4, w * 0.7, my + w * 0.2); c.stroke()

def _an_mejillas(c, x, y, rx, cara):
    if cara in ("feliz", "contento", "sorpresa", "neutral"):
        for sd in (-1, 1):
            c.save(); c.translate(sd * x, y); c.scale(rx, rx * 0.55); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgba(1, 0.45, 0.6, 0.45); c.fill()

def _elipse(cx, cy, rx, ry):
    def f(c): c.save(); c.translate(cx, cy); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    return f

def _an_pajaro(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    al = math.sin(t * 9 + fase) * nada                     # aleteo
    pico = _ob_col("naranja")
    for sd in (-1, 1):                                       # patitas
        c.set_source_rgba(*_ob_tonos(pico)[2], 1); c.set_line_width(0.05); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(sd * 0.22, 0.75); c.line_to(sd * 0.22, 0.95); c.move_to(sd * 0.22, 0.95); c.line_to(sd * 0.34, 0.98)
        c.move_to(sd * 0.22, 0.95); c.line_to(sd * 0.1, 0.98); c.stroke()
    def cola(c): c.move_to(-0.2, 0.55); c.curve_to(-0.1, 0.95, 0.1, 0.95, 0.2, 0.55); c.close_path()
    _pieza(c, cola, _mezcla(base, (0.6, 0.3, 0), 0.3), (-0.2, 0.55, 0.2, 0.95), lw=0.03, brillo=False)
    for sd in (-1, 1):                                       # alas
        def ala(c, sd=sd):
            c.save(); c.translate(sd * 0.72, 0.15); c.rotate(sd * (0.35 + 0.45 * al)); c.scale(sd, 1)
            c.move_to(0, -0.15); c.curve_to(0.35, -0.25, 0.55, 0.0, 0.5, 0.3); c.curve_to(0.35, 0.25, 0.25, 0.3, 0.15, 0.25)
            c.curve_to(0.05, 0.2, 0.0, 0.1, 0, -0.15); c.close_path(); c.restore()
        _pieza(c, ala, _mezcla(base, (0.6, 0.3, 0), 0.25), (sd * 0.72 - 0.3, -0.2, sd * 0.72 + 0.3, 0.45), lw=0.03, brillo=False)
    cuerpo = _elipse(0, 0.12, 0.8, 0.72)
    _pieza(c, cuerpo, base, (-0.8, -0.6, 0.8, 0.84), lw=0.035)
    c.save(); c.new_path(); cuerpo(c); c.clip(); _elipse(0, 0.5, 0.52, 0.42)(c); c.set_source_rgba(*panza, 1); c.fill(); c.restore()
    def copete(c): c.move_to(-0.05, -0.56); c.curve_to(-0.15, -0.8, 0.05, -0.9, 0.08, -0.75); c.curve_to(0.15, -0.9, 0.3, -0.8, 0.12, -0.56); c.close_path()
    _pieza(c, copete, base, (-0.15, -0.9, 0.3, -0.56), lw=0.03, brillo=False)
    _an_ojos(c, 0.3, -0.05, 0.14, mira, parp, iris, cara)
    def pico_f(c):
        ab = 0.08 if cara == "sorpresa" else 0.0
        c.move_to(-0.13, 0.13); c.curve_to(-0.05, 0.08, 0.05, 0.08, 0.13, 0.13); c.line_to(0, 0.32 + ab); c.close_path()
    _pieza(c, pico_f, pico, (-0.13, 0.08, 0.13, 0.32), lw=0.025, brillo=False)
    _an_mejillas(c, 0.48, 0.18, 0.09, cara)

def _an_gato_perro(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase, perro):
    mov = math.sin(t * 3 + fase) * nada
    def cola(c):
        c.save(); c.translate(0.45, 0.8); c.rotate(-0.3 + 0.35 * mov)
        c.move_to(0, 0); c.curve_to(0.35, -0.05, 0.55, -0.3, 0.5, -0.6); c.curve_to(0.48, -0.72, 0.36, -0.7, 0.38, -0.58)
        c.curve_to(0.4, -0.3, 0.25, -0.15, 0, -0.12); c.close_path(); c.restore()
    _pieza(c, cola, base, (0.4, 0.1, 1.0, 0.9), lw=0.03, brillo=False)
    cuerpo = lambda c: (c.move_to(-0.5, 0.95), c.curve_to(-0.62, 0.5, -0.45, 0.15, 0, 0.15), c.curve_to(0.45, 0.15, 0.62, 0.5, 0.5, 0.95), c.close_path())
    _pieza(c, cuerpo, base, (-0.62, 0.15, 0.62, 0.95), lw=0.035, brillo=False)
    c.save(); c.new_path(); cuerpo(c); c.clip(); _elipse(0, 0.7, 0.28, 0.4)(c); c.set_source_rgba(*panza, 1); c.fill(); c.restore()
    for sd in (-1, 1):
        with _paso(c, (sd + 1) // 2): _pieza(c, _elipse(sd * 0.22, 0.92, 0.16, 0.09), _mezcla(base, panza, 0.5), (sd * 0.22 - 0.16, 0.83, sd * 0.22 + 0.16, 1.0), lw=0.025, brillo=False)      # camina=1 (18 dic)
    if perro:
        for sd in (-1, 1):                                   # orejas caídas, detrás
            def oreja(c, sd=sd):
                c.save(); c.translate(sd * 0.62, -0.5); c.rotate(sd * (0.25 + 0.08 * mov)); c.scale(sd, 1)
                c.move_to(-0.1, -0.1); c.curve_to(0.15, -0.2, 0.3, 0.1, 0.25, 0.45); c.curve_to(0.2, 0.6, 0.0, 0.55, -0.02, 0.35)
                c.curve_to(-0.05, 0.15, -0.15, 0.0, -0.1, -0.1); c.close_path(); c.restore()
            _pieza(c, oreja, _mezcla(base, (0.2, 0.1, 0), 0.35), (sd * 0.62 - 0.3, -0.65, sd * 0.62 + 0.3, 0.1), lw=0.03, brillo=False)
    else:
        for sd in (-1, 1):                                   # orejas de punta, redondeadas
            def oreja(c, sd=sd):
                c.move_to(sd * 0.25, -0.75); c.curve_to(sd * 0.45, -1.0, sd * 0.55, -1.1, sd * 0.62, -1.08)
                c.curve_to(sd * 0.7, -0.9, sd * 0.72, -0.7, sd * 0.68, -0.5); c.close_path()
            _pieza(c, oreja, base, (sd * 0.25, -1.1, sd * 0.72, -0.5), lw=0.03, brillo=False)
            c.move_to(sd * 0.38, -0.75); c.curve_to(sd * 0.5, -0.92, sd * 0.56, -0.95, sd * 0.6, -0.94); c.line_to(sd * 0.6, -0.65); c.close_path()
            c.set_source_rgba(1, 0.6, 0.7, 0.8); c.fill()
    cab = _elipse(0, -0.42, 0.72, 0.58)
    _pieza(c, cab, base, (-0.72, -1.0, 0.72, 0.16), lw=0.035)
    _pieza(c, _elipse(0, -0.2, 0.34 if perro else 0.28, 0.22 if perro else 0.18), panza, (-0.34, -0.42, 0.34, 0.02), lw=0.0, brillo=False, contorno=False, luz_borde=0.3)
    if not perro:                                            # rayitas en la frente (genéricas)
        c.set_source_rgba(*osc, 0.7); c.set_line_width(0.045); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-0.12, 0, 0.12): c.move_to(dx, -0.92); c.line_to(dx * 0.8, -0.78); c.stroke()
    _an_ojos(c, 0.3, -0.48, 0.13, mira, parp, iris, cara)
    nariz = _ob_col("negro") if perro else _ob_col("rosa")
    _pieza(c, lambda c: (c.move_to(-0.08 * (1.6 if perro else 1), -0.28), c.line_to(0.08 * (1.6 if perro else 1), -0.28), c.curve_to(0.05, -0.2, 0.02, -0.18, 0, -0.18), c.curve_to(-0.02, -0.18, -0.05, -0.2, -0.08 * (1.6 if perro else 1), -0.28), c.close_path()),
           nariz, (-0.13, -0.3, 0.13, -0.18), lw=0.02, brillo=False)
    _an_boca_frente(c, -0.17, 0.1, cara, iris)
    if not perro:                                            # bigotes
        c.set_source_rgba(*linea, 0.7); c.set_line_width(0.02)
        for sd in (-1, 1):
            for k_ in (-1, 0, 1): c.move_to(sd * 0.3, -0.22 + k_ * 0.04); c.line_to(sd * 0.62, -0.26 + k_ * 0.09); c.stroke()
    _an_mejillas(c, 0.42, -0.25, 0.09, cara)

def _an_rana(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    for sd in (-1, 1):                                       # patas traseras dobladas
        _pieza(c, _elipse(sd * 0.62, 0.72, 0.3, 0.22), _mezcla(base, (0, 0.2, 0.1), 0.25), (sd * 0.62 - 0.3, 0.5, sd * 0.62 + 0.3, 0.94), lw=0.03, brillo=False)
        _pieza(c, _elipse(sd * 0.8, 0.93, 0.22, 0.07), _mezcla(base, (0, 0.2, 0.1), 0.25), (sd * 0.8 - 0.22, 0.86, sd * 0.8 + 0.22, 1.0), lw=0.025, brillo=False)
    cuerpo = lambda c: (c.move_to(-0.75, 0.6), c.curve_to(-0.85, 0.0, -0.6, -0.4, 0, -0.4), c.curve_to(0.6, -0.4, 0.85, 0.0, 0.75, 0.6), c.curve_to(0.5, 0.95, -0.5, 0.95, -0.75, 0.6), c.close_path())
    _pieza(c, cuerpo, base, (-0.85, -0.4, 0.85, 0.9), lw=0.035)
    c.save(); c.new_path(); cuerpo(c); c.clip(); _elipse(0, 0.62, 0.48, 0.32)(c); c.set_source_rgba(*panza, 1); c.fill()
    for (px, py, pr) in ((-0.5, -0.05, 0.06), (0.45, 0.05, 0.05), (0.15, -0.25, 0.04)): c.arc(px, py, pr, 0, 6.3); c.set_source_rgba(*osc, 0.45); c.fill()
    c.restore()
    for sd in (-1, 1):
        _pieza(c, _elipse(sd * 0.18, 0.88, 0.12, 0.07), _mezcla(base, (0, 0.2, 0.1), 0.2), (sd * 0.18 - 0.12, 0.81, sd * 0.18 + 0.12, 0.95), lw=0.025, brillo=False)
        _pieza(c, _elipse(sd * 0.42, -0.42, 0.24, 0.22), base, (sd * 0.42 - 0.24, -0.64, sd * 0.42 + 0.24, -0.2), lw=0.035, brillo=False)
    _an_ojos(c, 0.42, -0.42, 0.16, mira, parp, iris, cara)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*linea, 1); c.set_line_width(0.035)
    if cara == "sorpresa": _an_boca_frente(c, -0.02, 0.18, cara, iris)
    else:
        c.move_to(-0.5, 0.02); c.curve_to(-0.2, 0.22 if cara in ("feliz", "contento") else 0.08, 0.2, 0.22 if cara in ("feliz", "contento") else 0.08, 0.5, 0.02); c.stroke()
    _an_mejillas(c, 0.55, 0.12, 0.1, cara)

# ---------- físicas para las explicaciones (12 dic, tarde) ----------
# Movimiento creíble, para usar en cualquier guion (devuelven números; el guion los usa en y, escala, etc.):
#   dy, ax, ay = cae(lt, t0=0.0, alto=600, rebote=0.35, dur=0.55)
#       cae con gravedad desde 'alto' px arriba, rebota (cada bote más bajo) y se aplasta al tocar el suelo:
#       y_dibujo = y_suelo - dy; escala x = ax, escala y = ay (estira al caer, aplasta al chocar).
#   h = hunde(lt, t0=0.0, prof=40)       la báscula / el suelo se hunde con el golpe y vuelve con resorte (px)
#   r = resorte(lt, t0=0.0, frec=3.0, amort=4.0)   oscilación amortiguada 1 → 0 (para tambalear, vibrar, girar)
#   d = flota(t, amp=14, frec=0.5, fase=0) vaivén suave de algo que flota (px)
def resorte(lt, t0=0.0, frec=3.0, amort=4.0):
    u = lt - t0
    if u <= 0: return 0.0
    return math.exp(-amort * u) * math.cos(2 * math.pi * frec * u)

def cae(lt, t0=0.0, alto=600, rebote=0.35, dur=0.55):
    u = lt - t0
    if u <= 0: return alto, 0.9, 1.15
    if u < dur:                                              # caída libre: y = alto (1 - (u/dur)^2)
        p = u / dur; return alto * (1 - p * p), 0.9 + 0.1 * (1 - p), 1.12 - 0.12 * (1 - p) + 0.0 * p
    u -= dur; h = alto * rebote; d = dur * math.sqrt(rebote) * 2
    for _ in range(3):
        if u < d:
            p = u / d; dy = 4 * h * p * (1 - p)
            choque = max(0.0, 1 - u / 0.09) if h > 3 else 0
            return dy, 1 + 0.22 * choque * min(1, h / 120) + 0.0, 1 - 0.2 * choque * min(1, h / 120)
        u -= d; h *= rebote; d *= math.sqrt(rebote)
    choque = max(0.0, 1 - u / 0.12)
    return 0.0, 1 + 0.06 * choque, 1 - 0.05 * choque

def hunde(lt, t0=0.0, prof=40, frec=2.2):
    u = lt - t0
    if u <= 0: return 0.0
    return prof * (1 - math.exp(-14 * u)) * math.exp(-3.5 * u) * 1.6 + prof * 0.35 * resorte(lt, t0 + 0.2, frec, 3.0) * (u > 0.2)

def flota(t, amp=14, frec=0.5, fase=0.0): return amp * math.sin(2 * math.pi * frec * t + fase)

# ---------- GLITCH, el compañero de la mascota (13 dic 2026, director de arte; diseño aprobado por Dany el 12 dic) ----------
# Bichito ORIGINAL del canal: cuerpo de cubo rosa-morado, un ojo grande y uno chico, antena-cable con punta cian,
# franja cian que corre, pixeles sueltos en la esquina, dos patitas y un bracito.
#   glitch(F, x, y_suelo, tam=230, gesto="flota", t=0.0, lt=None, texto=None, k=1.0, a=1.0, mira=1.0)
#     gesto: "flota" | "duda" (ceja + se inclina) | "sorpresa" (ojos enormes, se ROMPE en pixeles con colores
#            separados y bandas cortadas, y se vuelve a armar) | "feliz" (sonrisa, saltito y saluda)
#     lt = tiempo desde que empieza el gesto (por defecto t); texto = burbuja corta (máx. 3 palabras)
#     tam = ancho del cuerpo en px (230 se ve bien arriba a la derecha)
# Regla de uso (guía, regla 8): 1-2 veces por Short, en el giro o la revelación (nunca en el cuadro 0), arriba a la
# derecha (x ~800-900, y_suelo ~600-1000), sin tapar el texto, los subtítulos ni la zona de la mascota robot.
GLITCH_COL = {"rosa": (1.0, 0.35, 0.75), "morado": (0.55, 0.15, 0.85), "pata": (0.45, 0.12, 0.70),
              "cian": (0.30, 1.0, 0.95), "tinta": (0.07, 0.06, 0.15)}
_GL_PIX = [(-0.62, -0.95, 0.10, 1), (-0.25, -1.0, 0.08, 0), (0.15, -0.9, 0.12, 1), (0.6, -0.8, 0.09, 0), (0.9, -0.3, 0.11, 1),
           (-0.9, -0.1, 0.09, 0), (0.85, 0.4, 0.08, 1), (-0.7, 0.6, 0.12, 0), (0.3, 0.9, 0.09, 1), (-0.2, 0.8, 0.1, 0),
           (0.7, -1.1, 0.07, 1), (-1.0, -0.6, 0.08, 1), (1.05, 0.05, 0.1, 0), (-0.4, -1.2, 0.09, 0)]

def _gl_rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def _gl_ojo(c, x, y, r, abre, mx, my, tinta):
    if abre < 0.15:
        c.move_to(x - r, y); c.line_to(x + r, y); c.set_source_rgb(*tinta); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); return
    c.save(); c.translate(x, y); c.scale(1, abre); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
    c.set_source(rgrad(x, y + r * 0.3, r * 0.2, r * 1.15, [(0, (1, 1, 1, 1)), (0.75, (0.96, 0.96, 1, 1)), (1, (0.8, 0.78, 0.92, 1))]))
    c.fill_preserve(); c.set_source_rgb(*tinta); c.set_line_width(5); c.stroke()
    pr = r * 0.5 * min(1, abre + 0.2)
    c.arc(x + mx, y + my, pr, 0, 2 * math.pi); c.set_source_rgb(*tinta); c.fill()
    c.arc(x + mx + r * 0.2, y + my - r * 0.25, r * 0.17, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.arc(x + mx - r * 0.18, y + my + r * 0.2, r * 0.08, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

def _gl_burbuja(c, x, y, txt, a):
    if a <= 0.01 or not txt: return
    font(c, 50, "Bold"); e = c.text_extents(txt); w = e.x_advance + 56
    x = min(max(x, w / 2 + 24), W - w / 2 - 24)
    c.save(); c.translate(x, y); s = 0.6 + 0.4 * back(min(1, a)); c.scale(s, s)
    font(c, 50, "Bold")
    c.set_source_rgba(0, 0, 0, 0.35 * a); _gl_rr(c, -w / 2 + 6, -48 + 8, w, 86, 32); c.fill()
    _gl_rr(c, -w / 2, -48, w, 86, 32); c.set_source_rgba(1, 1, 1, 0.97 * a); c.fill_preserve()
    c.set_source_rgba(0.9, 0.25, 0.6, a); c.set_line_width(4); c.stroke()
    c.move_to(-16, 36); c.line_to(14, 36); c.line_to(-22, 70); c.close_path(); c.set_source_rgba(1, 1, 1, 0.97 * a); c.fill()
    c.move_to(-e.x_advance / 2, 12); c.set_source_rgba(0.85, 0.2, 0.55, a); c.show_text(txt); c.restore()

def glitch(F, x, y, tam=280, gesto="flota", t=0.0, lt=None, texto=None, k=1.0, a=1.0, mira=1.0, gesto2=None, dur=None):
    """GLITCH, compañero original de la mascota (ver el comentario de arriba). Desde el 15 dic (noche, pedido de Dany) entra
    armándose en píxeles con un salto (0.4 s), cambia solo a un segundo gesto (gesto2) y sale desarmándose (0.35 s) antes de que
    acabe la escena o a los 'dur' segundos; tam mínimo 260 y nunca se sale del cuadro."""
    if a <= 0.01: return
    auto = GLITCH_VIDA["on"] and lt is not None
    u_ent = u_sal = 1.0
    if auto:
        if lt <= 0.0: return
        tam = max(tam, GLITCH_VIDA["tam_min"]); x = min(x, 1058 - 0.82 * tam); queda = 99.0
        if _AHORA[0] is not None and _AHORA[0]["fin"] < TOTAL - 0.05: queda = _AHORA[0]["fin"] - _AHORA[1]
        if dur is not None: queda = min(queda, dur - lt)
        if queda <= 0 and dur is not None and lt >= dur: return
        u_ent = min(1.0, lt / 0.4); u_sal = max(0.0, min(1.0, queda / 0.35)) if lt > 0.8 else 1.0; k = 1.0
        _glitch_aviso(lt, queda)
        if lt + queda < 1.5: return                          # menos de 1.5 s sería un parpadeo: mejor no sale
        if lt > GLITCH_VIDA["cambio"] and queda + lt > GLITCH_VIDA["cambio"] + 0.9:
            gesto = gesto2 or {"duda": "sorpresa", "sorpresa": "feliz", "feliz": "duda", "flota": "feliz"}.get(gesto, "feliz"); lt = lt - GLITCH_VIDA["cambio"]; _tx = 1.0
        else: _tx = 0.0
    elif k <= 0.01: return
    if lt is None: lt = t
    C = GLITCH_COL; ink = C["tinta"]
    S = tam / 190.0                         # el diseño se dibuja a 190 px de ancho de cuerpo y se escala
    caja = int(620 * S) + 2
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, caja, caja); c = cairo.Context(surf)
    c.translate(caja / 2, caja * 0.66); c.scale(S, S)     # (0,0) = suelo bajo el cuerpo
    bob = math.sin(t * 3.2) * 8
    tb = t % 3.1; parp = 0.1 if tb < 0.12 else 1.0
    duda = ease(lt / 0.3) if gesto == "duda" else 0.0
    sorp = (ease(lt / 0.12) * (1 - ease((lt - 1.0) / 0.4))) if gesto == "sorpresa" else 0.0
    explota = (ease(lt / 0.25) * (1 - ease((lt - 0.7) / 0.6))) if gesto == "sorpresa" else 0.0
    feliz = ease(lt / 0.3) if gesto == "feliz" else 0.0
    salto = (-abs(math.sin(lt * 6)) * 30 * (1 - ease((lt - 0.7) / 0.4))) if gesto == "feliz" else 0.0
    tilt = 0.12 * duda - 0.05 * sorp
    cy = -150 + bob + salto
    # sombra en el suelo (se achica cuando sube)
    ks = max(0.3, 1 - (-salto + max(0, -bob)) / 80)
    c.save(); c.translate(0, 0); c.scale(1, 0.2)
    c.set_source(rgrad(0, 0, 0, 130 * ks, [(0, (0.02, 0, 0.06, 0.55)), (0.6, (0.02, 0, 0.06, 0.28)), (1, (0.02, 0, 0.06, 0))]))
    c.arc(0, 0, 130 * ks, 0, 2 * math.pi); c.fill(); c.restore()
    c.save(); c.translate(0, cy); c.rotate(tilt); sc = 1 + 0.08 * sorp; c.scale(sc, 1 / sc)
    # patitas
    for px in (-45, 45):
        _gl_rr(c, px - 22, 105, 44, 46, 12)
        c.set_source(lgrad(0, 105, 0, 151, [(0, (*_mezcla(C["pata"], (1, 1, 1), 0.2), 1)), (1, (*C["pata"], 1))])); c.fill_preserve()
        c.set_source_rgb(*ink); c.set_line_width(7); c.stroke()
    # antena-cable (visible sobre fondos oscuros: borde tinta + alma morada clara)
    ax, ay = -95, -152 - 25 * sorp
    for w_, col in ((11, ink), (5, _mezcla(C["rosa"], (1, 1, 1), 0.35))):
        c.move_to(-40, -70); c.curve_to(-50, -120, -90, -120 - 20 * sorp, ax, ay + 10)
        c.set_source_rgb(*col); c.set_line_width(w_); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.arc(ax, ay, 13 + 4 * sorp, 0, 2 * math.pi); c.set_source_rgb(*C["cian"]); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(5); c.stroke()
    c.arc(ax - 4, ay - 4, 4, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    # cuerpo: contorno, degradado rosa → morado, luz de borde arriba-izquierda, sombra interior abajo-derecha, brillo
    _gl_rr(c, -95, -70, 190, 180, 34); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke()
    _gl_rr(c, -95, -70, 190, 180, 34)
    c.set_source(lgrad(-95, -70, 95, 110, [(0, (*_mezcla(C["rosa"], (1, 1, 1), 0.18), 1)), (0.45, (*C["rosa"], 1)), (1, (*C["morado"], 1))])); c.fill()
    c.save(); _gl_rr(c, -95, -70, 190, 180, 34); c.clip()
    for col, al, dx, dy in ((_mezcla(C["rosa"], (1, 1, 1), 0.7), 0.75, 9, 10), (_mezcla(C["morado"], ink, 0.5), 0.5, -12, -13)):
        c.push_group(); c.set_source_rgba(*col, al); _gl_rr(c, -95, -70, 190, 180, 34); c.fill()
        c.set_operator(cairo.OPERATOR_CLEAR); c.translate(dx, dy); _gl_rr(c, -95, -70, 190, 180, 34); c.fill(); c.pop_group_to_source(); c.paint()
    fy = 15 + 6 * math.sin(t * 11)
    c.rectangle(-95, fy, 190, 10); c.set_source_rgba(*C["cian"], 0.85); c.fill()
    c.rectangle(-95, fy + 13, 190, 3); c.set_source_rgba(*C["cian"], 0.35); c.fill()
    c.save(); c.translate(-55, -45); c.rotate(-0.5); c.scale(26, 10); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.restore()
    # pixeles: 5 pegados en la esquina; al sorprenderse salen todos volando y regresan
    for i, (dx, dy, sz, cyan) in enumerate(_GL_PIX):
        base = (70 + i % 3 * 20, -95 + i % 4 * 18) if i < 5 else (-120 + i % 2 * 20, 30 + i % 3 * 15)
        r = explota * 200
        if i >= 5 and explota < 0.05: continue
        px = base[0] + dx * r; py = base[1] + dy * r - 20 * explota; z = sz * 190
        _gl_rr(c, px, py, z, z, 4); c.set_source_rgb(*(C["cian"] if cyan else C["rosa"])); c.fill_preserve()
        c.set_source_rgb(*ink); c.set_line_width(4); c.stroke()
    # ojos (miran hacia 'mira': 1 = derecha, -1 = izquierda)
    mx = (3 + 6 * duda) * mira + 3 * math.sin(t * 0.8); my = -2 * duda
    _gl_ojo(c, -38, -12, 36 * (1 + 0.25 * sorp), parp, mx, my, ink)
    _gl_ojo(c, 42, -4, 20 * (1 + 0.6 * sorp), parp, mx * 0.6, my, ink)
    if duda > 0.02:
        c.move_to(20, -38 - 14 * duda); c.line_to(64, -30 - 24 * duda); c.set_source_rgba(*ink, duda); c.set_line_width(8); c.stroke()
    c.set_source_rgb(*ink); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if sorp > 0.3:
        c.save(); c.translate(0, 58); c.scale(14 * sorp, 17 * sorp); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    elif feliz > 0.3:
        c.move_to(-26, 40); c.curve_to(-14, 64, 14, 64, 26, 40); c.close_path(); c.set_source_rgb(0.3, 0.05, 0.15); c.fill_preserve()
        c.set_source_rgb(*ink); c.set_line_width(6); c.stroke()
        for sd in (-1, 1):
            c.save(); c.translate(sd * 62, 28); c.scale(16, 9); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 0.75, 0.85, 0.6); c.fill()
    else:
        c.move_to(-20, 55); c.line_to(-5, 45); c.line_to(10, 58); c.line_to(25, 46); c.line_to(40, 56); c.stroke()
    # bracito (saluda cuando está feliz; se sacude con la sorpresa)
    ang = math.sin(lt * 10) * 0.5 * feliz if (gesto == "feliz" and lt > 0.35) else 0.0
    c.save(); c.translate(92, 20); c.rotate(-0.4 + ang - 0.6 * sorp + 0.05 * math.sin(t * 2))
    for w_, col in ((16, ink), (9, C["rosa"])):
        c.move_to(0, 0); c.curve_to(0, 30, 40, -20, 62, -48); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
    c.arc(62, -48, 15, 0, 2 * math.pi); c.set_source_rgb(*C["rosa"]); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(6); c.stroke()
    c.restore()
    c.restore()
    surf.flush()
    # efecto glitch: colores separados y bandas cortadas (fuerte al romperse; un parpadeo corto cada ~2.4 s)
    tic = (t % 2.4) < 0.09
    amt = max(explota, 0.35 if tic else 0.0)
    if amt > 0.05:
        arr = np.ndarray((caja, caja, 4), np.uint8, surf.get_data())
        kk = max(2, int(12 * amt * S))
        b = arr[:, :, 0].copy(); r_ = arr[:, :, 2].copy()
        arr[:, :, 0] = np.maximum(np.roll(b, kk, axis=1), arr[:, :, 0] * 0)
        arr[:, :, 2] = np.roll(r_, -kk, axis=1)
        arr[:, :, 3] = np.maximum(arr[:, :, 3], np.maximum(arr[:, :, 0], arr[:, :, 2]))
        rng_ = np.random.default_rng(int(t * 30) + 7)
        for _ in range(3 if explota > 0.05 else 1):
            y0 = int(rng_.integers(int(caja * 0.15), int(caja * 0.75))); h_ = int(rng_.integers(6, 18) * S) + 2
            arr[y0:y0 + h_] = np.roll(arr[y0:y0 + h_], int(rng_.integers(-25, 26) * S), axis=1)
        surf.mark_dirty()
    C2 = F.c
    if _NITIDO[0] is not None and F.c is _NITIDO[0][0]:   # en modo RETRO, Glitch sale nítido como la mascota
        C2 = _NITIDO[0][1]; C2.set_matrix(F.c.get_matrix())
    armado = min(u_ent, u_sal)
    C2.save(); C2.translate(x, y); C2.scale(k, k)
    if armado >= 0.999: C2.set_source_surface(surf, -caja / 2, -caja * 0.66); C2.paint_with_alpha(a)
    else: _glitch_pixeles(C2, surf, caja, armado, a, u_ent < 1)
    C2.restore()
    if armado < 0.999: a = a * armado
    # resplandor cian de la antena y de la franja
    g = F.g; g.save(); g.translate(x, y); g.scale(k * S, k * S)
    g.set_source(rgrad(ax * 1, cy + ay, 0, 40, [(0, (*C["cian"], 0.6 * a)), (1, (*C["cian"], 0))])); g.arc(ax, cy + ay, 40, 0, 2 * math.pi); g.fill()
    g.restore()
    # burbuja de diálogo (máx. 3 palabras), arriba a la izquierda del bicho para no salirse del cuadro
    if texto:
        ab = (1.0 if (auto and _tx) else ease((lt - (0.35 if auto else 0.1)) / 0.2)) * (1.0 if u_sal >= 1 else 0.0)
        _gl_burbuja(C2, x + tam * 0.1, y - tam * 1.95 + bob * S * 0.3, " ".join(str(texto).split()[:3]), ab * a * min(1, k))

# ---------- personas genéricas por oficio (13 dic 2026, director de arte; pedido de Dany, PRIORIDAD 0) ----------
#   persona(F, oficio, x, y_suelo, tam=520, col=None, cara="feliz", gesto="quieto", t=0.0, lt=None, k=1.0, a=1.0,
#           piel=None, pelo=None, mira=None, camina=0.0, salto=0.0, prop=True)
# Muñequito "chibi" del canal (cabeza grande, ~2.3 cabezas de alto) con el mismo acabado que criatura(): contorno del
# mismo tono, degradado con la luz arriba-izquierda, luz de borde, brillo, sombra en el suelo, ojos grandes con
# reflejos que parpadean y miran, cejas y boca para las 9 caras de criatura(), mejillas, respiración.
#   oficio: plomero, caballero, explorador, soldado, ninja, cientifico, piloto, cocinero, director, rey, vikingo, civil
#   gesto:  quieto, saluda, apunta, sorpresa, piensa (mano en la barbilla), festeja (brazos arriba y salta), sostiene
#   tam = alto total en px (sin contar el sombrero alto del cocinero). col = color de la ropa (tupla hx o nombre de
#   OBJETO_COLORES) para cambiar el del oficio; piel: "clara" "media" "morena" "oscura"; camina 0→1: paso en su lugar.
# Regla 7 de la guía: es el ARQUETIPO (el oficio), nunca el personaje de un juego: otros colores, sin letras ni
# emblemas, sin rasgos firma (nada de gorra roja con bigote, túnica verde con gorro, etc.), otra silueta.
PIEL = {"clara": hx("FFD9B8"), "media": hx("E8AE7E"), "morena": hx("C07A4C"), "oscura": hx("8A5232")}
PELO = {"negro": hx("2A2238"), "cafe": hx("6B3F24"), "rubio": hx("F2C14E"), "rojo": hx("D9572B"), "gris": hx("C9CDD9"), "blanco": hx("F2F4FA")}
OFICIOS = {
    # ropa, ropa2 (pantalón), sombrero, prop, piel por defecto, pelo
    "plomero":    dict(ropa=hx("2FA37A"), ropa2=hx("2FA37A"), camisa=hx("F2EEE4"), som="casco_obra", prop="llave", piel="media", pelo="negro"),
    "caballero":  dict(ropa=hx("B8C4E0"), ropa2=hx("8E9AB8"), som="yelmo", prop="espada", piel="clara", pelo="cafe"),
    "explorador": dict(ropa=hx("C9A86A"), ropa2=hx("7A6040"), som="salacot", prop="lupa", piel="morena", pelo="negro"),
    "soldado":    dict(ropa=hx("6E8A4A"), ropa2=hx("55703A"), som="casco", prop="prismaticos", piel="media", pelo="cafe"),
    "ninja":      dict(ropa=hx("3A3F7A"), ropa2=hx("2C3060"), som="capucha", prop="katana", piel="clara", pelo="negro"),
    "cientifico": dict(ropa=hx("F4F6FB"), ropa2=hx("5466A8"), camisa=hx("7FB2FF"), som="pelo_loco", prop="matraz", piel="clara", pelo="gris"),
    "piloto":     dict(ropa=hx("9C5A32"), ropa2=hx("4A4E6A"), som="gorro_piloto", prop=None, piel="oscura", pelo="negro"),
    "cocinero":   dict(ropa=hx("F4F6FB"), ropa2=hx("3A3F5C"), som="gorro_chef", prop="sarten", piel="media", pelo="cafe"),
    "director":   dict(ropa=hx("4A7BD9"), ropa2=hx("3A3F5C"), som="lentes", prop="tablilla", piel="media", pelo="negro"),
    "rey":        dict(ropa=hx("8E3FD9"), ropa2=hx("5A2A8A"), som="corona", prop="cetro", piel="clara", pelo="blanco"),
    "vikingo":    dict(ropa=hx("8A5A3A"), ropa2=hx("5A4A3A"), som="cuernos", prop="escudo", piel="clara", pelo="rojo"),
    "civil":      dict(ropa=hx("FF7A5C"), ropa2=hx("3F5BA8"), som=None, prop=None, piel="media", pelo="cafe"),
}

def _pe_traza_rr(x, y, w, h, r):
    def f(c):
        rr_ = min(r, w / 2, h / 2)
        c.new_sub_path(); c.arc(x + w - rr_, y + rr_, rr_, -math.pi / 2, 0); c.arc(x + w - rr_, y + h - rr_, rr_, 0, math.pi / 2)
        c.arc(x + rr_, y + h - rr_, rr_, math.pi / 2, math.pi); c.arc(x + rr_, y + rr_, rr_, math.pi, 1.5 * math.pi); c.close_path()
    return f

def _pe_elipse(x, y, rx, ry):
    def f(c):
        c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    return f

_BLOQUES = [False]
def _pe_brazo(c, sx, sy, hx_, hy, manga, piel, lw, mano_col=None, grosor=10.5, abierta=False, dedo=0.0):
    """brazo con codo suave: contorno, manga con degradado y mano redonda"""
    luz, osc, linea = _ob_tonos(manga)
    mx_, my_ = (sx + hx_) / 2, (sy + hy) / 2
    nx, ny = -(hy - sy), (hx_ - sx); d = math.hypot(nx, ny) or 1
    bend = 4.0 * (1 if sx > 0 else -1)
    cx_, cy_ = mx_ + nx / d * bend * (1 if hy > sy else -1), my_ + ny / d * bend
    def camino(cc): cc.move_to(sx, sy); cc.curve_to(cx_, cy_, cx_, cy_, hx_, hy)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if _PLG[0]: _tubo_poligonos(c, camino, grosor, manga)
    else: camino(c); c.set_source_rgba(*linea, 1); c.set_line_width(grosor + lw * 2); c.stroke()
    if not _PLG[0]: camino(c); c.set_source(lgrad(sx - 8, sy - 8, hx_ + 8, hy + 8, [(0, (*luz, 1)), (0.5, (*manga, 1)), (1, (*osc, 1))])); c.set_line_width(grosor); c.stroke()
    mc = mano_col or piel; r = 5.6 if not abierta else 6.4
    if _BLOQUES[0]:                                                # versión de 2002: mano de una pieza, sin dedos (19 dic)
        c.save(); c.translate(hx_, hy); c.rotate(math.atan2(hy - sy, hx_ - sx) - math.pi / 2); c.set_line_join(cairo.LINE_JOIN_MITER)
        for tri, q_ in ((((-5.4, -4), (4.2, -4), (4.2, 8), (-5.4, 8)), 1.0), (((4.2, -4), (7, -5.5), (7, 6), (4.2, 8)), 0.62), (((-5.4, -4), (-2.6, -5.5), (7, -5.5), (4.2, -4)), 1.18), (((-5.4, -1), (-8.4, 1.5), (-7.4, 5), (-5.4, 4)), 0.85)):
            c.new_path(); [c.line_to(*v) for v in tri]; c.close_path(); c.set_source_rgba(*[min(1, v * q_) for v in mc[:3]], 1); c.fill_preserve(); c.set_line_width(0.5); c.stroke()
        c.restore(); return
    _pieza(c, _pe_elipse(hx_, hy, r, r), mc, (hx_ - r, hy - r, hx_ + r, hy + r), lw=lw * 0.8, brillo=False)
    if abierta:   # dedos abiertos (sorpresa / festejo)
        lu, os_, li = _ob_tonos(mc)
        for an in (-0.7, 0.0, 0.7):
            ddx = math.sin(an) * 8; ddy = -math.cos(an) * 8
            c.move_to(hx_, hy); c.line_to(hx_ + ddx, hy + ddy); c.set_source_rgba(*li, 1); c.set_line_width(4.2 if _PLG[0] else 4.2 + lw * 2); c.stroke()
            c.move_to(hx_, hy); c.line_to(hx_ + ddx, hy + ddy); c.set_source_rgba(*mc, 1); c.set_line_width(4.2); c.stroke()
    if dedo:      # índice que apunta
        lu, os_, li = _ob_tonos(mc)
        c.move_to(hx_, hy); c.line_to(hx_ + 9 * dedo, hy - 1); c.set_source_rgba(*li, 1); c.set_line_width(4 if _PLG[0] else 4 + lw * 2); c.stroke()
        c.move_to(hx_, hy); c.line_to(hx_ + 9 * dedo, hy - 1); c.set_source_rgba(*mc, 1); c.set_line_width(4); c.stroke()

def _pe_cara(c, cara, mira, parp, t, piel):
    """cara en unidades de la cabeza (radio 1), igual que criatura() pero con ojos un poco más abajo"""
    iris = (0.09, 0.07, 0.16)
    ey = 0.08; ex = 0.38; r = 0.27 * (1.15 if cara == "sorpresa" else 1.0)
    if _SPRITE[0]:                                                   # cara de sprite: rasgos de 1-2 píxeles, sin medios tonos
        c.set_source_rgba(*iris, 1)
        for sd in (-1, 1):
            if parp < 0.5 or cara in ("contento", "cansado"):
                c.rectangle(sd * ex - 0.14, ey - 0.03, 0.28, 0.11); c.fill()
                if cara == "cansado": c.set_source_rgba(0.42, 0.25, 0.48, 1); c.rectangle(sd * ex - 0.14, ey + 0.13, 0.28, 0.07); c.fill(); c.set_source_rgba(*iris, 1)
            elif cara == "concentrado":
                c.rectangle(sd * ex - 0.08, ey - 0.08, 0.17, 0.22); c.fill()
                c.rectangle(sd * ex - 0.18, ey - 0.27, 0.34, 0.09); c.fill()             # ceja baja: pensando
            else:
                hh = 0.36 if cara == "sorpresa" else 0.3
                c.rectangle(sd * ex - 0.08 + mira * 0.05, ey - hh / 2, 0.17, hh); c.fill()
                c.set_source_rgba(1, 1, 1, 1); c.rectangle(sd * ex - 0.08 + mira * 0.05, ey - hh / 2, 0.08, 0.09); c.fill()
                c.set_source_rgba(*iris, 1)
        if cara == "enojo":
            for sd in (-1, 1): c.move_to(sd * (ex + 0.18), ey - 0.3); c.line_to(sd * (ex - 0.14), ey - 0.2); c.set_line_width(0.12); c.stroke()
        my = 0.5
        if cara == "sorpresa": c.rectangle(-0.08, my - 0.06, 0.16, 0.2); c.set_source_rgba(0.32, 0.07, 0.12, 1); c.fill()
        elif cara in ("feliz", "contento"):
            c.rectangle(-0.2, my - 0.04, 0.4, 0.1); c.rectangle(-0.12, my + 0.04, 0.24, 0.08); c.set_source_rgba(0.32, 0.07, 0.12, 1); c.fill()
        elif cara in ("enojo", "triste"): c.rectangle(-0.15, my + 0.02, 0.3, 0.09); c.fill()
        else: c.rectangle(-0.12, my, 0.24, 0.08); c.fill()
        return
    if cara == "confundido":
        _cr_ojo(c, -ex, ey, r * 1.1, mira, parp, iris, "neutral", -1); _cr_ojo(c, ex, ey + 0.02, r * 0.82, mira, parp, iris, "neutral", 1)
    else:
        _cr_ojo(c, -ex, ey, r, mira, parp, iris, cara, -1); _cr_ojo(c, ex, ey, r, mira, parp, iris, cara, 1)
    if cara == "cansado":                                            # párpados a media asta y ojeras (21 dic)
        cae_ = 0.52 + 0.08 * math.sin(t * 1.3)
        for sd in (-1, 1):
            c.save(); c.arc(sd * ex, ey, r * 1.04, 0, 2 * math.pi); c.clip()
            c.rectangle(sd * ex - r * 1.1, ey - r * 1.1, r * 2.2, r * 2.2 * cae_); c.set_source_rgba(*_mezcla(piel, (0.3, 0.2, 0.35), 0.12), 1); c.fill(); c.restore()
            c.move_to(sd * ex - r * 1.05, ey - r * 1.1 + r * 2.2 * cae_); c.line_to(sd * ex + r * 1.05, ey - r * 1.1 + r * 2.2 * cae_)
            c.set_source_rgba(*iris, 1); c.set_line_width(0.07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            for j, al in ((0, 0.6), (1, 0.35)):
                c.arc(sd * ex, ey + r * 0.15 + j * 0.09, r * (1.0 + 0.1 * j), math.pi * 0.2, math.pi * 0.8)
                c.set_source_rgba(0.42, 0.25, 0.48, al); c.set_line_width(0.075); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*_mezcla(piel, iris, 0.75), 1); c.set_line_width(0.085)
    cejas = {"cansado": (0.08, -0.03), "enojo": (-0.06, 0.09), "concentrado": (-0.04, 0.06), "triste": (0.07, -0.08), "sorpresa": (-0.09, -0.09),
             "feliz": (-0.02, -0.03), "contento": (-0.02, -0.03), "neutral": (0.0, 0.0)}
    yb = ey - r - 0.13
    if cara in cejas:
        yo, yi = cejas[cara]
        for sd in (-1, 1): c.move_to(sd * (ex + 0.18), yb + yo); c.line_to(sd * (ex - 0.14), yb + yi); c.stroke()
    elif cara == "confundido":
        c.move_to(-ex - 0.2, yb - 0.06); c.line_to(-ex + 0.16, yb - 0.16); c.stroke()
        c.move_to(ex - 0.16, yb + 0.04); c.line_to(ex + 0.2, yb + 0.04); c.stroke()
    my = 0.5; c.set_source_rgba(*iris, 1); c.set_line_width(0.07)
    if cara in ("feliz", "contento"):
        c.move_to(-0.2, my - 0.03); c.curve_to(-0.1, my + 0.18, 0.1, my + 0.18, 0.2, my - 0.03); c.close_path()
        c.set_source_rgba(0.32, 0.07, 0.12, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.set_line_width(0.05); c.stroke()
        c.save(); c.move_to(-0.2, my - 0.03); c.curve_to(-0.1, my + 0.18, 0.1, my + 0.18, 0.2, my - 0.03); c.clip()
        c.arc(0, my + 0.18, 0.1, 0, 2 * math.pi); c.set_source_rgba(1, 0.45, 0.5, 1); c.fill(); c.restore()
    elif cara == "sorpresa":
        c.save(); c.translate(0, my + 0.04); c.scale(0.09, 0.12); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.32, 0.07, 0.12, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.set_line_width(0.05); c.stroke()
    elif cara in ("enojo", "triste"):
        c.move_to(-0.15, my + 0.1); c.curve_to(-0.07, my - 0.02, 0.07, my - 0.02, 0.15, my + 0.1); c.stroke()
    elif cara in ("confundido", "mareado", "cansado"):
        c.move_to(-0.17, my + 0.05)
        for i in range(1, 13): c.line_to(-0.17 + 0.34 * i / 12, my + 0.05 + 0.03 * math.sin(i * 1.6))
        c.stroke()
    elif cara == "concentrado":
        c.move_to(-0.09, my + 0.05); c.line_to(0.09, my + 0.05); c.stroke()
    else:
        c.move_to(-0.11, my + 0.04); c.curve_to(-0.05, my + 0.1, 0.05, my + 0.1, 0.11, my + 0.04); c.stroke()
    if cara in ("feliz", "contento", "sorpresa", "neutral"):
        for sd in (-1, 1):
            c.save(); c.translate(sd * 0.62, 0.38); c.scale(0.15, 0.085); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(1, 0.45, 0.55, 0.42); c.fill()
    if cara in ("concentrado", "triste"):
        dx, dy = (0.82, -0.45) if cara == "concentrado" else (-ex - 0.05, ey + r + 0.12 + 0.15 * ((t * 0.8) % 1))
        c.move_to(dx, dy - 0.14); c.curve_to(dx + 0.09, dy - 0.02, dx + 0.08, dy + 0.07, dx, dy + 0.07)
        c.curve_to(dx - 0.08, dy + 0.07, dx - 0.09, dy - 0.02, dx, dy - 0.14); c.close_path()
        c.set_source_rgba(0.6, 0.88, 1, 0.95); c.fill_preserve(); c.set_source_rgba(0.2, 0.4, 0.7, 1); c.set_line_width(0.03); c.stroke()

def _pe_prop(c, prop, x, y, lw, t, arriba=False):
    """objeto del oficio en la mano (x, y); todos genéricos"""
    P = _pieza
    if prop == "hamburguesa":                                       # 21 dic: se la lleva a la boca con gesto="come"
        c.save(); c.translate(x, y - 4); c.scale(0.115, 0.115); _hamb_capas(c, 0, 0, t, 0.0); c.restore(); return
    if prop == "pesa":                                              # mancuerna en la mano
        c.save(); c.translate(x, y); c.rotate(0.15)
        c.move_to(-13, 0); c.line_to(13, 0); c.set_source_rgba(0.2, 0.2, 0.3, 1); c.set_line_width(4.2); c.stroke()
        c.move_to(-13, 0); c.line_to(13, 0); c.set_source_rgba(0.78, 0.8, 0.88, 1); c.set_line_width(2.4); c.stroke()
        for sd in (-1, 1): P(c, _pe_traza_rr(sd * 12 - 3.5, -9, 7, 18, 2.5), hx("3A3F62"), (sd * 12 - 4, -9, sd * 12 + 4, 9), lw=lw * 0.8, brillo=True)
        c.restore(); return
    if prop == "llave":
        c.save(); c.translate(x, y); c.rotate(2.75 if not arriba else -0.2)
        P(c, _pe_traza_rr(-2.6, -30, 5.2, 30, 2.4), hx("B8C4E0"), (-3, -30, 3, 0), lw=lw * 0.8, brillo=False)
        def boca(cc):
            cc.new_sub_path(); cc.arc(0, -33, 7.5, 0, 2 * math.pi); cc.new_sub_path()
            cc.rectangle(-2.6, -44, 5.2, 9)
        c.save(); c.push_group(); P(c, _pe_elipse(0, -33, 7.5, 7.5), hx("B8C4E0"), (-8, -41, 8, -25), lw=lw * 0.8, brillo=False)
        c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(-2.8, -44, 5.6, 9.5); c.fill(); c.pop_group_to_source(); c.paint(); c.restore()
        c.restore()
    elif prop == "espada":
        c.save(); c.translate(x, y); c.rotate(0.25 if not arriba else -0.1)
        def hoja(cc): cc.move_to(-3.2, -6); cc.line_to(-3.2, -44); cc.line_to(0, -50); cc.line_to(3.2, -44); cc.line_to(3.2, -6); cc.close_path()
        P(c, hoja, hx("DDE6F5"), (-3, -50, 3, -6), lw=lw * 0.8, brillo=False)
        c.move_to(0, -8); c.line_to(0, -44); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(1.0); c.stroke()
        P(c, _pe_traza_rr(-9, -8, 18, 4.2, 2), hx("FFC23A"), (-9, -8, 9, -4), lw=lw * 0.8, brillo=False)
        P(c, _pe_traza_rr(-2.4, -4, 4.8, 10, 2), hx("8A4A2A"), (-2, -4, 2, 6), lw=lw * 0.8, brillo=False)
        c.restore()
    elif prop == "lupa":
        c.save(); c.translate(x, y); c.rotate(0.6)
        P(c, _pe_traza_rr(-2.4, -2, 4.8, 15, 2.2), hx("8A4A2A"), (-2, -2, 2, 13), lw=lw * 0.8, brillo=False)
        P(c, _pe_elipse(0, -11, 10, 10), hx("FFC23A"), (-10, -21, 10, -1), lw=lw * 0.8, brillo=False)
        c.arc(0, -11, 7.2, 0, 2 * math.pi); c.set_source(rgrad(-2, -14, 0, 8, [(0, (0.85, 0.97, 1, 1)), (1, (0.45, 0.75, 0.95, 1))])); c.fill()
        c.save(); c.translate(-2.5, -14); c.rotate(-0.6); c.scale(3, 1.4); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
        c.restore()
    elif prop == "prismaticos":
        for sd in (-1, 1):
            P(c, _pe_traza_rr(x + sd * 6.5 - 5, y - 9, 10, 15, 3.5), hx("3A3F5C"), (x - 12, y - 9, x + 12, y + 6), lw=lw * 0.8, brillo=False)
            c.arc(x + sd * 6.5, y + 4, 3.4, 0, 2 * math.pi); c.set_source(rgrad(x + sd * 6.5 - 1, y + 3, 0, 3.4, [(0, (0.7, 0.95, 1, 1)), (1, (0.2, 0.5, 0.8, 1))])); c.fill()
        P(c, _pe_traza_rr(x - 2.5, y - 5, 5, 7, 1.5), hx("55703A"), (x - 3, y - 5, x + 3, y + 2), lw=lw * 0.6, brillo=False)
    elif prop == "katana":   # empuñadura sobre el hombro (la espada va en la espalda)
        pass
    elif prop == "matraz":
        def fr(cc):
            cc.move_to(x - 3.4, y - 22); cc.line_to(x - 3.4, y - 13); cc.line_to(x - 12, y + 2); cc.curve_to(x - 13, y + 6, x - 10, y + 7, x - 7, y + 7)
            cc.line_to(x + 7, y + 7); cc.curve_to(x + 10, y + 7, x + 13, y + 6, x + 12, y + 2); cc.line_to(x + 3.4, y - 13); cc.line_to(x + 3.4, y - 22); cc.close_path()
        P(c, fr, hx("D8F0FF"), (x - 13, y - 22, x + 13, y + 7), lw=lw * 0.8, brillo=False)
        c.save(); fr(c); c.clip(); c.rectangle(x - 14, y - 4 + 0.8 * math.sin(t * 6), 28, 12)
        c.set_source(lgrad(0, y - 4, 0, y + 8, [(0, (0.45, 1.0, 0.55, 0.95)), (1, (0.15, 0.75, 0.35, 0.95))])); c.fill()
        for i in range(3):
            u = (t * 0.9 + i * 0.33) % 1
            c.arc(x - 5 + i * 5, y + 5 - u * 12, 1.4 + 0.6 * i % 2, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * (1 - u)); c.fill()
        c.restore()
        c.move_to(x - 8, y - 6); c.line_to(x - 4, y - 12); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(1.4); c.stroke()
    elif prop == "sarten":
        c.save(); c.translate(x, y); c.rotate(-0.35)
        P(c, _pe_traza_rr(-2.2, -4, 22, 4.6, 2.2), hx("8A4A2A"), (-2, -4, 20, 1), lw=lw * 0.8, brillo=False)
        P(c, _pe_elipse(-14, -2, 13, 6.5), hx("4A4E6A"), (-27, -8, -1, 5), lw=lw * 0.8, brillo=False)
        c.save(); c.translate(-14, -3.4); c.scale(10, 4.2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.15, 0.16, 0.25, 1); c.fill()
        c.restore()
    elif prop == "tablilla":
        c.save(); c.translate(x, y); c.rotate(-0.12)
        P(c, _pe_traza_rr(-11, -16, 22, 28, 2.5), hx("C8662A"), (-11, -16, 11, 12), lw=lw * 0.8, brillo=False)
        c.rectangle(-8.5, -12.5, 17, 22); c.set_source_rgba(0.97, 0.97, 1, 1); c.fill()
        for i in range(4): c.rectangle(-6.5, -8.5 + i * 4.6, 13 - (i % 2) * 4, 1.6); c.set_source_rgba(0.45, 0.5, 0.7, 1); c.fill()
        P(c, _pe_traza_rr(-5, -18.5, 10, 4.5, 1.5), hx("B8C4E0"), (-5, -19, 5, -14), lw=lw * 0.6, brillo=False)
        c.restore()
    elif prop == "cetro":
        P(c, _pe_traza_rr(x - 2, y - 30, 4, 40, 2), hx("FFC23A"), (x - 2, y - 30, x + 2, y + 10), lw=lw * 0.8, brillo=False)
        P(c, _pe_elipse(x, y - 33, 6, 6), hx("FF4D5E"), (x - 6, y - 39, x + 6, y - 27), lw=lw * 0.8, brillo=False)
        c.arc(x - 1.8, y - 35, 1.6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    elif prop == "escudo":
        P(c, _pe_elipse(x, y, 15, 15), hx("C8662A"), (x - 15, y - 15, x + 15, y + 15), lw=lw * 0.9, brillo=False)
        for an in (0, math.pi / 2): c.move_to(x + 13.5 * math.cos(an), y + 13.5 * math.sin(an)); c.line_to(x - 13.5 * math.cos(an), y - 13.5 * math.sin(an))
        c.set_source_rgba(0.4, 0.2, 0.1, 0.6); c.set_line_width(1.2); c.stroke()
        c.arc(x, y, 13.5, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.78, 0.88, 1); c.set_line_width(2.4); c.stroke()
        P(c, _pe_elipse(x, y, 4.5, 4.5), hx("B8C4E0"), (x - 5, y - 5, x + 5, y + 5), lw=lw * 0.6, brillo=False)

def _pe_sombrero(c, som, lw, t, pelo):
    """lo que va encima de la cabeza (cabeza = círculo de radio 22 en (0, -74))"""
    P = _pieza; hy = -74
    if som == "casco_obra":
        def f(cc): cc.move_to(-21, hy - 6); cc.curve_to(-21, hy - 34, 21, hy - 34, 21, hy - 6); cc.close_path()
        P(c, f, hx("FFC23A"), (-21, hy - 30, 21, hy - 6), lw=lw)
        P(c, _pe_traza_rr(-27, hy - 9, 54, 6.5, 3), hx("F2A93A"), (-27, hy - 9, 27, hy - 2), lw=lw, brillo=False)
        P(c, _pe_traza_rr(-3.5, hy - 31, 7, 23, 3), hx("FFD866"), (-3, hy - 31, 3, hy - 8), lw=lw * 0.7, brillo=False)
    elif som == "yelmo":
        def f(cc): cc.move_to(-24, hy + 10); cc.curve_to(-26, hy - 34, 26, hy - 34, 24, hy + 10); cc.line_to(17, hy + 10); cc.line_to(17, hy - 8); cc.line_to(-17, hy - 8); cc.line_to(-17, hy + 10); cc.close_path()
        P(c, f, hx("C9D3EC"), (-26, hy - 32, 26, hy + 10), lw=lw)
        P(c, _pe_traza_rr(-19, hy - 12, 38, 5.5, 2.5), hx("8E9AB8"), (-19, hy - 12, 19, hy - 6), lw=lw * 0.8, brillo=False)
        sw = math.sin(t * 2.4) * 2.5   # penacho que se mece
        def pl(cc): cc.move_to(-3, hy - 21); cc.curve_to(-6 + sw, hy - 50, 12 + sw, hy - 54, 20 + sw * 1.4, hy - 40); cc.curve_to(10 + sw, hy - 42, 4, hy - 36, 4, hy - 21); cc.close_path()
        P(c, pl, hx("2FA3E6"), (-6, hy - 54, 20, hy - 28), lw=lw * 0.9, brillo=False)
    elif som == "salacot":
        P(c, _pe_elipse(0, hy - 10, 33, 7), hx("B89A5A"), (-33, hy - 17, 33, hy - 3), lw=lw, brillo=False)
        def f(cc): cc.move_to(-21, hy - 10); cc.curve_to(-21, hy - 38, 21, hy - 38, 21, hy - 10); cc.close_path()
        P(c, f, hx("E6CF96"), (-21, hy - 34, 21, hy - 10), lw=lw)
        P(c, _pe_traza_rr(-21, hy - 15, 42, 4.5, 2), hx("8A5A3A"), (-21, hy - 15, 21, hy - 11), lw=lw * 0.7, brillo=False)
    elif som == "casco":
        def f(cc): cc.move_to(-25, hy - 4); cc.curve_to(-25, hy - 38, 25, hy - 38, 25, hy - 4); cc.close_path()
        P(c, f, hx("6E8A4A"), (-25, hy - 34, 25, hy - 4), lw=lw)
        for i, (px, py) in enumerate(((-12, hy - 22), (6, hy - 26), (14, hy - 12), (-4, hy - 12))):
            c.save(); c.translate(px, py); c.rotate(i); c.scale(5, 3); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.3, 0.38, 0.2, 0.55); c.fill()
        c.move_to(-21, hy - 4); c.curve_to(-20, hy + 16, -12, hy + 22, -8, hy + 22); c.set_source_rgba(0.3, 0.25, 0.15, 1); c.set_line_width(1.6); c.stroke()
    elif som == "capucha":   # la capucha se dibuja antes que la cara (ver persona); aquí el nudo y las cintas
        sw = math.sin(t * 3.0) * 3
        for d_, ln in ((1, 0), (1, 6)):
            def cinta(cc, ln=ln):
                cc.move_to(20, hy - 14); cc.curve_to(32, hy - 18 + ln, 36 + sw, hy - 8 + ln, 44 + sw, hy - 2 + ln * 1.5)
                cc.line_to(41 + sw, hy + 3 + ln * 1.5); cc.curve_to(33, hy - 3 + ln, 28, hy - 10 + ln, 20, hy - 8); cc.close_path()
            P(c, cinta, hx("FF4D5E"), (20, hy - 18, 44, hy + 8), lw=lw * 0.8, brillo=False)
    elif som == "pelo_loco":
        for i, (px, py, r) in enumerate(((-22, hy - 6, 9), (-17, hy - 20, 10), (-4, hy - 27, 10), (10, hy - 25, 10), (21, hy - 13, 9), (24, hy, 7), (-25, hy + 6, 6))):
            P(c, _pe_elipse(px, py + math.sin(t * 3 + i) * 0.8, r, r), pelo, (px - r, py - r, px + r, py + r), lw=lw * 0.8, brillo=False)
    elif som == "gorro_piloto":
        def f(cc): cc.move_to(-23, hy + 12); cc.curve_to(-26, hy - 34, 26, hy - 34, 23, hy + 12); cc.line_to(17, hy + 14); cc.line_to(18, hy - 6); cc.curve_to(10, hy - 14, -10, hy - 14, -18, hy - 6); cc.line_to(-17, hy + 14); cc.close_path()
        P(c, f, hx("9C5A32"), (-26, hy - 32, 26, hy + 14), lw=lw)
        for sd in (-1, 1):   # gafas sobre la frente
            P(c, _pe_elipse(sd * 9, hy - 17, 8.5, 7), hx("C8662A"), (sd * 9 - 9, hy - 24, sd * 9 + 9, hy - 10), lw=lw * 0.8, brillo=False)
            c.save(); c.translate(sd * 9, hy - 17); c.scale(6, 4.8); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source(rgrad(sd * 9 - 2, hy - 19, 0, 6, [(0, (0.75, 0.97, 1, 1)), (1, (0.25, 0.6, 0.85, 1))])); c.fill()
            c.arc(sd * 9 - 2, hy - 19, 1.5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    elif som == "gorro_chef":
        def f(cc):
            cc.move_to(-17, hy - 14); cc.curve_to(-30, hy - 22, -28, hy - 48, -12, hy - 46); cc.curve_to(-8, hy - 62, 10, hy - 62, 13, hy - 46)
            cc.curve_to(30, hy - 48, 30, hy - 22, 17, hy - 14); cc.close_path()
        P(c, f, hx("F4F6FB"), (-30, hy - 60, 30, hy - 14), lw=lw)
        P(c, _pe_traza_rr(-19, hy - 19, 38, 10, 3), hx("E1E6F2"), (-19, hy - 19, 19, hy - 9), lw=lw * 0.8, brillo=False)
    elif som == "lentes":
        for sd in (-1, 1):
            c.save(); c.translate(sd * 8.4, hy + 1.8); c.new_sub_path(); _pe_traza_rr(-6.5, -5.5, 13, 11, 3)(c); c.restore()
            c.set_source_rgba(0.1, 0.08, 0.18, 1); c.set_line_width(1.8); c.stroke()
        c.move_to(-2, hy + 1); c.line_to(2, hy + 1); c.stroke()
    elif som == "vendas":                                          # zombi: venda en la frente, costura y ojeras
        P(c, _pe_traza_rr(-22.5, hy - 14, 45, 6.5, 2), hx("F2E6D0"), (-22, hy - 14, 22, hy - 7), lw=lw * 0.8, brillo=False)
        c.move_to(-21, hy - 8); c.line_to(-5, hy - 14); c.move_to(6, hy - 8); c.line_to(20, hy - 13); c.set_source_rgba(0.6, 0.5, 0.42, 1); c.set_line_width(1); c.stroke()
        for sd in (-1, 1): c.save(); c.translate(sd * 8, hy + 8.6); c.scale(5.4, 1.5); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.set_source_rgba(0.35, 0.2, 0.5, 0.75); c.fill()
        c.move_to(12, hy + 13); c.line_to(18, hy + 9); c.set_source_rgba(0.3, 0.16, 0.42, 1); c.set_line_width(1.2); c.stroke()
        for i in range(3): c.move_to(12.6 + i * 2, hy + 10.5 - i * 1.3); c.line_to(14 + i * 2, hy + 14 - i * 1.3); c.stroke()
        for i, dx in enumerate((-12, -4, 5, 13)): c.move_to(dx - 3, hy - 18); c.line_to(dx + (2 if i % 2 else -3), hy - 29 + 3 * (i % 2)); c.line_to(dx + 4, hy - 19); c.close_path(); c.set_source_rgba(0.14, 0.08, 0.24, 1); c.set_line_width(2.4); c.stroke_preserve(); c.set_source_rgba(*_mezcla(pelo, (0.7, 0.5, 1), 0.25), 1); c.fill()
    elif som == "audifonos":
        for w_, cc_ in ((7.4, (0.12, 0.06, 0.2)), (4.4, hx("FF5D8F")[:3])): c.new_path(); c.arc(0, hy + 1, 24.5, math.pi * 1.04, math.pi * 1.96); c.set_source_rgba(*cc_, 1); c.set_line_width(w_); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        for sd in (-1, 1): P(c, _pe_traza_rr(sd * 24 - 5, hy - 7, 10, 17, 4), hx("FF5D8F"), (sd * 24 - 5, hy - 7, sd * 24 + 5, hy + 10), lw=lw * 0.9, brillo=False)
    elif som == "corona":
        def f(cc):
            cc.move_to(-17, hy - 12); cc.line_to(-19, hy - 32); cc.line_to(-9, hy - 23); cc.line_to(0, hy - 37); cc.line_to(9, hy - 23)
            cc.line_to(19, hy - 32); cc.line_to(17, hy - 12); cc.close_path()
        P(c, f, hx("FFC23A"), (-19, hy - 37, 19, hy - 12), lw=lw)
        for px, col in ((-9, hx("FF4D5E")), (0, hx("4FB8FF")), (9, hx("3BE38A"))):
            c.arc(px, hy - 17, 2.4, 0, 2 * math.pi); c.set_source_rgba(*col[:3], 1); c.fill()
            c.arc(px - 0.8, hy - 17.8, 0.8, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    elif som == "cuernos":
        for sd in (-1, 1):
            def cu(cc, sd=sd):
                cc.move_to(sd * 18, hy - 14); cc.curve_to(sd * 30, hy - 18, sd * 36, hy - 30, sd * 34, hy - 44)
                cc.curve_to(sd * 28, hy - 32, sd * 24, hy - 26, sd * 16, hy - 24); cc.close_path()
            P(c, cu, hx("F2E6C8"), (sd * 16 if sd > 0 else -36, hy - 44, 36 if sd > 0 else -16, hy - 14), lw=lw * 0.9, brillo=False)
        def f(cc): cc.move_to(-23, hy - 4); cc.curve_to(-23, hy - 36, 23, hy - 36, 23, hy - 4); cc.close_path()
        P(c, f, hx("9AA6C0"), (-23, hy - 32, 23, hy - 4), lw=lw)
        P(c, _pe_traza_rr(-24, hy - 8, 48, 6, 2.5), hx("C8662A"), (-24, hy - 8, 24, hy - 2), lw=lw * 0.8, brillo=False)

def persona(F, oficio="civil", x=540, y=1500, tam=520, col=None, cara="feliz", gesto="quieto", t=0.0, lt=None, k=1.0, a=1.0,
            piel=None, pelo=None, mira=None, camina=0.0, salto=0.0, prop=True, cuerpo=0.0, musculo=0.0):
    """persona genérica por oficio, con el acabado del canal (ver el comentario de arriba).
    En escenas RETRO sale como SPRITE de juego (14 dic, pedido de Dany): ver _persona_sprite.
    cuerpo (21 dic): -1 flaco · 0 normal · 1 gordo (panza, cachetes, papada, piernas y brazos gruesos); se puede animar.
    musculo (21 dic): 0 → 1 hombros anchos, cintura en V, pecho y bíceps marcados. cara="cansado": párpados caídos y ojeras."""
    if k <= 0.01 or a <= 0.01: return
    if RETRO["on"] and _NITIDO[0] is not None and RETRO.get("sprite", True) and not _SPRITE[0]:
        return _persona_sprite(F, oficio, x, y, tam, col, cara, gesto, t, lt, k, a, piel, pelo, mira, camina, salto, prop, cuerpo, musculo)
    gg = max(0.0, min(1.2, cuerpo)); ff = max(0.0, min(1.0, -cuerpo)); mm = max(0.0, min(1.0, musculo))   # complexión (21 dic)
    if lt is None: lt = t
    o = OFICIOS.get(oficio, OFICIOS["civil"])
    ropa = _ob_col(col) if col is not None else o["ropa"][:3]
    ropa2 = o["ropa2"][:3]; camisa = o.get("camisa", ropa)[:3]
    pi = PIEL.get(piel or o["piel"], PIEL["media"])[:3]
    pe = PELO.get(pelo or o["pelo"], PELO["cafe"])[:3]
    s = tam / 100.0; lw = 1.25
    fase = (sum(map(ord, oficio)) % 7) * 0.9
    resp = 0.0 if _SPRITE[0] else math.sin(2 * math.pi * t / 1.8 + fase)   # un sprite no "respira" (las filas parpadearían)
    tb = (t + fase) % 3.3; parp = 1.0 - (1 - abs(tb - 0.07) / 0.07) if tb < 0.14 else 1.0
    if gesto == "guardia" and mira is None: mira = 0.85 if x < W / 2 else -0.85     # en guardia mira al centro (26 dic)
    if mira is None: mira = 0.4 * math.sin(t * 0.7 + fase)
    g_in = ease(lt / 0.25)                                         # el gesto entra en 0.25 s
    if gesto == "festeja": salto = max(salto, abs(math.sin(lt * 5.5)) * 0.9)
    if gesto == "sorpresa": salto = max(salto, 0.6 * math.sin(math.pi * min(1, lt / 0.35)))
    if gesto == "baila": salto = max(salto, 0.35 * abs(math.sin(lt * 7.5)))   # rebota al ritmo (19 dic)
    if gesto == "guardia": salto = max(salto, 0.28 * abs(math.sin(lt * 6.2)))    # rebote de pelea en las puntas (26 dic)
    alto = salto * 14
    if _PATAS[0]: camina = max(camina, 1.6 * _PATAS[0])            # de cabeza: patalea
    paso = math.sin(t * 9) * camina + (0.8 * math.sin(lt * 7.5) if gesto == "baila" else 0)
    if _SPRITE[0]: paso = (1, 0, -1, 0)[int(math.floor(t * 8 + 1e-6)) % 4] * camina   # ciclo de 4 cuadros, como un juego
    c = F.c
    if not _SPRITE[0]: _ob_sombra(c, x, y + 2 * s, 30 * s * k * (1 - 0.25 * salto) * (1 + 0.35 * gg + 0.15 * mm), 6 * s * k * (1 - 0.25 * salto), a)
    c.save(); c.translate(x, y - alto * s); c.scale(s * k, s * k)
    if gesto == "baila" and not _SPRITE[0]: c.rotate(0.085 * math.sin(lt * 7.5)); c.transform(cairo.Matrix(1, 0, 0.09 * math.sin(lt * 7.5 + 0.9), 1, 0, 0))   # caderas
    c.scale(1 + 0.012 * resp - 0.04 * salto, 1 - 0.012 * resp + 0.05 * salto)
    c.push_group()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    # espada de la ninja en la espalda (detrás de todo)
    if oficio == "ninja" and prop:
        c.save(); c.translate(-14, -50); c.rotate(-0.75)
        _pieza(c, _pe_traza_rr(-2.6, -4, 5.2, 44, 2.4), hx("2A2238"), (-3, -4, 3, 40), lw=lw * 0.8, brillo=False)
        _pieza(c, _pe_traza_rr(-2.4, -18, 4.8, 13, 2), hx("FF4D5E"), (-2, -18, 2, -5), lw=lw * 0.8, brillo=False)
        _pieza(c, _pe_traza_rr(-7, -6, 14, 3.5, 1.5), hx("FFC23A"), (-7, -6, 7, -2), lw=lw * 0.7, brillo=False)
        c.restore()
    # capa del rey (detrás del cuerpo)
    if oficio == "rey":
        sw = math.sin(t * 2) * 1.5
        def capa(cc): cc.move_to(-17, -52); cc.curve_to(-30, -30, -32 + sw, -10, -30 + sw, -2); cc.line_to(30 + sw, -2); cc.curve_to(32 + sw, -10, 30, -30, 17, -52); cc.close_path()
        _pieza(c, capa, hx("E03A4E"), (-32, -52, 32, -2), lw=lw, brillo=False)
    if oficio in _LARGO: _melena(c, pe, lw, t, -74)
    # piernas y zapatos (paso en su lugar con 'camina')
    lx_ = 8.5 + 4.5 * gg + 2.5 * mm - 1.6 * ff; lw_ = 11.6 * (1 + 0.55 * gg + 0.3 * mm - 0.28 * ff)
    for sd in (-1, 1):
        lift = max(0.0, paso * sd) * 4
        _pieza(c, _pe_traza_rr(sd * lx_ - lw_ / 2, -20, lw_, 16 - lift, 4.5 + 1.5 * gg), ropa2, (sd * lx_ - lw_ / 2 - 0.2, -20, sd * lx_ + lw_ / 2 + 0.2, -4), lw=lw, brillo=False)
        zap = hx("3A2A28") if oficio not in ("ninja",) else hx("2C3060")
        if oficio == "caballero": zap = hx("8E9AB8")
        zap = _ZAPATO.get(oficio, zap)                               # 24 dic: botas y sandalias por oficio
        zx_ = sd * (lx_ + 1.5)
        _pieza(c, _pe_elipse(zx_, -3.8 - lift, 8.8 + 1.5 * gg, 4.6), zap, (zx_ - 9, -9 - lift, zx_ + 9, 1 - lift), lw=lw, brillo=False)
    # torso
    sh_ = 15 + 2 * gg + 8 * mm - 3 * ff; pe_ = 20 + 3 * gg + 8 * mm - 3.5 * ff         # hombro y pecho
    pz_ = 21 + 17 * gg - 4 * mm - 4 * ff; bt_ = 14 + 11 * gg - 2 * mm - 2.5 * ff; by_ = -14 + 3 * gg   # panza y orilla de abajo
    def torso(cc):
        if not (gg or mm or ff):
            cc.move_to(-15, -54); cc.curve_to(-19, -54, -20, -50, -20, -46); cc.line_to(-21, -20); cc.curve_to(-21, -15, -18, -14, -14, -14)
            cc.line_to(14, -14); cc.curve_to(18, -14, 21, -15, 21, -20); cc.line_to(20, -46); cc.curve_to(20, -50, 19, -54, 15, -54); cc.close_path(); return
        cc.move_to(-sh_, -54); cc.curve_to(-pe_ + 1, -54, -pe_, -50, -pe_, -46)
        cc.curve_to(-pe_ - 0.3 * (pz_ - pe_), -38, -pz_, -34, -pz_, -25); cc.curve_to(-pz_, -17 + 3 * gg, -bt_ - 5, by_, -bt_, by_)
        cc.line_to(bt_, by_); cc.curve_to(bt_ + 5, by_, pz_, -17 + 3 * gg, pz_, -25); cc.curve_to(pz_, -34, pe_ + 0.3 * (pz_ - pe_), -38, pe_, -46)
        cc.curve_to(pe_, -50, pe_ - 1, -54, sh_, -54); cc.close_path()
    wx_ = max(pz_, pe_) + 1 if (gg or mm or ff) else 21
    _pieza(c, torso, ropa, (-wx_, -54, wx_, by_), lw=lw)
    c.save(); torso(c); c.clip()                         # detalles de la ropa por oficio
    c.save(); c.scale(max(pz_, pe_) / 21.0, 1)           # los detalles se estiran con el cuerpo (21 dic)
    if oficio == "plomero":
        c.rectangle(-22, -56, 44, 12); c.set_source_rgba(*camisa, 1); c.fill()
        for sd in (-1, 1): c.rectangle(sd * 11 - 3, -56, 6, 16); c.set_source_rgba(*ropa, 1); c.fill()
        for sd in (-1, 1): c.arc(sd * 11, -42, 2.1, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.78, 0.88, 1); c.fill()
        c.rectangle(-22, -24, 44, 5); c.set_source_rgba(0.45, 0.28, 0.18, 1); c.fill()                    # cinturón de herramientas
        for i, px in enumerate((-15, -7, 9)): c.rectangle(px, -24, 5, 8 + i % 2 * 2); c.set_source_rgba(0.6, 0.38, 0.22, 1); c.fill()
    elif oficio == "caballero":
        for yy in (-44, -34, -24): c.move_to(-20, yy); c.curve_to(-8, yy + 3, 8, yy + 3, 20, yy); c.set_source_rgba(0.35, 0.4, 0.55, 0.6); c.set_line_width(1.2); c.stroke()
        c.rectangle(-22, -24, 44, 5); c.set_source_rgba(0.45, 0.28, 0.18, 1); c.fill()
        c.arc(0, -21.5, 2.6, 0, 2 * math.pi); c.set_source_rgba(1, 0.76, 0.23, 1); c.fill()
    elif oficio == "explorador":
        for sd in (-1, 1): c.rectangle(sd * 9 - 5, -46, 10, 8); c.set_source_rgba(0.55, 0.42, 0.25, 0.7); c.fill()
        c.move_to(-14, -54); c.line_to(0, -45); c.line_to(14, -54); c.set_source_rgba(0.85, 0.25, 0.2, 1); c.set_line_width(5); c.stroke()
        c.rectangle(-22, -22, 44, 4); c.set_source_rgba(0.45, 0.28, 0.18, 1); c.fill()
        c.move_to(-16, -54); c.line_to(-20, -20); c.set_source_rgba(0.45, 0.3, 0.2, 1); c.set_line_width(3); c.stroke()   # correa de la mochila
    elif oficio == "soldado":
        for i in range(7):
            c.save(); c.translate(-16 + (i * 13) % 34, -50 + (i * 7) % 32); c.rotate(i * 0.9); c.scale(5, 2.8); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.3, 0.4, 0.22, 0.55); c.fill()
        c.rectangle(-22, -22, 44, 5); c.set_source_rgba(0.3, 0.25, 0.15, 1); c.fill()
        for sd in (-1, 1): c.rectangle(sd * 9 - 4.5, -47, 9, 7); c.set_source_rgba(0.35, 0.45, 0.25, 0.9); c.fill()
    elif oficio == "ninja":
        c.move_to(-20, -50); c.line_to(0, -32); c.line_to(20, -50); c.set_source_rgba(0.2, 0.22, 0.45, 1); c.set_line_width(2); c.stroke()
        c.rectangle(-22, -26, 44, 6); c.set_source_rgba(1, 0.3, 0.37, 1); c.fill()
    elif oficio == "cientifico":
        c.move_to(-7, -55); c.line_to(0, -40); c.line_to(7, -55); c.close_path(); c.set_source_rgba(*camisa, 1); c.fill()
        c.move_to(-1.2, -50); c.line_to(1.2, -50); c.line_to(2.5, -36); c.line_to(0, -33); c.line_to(-2.5, -36); c.close_path(); c.set_source_rgba(0.95, 0.35, 0.4, 1); c.fill()
        c.move_to(0, -40); c.line_to(0, -14); c.set_source_rgba(0.7, 0.75, 0.85, 1); c.set_line_width(1.2); c.stroke()
        c.rectangle(-17, -42, 8, 7); c.set_source_rgba(0.82, 0.86, 0.95, 1); c.fill()
        c.rectangle(-15, -46, 1.4, 6); c.set_source_rgba(0.3, 0.5, 1, 1); c.fill()
    elif oficio == "piloto":
        c.move_to(-21, -54); c.curve_to(-10, -46, 10, -46, 21, -54); c.line_to(21, -58); c.line_to(-21, -58); c.close_path(); c.set_source_rgba(0.96, 0.92, 0.82, 1); c.fill()
        c.move_to(0, -48); c.line_to(0, -14); c.set_source_rgba(0.35, 0.2, 0.12, 1); c.set_line_width(1.5); c.stroke()
        for sd in (-1, 1): c.rectangle(sd * 10 - 4, -36, 8, 6); c.set_source_rgba(0.5, 0.28, 0.16, 1); c.fill()
    elif oficio == "cocinero":
        for sd in (-1, 1):
            for yy in (-44, -34, -24): c.arc(sd * 6, yy, 1.8, 0, 2 * math.pi); c.set_source_rgba(0.6, 0.65, 0.8, 1); c.fill()
        c.move_to(-12, -55); c.curve_to(-6, -47, 6, -47, 12, -55); c.set_source_rgba(1, 0.3, 0.37, 1); c.set_line_width(5); c.stroke()
    elif oficio == "director":
        c.move_to(-7, -55); c.line_to(0, -46); c.line_to(7, -55); c.close_path(); c.set_source_rgba(0.97, 0.97, 1, 1); c.fill()
        for yy in range(-44, -16, 6): c.move_to(-21, yy); c.line_to(21, yy); c.set_source_rgba(0.25, 0.45, 0.85, 0.5); c.set_line_width(1.2); c.stroke()
    elif oficio == "rey":
        c.rectangle(-22, -22, 44, 4.5); c.set_source_rgba(1, 0.76, 0.23, 1); c.fill()
        c.move_to(-17, -54); c.curve_to(-8, -46, 8, -46, 17, -54); c.line_to(17, -58); c.line_to(-17, -58); c.close_path(); c.set_source_rgba(0.97, 0.97, 1, 1); c.fill()
        for px in (-11, -3, 5, 13): c.arc(px, -51, 0.9, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.1, 0.15, 1); c.fill()
    elif oficio == "vikingo":
        c.move_to(-21, -54); c.line_to(-21, -14); c.line_to(-12, -14); c.line_to(-8, -54); c.close_path(); c.set_source_rgba(0.75, 0.6, 0.42, 1); c.fill()
        c.move_to(21, -54); c.line_to(21, -14); c.line_to(12, -14); c.line_to(8, -54); c.close_path(); c.fill()
        c.rectangle(-22, -24, 44, 5); c.set_source_rgba(0.3, 0.2, 0.12, 1); c.fill()
        c.rectangle(-3.5, -25, 7, 7); c.set_source_rgba(0.75, 0.78, 0.88, 1); c.fill()
    elif oficio == "zombi":                                        # ropa rota: jirones abajo, parche y piel que asoma
        c.move_to(-22, -13)
        for i in range(8): c.line_to(-21 + i * 6, -22 + 7 * (i % 2))
        c.line_to(22, -13); c.close_path(); c.set_source_rgba(*ropa2, 1); c.fill()
        c.move_to(4, -46); c.line_to(14, -43); c.line_to(11, -38); c.line_to(16, -33); c.line_to(6, -35); c.close_path(); c.set_source_rgba(*pi, 1); c.fill()
        c.rectangle(-16, -42, 11, 10); c.set_source_rgba(0.35, 0.62, 0.78, 1); c.fill()
        for i in range(4): c.move_to(-17 + i * 3.6, -44); c.line_to(-16 + i * 3.6, -40); c.set_source_rgba(1, 0.95, 0.85, 1); c.set_line_width(1); c.stroke()
    elif oficio == "programador":                                  # sudadera: cierre, cordones y bolsa
        c.move_to(-15, -54); c.curve_to(-9, -42, 9, -42, 15, -54); c.set_source_rgba(*_mezcla(ropa, (0, 0, 0.1), 0.4), 1); c.set_line_width(5); c.stroke()
        for sd in (-1, 1): c.move_to(sd * 5, -47); c.line_to(sd * 5.5, -37); c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(1.7); c.stroke()
        c.move_to(-12, -16); c.line_to(-9, -27); c.line_to(9, -27); c.line_to(12, -16); c.set_source_rgba(*_mezcla(ropa, (0, 0, 0.1), 0.4), 1); c.set_line_width(1.8); c.stroke()
    elif oficio in _ROPA_NUEVA: _ropa_nueva(c, oficio, ropa, ropa2)      # 18 dic (24 dic: también astronauta, romano, general)
    elif oficio == "civil":
        c.move_to(-8, -55); c.curve_to(-6, -48, 6, -48, 8, -55); c.set_source_rgba(*_mezcla(ropa, (1, 1, 1), 0.35), 1); c.set_line_width(2.4); c.stroke()
    c.restore()
    if gg > 0.05:                                        # panza: brillo redondo, sombra abajo y tela que jala
        lu_, os_, li_ = _ob_tonos(ropa)
        c.save(); c.translate(0, -26); c.scale(pz_ * 0.85, 12 + 4 * gg); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source(rgrad(-pz_ * 0.3, -32, 2, pz_ * 1.1, [(0, (*lu_, 0.55 * min(1, gg))), (1, (*lu_, 0))])); c.fill()
        c.move_to(-pz_, by_ - 3); c.curve_to(-pz_ * 0.5, by_ + 3, pz_ * 0.5, by_ + 3, pz_, by_ - 3); c.line_to(pz_, by_ + 4); c.line_to(-pz_, by_ + 4); c.close_path()
        c.set_source_rgba(*os_, 0.45 * min(1, gg)); c.fill()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*li_, 0.45 * min(1, gg)); c.set_line_width(1.1)
        for sd in (-1, 1): c.move_to(sd * pz_ * 0.95, -36); c.curve_to(sd * pz_ * 0.75, -34, sd * pz_ * 0.6, -31, sd * pz_ * 0.5, -27); c.stroke()
        if gg > 0.6: c.arc(0, -22, 1.3, 0, 2 * math.pi); c.set_source_rgba(*os_, min(1, (gg - 0.6) * 3)); c.fill()   # ombligo que asoma
    if mm > 0.05:                                        # pecho y abdomen marcados
        lu_, os_, li_ = _ob_tonos(ropa)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(1.3)
        for sd in (-1, 1):
            c.move_to(sd * 2, -46); c.curve_to(sd * pe_ * 0.4, -35, sd * pe_ * 0.8, -36, sd * pe_ * 0.9, -44); c.set_source_rgba(*li_, 0.7 * mm); c.stroke()
            c.move_to(sd * pe_ * 0.75, -48); c.curve_to(sd * pe_ * 0.45, -50, sd * pe_ * 0.2, -49, sd * 3, -47); c.set_source_rgba(*lu_, 0.55 * mm); c.stroke()
        c.move_to(0, -44); c.line_to(0, -18); c.set_source_rgba(*li_, 0.5 * mm); c.stroke()
        for yy in (-31, -24): c.move_to(-6, yy); c.line_to(6, yy); c.set_source_rgba(*li_, 0.35 * mm); c.stroke()
    c.restore()
    # brazos según el gesto (la mano derecha de la pantalla lleva el objeto)
    swing = math.sin(t * 1.8 + fase) * 1.2 - paso * 3
    off_ = 10 * gg + 7 * mm - 2.5 * ff                                # brazos por fuera de la panza o los hombros (21 dic)
    quieto = {1: (25 + off_, -26 + swing), -1: (-25 - off_, -26 - swing)}
    pos = {1: (25, -26 + swing), -1: (-25, -26 - swing)}; abiertas = set(); dedo = 0.0
    if gesto == "saluda": pos[1] = (37 + math.sin(lt * 11) * 4, -80)
    elif gesto == "apunta":
        d = 1 if (mira or 0) >= 0 else -1; pos[d] = (d * 44, -54); dedo = d
    elif gesto == "sorpresa": pos = {1: (38, -80), -1: (-38, -80)}; abiertas = {1, -1}
    elif gesto == "piensa": pos[1] = (7, -58); pos[-1] = (-2, -34)
    elif gesto == "festeja": pos = {1: (40, -88), -1: (-40, -88)}; abiertas = {1, -1}
    elif gesto == "sostiene": pos = {1: (12, -36), -1: (-12, -36)}
    elif gesto == "zombi": pos = {1: (36, -54 + 2.5 * math.sin(t * 3)), -1: (15, -50 + 2.5 * math.sin(t * 3 + 1))}; abiertas = {1, -1}
    elif gesto == "teclea": pos = {1: (14, -37 + 2.2 * (math.sin(t * 21) > 0)), -1: (-12, -37 + 2.2 * (math.sin(t * 17 + 1) > 0))}
    elif gesto == "maneja": m_ = 2 * math.sin(t * 2.6); pos = {1: (33, -44 + m_), -1: (21, -38 - m_)}                              # manos en el volante (18 dic)
    elif gesto == "corre": m_ = math.sin(t * 13); pos = {1: (29, -42 + 11 * m_), -1: (-29, -42 - 11 * m_)}
    elif gesto == "baila":                                                                                                          # un brazo arriba y el otro abajo, alternando (19 dic)
        m_ = max(-1, min(1, 1.6 * math.sin(lt * 7.5))); pos = {sd: (sd * (31 + 7 * sd * m_), -56 - 32 * sd * m_) for sd in (-1, 1)}
    elif gesto == "levanta":                                                                                                         # sube y baja una barra con pesas (21 dic)
        m_ = 0.5 - 0.5 * math.cos(lt * 3.2); pos = {sd: (sd * 31, -78 - 30 * m_) for sd in (-1, 1)}
    elif gesto == "guardia":                                                                                                         # puños arriba, uno adelante (26 dic)
        d = 1 if x < W / 2 else -1; b_ = 2.2 * math.sin(lt * 6.2); pos = {d: (d * 36, -52 + b_), -d: (d * 15, -45 + b_)}
    elif gesto == "come":                                                                                                            # se lleva la mano a la boca y mastica (21 dic)
        m_ = max(0.0, math.sin(lt * 4.5)); pos[1] = (10 + 6 * (1 - m_), -60 + 10 * (1 - m_))
    if off_ and gesto != "maneja": pos = {sd: ((p_[0] + sd * off_) if abs(p_[0]) > 14 else p_[0], p_[1]) for sd, p_ in pos.items()}
    brazos = {}
    for sd in (-1, 1):
        q = quieto[sd]; p = pos[sd]
        brazos[sd] = (lerp(q[0], p[0], g_in), lerp(q[1], p[1], g_in))
    manga = ropa if oficio not in ("plomero",) else camisa
    guante = hx("8E9AB8")[:3] if oficio == "caballero" else (hx("2C3060")[:3] if oficio == "ninja" else None)
    if oficio in _GUANTE: guante = _GUANTE[oficio][:3]
    hy_ = -74
    # cabeza: orejas, cara, pelo / sombrero
    def dibuja_cabeza():
        if oficio == "ninja":   # capucha que cubre todo menos la franja de los ojos
            _pieza(c, _pe_elipse(0, hy_, 24, 23.5), ropa, (-24, hy_ - 23, 24, hy_ + 23), lw=lw)
            def franja(cc): _pe_traza_rr(-18, hy_ - 9, 36, 17, 8)(cc)
            _pieza(c, franja, pi, (-18, hy_ - 9, 18, hy_ + 8), lw=lw * 0.8, brillo=False)
            c.save(); c.translate(0, hy_ - 2); c.scale(21, 21); _cr_ojo(c, -0.38, 0.06, 0.3, mira, parp, (0.09, 0.07, 0.16), cara if cara in ("contento", "concentrado", "mareado") else "neutral", -1)
            _cr_ojo(c, 0.38, 0.06, 0.3, mira, parp, (0.09, 0.07, 0.16), cara if cara in ("contento", "concentrado", "mareado") else "neutral", 1)
            if cara in ("enojo", "concentrado", "sorpresa", "triste"):
                yo, yi = {"enojo": (-0.06, 0.12), "concentrado": (-0.04, 0.08), "sorpresa": (-0.12, -0.12), "triste": (0.08, -0.08)}[cara]
                c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.09, 0.07, 0.16, 1); c.set_line_width(0.08)
                for sd in (-1, 1): c.move_to(sd * 0.56, -0.28 + yo); c.line_to(sd * 0.22, -0.28 + yi); c.stroke()
            c.restore()
            _pe_sombrero(c, "capucha", lw, t, pe); return
        cw_ = 22 + 4.5 * gg - 2 * ff; ox_ = cw_ - 0.5
        if gg > 0.25:                                    # papada
            _pieza(c, _pe_elipse(0, hy_ + 17 + 2 * gg, 13 + 6 * gg, 5 + 4 * gg), pi, (-19, hy_ + 10, 19, hy_ + 28), lw=lw, brillo=False)
        for sd in (-1, 1): _pieza(c, _pe_elipse(sd * ox_, hy_ + 3, 4.5, 5.5), pi, (sd * ox_ - 5, hy_ - 3, sd * ox_ + 5, hy_ + 9), lw=lw, brillo=False)
        if oficio == "vikingo":   # barba grande detrás de la cara
            def barba(cc): cc.move_to(-20, hy_ + 2); cc.curve_to(-22, hy_ + 30, -8, hy_ + 36, 0, hy_ + 38); cc.curve_to(8, hy_ + 36, 22, hy_ + 30, 20, hy_ + 2); cc.close_path()
            _pieza(c, barba, pe, (-22, hy_ + 2, 22, hy_ + 38), lw=lw, brillo=False)
        _pieza(c, _pe_elipse(0, hy_ + 1.5 * gg, cw_, 21.5 + 1.5 * gg), pi, (-cw_, hy_ - 21, cw_, hy_ + 21 + 2 * gg), lw=lw)
        if gg > 0.05:                                    # cachetes inflados con brillo
            for sd in (-1, 1):
                c.save(); c.translate(sd * (cw_ - 7), hy_ + 9); c.scale(7 * gg + 1, 5.5 * gg + 1); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                c.set_source_rgba(*_mezcla(pi, (1, 0.5, 0.55), 0.22), min(1, gg * 1.4)); c.fill()
        if ff > 0.3:                                     # cachetes hundidos
            for sd in (-1, 1): c.move_to(sd * 15, hy_ + 4); c.curve_to(sd * 13, hy_ + 9, sd * 13, hy_ + 12, sd * 15, hy_ + 15); c.set_source_rgba(*_ob_tonos(pi)[1], 0.6 * ff); c.set_line_width(1.2); c.stroke()
        # pelo debajo del sombrero (flequillo)
        som = o["som"]
        if som not in ("pelo_loco",) and oficio not in ("caballero", "piloto"):
            def fleco(cc):
                cc.move_to(-21, hy_ - 2); cc.curve_to(-23, hy_ - 26, 23, hy_ - 26, 21, hy_ - 2)
                cc.curve_to(14, hy_ - 12, 4, hy_ - 9, -2, hy_ - 13); cc.curve_to(-9, hy_ - 8, -16, hy_ - 9, -21, hy_ - 2); cc.close_path()
            _pieza(c, fleco, pe, (-23, hy_ - 24, 23, hy_ - 2), lw=lw * 0.9)
        c.save(); c.translate(0, hy_); c.scale(21, 21); _pe_cara(c, cara, mira, parp, t, pi); c.restore()
        if oficio == "vikingo":   # bigote encima de la boca, que no tape la boca
            for sd in (-1, 1):
                def big(cc, sd=sd): cc.move_to(0, hy_ + 7); cc.curve_to(sd * 6, hy_ + 4, sd * 13, hy_ + 6, sd * 15, hy_ + 11); cc.curve_to(sd * 9, hy_ + 9, sd * 4, hy_ + 10, 0, hy_ + 9); cc.close_path()
                _pieza(c, big, pe, (min(0, sd * 15), hy_ + 4, max(0, sd * 15), hy_ + 11), lw=lw * 0.7, brillo=False)
        if som: _pe_sombrero(c, som, lw, t, pe)
    # orden: brazo de atrás (si cruza), cabeza, brazos
    if gesto == "levanta":                                                                                                           # barra detrás de la cabeza y de las manos: sube por encima del gorro
        (ax_, ay_), (bx_, by2_) = brazos[-1], brazos[1]; c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(ax_ - 22, ay_); c.line_to(bx_ + 22, by2_); c.set_source_rgba(0.2, 0.2, 0.3, 1); c.set_line_width(4.4); c.stroke()
        c.move_to(ax_ - 22, ay_); c.line_to(bx_ + 22, by2_); c.set_source_rgba(0.78, 0.8, 0.88, 1); c.set_line_width(2.6); c.stroke()
        for px_, py_ in ((ax_ - 18, ay_), (bx_ + 18, by2_)):
            for dd, hh in ((0, 15), (5 if px_ > 0 else -5, 11)):
                _pieza(c, _pe_traza_rr(px_ + dd - 2.6, py_ - hh, 5.2, hh * 2, 2.2), hx("3A3F62"), (px_ + dd - 3, py_ - hh, px_ + dd + 3, py_ + hh), lw=lw * 0.8, brillo=False)
    dibuja_cabeza()
    hom_ = 17 + 3 * gg + 8.5 * mm - 2.5 * ff; gro_ = 10.5 * (1 + 0.4 * gg + 0.5 * mm - 0.3 * ff)
    for sd in (-1, 1):
        hx_, hy2 = brazos[sd]
        _pe_brazo(c, sd * hom_, -49, hx_, hy2, manga, pi, lw, mano_col=guante, grosor=gro_, abierta=(sd in abiertas and g_in > 0.5), dedo=(dedo if sd == dedo else 0))
        if mm > 0.05:                                    # bíceps que se infla
            bx2, by3 = lerp(sd * hom_, hx_, 0.32), lerp(-49, hy2, 0.32) - 1
            _pieza(c, _pe_elipse(bx2, by3, gro_ * (0.45 + 0.35 * mm), gro_ * (0.38 + 0.3 * mm)), manga, (bx2 - gro_, by3 - gro_, bx2 + gro_, by3 + gro_), lw=lw * 0.8, brillo=True)
    # escudo del caballero en el brazo izquierdo de la pantalla
    if oficio == "caballero" and prop and gesto not in ("sorpresa", "festeja"):
        lx, ly = brazos[-1]
        _pieza(c, _pe_elipse(lx - 4, ly - 4, 14, 16), hx("4F8BFF"), (lx - 18, ly - 20, lx + 10, ly + 12), lw=lw)
        _estrella_camino(c, lx - 4, ly - 4, 7.5); c.set_source_rgba(1, 0.85, 0.35, 1); c.fill()
    # objeto del oficio en la mano derecha de la pantalla
    if isinstance(prop, str): o = dict(o, prop=prop)               # prop="lupa": cualquier persona con cualquier objeto (19 dic)
    if prop and o["prop"] and o["prop"] != "katana" and gesto not in ("sorpresa", "saluda", "piensa", "apunta", "levanta"):
        if oficio == "caballero" and gesto == "festeja": hx_, hy2 = brazos[1]; _pe_prop(c, "espada", hx_, hy2, lw, t, arriba=True)
        elif gesto == "festeja": pass
        else:
            hx_, hy2 = brazos[1]
            if o["prop"] in ("escudo", "escudo_romano"): hx_, hy2 = brazos[-1]; hx_ -= 4
            if o["prop"] == "prismaticos": hx_, hy2 = (0, -38) if gesto == "sostiene" else (hx_, hy2)
            _pe_prop(c, o["prop"], hx_, hy2, lw, t)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()

# ---------- modo RETRO para toda la escena (13 dic 2026, director de arte; pedido de Dany, PRIORIDAD 0A) ----------
# Para juegos retro (NES, Game Boy, arcade): con una línea en el guion,  motor.RETRO["on"] = True
# todo lo que dibuja la escena (fondos, criatura(), persona(), animal(), objetos, figuras a mano) sale en PIXEL ART:
#   · se baja la resolución a bloques de RETRO["pixel"] px (8 = 135 × 240 "píxeles") y se agranda sin suavizado
#   · los colores se reducen: RETRO["paleta"] = "niveles" (por defecto: 8 niveles por canal, colores fieles a la escena),
#     "escena" (paleta corta de 28: 8 colores
#     fijos del canal + 4 tonos de piel + 16 sacados de la misma escena, así conserva su identidad) o 16 / 24 (paletas fijas del canal),
#     con un tramado ordenado suave en los degradados (como en las consolas de 8 bits)
#   · contorno de 1 píxel en un tono oscuro del mismo color (no negro puro) alrededor de las figuras claras
#   · la escena se anima a saltos (RETRO["fps"] = 12 dibujos por segundo)
# NO toca la mascota, el texto del gancho, los subtítulos ni el logo (se dibujan después, nítidos). El texto que la
# escena escribe con texto() o chip() también queda nítido encima del pixel art (la placa sí sale en píxeles).
# El volumen suave (VOLUMEN) se apaga en las escenas retro (en pixel art la luz va en la paleta).
RETRO = {"on": False, "pixel": 8, "paleta": "niveles", "fps": 12, "contorno": 1.0, "tramado": 0.35, "limpio": True}
_RETRO_PAL = {
    16: ["0B0A1A", "1E1B3A", "3A2E6B", "6A3FB5", "B07CFF", "FF6FB0", "FF4D5E", "FF9A3D", "FFD447", "FFF3D6",
         "FFFFFF", "2FA37A", "6FF2A8", "2EC5E6", "3F6FE0", "8E9AB8"],
    24: ["0B0A1A", "1E1B3A", "2A2550", "3A2E6B", "6A3FB5", "B07CFF", "FF6FB0", "C2185B", "FF4D5E", "B5462E",
         "FF9A3D", "FFD447", "FFF3D6", "FFFFFF", "1F6B4A", "2FA37A", "6FF2A8", "2EC5E6", "1E3F99", "3F6FE0",
         "9FD8FF", "8E9AB8", "4A4E6A", "C8A06A"],
}
_BAYER4 = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) + 0.5) / 16 - 0.5

def _retro_px():
    p = int(_MUNDO[0] or RETRO.get("pixel", 10))          # en una toma con mundo_pixel() todo usa la misma cuadrícula (20 dic)
    ok = [d for d in (6, 8, 10, 12, 15, 20, 24, 30) if W % d == 0 and H % d == 0]
    return min(ok, key=lambda d: abs(d - p))

_RETRO_CACHE = {}
def _retro_paleta(e):
    """paleta de la escena: 8 colores fijos del canal + 4 tonos de piel + 16 sacados de la propia escena (dibujada en el 20, 50 y 85 % de
    su duración, siempre igual: así no parpadea entre cuadros ni entre procesos)"""
    if e is None: return None
    key = e["id"]
    if key in _RETRO_CACHE: return _RETRO_CACHE[key]
    ims = []
    for f in (0.2, 0.5, 0.85):
        tt = e["ini"] + (e["fin"] - e["ini"]) * f; Fx = Fr(); _ESCENAS[e["id"]](Fx, tt, tt - e["ini"], e); Fx.surf.flush()
        ims.append(np.ndarray((H, W, 4), np.uint8, Fx.surf.get_data())[::6, ::6, [2, 1, 0]].copy())
    im = Image.fromarray(np.concatenate(ims, 0)).quantize(colors=16, method=Image.Quantize.MEDIANCUT)
    pq = np.array(im.getpalette()[:48], np.float32).reshape(16, 3)
    base = np.array([[int(hh[i:i + 2], 16) for i in (0, 2, 4)] for hh in _RETRO_PAL[16][:3] + ["FFFFFF", "FFF3D6", "FFD447", "FF4D5E", "2EC5E6",
                                                                                "FFD9B8", "E8AE7E", "C07A4C", "8A5232"]], np.float32)   # + tonos de piel
    _RETRO_CACHE[key] = np.concatenate([base, pq], 0); return _RETRO_CACHE[key]

def _retro_limpio(blk, sm, w, h):
    """15 dic (director de arte): cada bloque toma UN color de los que tiene, no la mezcla. Donde hay un borde, el bloque es o la
    figura o el contorno (antes salía un promedio sucio y el contorno se cortaba: "dibujo amateur"). Devuelve también qué
    bloques son tinta (contorno oscuro ya dibujado)."""
    L = blk[..., 0] * 0.11 + blk[..., 1] * 0.59 + blk[..., 2] * 0.30
    lo, hi = L.min(-1), L.max(-1)
    mid = (lo + hi) / 2; osc = L < mid[..., None]; fo = osc.mean(-1)
    borde = (hi - lo) > 42
    n_o = np.maximum(osc.sum(-1), 1)[..., None]; n_c = np.maximum((~osc).sum(-1), 1)[..., None]
    c_o = (blk * osc[..., None]).sum(2) / n_o; c_c = (blk * ~osc[..., None]).sum(2) / n_c
    linea = lo < 46                                          # hay tinta: basta con que ocupe 2 de cada 5 partes
    usa_o = fo >= np.where(linea, 0.40, 0.5)
    # línea clara fina (marco de un chip, cadena, rayo): ningún vecino es claro → se conserva aunque ocupe poco del bloque
    Lb = np.pad(L.mean(-1), 1, mode="edge")
    claros = sum((Lb[1 + dy:h + 1 + dy, 1 + dx:w + 1 + dx] > mid).astype(np.int8) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)
    usa_o &= ~((claros <= 1) & (fo < 0.85))
    out = np.where((borde & usa_o)[..., None], c_o, np.where(borde[..., None], c_c, sm))
    lum = out[..., 0] * 0.11 + out[..., 1] * 0.59 + out[..., 2] * 0.30
    tinta = (lum < 50) & borde & usa_o
    # motas: un bloque solo, muy distinto de sus 8 vecinos que son todos parecidos entre sí → toma el color de ellos
    p = np.pad(out[..., :3], ((1, 1), (1, 1), (0, 0)), mode="edge")
    vs = np.stack([p[1 + dy:h + 1 + dy, 1 + dx:w + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx], 2)
    m = vs.mean(2); disp = np.abs(vs - m[:, :, None]).max((2, 3)); dif = np.abs(out[..., :3] - m).max(-1)
    sola = (disp < 26) & (dif > 34) & (lum < 150)
    out[..., :3] = np.where(sola[..., None], m, out[..., :3])
    return out, tinta

def _retro_rampa(rgb, n=11):
    """colores por RAMPAS: se redondea el brillo (con tramado) y se conserva el tono; antes cada canal (rojo, verde, azul) se
    redondeaba por su cuenta y el fondo azul salía salpicado de puntos morados y verdes"""
    rgb = np.clip(rgb, 0, 255); v = rgb.max(-1, keepdims=True)
    nv = np.round(np.minimum(1, (v / 255) ** 0.7 * 1.04) * n) / n; nv = nv ** (1 / 0.7) * 255     # 1.04: fondos un poco más vivos
    prop = rgb / np.maximum(v, 1); prop = np.round(prop ** RETRO.get("viveza", 1.12) * 12) / 12                  # 12 pasos de saturación: tonos estables
    return prop * nv

def _retro(F, e=None):
    """pasa a pixel art lo que la escena dibujó en F (antes de la mascota y el gancho)"""
    p = _retro_px(); w, h = W // p, H // p
    F.surf.flush()
    arr = np.ndarray((H, W, 4), np.uint8, F.surf.get_data())
    blk = arr.reshape(h, p, w, p, 4).transpose(0, 2, 1, 3, 4).reshape(h, w, p * p, 4).astype(np.float32)
    sm = blk.mean(axis=2)                                                           # promedio de cada bloque (BGRA)
    sm0 = sm.copy()
    # las líneas finas y claras (rayas, números, brillos) no se pierden: si un bloque tiene un color MÁS CLARO que resalta
    # (≥ 15 % del bloque) y que se aleja más de lo que lo rodea que el promedio, el bloque toma ese color (las líneas
    # oscuras finas no, porque se volverían barras gruesas)
    dd = np.sqrt(((blk[:, :, :, :3] - sm[:, :, None, :3]) ** 2).sum(-1))
    j = dd.argmax(-1); out_c = np.take_along_axis(blk, j[:, :, None, None], 2)[:, :, 0]
    frac = (np.sqrt(((blk[:, :, :, :3] - out_c[:, :, None, :3]) ** 2).sum(-1)) < 50).mean(-1)
    pad = np.pad(sm[:, :, :3], ((1, 1), (1, 1), (0, 0)), mode="edge")
    nb = sum(pad[1 + dy:h + 1 + dy, 1 + dx:w + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) / 9
    lum_ = lambda v: v[..., 0] * 0.11 + v[..., 1] * 0.59 + v[..., 2] * 0.3       # (BGR)
    usa = (dd.max(-1) > 60) & (frac >= 0.15) & (lum_(out_c) > lum_(sm)) & (np.sqrt(((out_c[:, :, :3] - nb) ** 2).sum(-1)) > np.sqrt(((sm[:, :, :3] - nb) ** 2).sum(-1)) + 20)
    sm = np.where(usa[:, :, None], out_c, sm)
    limpio = RETRO.get("limpio", True)
    if limpio: sm, tinta_ = _retro_limpio(blk, sm, w, h)                            # bordes nítidos y contornos sin cortes (15 dic)
    al = sm[:, :, 3:4]
    rgb = sm[:, :, [2, 1, 0]] / np.maximum(al, 1) * 255.0                          # quitar alfa premultiplicado
    pal = _retro_paleta(e) if RETRO.get("paleta") == "escena" else None
    if pal is None and RETRO.get("paleta") != "niveles": pal = np.array([[int(hh[i:i + 2], 16) for i in (0, 2, 4)] for hh in _RETRO_PAL[16 if RETRO.get("paleta", 24) == 16 else 24]], np.float32)
    if RETRO.get("tramado", 1.0) > 0:
        by = np.tile(_BAYER4, (h // 4 + 1, w // 4 + 1))[:h, :w][:, :, None]
        liso = (dd.max(-1) < 45)[:, :, None]                                         # tramado solo en degradados lisos
        rgb = rgb + by * 14 * RETRO["tramado"] * liso
    if RETRO.get("paleta") == "niveles" and limpio: q = _retro_rampa(rgb)
    elif RETRO.get("paleta") == "niveles":
        n_ = 8; q = np.round(np.clip(rgb, 0, 255) / 255 * (n_ - 1)) / (n_ - 1) * 255   # 8 niveles por canal
    else:   # color más cercano de la paleta (pesos de luminancia para que no se vaya al gris)
        wts = np.array([0.35, 0.45, 0.2], np.float32)
        d = (((rgb[:, :, None, :] - pal[None, None, :, :]) ** 2) * wts).sum(-1)
        idx = d.argmin(-1); q = pal[idx]
    if RETRO.get("contorno", 1.0) > 0:
        lum = (q * np.array([0.3, 0.59, 0.11], np.float32)).sum(-1)
        pad = np.pad(lum, 1, mode="edge")
        vec_min = np.minimum.reduce([pad[:-2, 1:-1], pad[2:, 1:-1], pad[1:-1, :-2], pad[1:-1, 2:]])
        borde = (lum - vec_min) > 70                                               # figura clara junto a fondo oscuro
        # no oscurecer líneas finas (quedarían negras): exige al menos 3 vecinos claros
        vec = np.stack([pad[:-2, 1:-1], pad[2:, 1:-1], pad[1:-1, :-2], pad[1:-1, 2:]], -1)
        nclaro = (vec > lum[:, :, None] - 40).sum(-1)
        borde &= nclaro >= 3
        if limpio:                                                                 # si ya tiene contorno dibujado, no poner otro a medias
            pt = np.pad(tinta_, 1, mode="edge")
            borde &= vec_min < 70                                                  # solo contra fondo oscuro, no entre dos colores de la figura
            borde &= ~(pt[:-2, 1:-1] | pt[2:, 1:-1] | pt[1:-1, :-2] | pt[1:-1, 2:])
        borde &= lum < 205                                                         # blancos (ojos, brillos) quedan limpios
        osc = q * 0.42 + np.array([12, 6, 30], np.float32) * 0.58 * 0.5
        f = RETRO["contorno"]
        q = np.where(borde[:, :, None], q * (1 - f) + osc * f, q)
    spr = _SPR_BUF[0]                       # sprites de persona: sus colores exactos, sin tramado ni recolor (14 dic)
    if spr is not None:
        sp = spr[:h, :w].astype(np.float32)
        ok = (sp[:, :, 3] == 255) & (sm0[:, :, 3] > 250) & (np.abs(sm0[:, :, :3] - sp[:, :, :3]).max(-1) < 6)
        q = np.where(ok[:, :, None], sp[:, :, [2, 1, 0]], q)
    big = np.repeat(np.repeat(q, p, axis=0), p, axis=1)
    alb = np.repeat(np.repeat(al, p, axis=0), p, axis=1)
    out = np.empty((H, W, 4), np.uint8)
    out[:, :, [2, 1, 0]] = np.clip(big * alb / 255.0, 0, 255).astype(np.uint8)
    out[:, :, 3] = np.clip(alb[:, :, 0], 0, 255).astype(np.uint8)
    arr[:] = out
    F.surf.mark_dirty()
    # el resplandor neón también a bloques (más grandes), para que no se vea suave encima del pixel art
    F.gs.flush()
    g = np.ndarray((H, W, 4), np.uint8, F.gs.get_data())
    gs = g.astype(np.float32).reshape(h, p, w, p, 4).mean(axis=(1, 3))
    g[:] = np.repeat(np.repeat(gs, p, axis=0), p, axis=1).astype(np.uint8)
    F.gs.mark_dirty()

def _dibuja_escena(F, e, t):
    """dibuja la escena e en F en el tiempo t (en modo RETRO: a saltos y en píxeles)"""
    _AHORA[0], _AHORA[1] = e, t
    _MUNDO[0] = 0
    if POLIGONOS["on"] and not RETRO["on"]: return _escena_poligonos(F, e, t)
    if RETRO["on"]:
        tq = math.floor(t * RETRO["fps"] + 1e-6) / RETRO["fps"]
        tq = max(tq, e["ini"])
        ov = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); _NITIDO[0] = (F.c, cairo.Context(ov)); _SPR_BUF[0] = None
        z, dx = _cam_auto(e, tq); cx, cy = CAMARA["centro"]
        if z != 1.0 or dx: F.save(); [ (c.translate(cx + dx, cy), c.scale(z, z), c.translate(-cx, -cy)) for c in F.both() ]
        try: _llama_escena(F, e, tq)
        finally:
            _NITIDO[0] = None
            if z != 1.0 or dx: F.restore()
        _retro(F, e)
        if _MUNDO[0]: _rayas_tele(F)
        F.c.save(); F.c.identity_matrix(); F.c.set_source_surface(ov, 0, 0); F.c.paint(); F.c.restore()
    else:
        z, dx = _cam_auto(e, t); cx, cy = CAMARA["centro"]   # cámara viva (14 dic)
        if z != 1.0 or dx: F.save(); [ (c.translate(cx + dx, cy), c.scale(z, z), c.translate(-cx, -cy)) for c in F.both() ]
        try: _llama_escena(F, e, t)
        finally:
            if z != 1.0 or dx: F.restore()
        if _MUNDO[0]: _rayas_tele(F)

# ---------- objetos para los próximos Shorts (13 dic 2026, director de arte; guion de la cola: Zelda y Kioto) ----------
#   reloj_arena(F, x, y_suelo, tam=320, t=0.0, avance=None, k=1.0, a=1.0, col="madera")   avance 0→1 = arena que ya cayó
#   templo(F, x, y_suelo, tam=420, col="rojo", t=0.0, k=1.0, a=1.0, pisos=2)              templo de techos curvos genérico
#   pin(F, x, y_punta, tam=150, col="rojo", t=0.0, k=1.0, a=1.0, cae=None)               marcador de mapa; cae=lt para que caiga con rebote
# Mismo acabado que cartucho()/cofre(); genéricos (ningún templo, mapa ni reloj real o de un juego).
def reloj_arena(F, x, y, tam=320, t=0.0, avance=None, k=1.0, a=1.0, col="madera"):
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "madera"); s = tam / 2
    if avance is None: avance = (t / 4.0) % 1.0
    c = F.c; _ob_sombra(c, x, y, s * 0.9 * k, s * 0.14 * k, a)
    c = _ob_inicio(F, x, y, s, k, a)
    for yy in (-0.12, -2.72):    # tapas de madera
        _pieza(c, _pe_traza_rr(-0.85, yy, 1.7, 0.16 if yy < -1 else 0.12, 0.06), base, (-0.85, yy, 0.85, yy + 0.16), lw=0.035, brillo=False)
    _pieza(c, _pe_traza_rr(-0.95, -0.2, 1.9, 0.2, 0.08), base, (-0.95, -0.2, 0.95, 0), lw=0.035)
    _pieza(c, _pe_traza_rr(-0.95, -2.8, 1.9, 0.2, 0.08), base, (-0.95, -2.8, 0.95, -2.6), lw=0.035)
    for sd in (-1, 1): _pieza(c, _pe_traza_rr(sd * 0.72 - 0.06, -2.62, 0.12, 2.44, 0.05), base, (sd * 0.72 - 0.06, -2.62, sd * 0.72 + 0.06, -0.18), lw=0.03, brillo=False)
    def vidrio(cc):
        cc.move_to(-0.58, -2.6); cc.curve_to(-0.6, -1.9, -0.1, -1.6, -0.08, -1.4); cc.curve_to(-0.1, -1.2, -0.6, -0.9, -0.58, -0.2)
        cc.line_to(0.58, -0.2); cc.curve_to(0.6, -0.9, 0.1, -1.2, 0.08, -1.4); cc.curve_to(0.1, -1.6, 0.6, -1.9, 0.58, -2.6); cc.close_path()
    c.save(); vidrio(c); c.clip()
    arena = hx("FFC94A")[:3]
    ya = lerp(-2.45, -1.45, avance)                                      # arriba queda menos
    c.rectangle(-0.7, ya, 1.4, -1.42 - ya); c.set_source(lgrad(0, ya, 0, -1.4, [(0, (*_mezcla(arena, (1, 1, 1), 0.3), 1)), (1, (*arena, 1))])); c.fill()
    hb = lerp(0.0, 0.85, avance)                                         # montón abajo
    c.move_to(-0.62, -0.2); c.curve_to(-0.4, -0.2 - hb * 0.6, -0.15, -0.2 - hb, 0, -0.2 - hb); c.curve_to(0.15, -0.2 - hb, 0.4, -0.2 - hb * 0.6, 0.62, -0.2); c.close_path()
    c.set_source(lgrad(0, -0.2 - hb, 0, -0.2, [(0, (*_mezcla(arena, (1, 1, 1), 0.25), 1)), (1, (*_mezcla(arena, (0.5, 0.3, 0), 0.3), 1))])); c.fill()
    if avance < 0.99:
        c.rectangle(-0.025, -1.42, 0.05, 1.22 - hb); c.set_source_rgba(*arena, 1); c.fill()
        for i in range(4):
            u = (t * 2.2 + i * 0.25) % 1; c.arc(0.03 * math.sin(i * 7), -1.4 + u * (1.2 - hb), 0.022, 0, 2 * math.pi); c.set_source_rgba(1, 0.95, 0.7, 1); c.fill()
    c.restore()
    vidrio(c); c.set_source_rgba(0.75, 0.9, 1, 0.16); c.fill_preserve(); c.set_source_rgba(0.85, 0.95, 1, 0.9); c.set_line_width(0.04); c.stroke()
    c.save(); c.translate(-0.36, -2.1); c.rotate(0.2); c.scale(0.06, 0.32); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.save(); c.translate(-0.36, -0.75); c.rotate(-0.2); c.scale(0.05, 0.22); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    _ob_fin(c, a)

def templo(F, x, y, tam=420, col="rojo", t=0.0, k=1.0, a=1.0, pisos=2):
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "rojo"); s = tam / 2
    techo = hx("3A3F5C")[:3]; pared = hx("F2E6C8")[:3]
    c = F.c; _ob_sombra(c, x, y, s * 1.05 * k, s * 0.12 * k, a)
    c = _ob_inicio(F, x, y, s, k, a)
    _pieza(c, _pe_traza_rr(-1.0, -0.16, 2.0, 0.16, 0.04), hx("8E9AB8"), (-1, -0.16, 1, 0), lw=0.03, brillo=False)    # base de piedra
    yb = -0.16
    for p in range(pisos):
        w = 0.72 - 0.14 * p; h = 0.5 - 0.06 * p
        _pieza(c, _pe_traza_rr(-w, yb - h, 2 * w, h, 0.03), pared, (-w, yb - h, w, yb), lw=0.03, brillo=False)
        for i in range(-2, 3):                                          # columnas rojas
            px = i * w * 0.45
            _pieza(c, _pe_traza_rr(px - 0.045, yb - h, 0.09, h, 0.02), base, (px - 0.05, yb - h, px + 0.05, yb), lw=0.022, brillo=False)
        if p == 0:
            c.rectangle(-0.16, yb - h * 0.75, 0.32, h * 0.75); c.set_source_rgba(0.25, 0.12, 0.1, 1); c.fill()
            c.rectangle(-0.16, yb - h * 0.75, 0.32, 0.05); c.set_source_rgba(1, 0.8, 0.35, 0.8); c.fill()
        yt = yb - h; ww = w + 0.32
        def roof(cc, yt=yt, ww=ww, w=w):
            cc.move_to(-ww - 0.06, yt + 0.02); cc.curve_to(-ww + 0.18, yt - 0.06, -w + 0.05, yt - 0.18, -w * 0.55, yt - 0.3)
            cc.line_to(w * 0.55, yt - 0.3); cc.curve_to(w - 0.05, yt - 0.18, ww - 0.18, yt - 0.06, ww + 0.06, yt + 0.02)
            cc.curve_to(ww - 0.1, yt + 0.04, ww - 0.2, yt + 0.06, ww - 0.3, yt + 0.05); cc.line_to(-ww + 0.3, yt + 0.05)
            cc.curve_to(-ww + 0.2, yt + 0.06, -ww + 0.1, yt + 0.04, -ww - 0.06, yt + 0.02); cc.close_path()
        _pieza(c, roof, techo, (-ww, yt - 0.3, ww, yt + 0.06), lw=0.03)
        c.move_to(-ww + 0.3, yt + 0.035); c.line_to(ww - 0.3, yt + 0.035); c.set_source_rgba(*base, 1); c.set_line_width(0.035); c.stroke()
        yb = yt - 0.28
    _pieza(c, _pe_traza_rr(-0.03, yb - 0.32, 0.06, 0.34, 0.02), hx("FFC23A"), (-0.03, yb - 0.32, 0.03, yb), lw=0.02, brillo=False)   # remate
    for i in range(3):
        _pieza(c, _pe_elipse(0, yb - 0.08 - i * 0.09, 0.06 - i * 0.012, 0.025), hx("FFC23A"), (-0.06, yb - 0.12 - i * 0.09, 0.06, yb - 0.05 - i * 0.09), lw=0.015, brillo=False)
    _ob_fin(c, a)

def pin(F, x, y, tam=150, col="rojo", t=0.0, k=1.0, a=1.0, cae=None):
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "rojo"); s = tam / 2
    dy, ax_, ay_ = (0.0, 1.0, 1.0) if cae is None else globals()["cae"](cae, alto=420, rebote=0.3, dur=0.4)
    c = F.c; sh = max(0.25, 1 - dy / 420)
    _ob_sombra(c, x, y, s * 0.45 * k * sh, s * 0.13 * k * sh, a * sh)
    c.save(); c.translate(x, y - dy); c.scale(s * k * ax_, s * k * ay_); c.push_group()
    def gota(cc):
        cc.move_to(0, 0); cc.curve_to(-0.2, -0.45, -0.72, -0.85, -0.72, -1.4); cc.curve_to(-0.72, -1.82, -0.4, -2.12, 0, -2.12)
        cc.curve_to(0.4, -2.12, 0.72, -1.82, 0.72, -1.4); cc.curve_to(0.72, -0.85, 0.2, -0.45, 0, 0); cc.close_path()
    _pieza(c, gota, base, (-0.72, -2.12, 0.72, 0), lw=0.07)
    _pieza(c, _pe_elipse(0, -1.42, 0.3, 0.3), hx("FFF3D6"), (-0.3, -1.72, 0.3, -1.12), lw=0.05, brillo=False)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    if cae is not None and 0 < cae - 0.4 < 0.6:        # onda en el suelo al caer
        u = (cae - 0.4) / 0.6
        c.save(); c.translate(x, y); c.scale(1, 0.3); c.arc(0, 0, s * (0.3 + 1.2 * u), 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*base, 0.7 * (1 - u)); c.set_line_width(5); c.stroke()

NEURONAS = None
def red_neuronal(F, t, k, cx=W / 2, cy=980):
    global NEURONAS
    if NEURONAS is None:
        r = np.random.default_rng(11); pts = []
        for i in range(26):
            a = r.uniform(0, 2 * math.pi); d = r.uniform(120, 560)
            pts.append((cx + math.cos(a) * d * 0.95, cy + math.sin(a) * d * 1.25, r.uniform(0, 1)))
        ed = []
        for i, p in enumerate(pts):
            ds = sorted(range(len(pts)), key=lambda j: (pts[j][0] - p[0]) ** 2 + (pts[j][1] - p[1]) ** 2)[1:4]
            for j in ds:
                if (j, i) not in ed: ed.append((i, j))
        NEURONAS = (pts, ed)
    pts, ed = NEURONAS
    for i, j in ed:
        x0, y0, o0 = pts[i]; x1, y1, _ = pts[j]
        on = max(0, min(1, (k * 1.4 - o0)))
        mx, my = (x0 + x1) / 2 + (y1 - y0) * 0.15, (y0 + y1) / 2 - (x1 - x0) * 0.15
        for cc, w, a in ((F.c, 2.5, 0.25 + 0.6 * on), (F.g, 6, 0.8 * on)):
            cc.set_source_rgba(1, 0.72, 0.35, a); cc.set_line_width(w)
            cc.move_to(x0, y0); cc.curve_to(mx, my, mx, my, x1, y1); cc.stroke()
    for x, y, o in pts:
        on = max(0, min(1, (k * 1.4 - o))); pul = 0.7 + 0.3 * math.sin(t * 4 + o * 9)
        for cc, rr, a in ((F.c, 9, 0.4 + 0.6 * on), (F.g, 22, on * pul)):
            cc.set_source_rgba(1, 0.8, 0.45, a); cc.arc(x, y, rr, 0, 6.3); cc.fill()

# ---------- subtítulos (arriba, como el video de referencia) ----------
# ---------- mascota original del canal (robotito con cabeza de monitor retro) ----------
# Sale sola en todos los videos, abajo a la izquierda (x 60–310, y 1300–1660): no pongas nada ahí.
# Chips de abajo: usa chipb(F, y, "TEXTO") en lugar de chip(F, W / 2, y, ...), así no la tapan.
# Gestos: por defecto según la línea que se está diciendo ("?" → duda, "!" o "…" → wow, si no → feliz).
# Para controlarlos a mano: usar_gestos(lambda t: "feliz" | "duda" | "wow"). Para quitarla: import motor; motor.MASCOTA = False.
MASCOTA = True
CYAN, MAG, AMBAR = hx("27E0FF"), hx("FF4FD8"), hx("FFB547")
_GESTOS = [None]
def usar_gestos(fn): _GESTOS[0] = fn
MX, MY, MS = 175, 1470, 1.0        # abajo a la izquierda, fuera de la zona de botones de YouTube
def chipb(F, y, s, size=60, col=GOLD, k=1.0, glow=1.0):
    """chip de abajo: corrido a la derecha para no tapar a la mascota, y encogido si no cabe entre x 330 y 930"""
    font(F.c, size); w = F.c.text_extents(s).x_advance + size * 0.7
    size = size * min(1.0, 600 / w)
    chip(F, 630, y, s, size, col=col, k=k, glow=glow)

def gesto(t):
    if _GESTOS[0]: return _GESTOS[0](t)
    s = next((s for s in voz if s["ini"] <= t < s["fin"]), voz[-1] if voz else None)
    if not s: return "feliz"
    tx = s["texto"]
    if "?" in tx: return "duda"
    if "!" in tx or "…" in tx or "..." in tx: return "wow"
    return "feliz"

# Mascota viva (9 dic 2026): mismo robotito, con principios de animación: se aplasta al tocar el piso y se estira al
# subir, inclina la cabeza en "duda", da un saltito con los brazos arriba en "wow", la cabeza llega un poco después que
# el cuerpo, el "?"/"!" aparece con rebote, mira hacia la escena, brillo en los ojos y mejillas cuando está feliz.
# Todo entra en 0.6 s (el cuadro 0 queda idéntico). Apagar: motor.VIDA["on"] = False (o VIDA["fuerza"] = 0.5).
VIDA = {"on": True, "fuerza": 1.0}

def _cambio_gesto(t, ex):
    """segundos desde que empezó el gesto actual (máx. 0.6)"""
    for k in range(1, 19):
        if t - k / 30 < 0 or gesto(t - k / 30) != ex: return (k - 0.5) / 30
    return 0.6

def mascota(F, t):
    c, g = F.c, F.g
    ex = gesto(t)
    v = VIDA["fuerza"] * ease(t / 0.6) if VIDA["on"] else 0.0
    fase = (t * 2.6) % math.pi
    bote = 8 * abs(math.sin(t * 2.6))
    dc = _cambio_gesto(t, ex) if v > 0 else 0.6
    salto = 0.0
    if ex == "wow" and v > 0: salto = 16 * math.sin(math.pi * min(1, dc / 0.45)) * v    # saltito al sorprenderse
    x, y, s = MX, MY - bote - salto, MS
    # aplastar y estirar: aplastado al tocar el piso, estirado al subir rápido
    cerca = max(0.0, 1 - min(fase, math.pi - fase) / 0.45)       # 1 justo en el piso
    vel = math.cos(t * 2.6) * (1 if math.sin(t * 2.6) >= 0 else -1)
    sy = 1 - 0.07 * cerca * v + 0.035 * max(0.0, vel) * (1 - cerca) * v
    sx = 1 / sy
    # sombra de contacto en el piso (5 dic 2026): la asienta en la escena; se achica cuando bota
    k_s = 1 - (bote + salto) / 30
    c.save(); c.translate(MX, MY + 176 * s); c.scale(1, 0.18)
    c.set_source(rgrad(0, 0, 0, 78 * s * k_s * sx, [(0, (0, 0, 0, 0.55 * k_s)), (0.6, (0, 0, 0, 0.28 * k_s)), (1, (0, 0, 0, 0))]))
    c.arc(0, 0, 78 * s * k_s * sx, 0, 6.3); c.fill(); c.restore()
    for cc in (c, g): cc.save(); cc.translate(x, y + 178 * s); cc.scale(s * sx, s * sy); cc.translate(0, -178)
    # piernas y pies
    c.set_source_rgba(0.55, 0.5, 0.8, 1)
    for dx in (-30, 30): c.rectangle(dx - 8, 120, 16, 44); c.fill()
    for dx in (-36, 36): rrect(c, dx - 24, 158, 48, 20, 9); c.set_source(lgrad(0, 158, 0, 178, [(0, hx("FF7AE0")), (1, hx("B03C9C"))])); c.fill()
    # cuerpo
    rrect(c, -62, 40, 124, 90, 20); c.set_source(lgrad(-62, 40, 62, 130, [(0, hx("6C55D8")), (1, hx("3A2A86"))])); c.fill_preserve()
    c.set_source_rgba(0.8, 0.7, 1, 0.9); c.set_line_width(4); c.stroke()
    if v > 0:   # volumen del cuerpo: sombra de la cabeza arriba y luz de contorno a la izquierda
        c.save(); rrect(c, -60, 42, 120, 86, 18); c.clip()
        c.set_source(lgrad(0, 42, 0, 66, [(0, (0.05, 0.02, 0.15, 0.45 * v)), (1, (0.05, 0.02, 0.15, 0))])); c.paint()
        c.set_source(lgrad(-60, 0, -40, 0, [(0, (0.85, 0.8, 1, 0.30 * v)), (1, (0.85, 0.8, 1, 0))])); c.paint()
        c.restore()
    for i, col in enumerate((CYAN, AMBAR, MAG)):
        on = 0.5 + 0.5 * math.sin(t * 6 + i * 2)
        c.set_source_rgba(*col[:3], 0.4 + 0.6 * on); c.arc(-30 + i * 30, 85, 9, 0, 6.3); c.fill()
        g.set_source_rgba(*col[:3], 0.6 * on); g.arc(-30 + i * 30, 85, 16, 0, 6.3); g.fill()
    # brazos: el derecho señala hacia el cuadrito; en "wow" los dos suben
    arriba = v * eio(min(1, dc / 0.25)) if ex == "wow" else 0.0
    def brazos():
        c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.55, 0.5, 0.8, 1)
        ai = (-92, 100 + 6 * math.sin(t * 3))
        ai = (lerp(ai[0], -94, arriba), lerp(ai[1], -12 + 5 * math.sin(t * 9), arriba))
        c.move_to(-60, 60); c.line_to(*ai); c.stroke()
        ang = lerp(-0.9 + 0.12 * math.sin(t * 4), -1.12 + 0.08 * math.sin(t * 9), arriba)
        c.move_to(60, 58); c.line_to(60 + 70 * math.cos(ang), 58 + 70 * math.sin(ang)); c.stroke()
        c.set_source_rgba(1, 0.48, 0.88, 1); c.arc(60 + 74 * math.cos(ang), 58 + 74 * math.sin(ang), 13, 0, 6.3); c.fill()
        c.arc(ai[0] - 2 * (1 - arriba), ai[1] + 4 * (1 - arriba), 13, 0, 6.3); c.fill()
    if arriba < 0.5: brazos()   # en "wow" los brazos suben por delante de la cabeza (se dibujan después)
    # cabeza: llega un poco después que el cuerpo (retraso) y se inclina en "duda"
    incl = 0.0
    if v > 0:
        incl = 0.018 * math.sin(t * 2.6 - 0.9) * v
        if ex == "duda": incl += -0.14 * back(min(1, dc / 0.4)) * v
        if ex == "wow": incl += 0.05 * math.sin(math.pi * min(1, dc / 0.45)) * v
    for cc in (c, g): cc.save(); cc.translate(0, 40); cc.rotate(incl); cc.translate(0, -40)
    # antena (se mece con el bote)
    sw = 7 * math.sin(t * 2.6 - 1.4) * v
    c.set_line_width(5); c.set_source_rgba(0.7, 0.65, 0.95, 1); c.move_to(0, -90); c.line_to(14 + sw, -132); c.stroke()
    pul = 0.6 + 0.4 * math.sin(t * 5)
    c.set_source_rgba(*AMBAR[:3], 1); c.arc(14 + sw, -138, 11, 0, 6.3); c.fill()
    g.set_source_rgba(*AMBAR[:3], 0.9 * pul); g.arc(14 + sw, -138, 26, 0, 6.3); g.fill()
    if v > 0: c.set_source_rgba(1, 1, 1, 0.8 * v); c.arc(10 + sw, -142, 3.5, 0, 6.3); c.fill()
    # cabeza: monitor
    rrect(c, -88, -92, 176, 136, 26); c.set_source(lgrad(0, -92, 0, 44, [(0, hx("D9D2FF")), (1, hx("9C90D8"))])); c.fill()
    if v > 0:   # sombra suave abajo a la derecha del monitor (luz de arriba a la izquierda, como VOLUMEN)
        c.save(); rrect(c, -88, -92, 176, 136, 26); c.clip()
        c.set_source(lgrad(20, 0, 88, 0, [(0, (0.2, 0.1, 0.45, 0)), (1, (0.2, 0.1, 0.45, 0.28 * v))])); c.paint()
        c.set_source(lgrad(0, 10, 0, 44, [(0, (0.2, 0.1, 0.45, 0)), (1, (0.2, 0.1, 0.45, 0.25 * v))])); c.paint()
        c.restore()
    rrect(c, -70, -76, 140, 100, 18); c.set_source_rgba(0.03, 0.04, 0.1, 1); c.fill()
    for i in range(6): c.set_source_rgba(0.3, 0.9, 1, 0.07); c.rectangle(-70, -74 + i * 17, 140, 3); c.fill()
    # cara en la pantalla (píxeles cian)
    px = 10
    mira = 4 * v * eio(0.5 + 0.5 * math.sin(t * 0.9))     # los ojos se van hacia la escena (derecha) y regresan
    def p(q, r, col=CYAN, dx=0.0):
        c.set_source_rgba(*col[:3], 1); c.rectangle(q * px + dx, r * px, px - 1, px - 1); c.fill()
        g.set_source_rgba(*col[:3], 0.7); g.rectangle(q * px - 2 + dx, r * px - 2, px + 4, px + 4); g.fill()
    parpadeo = (t % 3.1) < 0.12
    for q0 in (-4, 2):
        if parpadeo: p(q0, -3, dx=mira); p(q0 + 1, -3, dx=mira)
        elif ex == "wow":
            for dq, dr in ((0, -5), (1, -5), (0, -4), (1, -4), (0, -3), (1, -3)): p(q0 + dq, dr, dx=mira)
        else:
            for dq, dr in ((0, -4), (1, -4), (0, -3), (1, -3)): p(q0 + dq, dr, dx=mira)
        if v > 0 and not parpadeo:   # brillo en el ojo
            r0 = -5 if ex == "wow" else -4
            c.set_source_rgba(1, 1, 1, 0.95 * v); c.rectangle(q0 * px + mira + 1, r0 * px + 1, 5, 5); c.fill()
    if ex == "feliz":
        for q, r in ((-3, 0), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 0)): p(q, r)
        if v > 0:   # mejillas
            for q in (-6, 4):
                c.set_source_rgba(*MAG[:3], 0.55 * v); c.rectangle(q * px + 3, -1 * px + 2, 2 * px - 6, px - 4); c.fill()
    elif ex == "duda":
        for q, r in ((-3, 1), (-2, 0), (-1, 1), (0, 0), (1, 1), (2, 0)): p(q, r, AMBAR)
    else:
        for q, r in ((-1, 0), (0, 0), (-1, 1), (0, 1)): p(q, r, MAG)
    # reflejo de vidrio en la pantalla y brillo en el borde de arriba del monitor (5 dic 2026)
    c.save(); rrect(c, -70, -76, 140, 100, 18); c.clip()
    c.move_to(-70, -76); c.line_to(-8, -76); c.line_to(-70, 2); c.close_path()
    c.set_source(lgrad(-70, -76, -30, -30, [(0, (1, 1, 1, 0.16)), (1, (1, 1, 1, 0.0))])); c.fill(); c.restore()
    c.set_line_width(3); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.55)
    c.move_to(-60, -89); c.line_to(60, -89); c.stroke()
    for cc in (c, g): cc.restore()
    if arriba >= 0.5: brazos()
    # "?" / "!" aparecen con rebote y flotan (fuera de la cabeza, sin inclinarse)
    if ex in ("duda", "wow"):
        col = AMBAR if ex == "duda" else MAG; sgn = "?" if ex == "duda" else "!"
        k = lerp(1.0, back(min(1, dc / 0.3)), v); fl = 4 * math.sin(t * 4) * v
        for cc, a in ((c, 1.0), (g, 0.8)):
            cc.save(); cc.translate(108, -130 + fl); cc.scale(max(0.01, k), max(0.01, k))
            texto(cc, sgn, 0, 20, 64, (*col[:3], a), "Black"); cc.restore()
    for cc in (c, g): cc.restore()


def grupos(pal, maxw=4):
    g, cur = [], []
    for p in pal:
        cur.append(p)
        if len(cur) >= maxw or p[0][-1] in ".,:?…": g.append(cur); cur = []
    if cur: g.append(cur)
    return g

def subtitulos(F, t):
    s = next((s for s in voz if s["ini"] <= t < s["fin"]), voz[-1])
    g = None
    for gg in s["grp"]:
        if gg[0][1] - 0.05 <= t or t < 0.1: g = gg if g is None or gg[0][1] - 0.05 <= t else g
    if g is None: return
    c = F.c; size = 64; font(c, size, "Bold")
    vis = [p for p in g if p[1] - 0.04 <= t] or g[:1]
    linea = " ".join(p[0] for p in g); font(c, size, "Bold")
    tot = c.text_extents(linea).x_advance; x = W / 2 - tot / 2; y = 260
    esp = c.text_extents(" a").x_advance - c.text_extents("a").x_advance
    for p in g:
        w, a, b = p; font(c, size, "Bold"); ww = c.text_extents(w).x_advance
        dichas = [q for q in g if q[1] - 0.04 <= t] or g[:1]
        dicha = p in dichas
        actual = p is dichas[-1]
        if dicha:
            if actual:
                rrect(c, x - 10, y - 46, ww + 20, 84, 10); c.set_source_rgba(0.05, 0.06, 0.15, 0.55); c.fill_preserve()
                c.set_source_rgba(0.36, 0.55, 1, 1); c.set_line_width(3); c.stroke()
                for hx_, hy_ in ((x - 10, y - 46), (x + ww + 10, y + 38)):
                    c.set_source_rgba(1, 1, 1, 1); c.arc(hx_, hy_, 7, 0, 6.3); c.fill()
                    c.set_source_rgba(0.36, 0.55, 1, 1); c.set_line_width(3); c.arc(hx_, hy_, 7, 0, 6.3); c.stroke()
            c.move_to(x + 2, y + size * 0.36 + 3); c.set_source_rgba(0, 0, 0, 0.5); c.show_text(w)
            c.move_to(x, y + size * 0.36); c.set_source_rgba(1, 1, 1, 1 if actual else 0.55); c.show_text(w)
        x += ww + esp

# ---------- gancho gigante del inicio (cambio 10 nov 2026: ~56 % deslizaba al inicio) ----------
# Durante la línea 0 el motor pone solo el gancho en letras enormes, blancas con borde negro, con la palabra
# clave en amarillo, rayos de luz que giran y un zoom de golpe. Sin logo ni subtítulos encima mientras tanto.
# En el guion: GANCHO["resalta"] = ["PALABRA", ...] (si no, se resalta la última palabra); GANCHO["texto"] para
# otro texto que el de la voz; GANCHO["y"] para moverlo (centro, por defecto 560). La escena A deja libre y 300–820.
GANCHO = {"on": True, "texto": None, "resalta": None, "y": 560, "col": hx("FFE14A")}
def _gancho_fin():
    return voz[0]["fin"] if voz else 0.0
def _palabras_gancho():
    tx = GANCHO["texto"] or voz[0]["texto"]
    tx = tx.replace("…", " ").replace("...", " ").upper().rstrip(" .")
    ws = tx.split()
    res = [re.sub(r"\W", "", w) for w in (GANCHO["resalta"] or [])]
    res = [r.upper() for r in res] or [re.sub(r"\W", "", ws[-1])]
    return [(w, re.sub(r"\W", "", w) in res) for w in ws]
def gancho(F, t):
    fin = _gancho_fin()
    if not GANCHO["on"] or t >= fin: return
    out = ease((fin - t) / 0.25)                       # se encoge al salir
    pop = 1 + 0.06 * (1 - ease(t / 0.3))               # entra grande y se asienta (legible desde el fotograma 0)
    c, g = F.c, F.g
    ws = _palabras_gancho()
    size = 124
    while True:                                        # acomoda en ≤ 3 renglones de ≤ 760 px
        font(c, size); esp = c.text_extents("A A").x_advance - c.text_extents("AA").x_advance
        lineas, cur, wcur = [], [], 0
        for w, r in ws:
            ww = c.text_extents(w).x_advance
            if cur and wcur + esp + ww > 760: lineas.append(cur); cur, wcur = [], 0
            cur.append((w, r, ww)); wcur += (esp if len(cur) > 1 else 0) + ww
        if cur: lineas.append(cur)
        if len(lineas) <= 3 or size <= 80: break
        size -= 6
    lh = size * 1.12; y0 = GANCHO["y"] - lh * (len(lineas) - 1) / 2
    cy = GANCHO["y"]
    # rayos de luz detrás (movimiento desde el fotograma 0)
    g.save(); g.translate(W / 2, cy); g.rotate(t * 0.9)
    for i in range(14):
        a = i * 2 * math.pi / 14
        g.move_to(0, 0); g.arc(0, 0, 900, a, a + 0.11); g.close_path()
        g.set_source_rgba(*GANCHO["col"][:3], 0.16 * out); g.fill()
    g.restore()
    # banda oscura para contraste
    hb = lh * len(lineas) + 70
    c.set_source(lgrad(0, cy - hb / 2 - 40, 0, cy + hb / 2 + 40, [(0, (0, 0, 0, 0)), (0.18, (0.02, 0.01, 0.06, 0.9 * out)),
                                                              (0.82, (0.02, 0.01, 0.06, 0.9 * out)), (1, (0, 0, 0, 0))]))
    c.rectangle(-50, cy - hb / 2 - 40, W + 100, hb + 80); c.fill()
    k = pop * out
    for cc in (c, g): cc.save(); cc.translate(W / 2, cy); cc.scale(k, k); cc.translate(-W / 2, -cy)
    for n, lin in enumerate(lineas):
        tot = sum(ww for _, _, ww in lin) + esp * (len(lin) - 1)
        x = W / 2 - tot / 2; y = y0 + n * lh + size * 0.36
        for w, r, ww in lin:
            font(c, size)
            col = GANCHO["col"] if r else (1, 1, 1, 1)
            c.move_to(x + 6, y + 8); c.text_path(w); c.set_source_rgba(0, 0, 0, 0.6); c.fill()        # sombra
            c.move_to(x, y); c.text_path(w); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(size * 0.16)
            c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(*col[:3], 1); c.fill()
            if r:
                font(g, size); g.move_to(x, y); g.text_path(w); g.set_source_rgba(*col[:3], 0.9); g.fill()
            x += ww + esp
    for cc in (c, g): cc.restore()

SERIE = {"texto": None}   # p. ej. SERIE["texto"] = "SECRETO #13": etiqueta de colección arriba, junto al logo
def serie(F, t):
    if not SERIE["texto"] or (GANCHO["on"] and t < _gancho_fin()): return
    k = ease((t - _gancho_fin()) / 0.4) if GANCHO["on"] else 1.0
    chip(F, 700, 143, SERIE["texto"], 34, col=hx("FFE14A"), k=k, glow=0.6)

def _punch(img, t):
    """zoom de golpe en los primeros 0.35 s (1.08 → 1.0)"""
    if not GANCHO["on"] or t >= 0.35: return img
    z = 1 + 0.08 * (1 - ease(t / 0.35))
    w, h = int(W / z), int(H / z); x0, y0 = (W - w) // 2, (H - h) // 2
    return np.asarray(Image.fromarray(img[y0:y0 + h, x0:x0 + w]).resize((W, H), Image.BILINEAR))

def frame(t):
    i = next((k for k, e in enumerate(ESC) if e["ini"] <= t < e["fin"]), len(ESC) - 1)
    e = ESC[i]; _T[0] = t
    F = Fr(); _ESCENARIO[0] = False; _C3D[0] = False; _dibuja_escena(F, e, t); propio = float(_ESCENARIO[0])   # 15 dic: escenario() trae su propio suelo
    tres = _C3D[0]; mundo = _MUNDO[0]
    if MASCOTA and not tres: mascota(F, t)
    gancho(F, t)
    serie(F, t)
    img = _punch(F.imagen(), t); _C3D[0] = False
    # transición: fundido con zoom desde la escena anterior (0.3 s)
    lt = t - e["ini"]
    if i > 0 and lt < 0.3:
        ep = ESC[i - 1]; F2 = Fr(); _ESCENARIO[0] = False; _dibuja_escena(F2, ep, t); previo = float(_ESCENARIO[0])
        if MASCOTA and not _C3D[0]: mascota(F2, t)
        a = eio(lt / 0.3); prev = F2.imagen(); _C3D[0] = False
        if EMPUJE["on"]:
            img = _zoom_img(img, 1 + EMPUJE["entra"] * (1 - ease(lt / 0.3)))
            prev = _zoom_img(prev, 1 + EMPUJE["sale"] * eio(lt / 0.3))
        img = (img * a + prev * (1 - a)).astype(np.uint8); propio = propio * a + previo * (1 - a)
    if propio < 0.999:
        lleno = _fondo_lleno(_suelo(img, t), t)
        img = lleno if propio <= 0.001 else (img * propio + lleno.astype(np.float32) * (1 - propio)).astype(np.uint8)
    if not tres and not mundo: img = _luces(img, t)
    if MARCA and not (GANCHO["on"] and t < _gancho_fin() + 0.3):
        mk = _marca(); x0, y0 = 54, 96; h_, w_ = mk.shape[:2]
        al = mk[:, :, 3:4] / 255; reg = img[y0:y0 + h_, x0:x0 + w_].astype(np.float32)
        img[y0:y0 + h_, x0:x0 + w_] = (reg * (1 - al) + mk[:, :, :3] * al).astype(np.uint8)
    F3 = Fr()
    if not (GANCHO["on"] and t < _gancho_fin()): (_subs_fuertes if SUBS["on"] else subtitulos)(F3, t)
    sub = np.ndarray((H, W, 4), np.uint8, F3.surf.get_data())
    al = sub[:, :, 3:4].astype(np.float32) / 255
    img = (img * (1 - al) + sub[:, :, [2, 1, 0]].astype(np.float32)).clip(0, 255).astype(np.uint8)
    return img


def _render_escena(i):
    e = ESC[i]; n0 = int(round(e["ini"] * FPS)); n1 = int(round(e["fin"] * FPS))
    os.makedirs("esc", exist_ok=True)
    out = f"esc/{i:02d}.mp4"; tmp = out[:-4] + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    _MOM.clear(); _AVISOS.clear()
    for n in range(n0, n1): p.stdin.write(frame(n / FPS).tobytes())
    json.dump({"mom": _MOM, "avisos": sorted(_AVISOS)}, open(f"esc/{i:02d}.json", "w"), ensure_ascii=False)
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); return (n1 - n0) / FPS

# ---------- audio ----------
SR = 44100
_rng = np.random.default_rng(5)
def _env(L, tau): return np.exp(-np.arange(L) / (tau * SR))
def _whoosh():
    L = int(0.45 * SR); n = _rng.standard_normal(L); k = np.cumsum(n); k -= np.convolve(k, np.ones(80) / 80, "same")
    w = k * np.sin(np.linspace(0, np.pi, L)) ** 2; return w / np.abs(w).max()
def _pew():
    L = int(0.25 * SR); tt = np.arange(L) / SR; f = 1800 * np.exp(-tt * 14) + 200
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(L, 0.07)
def _pop(f0=900):
    L = int(0.18 * SR); tt = np.arange(L) / SR; f = f0 * (1 + 0.6 * np.exp(-tt * 40))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(L, 0.04)
def _ding(f0=1568):
    L = int(0.9 * SR); tt = np.arange(L) / SR
    return (np.sin(2 * np.pi * f0 * tt) + 0.4 * np.sin(2 * np.pi * f0 * 2.01 * tt)) * _env(L, 0.25)
def _buzz():
    L = int(0.35 * SR); tt = np.arange(L) / SR
    return np.sign(np.sin(2 * np.pi * 140 * tt)) * 0.5 * _env(L, 0.12)
def _boom():
    L = int(0.8 * SR); tt = np.arange(L) / SR; f = 40 + 80 * np.exp(-tt * 12)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * _rng.standard_normal(L) * np.exp(-tt * 20)) * _env(L, 0.25)
SFX = {"whoosh": _whoosh, "pew": _pew, "pop": _pop, "ding": _ding, "buzz": _buzz, "boom": _boom}

MODOS = {  # progresiones para variar la música de un día a otro
    "misterio": ([[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]], 84),
    "aventura": ([[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]], 100),
    "epico": ([[50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 49, 52]], 92),
    "retro": ([[64, 67, 71], [60, 64, 67], [62, 66, 69], [59, 62, 66]], 120),
}
def _musica(N, modo):
    prog, bpm = MODOS[modo]; total = N / SR
    hz = lambda m: 440 * 2 ** ((m - 69) / 12); bar = 4 * 60 / bpm; mus = np.zeros(N)
    for k in range(int(total / bar) + 1):
        ch = prog[k % 4]; st = int(k * bar * SR); L = min(int(bar * SR) + 4000, N - st)
        if L <= 0: break
        x = np.arange(L) / SR; e = (np.minimum(1, x / 0.6) * np.minimum(1, (bar + 0.09 - x) / 0.6)).clip(0)
        onda = (lambda f, xx: np.sign(np.sin(2 * np.pi * f * xx)) * 0.35) if modo == "retro" else (lambda f, xx: np.sin(2 * np.pi * f * xx))
        pad = sum(np.sin(2 * np.pi * hz(m) * x + 0.3 * np.sin(2 * np.pi * 0.3 * x)) + 0.25 * np.sin(2 * np.pi * hz(m + 12) * 1.002 * x) for m in ch) / 3
        mus[st:st + L] += 0.18 * pad * e + 0.22 * np.sin(2 * np.pi * hz(ch[0] - 24) * x) * e
        for j in range(8):
            s2 = st + int(j * bar / 8 * SR); Lp = min(int(0.5 * SR), N - s2)
            if Lp <= 0: break
            xp = np.arange(Lp) / SR; nota = ch[[0, 1, 2, 1][j % 4]] + 12
            mus[s2:s2 + Lp] += 0.12 * onda(hz(nota), xp) * _env(Lp, 0.18)
        for j in range(4):
            s2 = st + int(j * bar / 4 * SR); Lk = min(int(0.3 * SR), N - s2)
            if Lk <= 0: break
            xk = np.arange(Lk) / SR; f = 45 + 60 * np.exp(-xk * 30)
            mus[s2:s2 + Lk] += 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(Lk, 0.1)
    return mus / np.abs(mus).max()

def _audio(total, eventos, modo):
    import soundfile as sf
    N = int(total * SR); v = np.zeros(N); fx = np.zeros(N)
    for i, s in enumerate(voz):
        a, sr = sf.read(f"v{i:02d}.wav")
        x = np.interp(np.arange(int(len(a) * SR / sr)) / SR, np.arange(len(a)) / sr, a)
        st = int((s["ini"] + 0.03) * SR); v[st:st + len(x)] += x[:max(0, N - st)]
    for e in ESC[1:]: eventos = list(eventos) + [("whoosh", e["ini"] - 0.15, 0.22)]
    for ev in eventos:
        nombre, t, g = ev[:3]; arg = ev[3:] if len(ev) > 3 else ()
        sig = SFX[nombre](*arg); st = int(max(0, t) * SR); fx[st:st + len(sig)] += g * sig[:max(0, N - st)]
    mus = _musica(N, modo)
    ev_ = np.convolve(np.abs(v), np.ones(2205) / 2205, "same")
    duck = np.convolve(np.where(ev_ > 0.01, 0.15, 0.28), np.ones(4410) / 4410, "same")
    mix = 0.95 * v + mus * duck + fx; mix /= max(1, np.abs(mix).max() / 0.95)
    sf.write("mezcla.wav", np.stack([mix, mix], 1), SR)

def _hoja(ts, salida="hoja.jpg"):
    os.makedirs("prueba", exist_ok=True); ims = []
    for tt in ts:
        im = Image.fromarray(frame(tt)); im.save(f"prueba/t{tt:06.2f}.jpg", quality=85); ims.append(im.resize((270, 480)))
    s = Image.new("RGB", (270 * 8, 480 * ((len(ims) + 7) // 8)))
    for k, im in enumerate(ims): s.paste(im, ((k % 8) * 270, (k // 8) * 480))
    s.save(salida, quality=85); print("hoja de prueba:", os.path.abspath(salida))

def producir(escenas, sfx=lambda: [], modo="misterio", salida="short.mp4"):
    """--test: solo fotogramas; sin argumentos: video completo"""
    _ESCENAS.clear(); _ESCENAS.update(escenas)
    faltan = [e["id"] for e in ESC if e["id"] not in escenas]
    assert not faltan, f"faltan escenas: {faltan}"
    if "--test" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--test") + 1:]]
        if not ts:
            for e in ESC: d = e["fin"] - e["ini"]; ts += [e["ini"] + 0.35, e["ini"] + d * 0.75]
            ts[0] = 0.0
        _hoja(ts); return
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max(1, os.cpu_count() or 2)) as ex:
        durs = list(ex.map(_render_escena, range(len(ESC))))
    with open("esc/lista.txt", "w") as fh:
        for i in range(len(ESC)): fh.write(f"file '{i:02d}.mp4'\n")
    total = sum(durs); _avisos_letreros(); _audio(total, _sonidos_auto(list(sfx())), modo)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "esc/lista.txt", "-c", "copy", "mudo.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "mudo.mp4", "-i", "mezcla.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-shortest", "final.tmp.mp4"], check=True)
    os.replace("final.tmp.mp4", salida)
    # hoja de verificación sacada del video final
    _hoja([0.0] + [e["ini"] + (e["fin"] - e["ini"]) * 0.7 for e in ESC], "hoja_final.jpg")
    print(f"listo: {os.path.abspath(salida)} ({total:.1f} s)")

# =====================================================================================================================
# ---------- 14 dic 2026 (director de arte): cámara viva, cámara con revelación, entradas animadas, ----------
# ---------- serpiente / dragón / abeja en animal(), y objetos para Mario 3 Parte 2 (bota, pinchos, planta) ----------
# =====================================================================================================================
from contextlib import contextmanager

# 1) CÁMARA VIVA (automática; PRIORIDAD de Dany "casi no hay movimiento de cámara"): cada escena se mueve sola, con un
#    empuje lento hacia adentro o alejándose (alterna de escena a escena) y una deriva lateral leve, como una cámara de
#    documental. La mascota, el gancho, el logo y los subtítulos NO se mueven (se dibujan aparte). No toca el cuadro 0 ni
#    el gancho (entra 0.3 s después); la última escena termina en zoom 1 para que el bucle regrese limpio al cuadro 0.
#    Para apagarla en un guion: motor.CAMARA["on"] = False   (o bajar CAMARA["empuje"]; 0.09 = 9 %)
CAMARA = {"on": True, "empuje": 0.09, "deriva": 0.6, "centro": (540, 760)}
def _cam_auto(e, t):
    if not CAMARA["on"]: return 1.0, 0.0
    i = next((n for n, ee in enumerate(ESC) if ee is e), None)
    if i is None: return 1.0, 0.0
    if RETRO["on"]:   # en RETRO un zoom continuo hace que los píxeles "bailen": acercamiento DE GOLPE (5 %) a media escena, como un corte (15 dic)
        d_ = e["fin"] - e["ini"]
        return (CAMARA.get("golpe", 1.05) if 0 < i < len(ESC) - 1 and d_ >= 3.0 and t - e["ini"] >= 0.55 * d_ else 1.0), 0.0
    t0 = e["ini"]
    if i == 0 and GANCHO["on"]: t0 = max(t0, _gancho_fin() + 0.3)
    dur = e["fin"] - t0
    if dur < 0.5 or t <= t0: u = 0.0
    else: x = min(1.0, (t - t0) / dur); u = 0.5 * x + 0.5 * eio(x)
    adentro = (i % 2 == 0) and i != len(ESC) - 1
    if i == 0 and t <= t0: return 1.0, 0.0
    z = 1 + CAMARA["empuje"] * (u if adentro else 1 - u)
    lado = 1 if (i // 2) % 2 == 0 else -1
    return z, (z - 1) * 540 * CAMARA["deriva"] * lado * (2 * u - 1)

# 2) CÁMARA CON REVELACIÓN (una línea en el guion; para el giro después del s 20, como la referencia @CuriosidexPok):
#       with camara(F, lt, desde=2.4, hasta=1.0, centro=(540, 900), t0=0.0, dur=1.3):
#           ... dibujar la escena completa ...
#    Empieza muy cerca de 'centro' (zoom 'desde') y se aleja hasta ver toda la escena: revela DÓNDE estaba el objeto.
#    Al revés (desde=1.0, hasta=2.2) acerca la cámara a un detalle. Nunca muestra fuera del cuadro (zoom mínimo 1).
@contextmanager
def camara(F, lt, desde=2.4, hasta=1.0, centro=(540, 900), t0=0.0, dur=1.3):
    u = eio((lt - t0) / max(1e-3, dur)); u = 0.35 * u + 0.65 * ease((lt - t0) / max(1e-3, dur))
    z = max(1.0, lerp(desde, hasta, u))
    f = (z - 1) / max(1e-3, max(desde, hasta) - 1)
    cx, cy = lerp(W / 2, centro[0], f), lerp(H / 2, centro[1], f)
    hw, hh = W / 2 / z, H / 2 / z
    cx, cy = min(max(cx, hw), W - hw), min(max(cy, hh), H - hh)
    F.save(); F.cam(zoom=z, cx=cx, cy=cy)
    try: yield z
    finally: F.restore()

# 3) ENTRADAS ANIMADAS (automáticas en todos los objetos del motor que usan k: cartucho, consola, cofre, trofeo,
#    reloj_arena, templo, bota, planta_dientes): mientras k sube de 0 a 1 el objeto entra con rebote (se pasa ~12 % y
#    regresa), se estira y se aplasta y gira un poco. Con k = 1 queda idéntico a antes.
#    Para cualquier dibujo hecho a mano en el guion:
#       with aparece(F, lt, x, y, t0=0.0, dur=0.5, modo="rebote"):   # modo: "rebote" | "cae" | "gira" | "desliza"
#           ... dibujar el objeto alrededor de (x, y) ...
#    entra(lt, t0=0.0, dur=0.45) da el k (0→1) listo para pasar a los objetos del motor.
ENTRADA = {"on": True, "rebote": 0.7, "estira": 0.16, "gira": 0.22}
def _entrada(k):
    if not ENTRADA["on"] or k >= 0.999: return k, k, 0.0
    g = k * (1 + ENTRADA["rebote"] * math.sin(math.pi * k) * k)
    sq = ENTRADA["estira"] * math.sin(2 * math.pi * k)
    return g * (1 - sq), g * (1 + sq), -ENTRADA["gira"] * (1 - k) ** 2

def entra(lt, t0=0.0, dur=0.45): return ease((lt - t0) / max(1e-3, dur))

@contextmanager
def aparece(F, lt, x, y, t0=0.0, dur=0.5, modo="rebote"):
    u = (lt - t0) / max(1e-3, dur)
    F.save()
    for c in F.both():
        c.translate(x, y)
        if u < 1:
            if modo == "cae":
                dy, ax, ay = cae(lt, t0, alto=700, rebote=0.3, dur=dur * 0.7); c.translate(0, -dy); c.scale(ax, ay)
            elif modo == "gira":
                k = ease(u); c.rotate(-2 * math.pi * (1 - k)); c.scale(max(0.01, k), max(0.01, k))
            elif modo == "desliza":
                k = back(u); c.translate((1 - k) * 900, 0); c.rotate(0.25 * (1 - min(1, k)))
            else:
                sx, sy, rot = _entrada(ease(u)); c.rotate(rot); c.scale(max(0.01, sx), max(0.01, sy))
        c.translate(-x, -y)
    try: yield
    finally: F.restore()

# 4) OBJETOS PARA MARIO 3 PARTE 2 (paso 2d; todos genéricos, nada del diseño del juego):
#   bota(F, x, y_suelo, tam=420, col="lima", t=0.0, k=1.0, a=1.0, salto=None, voltea=False)
#       bota de lluvia de hule (caña, puntera redonda, suela clara con dibujo); salto=lt → brinca en su lugar con
#       aplaste al caer (física de cae()). Sin hebilla ni forma del zapato del juego.
#   pinchos(F, x0, x1, y_suelo, alto=110, col="plata", t=0.0, k=1.0, a=1.0, doblados=0.0, centro=None)
#       fila de pinchos de metal sobre una base; doblados 0→1 dobla las puntas alrededor de 'centro' (x).
#   planta_dientes(F, x, y_suelo, tam=460, col="menta", t=0.0, k=1.0, a=1.0, abre=None, voltea=False)
#       planta carnívora inspirada en la atrapamoscas real (dos lóbulos con dientes y pelitos, tallo y hojas);
#       abre=None → abre y cierra sola; 0..1 = fija. Sin tubo, sin manchas, sin cabeza redonda de juego.
def bota(F, x, y, tam=420, col="lima", t=0.0, k=1.0, a=1.0, salto=None, voltea=False):
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "lima"); s = tam / 2
    dy, ax_, ay_ = 0.0, 1.0, 1.0
    if salto is not None:
        p = (salto % 0.9) / 0.9; h = tam * 0.45
        if p < 0.78: q = p / 0.78; dy = 4 * h * q * (1 - q); ax_, ay_ = 1 - 0.06 * (1 - abs(2 * q - 1)), 1 + 0.08 * (1 - abs(2 * q - 1))
        else: q = (p - 0.78) / 0.22; sq = math.sin(math.pi * q); ax_, ay_ = 1 + 0.16 * sq, 1 - 0.14 * sq
    c = F.c; sh = max(0.3, 1 - dy / (tam * 0.9))
    _ob_sombra(c, x + s * 0.15, y, s * 0.95 * k * sh, s * 0.12 * k * sh, a * sh)
    sx, sy, rot = _entrada(k)
    c.save(); c.translate(x, y - dy); c.rotate(rot); c.scale(s * sx * ax_ * (-1 if voltea else 1), s * sy * ay_); c.push_group()
    def cuerpo(cc):
        cc.move_to(-0.56, -1.62); cc.line_to(0.2, -1.62); cc.curve_to(0.22, -1.2, 0.24, -0.95, 0.34, -0.8)
        cc.curve_to(0.6, -0.78, 0.98, -0.62, 1.0, -0.3); cc.curve_to(1.01, -0.16, 0.92, -0.1, 0.8, -0.1)
        cc.line_to(-0.56, -0.1); cc.curve_to(-0.68, -0.1, -0.68, -0.32, -0.64, -0.6); cc.close_path()
    _pieza(c, cuerpo, base, (-0.68, -1.62, 1.01, -0.1), lw=0.05)
    luz, osc, linea = _ob_tonos(base)
    c.save(); c.new_path(); cuerpo(c); c.clip()
    _pe_elipse(0.72, -0.42, 0.34, 0.26)(c); c.set_source_rgba(*_mezcla(base, (1, 1, 0.85), 0.45), 0.55); c.fill()   # puntera
    c.rectangle(-0.7, -1.05, 1.2, 0.14); c.set_source_rgba(*osc, 0.55); c.fill()                                    # franja
    c.rectangle(-0.7, -1.05, 1.2, 0.035); c.set_source_rgba(*luz, 0.6); c.fill()
    _ob_brillo_pasa(c, (-0.68, -1.62, 1.0, -0.1), t, periodo=3.1)
    c.restore()
    _pieza(c, lambda cc: rrect(cc, -0.66, -1.8, 0.94, 0.24, 0.1), _mezcla(base, (1, 1, 1), 0.35), (-0.66, -1.8, 0.28, -1.56), lw=0.045, brillo=False)
    suela = hx("F4EEDC")
    _pieza(c, lambda cc: rrect(cc, -0.66, -0.2, 1.72, 0.2, 0.08), suela, (-0.66, -0.2, 1.06, 0.0), lw=0.04, brillo=False)
    c.set_source_rgba(*_ob_tonos(suela[:3])[2], 0.6)
    for i in range(9): c.rectangle(-0.58 + i * 0.18, -0.06, 0.09, 0.05); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def pinchos(F, x0, x1, y, alto=110, col="plata", t=0.0, k=1.0, a=1.0, doblados=0.0, centro=None):
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "plata"); luz, osc, linea = _ob_tonos(base)
    c = F.c; c.save(); c.push_group()
    ah = alto * k; w = alto * 0.62; n = max(2, int((x1 - x0) / w)); w = (x1 - x0) / n
    cen = (x0 + x1) / 2 if centro is None else centro
    _pieza(c, lambda cc: rrect(cc, x0 - 6, y - alto * 0.26, x1 - x0 + 12, alto * 0.26, 8), _mezcla(base, (0.2, 0.15, 0.35), 0.5),
           (x0, y - alto * 0.26, x1, y), lw=3.5, brillo=False)
    for i in range(n):
        xi = x0 + (i + 0.5) * w
        d = doblados * max(0.0, 1 - abs(xi - cen) / (alto * 2.2))
        bend = d * w * 0.9 * (1 if xi >= cen else -1)
        tip = (xi + bend, y - alto * 0.22 - (ah - alto * 0.22) * (1 - 0.55 * d))
        def pico(cc, xi=xi, tip=tip):
            cc.move_to(xi - w * 0.46, y - alto * 0.2); cc.curve_to(xi - w * 0.3, y - alto * 0.45, tip[0] - w * 0.08, tip[1] + alto * 0.2, *tip)
            cc.curve_to(tip[0] + w * 0.08, tip[1] + alto * 0.2, xi + w * 0.3, y - alto * 0.45, xi + w * 0.46, y - alto * 0.2); cc.close_path()
        _pieza(c, pico, base, (xi - w * 0.46, tip[1], xi + w * 0.46, y - alto * 0.2), lw=3.0, brillo=False)
        c.move_to(xi - w * 0.2, y - alto * 0.28); c.line_to(tip[0] - 1.5, tip[1] + 8)
        c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        tb = (t * 0.8 + i * 0.37) % 2.2                       # destello que recorre las puntas
        if tb < 0.25:
            c.arc(tip[0], tip[1] + 6, 9 * (1 - abs(tb - 0.12) / 0.13), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def planta_dientes(F, x, y, tam=460, col="menta", t=0.0, k=1.0, a=1.0, abre=None, voltea=False):
    if k <= 0.01 or a <= 0.01: return
    base = _ob_col(col, "menta"); s = tam / 2
    hoja = _mezcla(base, (0.1, 0.45, 0.2), 0.35); boca = hx("E83A5C")[:3]
    if abre is None: abre = 0.55 + 0.45 * math.sin(t * 2.6) ** 3 if math.sin(t * 2.6) > 0 else 0.55 + 0.55 * math.sin(t * 2.6)
    abre = max(0.0, min(1.0, abre)); ang = 0.1 + 0.95 * abre
    sway = 0.07 * math.sin(t * 1.4)
    c = F.c; _ob_sombra(c, x, y, s * 0.55 * k, s * 0.1 * k, a)
    sx, sy, rot = _entrada(k)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx * (-1 if voltea else 1), s * sy); c.push_group()
    # tallo y hojas
    c.move_to(0, 0); c.curve_to(-0.1, -0.5, 0.15 + sway, -0.9, sway * 2, -1.3)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*_ob_tonos(hoja)[2], 1); c.set_line_width(0.2); c.stroke_preserve()
    c.set_source_rgba(*hoja, 1); c.set_line_width(0.12); c.stroke()
    for sd, yy in ((-1, -0.25), (1, -0.55)):
        def lh(cc, sd=sd, yy=yy):
            cc.move_to(0, yy); cc.curve_to(sd * 0.25, yy - 0.35, sd * 0.75, yy - 0.3, sd * 0.85, yy - 0.12)
            cc.curve_to(sd * 0.6, yy + 0.05, sd * 0.25, yy + 0.08, 0, yy); cc.close_path()
        _pieza(c, lh, hoja, (min(0, sd * 0.85), yy - 0.4, max(0, sd * 0.85), yy + 0.08), lw=0.035, brillo=False)
        c.move_to(0, yy); c.curve_to(sd * 0.3, yy - 0.2, sd * 0.6, yy - 0.2, sd * 0.8, yy - 0.13)
        c.set_source_rgba(*_ob_tonos(hoja)[0], 0.7); c.set_line_width(0.02); c.stroke()
    # cabeza: dos lóbulos con bisagra en (bx, by)
    bx, by = -0.2 + sway * 2, -1.45
    c.save(); c.translate(bx, by)
    c.move_to(0, 0); c.line_to(1.05 * math.cos(-ang / 2), 1.05 * math.sin(-ang / 2)); c.line_to(1.05 * math.cos(ang / 2), 1.05 * math.sin(ang / 2)); c.close_path()
    c.set_source(rgrad(0.2, 0, 0, 1.1, [(0, (*_mezcla(boca, (0.2, 0, 0.05), 0.6), 1)), (1, (*boca, 1))])); c.fill()
    for lado in (-1, 1):
        c.save(); c.rotate(lado * ang / 2); c.scale(1, -lado)
        P = ((0, 0), (0.1, -0.42), (0.8, -0.5), (1.12, -0.04))
        def lob(cc):
            cc.move_to(*P[0]); cc.curve_to(*P[1], *P[2], *P[3]); cc.curve_to(0.8, 0.0, 0.3, 0.03, 0.0, 0.02); cc.close_path()
        _pieza(c, lob, base, (0, -0.42, 1.12, 0.03), lw=0.035, brillo=lado < 0)
        c.set_source_rgba(*_ob_tonos(base)[2], 1); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(10):                                  # pelitos largos del borde (como la atrapamoscas real)
            u = 0.22 + 0.74 * i / 9; m = 1 - u
            bx_ = m**3 * P[0][0] + 3 * m * m * u * P[1][0] + 3 * m * u * u * P[2][0] + u**3 * P[3][0]
            by_ = m**3 * P[0][1] + 3 * m * m * u * P[1][1] + 3 * m * u * u * P[2][1] + u**3 * P[3][1]
            dx_ = 3 * m * m * (P[1][0] - P[0][0]) + 6 * m * u * (P[2][0] - P[1][0]) + 3 * u * u * (P[3][0] - P[2][0])
            dy_ = 3 * m * m * (P[1][1] - P[0][1]) + 6 * m * u * (P[2][1] - P[1][1]) + 3 * u * u * (P[3][1] - P[2][1])
            nn = math.hypot(dx_, dy_) or 1; nx_, ny_ = dy_ / nn, -dx_ / nn
            c.move_to(bx_, by_); c.line_to(bx_ + nx_ * 0.17, by_ + ny_ * 0.17); c.set_line_width(0.04); c.stroke()
        c.save(); c.new_path(); lob(c); c.clip(); _pe_elipse(0.55, 0.02, 0.55, 0.13)(c); c.set_source_rgba(*boca, 0.85); c.fill(); c.restore()
        for i in range(6):                                   # dientes
            tx = 0.2 + i * 0.16
            c.move_to(tx - 0.05, 0.01); c.line_to(tx, 0.13); c.line_to(tx + 0.05, 0.01); c.close_path()
            c.set_source_rgba(1, 0.98, 0.92, 1); c.fill_preserve(); c.set_source_rgba(0.3, 0.2, 0.3, 1); c.set_line_width(0.015); c.stroke()
        c.restore()
    c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

# 5) ANIMALES NUEVOS en animal() (PRIORIDAD 1): "serpiente" (enroscada, de frente, lengua bífida que sale y entra),
#    "dragon" (dragón genérico chibi: alas de murciélago que aletean, cuernos, panza de placas, humito por la nariz)
#    y "abeja" (cuerpo con rayas, alas transparentes que vibran, antenas). Se usan igual que los demás:
#       animal(F, x, y_suelo, tipo="dragon", tam=600, col=None, cara="feliz", t=t, k=k)   (pixel=6 para juegos retro)
def _an_serpiente(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    sw = 0.1 * math.sin(t * 1.7 + fase) * nada
    for (cy, rx, ry) in ((0.74, 0.98, 0.26), (0.48, 0.8, 0.24), (0.24, 0.6, 0.2)):
        _pieza(c, _elipse(0, cy, rx, ry), base, (-rx, cy - ry, rx, cy + ry), lw=0.035, brillo=False)
        c.save(); c.new_path(); _elipse(0, cy, rx, ry)(c); c.clip()
        _elipse(0, cy + ry * 0.75, rx * 0.95, ry * 0.45)(c); c.set_source_rgba(*panza, 0.9); c.fill()
        for j in range(-3, 4):                               # rombos del lomo
            dx = j * rx * 0.28; c.move_to(dx, cy - ry * 0.75); c.line_to(dx + 0.07, cy - ry * 0.35); c.line_to(dx, cy + ry * 0.05); c.line_to(dx - 0.07, cy - ry * 0.35); c.close_path()
            c.set_source_rgba(*osc, 0.55); c.fill()
        c.restore()
    hx_ = sw
    cuello = lambda cc: (cc.move_to(-0.2, 0.22), cc.curve_to(-0.22, -0.05, hx_ - 0.2, -0.2, hx_ - 0.18, -0.4), cc.line_to(hx_ + 0.18, -0.4),
                         cc.curve_to(hx_ + 0.2, -0.2, 0.22, -0.05, 0.2, 0.22), cc.close_path())
    _pieza(c, cuello, base, (-0.22, -0.4, 0.22, 0.22), lw=0.035, brillo=False)
    c.save(); c.new_path(); cuello(c); c.clip()
    for j in range(5): c.rectangle(-0.3 + hx_ * (1 - j / 5), 0.15 - j * 0.12, 0.6, 0.04); c.set_source_rgba(*panza, 0.8); c.fill()
    c.restore()
    lg = (t + fase) % 2.2                                    # lengua bífida
    if lg < 0.5:
        L = 0.3 * math.sin(math.pi * lg / 0.5); y0 = -0.36
        c.set_source_rgba(0.9, 0.15, 0.3, 1); c.set_line_width(0.035); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(hx_, y0); c.line_to(hx_, y0 + L); c.stroke()
        c.move_to(hx_, y0 + L); c.line_to(hx_ - 0.06, y0 + L + 0.08); c.move_to(hx_, y0 + L); c.line_to(hx_ + 0.06, y0 + L + 0.08); c.stroke()
    c.save(); c.translate(hx_, 0)
    cab = lambda cc: (cc.move_to(-0.42, -0.58), cc.curve_to(-0.45, -0.88, -0.2, -0.98, 0, -0.98), cc.curve_to(0.2, -0.98, 0.45, -0.88, 0.42, -0.58),
                      cc.curve_to(0.4, -0.38, 0.18, -0.3, 0, -0.3), cc.curve_to(-0.18, -0.3, -0.4, -0.38, -0.42, -0.58), cc.close_path())
    _pieza(c, cab, base, (-0.45, -0.98, 0.45, -0.3), lw=0.035)
    _an_ojos(c, 0.2, -0.68, 0.12, mira, parp, iris, cara)
    for sd in (-1, 1): c.arc(sd * 0.07, -0.4, 0.018, 0, 6.3); c.set_source_rgba(*linea, 1); c.fill()
    c.set_source_rgba(*linea, 1); c.set_line_width(0.025); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if cara == "sorpresa": _an_boca_frente(c, -0.38, 0.06, cara, iris)
    else: c.move_to(-0.16, -0.36); c.curve_to(-0.06, -0.31 if cara in ("feliz", "contento") else -0.35, 0.06, -0.31 if cara in ("feliz", "contento") else -0.35, 0.16, -0.36); c.stroke()
    _an_mejillas(c, 0.3, -0.5, 0.06, cara)
    c.restore()

def _an_dragon(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    al = math.sin(t * 4.2 + fase) * nada
    mem = _mezcla(base, (0.35, 0.1, 0.5), 0.35); cuerno = hx("FFF0C8")[:3]
    for sd in (-1, 1):                                       # alas de murciélago (detrás)
        def ala(cc, sd=sd):
            cc.save(); cc.translate(sd * 0.35, -0.05); cc.rotate(sd * (0.15 + 0.3 * al)); cc.scale(sd, 1)
            cc.move_to(0, 0); cc.curve_to(0.3, -0.55, 0.75, -0.85, 1.05, -0.75); cc.curve_to(0.98, -0.5, 1.0, -0.3, 1.02, -0.1)
            cc.curve_to(0.88, -0.2, 0.8, -0.12, 0.75, 0.02); cc.curve_to(0.62, -0.06, 0.52, 0.0, 0.48, 0.12)
            cc.curve_to(0.35, 0.05, 0.2, 0.1, 0.12, 0.22); cc.close_path(); cc.restore()
        _pieza(c, ala, mem, (sd * 0.35 - 1.1, -0.95, sd * 0.35 + 1.1, 0.25), lw=0.03, brillo=False)
        c.save(); c.translate(sd * 0.35, -0.05); c.rotate(sd * (0.15 + 0.3 * al)); c.scale(sd, 1)
        c.set_source_rgba(*_ob_tonos(mem)[2], 0.8); c.set_line_width(0.03); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for (ex, ey) in ((1.0, -0.72), (0.75, 0.0), (0.48, 0.1)): c.move_to(0.05, -0.02); c.line_to(ex, ey); c.stroke()
        c.restore()
    def cola(cc):                                            # cola que se mueve, con punta de flecha genérica
        cc.save(); cc.translate(0.4, 0.82); cc.rotate(-0.25 + 0.25 * math.sin(t * 2.2 + fase) * nada)
        cc.move_to(0, -0.1); cc.curve_to(0.35, -0.05, 0.55, -0.25, 0.62, -0.5); cc.line_to(0.5, -0.5); cc.line_to(0.72, -0.78)
        cc.line_to(0.82, -0.44); cc.line_to(0.7, -0.47); cc.curve_to(0.62, -0.1, 0.35, 0.08, 0, 0.08); cc.close_path(); cc.restore()
    _pieza(c, cola, base, (0.4, 0.0, 1.25, 0.9), lw=0.03, brillo=False)
    cuerpo = lambda cc: (cc.move_to(-0.5, 0.92), cc.curve_to(-0.68, 0.45, -0.45, 0.02, 0, 0.02), cc.curve_to(0.45, 0.02, 0.68, 0.45, 0.5, 0.92), cc.close_path())
    _pieza(c, cuerpo, base, (-0.68, 0.02, 0.68, 0.92), lw=0.035, brillo=False)
    c.save(); c.new_path(); cuerpo(c); c.clip()
    _elipse(0, 0.6, 0.3, 0.42)(c); c.set_source_rgba(*panza, 1); c.fill()
    c.set_source_rgba(*_mezcla(panza, (0.6, 0.4, 0.2), 0.35), 1); c.set_line_width(0.025)
    for j in range(4): yy = 0.3 + j * 0.15; c.move_to(-0.26, yy); c.curve_to(-0.1, yy + 0.04, 0.1, yy + 0.04, 0.26, yy); c.stroke()
    c.restore()
    for sd in (-1, 1):
        _pieza(c, _elipse(sd * 0.27, 0.92, 0.17, 0.09), _mezcla(base, panza, 0.35), (sd * 0.27 - 0.17, 0.83, sd * 0.27 + 0.17, 1.0), lw=0.025, brillo=False)
        for g in (-1, 0, 1): c.arc(sd * 0.27 + g * 0.08, 0.98, 0.025, 0, 6.3); c.set_source_rgba(*cuerno, 1); c.fill()
        _pieza(c, _elipse(sd * 0.42, 0.38, 0.1, 0.14), base, (sd * 0.42 - 0.1, 0.24, sd * 0.42 + 0.1, 0.52), lw=0.025, brillo=False)
    for sd in (-1, 1):                                       # cuernos
        def cu(cc, sd=sd):
            cc.move_to(sd * 0.28, -0.82); cc.curve_to(sd * 0.36, -1.0, sd * 0.5, -1.12, sd * 0.62, -1.12)
            cc.curve_to(sd * 0.55, -1.0, sd * 0.5, -0.88, sd * 0.5, -0.74); cc.close_path()
        _pieza(c, cu, cuerno, (min(sd * 0.28, sd * 0.62), -1.12, max(sd * 0.28, sd * 0.62), -0.74), lw=0.025, brillo=False)
    for j in (-1, 0, 1):                                     # crestas
        c.move_to(j * 0.15 - 0.06, -0.9); c.line_to(j * 0.15, -1.04 + abs(j) * 0.04); c.line_to(j * 0.15 + 0.06, -0.9); c.close_path()
        c.set_source_rgba(*_mezcla(base, (1, 0.6, 0.3), 0.45), 1); c.fill_preserve(); c.set_source_rgba(*linea, 1); c.set_line_width(0.02); c.stroke()
    cab = _elipse(0, -0.45, 0.66, 0.5)
    _pieza(c, cab, base, (-0.66, -0.95, 0.66, 0.05), lw=0.035)
    hoc = _elipse(0, -0.2, 0.38, 0.22)
    _pieza(c, hoc, _mezcla(base, panza, 0.55), (-0.38, -0.42, 0.38, 0.02), lw=0.025, brillo=False, luz_borde=0.4)
    for sd in (-1, 1): _elipse(sd * 0.12, -0.27, 0.035, 0.025)(c); c.set_source_rgba(*linea, 1); c.fill()
    _an_ojos(c, 0.3, -0.55, 0.13, mira, parp, iris, cara)
    _an_boca_frente(c, -0.14, 0.1, cara, iris)
    if cara in ("feliz", "contento"):                        # colmillitos
        for sd in (-1, 1): c.move_to(sd * 0.1 - 0.025, -0.1); c.line_to(sd * 0.1, -0.05); c.line_to(sd * 0.1 + 0.025, -0.1); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    hu = (t + fase) % 2.6                                    # humito por la nariz
    if hu < 1.0:
        for sd in (-1, 1):
            for j in range(3):
                u = hu - j * 0.15
                if 0 < u < 0.8:
                    c.arc(sd * (0.14 + 0.25 * u), -0.3 - 0.35 * u, 0.04 + 0.07 * u, 0, 6.3); c.set_source_rgba(0.92, 0.92, 1, 0.55 * (1 - u / 0.8)); c.fill()
    _an_mejillas(c, 0.45, -0.32, 0.08, cara)

def _an_abeja(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    vib = 0.75 + 0.25 * math.sin(t * 46 + fase) * nada
    oscuro = hx("2E2440")[:3]
    for sd in (-1, 1):                                       # alas transparentes que vibran
        for (dx, dy, rx, ry, rr) in ((0.55, -0.3, 0.42, 0.26, -0.5), (0.5, 0.02, 0.3, 0.18, 0.2)):
            c.save(); c.translate(sd * dx, dy); c.rotate(sd * rr); c.scale(rx, ry * vib); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgba(0.85, 0.95, 1, 0.55); c.fill_preserve(); c.set_source_rgba(0.4, 0.6, 0.85, 0.9); c.set_line_width(0.02); c.stroke()
    cuerpo = _elipse(0, 0.45, 0.58, 0.5)
    _pieza(c, cuerpo, base, (-0.58, -0.05, 0.58, 0.95), lw=0.035, brillo=False)
    c.save(); c.new_path(); cuerpo(c); c.clip()
    for yy in (0.32, 0.62): c.rectangle(-0.7, yy, 1.4, 0.13); c.set_source_rgba(*oscuro, 1); c.fill()
    c.restore()
    c.move_to(-0.08, 0.92); c.line_to(0, 1.02); c.line_to(0.08, 0.92); c.close_path(); c.set_source_rgba(*oscuro, 1); c.fill()
    c.set_source_rgba(*oscuro, 1); c.set_line_width(0.035); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):                                       # antenas y patitas
        c.move_to(sd * 0.15, -0.8); c.curve_to(sd * 0.2, -1.0, sd * 0.35, -1.05, sd * 0.4, -1.08); c.stroke()
        c.arc(sd * 0.42, -1.1, 0.06, 0, 6.3); c.fill()
        c.move_to(sd * 0.3, 0.85); c.line_to(sd * 0.36, 0.97); c.stroke()
    cab = _elipse(0, -0.42, 0.5, 0.44)
    _pieza(c, cab, base, (-0.5, -0.86, 0.5, 0.02), lw=0.035)
    _an_ojos(c, 0.2, -0.45, 0.12, mira, parp, iris, cara)
    _an_boca_frente(c, -0.22, 0.08, cara, iris)
    _an_mejillas(c, 0.33, -0.3, 0.07, cara)


# ---------- 14 dic 2026 (tarde, pedido de Dany): personas en RETRO como SPRITES de juego ----------
# Antes, en las escenas RETRO la persona se dibujaba lisa y luego TODA la escena se pasaba a píxeles: cada vez que el
# personaje se movía (o la cámara hacía zoom) los bordes caían en otros bloques y los píxeles cambiaban de color de un
# cuadro a otro, los brazos y la cara se mezclaban ("se ve como dibujo amateur"). Ahora, en una escena RETRO, persona():
#   · se dibuja en su propia cuadrícula de sprite (1 píxel del sprite = 8 px de pantalla, la misma rejilla del modo RETRO),
#     con su punto de apoyo pegado a la rejilla: al moverse avanza píxel entero, como en un juego;
#   · usa una PALETA FIJA por personaje (sacada una vez de sus colores, ~12 tonos planos + contorno): el mismo píxel no
#     cambia de color de un cuadro a otro;
#   · contorno de 1 píxel oscuro alrededor de la silueta; ojos grandes y nítidos (modo píxel de los ojos);
#   · animación a cuadros como en un juego: dibujos a 8 por segundo, sin "respiración", y los zooms del guion cambian su
#     tamaño en escalones (no en continuo);
#   · la sombra en el suelo se dibuja aparte.
# Nada que cambiar en los guiones. Para volver a lo anterior: motor.RETRO["sprite"] = False
_SPRITE = [False]
_SPRITE_PAL = {}
_SPR_BUF = [None]
class _FS:
    def __init__(s, c): s.c = c; s.g = c
def _persona_sprite(F, oficio, x, y, tam, col, cara, gesto, t, lt, k, a, piel, pelo, mira, camina, salto, prop, cuerpo=0.0, musculo=0.0):
    _sprite(F, lambda f, tq, lq, kq: persona(f, oficio, x, y, tam, col, cara, gesto, tq, lq, kq, 1.0, piel, pelo, mira, camina, salto, prop, cuerpo, musculo),
            x, y, (oficio, str(col), piel, pelo) + ((round(cuerpo, 2), round(musculo, 2)) if (cuerpo or musculo) else ()), t, lt, k, a, sombra=(tam * 0.30 * (1 + 0.3 * max(0, cuerpo)), tam * 0.06))

def _sprite_colores(dibuja, x, y, n):
    """los píxeles del sprite ya entrado (k = 1) y de tamaño normal: de ahí sale su paleta. Antes salía del primer cuadro que se
    dibujaba y, si el personaje venía entrando chiquito, se quedaba sin colores (15 dic)"""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // n + 4, 2 * H // n); cc = cairo.Context(surf)
    cc.scale(1 / n, 1 / n); cc.translate(W / 2 - x, 2 * H - 200 - y); g0, px0 = _SPRITE[0], _PIXEL[0]; _SPRITE[0] = _PIXEL[0] = True
    try: dibuja(_FS(cc), 1.0, 1.0, 1.0)
    finally: _SPRITE[0], _PIXEL[0] = g0, px0
    surf.flush(); d = np.ndarray((surf.get_height(), surf.get_stride() // 4, 4), np.uint8, surf.get_data()); al = d[:, :, 3].astype(np.float32)
    return (d[:, :, :3].astype(np.float32) * 255 / np.maximum(al, 1)[:, :, None])[al >= 128]

def _sprite(F, dibuja, x, y, clave, t, lt, k, a, sombra=None, extra=None):
    """dibuja(F_falso, t, lt, k) sale como sprite de juego: rejilla de 8 px, paleta fija por 'clave', contorno de 1 px, 8 dibujos/s"""
    n = _retro_px(); c = F.c
    fps = 8.0
    tq = math.floor(t * fps + 1e-6) / fps
    lq = None if lt is None else math.floor(lt * fps + 1e-6) / fps
    if sombra: _ob_sombra(c, x, y + sombra[1] / 3, sombra[0] * k, sombra[1] * k, a)   # sombra aparte (vector)
    m0 = c.get_matrix()
    dx, dy = m0.transform_point(x, y)
    ax_, ay_ = round(dx / n) * n, round(dy / n) * n                               # apoyo pegado a la rejilla
    q = 0.05
    sx_ = max(q, round(m0.xx / q) * q) if m0.xx > 0 else min(-q, round(m0.xx / q) * q)
    sy_ = max(q, round(m0.yy / q) * q) if m0.yy > 0 else min(-q, round(m0.yy / q) * q)   # también de cabeza (17 dic)
    kq = max(0.05, round(k / 0.1) * 0.1) if k < 0.999 else 1.0                  # la entrada también va en escalones
    sw_, sh_ = W // n + 4, H // n + 4
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw_, sh_); cc = cairo.Context(surf)
    cc.scale(1 / n, 1 / n); cc.translate(ax_, ay_); cc.transform(cairo.Matrix(sx_, 0, 0, sy_, 0, 0)); cc.translate(-x, -y)
    _SPRITE[0] = True; px0 = _PIXEL[0]; _PIXEL[0] = True
    try:
        dibuja(_FS(cc), tq, lq, kq)
    finally:
        _SPRITE[0] = False; _PIXEL[0] = px0
    surf.flush()
    d = np.ndarray((sh_, surf.get_stride() // 4, 4), np.uint8, surf.get_data())
    al = d[:, :, 3].astype(np.float32); op = al >= 128
    if not op.any(): return
    rgb = d[:, :, :3].astype(np.float32) * 255 / np.maximum(al, 1)[:, :, None]     # BGR sin alfa premultiplicado
    pal = _SPRITE_PAL.get(clave)
    if pal is None:                                                               # paleta fija del personaje (una vez)
        # colores dominantes (los que ocupan ≥ 3 píxeles), sin juntar tonos distintos (amarillo del casco ≠ piel)
        pix = _sprite_colores(dibuja, x, y, n).clip(0, 255)
        if len(pix) < 20: pix = rgb[op].clip(0, 255)
        b_ = (pix // 16).astype(np.int32); key = b_[:, 0] * 256 + b_[:, 1] * 16 + b_[:, 2]
        uk, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
        cand = [(cnt[i], pix[inv == i].mean(0)) for i in np.argsort(-cnt) if cnt[i] >= 3]
        if extra is not None:                                  # sin grises de mezcla: los ojos quedan blanco y tinta, no grises
            gris = lambda v: (v.max() - v.min()) < 0.22 * max(1, v.max()) and 45 < v.max() < 238
            cand = [q for q in cand if not gris(q[1]) or q[0] > 0.06 * len(pix)]
        sel = []
        for _, cc_ in cand:
            if all(np.sqrt((((cc_ - o) ** 2) * np.array([0.2, 0.45, 0.35])).sum()) > 16 for o in sel): sel.append(cc_)
            if len(sel) >= 18: break
        if extra is not None: sel += [np.array(v[:3][::-1], np.float32) * 255 for v in [(1, 1, 1), (0.09, 0.07, 0.16)] + list(extra)]
        pal = np.array(sel, np.float32)
        _SPRITE_PAL[clave] = pal
    wts = np.array([0.2, 0.45, 0.35], np.float32)                                 # (BGR) pesos de luminancia
    idx = (((rgb[:, :, None, :] - pal[None, None, :, :]) ** 2) * wts).sum(-1).argmin(-1)
    out = np.zeros_like(d)
    qq = pal[idx]
    out[op, :3] = qq[op].clip(0, 255).astype(np.uint8); out[op, 3] = 255
    borde = (~op) & (np.roll(op, 1, 0) | np.roll(op, -1, 0) | np.roll(op, 1, 1) | np.roll(op, -1, 1))
    ink = pal[np.argmin((pal * np.array([0.11, 0.59, 0.3], np.float32)).sum(-1))] * 0.6   # contorno: el tono más oscuro
    out[borde, 0], out[borde, 1], out[borde, 2], out[borde, 3] = int(ink[0]), int(ink[1]), int(ink[2]), 255
    d[:] = out; surf.mark_dirty()
    if a >= 0.999:                                                                # el paso RETRO respeta estos colores
        if _SPR_BUF[0] is None: _SPR_BUF[0] = np.zeros((sh_, sw_, 4), np.uint8)
        m_ = out[:, :sw_, 3] == 255; _SPR_BUF[0][m_] = out[:, :sw_][m_]
    c.save(); c.identity_matrix(); c.scale(n, n); c.set_source_surface(surf, 0, 0)
    c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint_with_alpha(a); c.restore()

# =====================================================================================================================
# ---------- 15 dic 2026 (director de arte): criaturas con brazos, piernas y gestos; criaturas y animales como sprites en ----------
# ---------- RETRO; escenario(); árbol, roca, carpeta, casilla, barra, rayo, balanza nueva; desarma(); sonidos nuevos ----------
# =====================================================================================================================
# 1) criatura(): ahora tiene brazos, piernas y gestos. El gesto sale solo según la cara, o se elige:
#       gesto = "quieto" "saluda" "apunta" "sorpresa" "miedo" "festeja" "piensa" "enojo" "esfuerzo" "triste";  lt=lt anima la entrada
#       camina=1 da pasos · cola=True · manchas=True · colmillos=True · accesorio="corona"|"lentes"|"audifonos"
#       silueta=True → solo la sombra negra con borde de luz de su color y dos ojos que brillan (para "el que nunca viste")
#       brazos=False → sin brazos, como antes
_ESCENARIO = [False]
_CR_GESTO = {"sorpresa": "sorpresa", "enojo": "enojo", "triste": "triste", "contento": "festeja", "confundido": "piensa",
             "concentrado": "esfuerzo", "mareado": "triste"}

def _cr_pincel(c, camino, w, base, luz, osc, linea, lw):
    """trazo grueso con contorno y volumen (brazos, piernas, colas)"""
    if _PLG[0]: return _tubo_poligonos(c, camino, w, base)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); camino(c); c.set_source_rgba(*linea, 1); c.set_line_width(w + lw * 1.9); c.stroke()
    c.new_path(); camino(c); c.set_source_rgba(*_mezcla(base, osc, 0.18), 1); c.set_line_width(w); c.stroke()
    c.save(); c.translate(-w * 0.14, -w * 0.16); c.new_path(); camino(c); c.set_source_rgba(*_mezcla(base, luz, 0.4), 1); c.set_line_width(w * 0.5); c.stroke(); c.restore()

def _cr_piernas(c, base, luz, osc, linea, lw, t, PL, camina, salto):
    fr = (1, 0, -1, 0)[int(math.floor(t * 8 + 1e-6)) % 4] if _SPRITE[0] else math.sin(t * 9)
    for sd in (-1, 1):
        p = fr * sd * camina; lev = max(0, p) * 0.14; x0 = sd * 0.40; x1 = x0 + p * 0.12 + sd * 0.03; y1 = 0.90 - lev + 0.06 * salto
        _cr_pincel(c, lambda q: (q.move_to(x0, 0.72 - PL), q.line_to(x1, y1 - 0.05)), 0.30, base, luz, osc, linea, lw)
        c.save(); c.translate(x1 + sd * 0.05, y1); c.scale(0.28, 0.135); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*linea, 1); c.set_line_width(0.001 if _PLG[0] else lw * 1.8); c.stroke_preserve()
        c.set_source(lgrad(0, y1 - 0.13, 0, y1 + 0.13, [(0, (*_mezcla(base, luz, 0.3), 1)), (1, (*osc, 1))])); c.fill()

def _cr_cola(c, base, luz, osc, linea, lw, t, PL, camina):
    v = 0.16 * math.sin(t * (6 if camina else 2.6))
    def cam(q): q.move_to(0.55, 0.68 - PL); q.curve_to(1.15, 0.85 - PL, 1.35, 0.45 - PL, 1.32 + v, 0.02 - PL)
    _cr_pincel(c, cam, 0.24, base, luz, osc, linea, lw)
    c.arc(1.32 + v, -0.04 - PL, 0.21, 0, 2 * math.pi); c.set_source_rgba(*linea, 1); c.set_line_width(0.001 if _PLG[0] else lw * 1.9); c.stroke_preserve()
    c.set_source(rgrad(1.26 + v, -0.12 - PL, 0.02, 0.28, [(0, (*luz, 1)), (1, (*_mezcla(base, (1, 1, 1), 0.2), 1))])); c.fill()

def _cr_brazos(c, gesto, g, base, luz, osc, linea, lw, t, lt, camina, forma):
    hx_ = {"gota": 0.90, "frijol": 0.84, "nube": 0.94}.get(forma, 0.93); hy = 0.24
    vai = 0.04 * math.sin(t * 2.2) if not _SPRITE[0] else 0.0
    sw = (math.sin(t * 9) if not _SPRITE[0] else (1, 0, -1, 0)[int(math.floor(t * 8 + 1e-6)) % 4]) * 0.16 * camina
    ola = math.sin(lt * 11) * 0.16
    for sd in (-1, 1):
        rep = (hx_ + 0.24, 0.64 + vai - sw * sd); codo = (hx_ + 0.30, 0.36)          # reposo: a los lados (x en "hacia afuera")
        m, e = rep, codo
        if gesto == "saluda" and sd > 0: m, e = (hx_ + 0.36 + ola, -0.62), (hx_ + 0.48, 0.12)
        elif gesto == "apunta" and sd > 0: m, e = (hx_ + 0.72, -0.10 + vai), (hx_ + 0.30, 0.34)
        elif gesto == "festeja": m, e = (hx_ + 0.24 + ola * sd * 0.5, -0.72), (hx_ + 0.42, 0.04)
        elif gesto == "sorpresa": m, e = (0.74, 0.30), (hx_ + 0.34, 0.62)
        elif gesto == "miedo": m, e = (0.27, 0.56), (hx_ + 0.20, 0.82)
        elif gesto == "piensa" and sd > 0: m, e = (0.30, 0.66), (hx_ + 0.26, 0.86)
        elif gesto == "piensa": m, e = (0.22, 0.86), (hx_ + 0.12, 0.96)
        elif gesto == "enojo": m, e = (0.80, 0.74), (hx_ + 0.52, 0.52)
        elif gesto == "esfuerzo": m, e = (hx_ + 0.30, 0.02 + 0.03 * math.sin(t * 30)), (hx_ + 0.42, 0.36)
        elif gesto == "triste": m, e = (hx_ + 0.02, 0.80), (hx_ + 0.16, 0.50)
        mx, my = lerp(rep[0], m[0], g) * sd, lerp(rep[1], m[1], g); ex, ey = lerp(codo[0], e[0], g) * sd, lerp(codo[1], e[1], g)
        x0 = sd * (hx_ - 0.12)
        _cr_pincel(c, lambda q: (q.move_to(x0, hy), q.curve_to(lerp(x0, ex, 0.7), lerp(hy, ey, 0.7), ex, ey, mx, my)), 0.21, base, luz, osc, linea, lw)
        c.arc(x0 - sd * 0.05, hy, 0.135, 0, 2 * math.pi); c.set_source_rgba(*_mezcla(base, osc, 0.10 if sd < 0 else 0.35), 1); c.fill()   # une el hombro con el cuerpo
        c.arc(mx, my, 0.165, 0, 2 * math.pi); c.set_source_rgba(*linea, 1); c.set_line_width(0.001 if _PLG[0] else lw * 1.8); c.stroke_preserve()
        c.set_source(rgrad(mx - 0.06, my - 0.07, 0.01, 0.22, [(0, (*luz, 1)), (1, (*base, 1))])); c.fill()

def _cr_accesorio(c, tipo, top, lw, t):
    oro = OBJETO_COLORES["oro"][:3]
    if tipo == "corona":
        def cor(q):
            y = top + 0.10; q.move_to(-0.42, y); q.line_to(-0.50, y - 0.42); q.line_to(-0.22, y - 0.22); q.line_to(0, y - 0.52)
            q.line_to(0.22, y - 0.22); q.line_to(0.50, y - 0.42); q.line_to(0.42, y); q.curve_to(0.2, y + 0.1, -0.2, y + 0.1, -0.42, y); q.close_path()
        _pieza(c, cor, oro, (-0.5, top - 0.42, 0.5, top + 0.15), lw=lw, brillo=False)
        c.arc(0, top - 0.02, 0.07, 0, 6.3); c.set_source_rgba(1, 0.25, 0.4, 1); c.fill()
    elif tipo == "lentes":
        for sd in (-1, 1):
            rrect(c, sd * 0.38 - 0.31, -0.28, 0.62, 0.44, 0.14); c.set_source_rgba(0.06, 0.05, 0.12, 1); c.fill()
            c.move_to(sd * 0.38 - 0.18, -0.06); c.line_to(sd * 0.38 + 0.02, -0.22); c.set_source_rgba(0.5, 0.9, 1, 0.9); c.set_line_width(0.07); c.stroke()
        c.move_to(-0.12, -0.14); c.line_to(0.12, -0.14); c.set_source_rgba(0.06, 0.05, 0.12, 1); c.set_line_width(0.1); c.stroke()
    elif tipo == "audifonos":
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, col in ((0.24, (0.08, 0.05, 0.14)), (0.11, (1, 0.35, 0.55))):
            c.new_path(); c.arc(0, -0.05, 0.98, math.pi * 1.02, math.pi * 1.98); c.set_source_rgba(*col, 1); c.set_line_width(w); c.stroke()
        for sd in (-1, 1):
            b = sd
            _pieza(c, lambda q, b=b: rrect(q, b * 0.98 - 0.15, -0.28, 0.30, 0.52, 0.13), (1, 0.35, 0.55), (b * 0.98 - 0.15, -0.28, b * 0.98 + 0.15, 0.24), lw=lw * 0.8, brillo=False)

# 2) ESCENARIOS de pantalla completa en 3-4 capas con paralaje (una línea al principio de la escena):
#       escenario(F, t, "bosque"|"tormenta"|"cueva"|"circuito"|"desierto"|"ciudad"|"oficina", x=0, piso=1330)
#    x = cuánto avanzó la cámara (px): x=300*lt para que el protagonista camine; si no, las capas derivan solas, despacio.
#    piso = altura del suelo (los protagonistas van con y_suelo = piso + 40 a + 80). Trae su propio suelo: el motor apaga ahí la
#    cuadrícula neón. Arriba queda oscuro y tranquilo para el texto. "circuito" = por dentro de la consola o el cartucho.
#    Todos son lugares genéricos inventados: ningún nivel ni mapa de un juego.
_ESC_PAL = {  # cielo arriba, cielo abajo, luz, lejos, medio, cerca, suelo, borde del suelo
    "bosque":   ("06122E", "1B6A78", "7DF0C8", "175264", "0F3D4C", "0A2A38", "14573F", "5BE08A"),
    "tormenta": ("07041C", "40207E", "B79CFF", "2E1A63", "221250", "160A38", "1C1140", "7C5CE0"),
    "cueva":    ("070C22", "245A8C", "39D8F0", "152A5C", "0C1638", "0A1028", "1B2447", "4C6FC4"),
    "circuito": ("031318", "0A4A48", "3DF5C0", "0D5F58", "0A4742", "062E2C", "07322F", "2FE0A8"),
    "desierto": ("1A0B38", "E0603F", "FFD07A", "A23A55", "7A2850", "4E1A40", "B8552E", "FFB45C"),
    "ciudad":   ("060A24", "3A2E7E", "FF8FD0", "2B2766", "1E1B4E", "121034", "17163A", "FF6FB0"),
    "oficina":  ("17163C", "33306E", "FFD98A", "3F3C80", "2A2860", "1C1A44", "5A3A3A", "C88A5A"),
}
_PLG_PROPIO = set()                                        # lugares que en polígonos usan su propio dibujo con aristas (19 dic)
_ESC_AZAR = np.random.default_rng(15).random((7, 64))
def _ez(a, i): return float(_ESC_AZAR[a % 7][i % 64])

def escenario(F, t, tipo="bosque", x=0.0, piso=1330, fuerza=1.0):
    _ESCENARIO[0] = True
    tipo = tipo if tipo in _ESC_PAL else "bosque"
    if _PLG[0] and tipo not in _PLG_PROPIO: return _escenario_poligonos(F, t, tipo, x + t * 14, piso)
    ci, ca, lz, le, me, ce, su, bo = [hx(v)[:3] for v in _ESC_PAL[tipo]]
    c, g = F.c, F.g; x = x + t * 14; X0, X1 = -500, W + 500
    c.set_source(lgrad(0, 260, 0, piso, [(0, (*ci, 1)), (0.45, (*_mezcla(ci, ca, 0.45), 1)), (1, (*ca, 1))])); c.rectangle(X0, -900, X1 - X0, H + 1800); c.fill()
    c.set_source(rgrad(640, piso - 260, 20, 780, [(0, (*lz, 0.42 * fuerza)), (0.5, (*lz, 0.13 * fuerza)), (1, (*lz, 0))])); c.rectangle(X0, -900, X1 - X0, H + 1800); c.fill()
    def rep(paso, vel):                                        # copias de la capa que cruzan la pantalla: (índice fijo, x)
        d = x * vel; n0 = int(math.floor((d + X0) / paso)); return [(n, n * paso - d) for n in range(n0, n0 + int((X1 - X0) / paso) + 2)]
    def loma(vel, alto, amp, col, sem):
        d = x * vel; c.new_path(); c.move_to(X0, H + 900)
        for q in range(X0, X1 + 1, 30):
            u = (q + d) / 210.0; c.line_to(q, piso - alto - amp * (0.6 * math.sin(u + sem) + 0.4 * math.sin(u * 2.3 + sem * 2)))
        c.line_to(X1, H + 900); c.close_path(); c.set_source_rgba(*col, 1); c.fill()
    globals()["_es_" + tipo](F, c, g, t, x, piso, rep, loma, dict(ci=ci, ca=ca, lz=lz, le=le, me=me, ce=ce, su=su, bo=bo))

def _es_suelo(c, piso, p, rep, piedras=True, vel=1.0):
    c.set_source(lgrad(0, piso, 0, piso + 520, [(0, (*p["su"], 1)), (1, (*_mezcla(p["su"], (0.02, 0.01, 0.06), 0.72), 1))])); c.rectangle(-500, piso, W + 1000, H + 900 - piso); c.fill()
    c.set_source_rgba(*p["bo"], 1); c.rectangle(-500, piso, W + 1000, 16); c.fill()
    c.set_source_rgba(*_mezcla(p["bo"], p["su"], 0.55), 1); c.rectangle(-500, piso + 16, W + 1000, 14); c.fill()
    if not piedras: return
    for f, (yy, hh) in enumerate(((90, 22), (190, 30), (320, 40), (470, 50))):       # hileras en perspectiva: más grandes cerca
        for n, q in rep(230 + f * 60, vel * (1 + 0.25 * f)):
            if _ez(f + 4, n) < 0.3: continue
            w = (34 + 120 * _ez(f, n)) * (1 + 0.3 * f); xx = q + 150 * _ez(f + 1, n); yy_ = yy + 46 * (_ez(f + 2, n) - 0.5) * (1 + 0.4 * f)
            rrect(c, xx, piso + yy_, w, hh, hh * 0.45); c.set_source_rgba(*_mezcla(p["su"], (0, 0, 0.05), 0.42), 1); c.fill()
            rrect(c, xx + 5, piso + yy_, w - 10, hh * 0.35, hh * 0.17); c.set_source_rgba(*_mezcla(p["su"], p["bo"], 0.30), 1); c.fill()

def _es_bosque(F, c, g, t, x, piso, rep, loma, p):
    loma(0.12, 250, 80, _mezcla(p["le"], p["ca"], 0.35), 0.4)
    def pinos(paso, vel, col, esc, sem):
        for n, q in rep(paso, vel):
            h = (300 + 200 * _ez(sem, n)) * esc; xx = q + paso * 0.5 * _ez(sem + 1, n); b = piso + 10; m = 2.5 * math.sin(t * 1.1 + n)
            c.set_source_rgba(*_mezcla(col, (0, 0, 0.05), 0.3), 1); c.rectangle(xx - 13 * esc, b - h * 0.3, 26 * esc, h * 0.3); c.fill()
            for lado, cc in ((0, col), (1, _mezcla(col, p["lz"], 0.16))):            # lado con luz a la izquierda
                for z in range(4):
                    y0 = b - h * (0.16 + 0.21 * z); w = h * (0.30 - 0.055 * z); pt = y0 - h * 0.33
                    c.move_to(xx + m * z, pt); c.line_to(xx - w, y0)
                    if lado == 0: c.line_to(xx + w, y0)
                    else: c.line_to(xx - w * 0.25, y0 + h * 0.02)
                    c.close_path(); c.set_source_rgba(*cc, 1); c.fill()
    pinos(150, 0.28, p["le"], 0.85, 0); loma(0.5, 40, 24, _mezcla(p["me"], p["su"], 0.4), 2.0); pinos(290, 0.55, p["me"], 1.25, 2)
    _es_suelo(c, piso, p, rep)
    for n, q in rep(46, 1.0):                                                        # pasto
        h = 16 + 26 * _ez(3, n); xx = q + 20 * _ez(4, n); m = 5 * math.sin(t * 2 + n * 0.7)
        c.move_to(xx - 9, piso + 6); c.line_to(xx + m, piso - h); c.line_to(xx + 9, piso + 6); c.close_path(); c.set_source_rgba(*p["bo"], 1); c.fill()
    for i in range(12):                                                             # luciérnagas
        fx = (_ez(5, i) * 1300 - x * 0.7 + 40 * math.sin(t * 0.8 + i)) % 1300 - 110; fy = piso - 90 - 420 * _ez(6, i) + 24 * math.sin(t * 1.3 + i * 2)
        al = 0.35 + 0.65 * max(0, math.sin(t * 2.4 + i * 1.7)); c.arc(fx, fy, 7, 0, 6.3); c.set_source_rgba(1, 1, 0.6, al); c.fill()
        g.arc(fx, fy, 14, 0, 6.3); g.set_source_rgba(0.9, 1, 0.4, 0.7 * al); g.fill()

def _nubes(c, rep, t, y, paso, vel, col, luz, esc, sem):
    for n, q in rep(paso, vel):
        xx = q + paso * 0.4 * _ez(sem, n); yy = y + 70 * _ez(sem + 1, n)
        bolas = [(dx * esc, dy * esc, r * esc) for dx, dy, r in ((-190, 20, 80), (-95, -28, 112), (20, -55, 135), (130, -15, 108), (215, 24, 74))]
        for dx, dy, r in bolas: c.arc(xx + dx, yy + dy - 9 * esc, r, 0, 6.3); c.set_source_rgba(*luz, 1); c.fill()
        for dx, dy, r in bolas: c.arc(xx + dx, yy + dy + 5 * esc, r, 0, 6.3); c.set_source_rgba(*col, 1); c.fill()
        c.rectangle(xx - 190 * esc, yy + 10 * esc, 400 * esc, 62 * esc); c.fill()
        for i in range(6): c.arc(xx + (-185 + 78 * i) * esc, yy + (72 + 12 * (i % 2)) * esc, 48 * esc, 0, 6.3); c.fill()

def rayo(F, x0, y0, x1, y1, p=1.0, ancho=26, col=None, semilla=0, ramas=True, a=1.0):
    """rayo de tormenta en zigzag de (x0, y0) a (x1, y1); p 0→1 = cuánto bajó; semilla cambia la forma (cámbiala cada ~0.1 s para que chisporrotee)"""
    if p <= 0.01 or a <= 0.01: return
    col = (col or hx("FFF27A"))[:3]; c = F.c; n = 9; L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / max(L, 1), (x1 - x0) / max(L, 1)
    pts = []
    for i in range(n + 1):
        u = i / n; d = 0 if i in (0, n) else (1 if i % 2 else -1) * L * (0.045 + 0.06 * _ez(2 + semilla, i + semilla * 5))
        pts.append((lerp(x0, x1, u) + nx * d, lerp(y0, y1, u) + ny * d))
    m = max(2, int(round(1 + p * n))); pts = pts[:m]
    tr = [(pts, 1.0)]
    if ramas:
        for i in (3, 6):
            if i < len(pts):
                s = 1 if i == 3 else -1; bx, by = pts[i]
                tr.append(([(bx, by), (bx + s * L * 0.09, by + L * 0.07), (bx + s * L * 0.10, by + L * 0.14), (bx + s * L * 0.17, by + L * 0.20)], 0.5))
    for w, cc, al in ((1.9, _ob_tonos(col)[2], 1), (1.0, col, 1), (0.38, (1, 1, 1), 1)):
        for pp, e in tr:                                        # afilado: más grueso arriba, punta abajo
            izq, der = [], []
            for i, (qx, qy) in enumerate(pp):
                h = ancho * e * w * 0.5 * (1 - 0.85 * i / max(1, len(pp) - 1)) + (ancho * 0.14 if w > 1.5 else 0); izq.append((qx + nx * h, qy + ny * h)); der.append((qx - nx * h, qy - ny * h))
            c.new_path(); [c.line_to(*q) for q in izq + der[::-1]]; c.close_path(); c.set_source_rgba(*cc, a * al); c.fill()
    g = F.g; g.set_line_cap(cairo.LINE_CAP_ROUND); g.set_line_join(cairo.LINE_JOIN_ROUND); g.new_path(); [g.line_to(*q) for q in pts]
    g.set_line_width(ancho * 1.6); g.set_source_rgba(*col, 0.7 * a); g.stroke()

def _es_tormenta(F, c, g, t, x, piso, rep, loma, p):
    per = 1.9; u = (t + 1.2) % per; n = int((t + 1.2) // per); fl = math.exp(-u * 7) if u < 0.8 else 0.0      # relámpago cada ~2 s
    if fl > 0.02:
        c.set_source(lgrad(0, 300, 0, piso, [(0, (0.6, 0.5, 1, 0.20 * fl)), (1, (0.85, 0.8, 1, 0.62 * fl))])); c.rectangle(-500, -900, W + 1000, H + 1800); c.fill()
    _nubes(c, rep, t, 760, 520, 0.10, _mezcla(p["le"], p["ca"], 0.3), _mezcla(p["le"], p["lz"], 0.30 + 0.4 * fl), 1.15, 0)
    loma(0.15, 170, 120, _mezcla(p["le"], (0, 0, 0), 0.1), 1.0)
    if u < 0.42:
        xr = 180 + 760 * _ez(3, n); rayo(F, xr, 700, xr + 130 * (_ez(4, n) - 0.5), piso - 60, p=min(1, u / 0.08), ancho=34, col=hx("E9DCFF"), semilla=int(u * 14) % 4, a=1 - max(0, (u - 0.25) / 0.17))
    _nubes(c, rep, t, 610, 600, 0.22, p["me"], _mezcla(p["me"], p["lz"], 0.28 + 0.5 * fl), 1.35, 2)
    loma(0.4, 50, 60, p["ce"], 3.0)
    _es_suelo(c, piso, p, rep)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(70):                                                             # lluvia en dos planos
        ce = i % 2; v = 1500 + 700 * ce; yy = (_ez(i, i * 3) * 2300 + t * v) % 2300 - 200; xx = (_ez(i + 1, i * 5) * 1500 - yy * 0.22 - x * 0.4) % 1500 - 200
        c.move_to(xx, yy); c.line_to(xx - 14, yy + 62 + 30 * ce); c.set_source_rgba(0.75, 0.75, 1, 0.22 + 0.16 * ce); c.set_line_width(4 + 3 * ce); c.stroke()

def _es_cueva(F, c, g, t, x, piso, rep, loma, p):
    def picos(paso, vel, col, esc, sem, arriba):
        for n, q in rep(paso, vel):
            w = paso * (0.42 + 0.3 * _ez(sem, n)); h = (150 + 330 * _ez(sem + 1, n)) * esc; xx = q + paso * 0.3 * _ez(sem + 2, n)
            b, s = (560 * esc, 1) if arriba else (piso + 14, -1)
            for lado, cc in ((0, col), (1, _mezcla(col, p["lz"], 0.20))):
                c.move_to(xx - w, b); c.curve_to(xx - w * 0.5, b + s * h * 0.12, xx - w * 0.16, b + s * h * 0.5, xx, b + s * h)
                if lado == 0: c.curve_to(xx + w * 0.16, b + s * h * 0.5, xx + w * 0.5, b + s * h * 0.12, xx + w, b)
                else: c.curve_to(xx - w * 0.04, b + s * h * 0.5, xx - w * 0.22, b + s * h * 0.12, xx - w * 0.5, b)
                c.close_path(); c.set_source_rgba(*cc, 1); c.fill()
        if arriba: c.set_source_rgba(*col, 1); c.rectangle(-500, -900, W + 1000, 900 + 562 * esc); c.fill()
    picos(210, 0.15, p["le"], 1.15, 0, True); picos(230, 0.2, p["le"], 1.0, 3, False)
    for n, q in rep(330, 0.4):                                                       # cristales que laten
        col = ((0.25, 0.9, 1), (1, 0.4, 0.85), (0.6, 0.5, 1))[n % 3]; xx = q + 130 * _ez(1, n); lat = 0.75 + 0.25 * math.sin(t * 2.4 + n)
        for k_, (dx, h, rot) in enumerate(((-46, 120, -0.35), (44, 140, 0.32), (0, 210, 0.0))):
            c.save(); c.translate(xx + dx, piso + 18); c.rotate(rot)
            for lado in (0, 1):
                c.move_to(-30 if lado == 0 else 2, 0); c.line_to(-30 if lado == 0 else 2, -h * 0.7); c.line_to(0, -h)
                if lado == 0: c.line_to(30, -h * 0.7); c.line_to(30, 0)
                else: c.line_to(30, -h * 0.7); c.line_to(30, 0)
                c.close_path(); c.set_source_rgba(*(_mezcla(col, (1, 1, 1), 0.35 * lat) if lado == 0 else _mezcla(col, (0.05, 0.02, 0.2), 0.45)), 1); c.fill()
            c.restore()
        g.save(); g.translate(xx, piso - 70); g.arc(0, 0, 150, 0, 6.3); g.set_source(rgrad(0, 0, 0, 150, [(0, (*col, 0.5 * lat)), (1, (*col, 0))])); g.fill(); g.restore()
    picos(300, 0.45, p["me"], 0.86, 1, True)
    _es_suelo(c, piso, p, rep)
    for i in range(3):                                                               # gotas que caen del techo
        u = (t * 0.7 + i * 0.37) % 1; xx = 250 + 330 * i - (x * 0.45) % 60; yy = 640 + (piso - 640) * u * u
        c.arc(xx, yy, 8, 0, 6.3); c.set_source_rgba(0.6, 0.92, 1, 0.9); c.fill()

def _es_circuito(F, c, g, t, x, piso, rep, loma, p):
    d = x * 0.35
    for n, q in rep(120, 0.35):                                                      # pistas con esquinas en diagonal y pulsos de luz
        y0 = 640 + 620 * _ez(0, n); s = 1 if _ez(1, n) > 0.5 else -1; y1 = y0 + s * 120; L = 1900
        pts = [(q, -300), (q, y0), (q + 60, y0 + 60), (q + 60, piso + 40)]
        for w, cc in ((20, _mezcla(p["le"], (0, 0, 0), 0.35)), (9, _mezcla(p["le"], p["lz"], 0.28))):
            c.new_path(); [c.line_to(*v) for v in pts]; c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*cc, 1); c.stroke()
        c.arc(q, y0 - 150, 19, 0, 6.3); c.set_source_rgba(*_mezcla(p["le"], p["lz"], 0.45), 1); c.fill(); c.arc(q, y0 - 150, 8, 0, 6.3); c.set_source_rgba(*p["ci"], 1); c.fill()
        u = (t * 0.45 + _ez(2, n)) % 1; py = lerp(250, piso, u); px = q + min(60, max(0, py - y0))
        if n % 2 == 0:
            rrect(c, px - 9, py - 34, 18, 68, 9); c.set_source_rgba(*_mezcla(p["lz"], (1, 1, 1), 0.5), 1); c.fill()
            g.arc(px, py, 40, 0, 6.3); g.set_source_rgba(*p["lz"], 0.6); g.fill()
    for n, q in rep(620, 0.6):                                                       # chips
        yy = 800 + 180 * _ez(3, n); w, h = 300, 190; xx = q + 80 * _ez(4, n)
        for i in range(7):
            for yb in (yy - 24, yy + h): rrect(c, xx + 22 + i * 38, yb, 20, 26, 5); c.set_source_rgba(0.72, 0.78, 0.86, 1); c.fill()
        _pieza(c, lambda cc: rrect(cc, xx, yy, w, h, 16), (0.13, 0.15, 0.24), (xx, yy, xx + w, yy + h), lw=9, brillo=False)
        c.arc(xx + 32, yy + 34, 11, 0, 6.3); c.set_source_rgba(0.42, 0.48, 0.62, 1); c.fill()
        on = (math.sin(t * 5 + n * 2) > 0); c.arc(xx + w - 36, yy + 34, 12, 0, 6.3); c.set_source_rgba(*((1, 0.35, 0.4) if on else (0.35, 0.1, 0.15)), 1); c.fill()
        for i in range(2): rrect(c, xx + 60, yy + 88 + i * 36, 180 - 60 * i, 14, 7); c.set_source_rgba(0.30, 0.35, 0.48, 1); c.fill()
    _es_suelo(c, piso, p, rep, piedras=False)
    for f, yy in enumerate((70, 150, 260, 400, 580)):                                # contactos dorados en perspectiva
        esc = 0.6 + 0.35 * f
        for n, q in rep(150 * esc, 0.6 + 0.2 * f):
            rrect(c, q, piso + yy, 74 * esc, 34 * esc, 8); c.set_source_rgba(*_mezcla((0.95, 0.72, 0.25), p["su"], 0.45), 1); c.fill()
            rrect(c, q, piso + yy, 74 * esc, 11 * esc, 5); c.set_source_rgba(*_mezcla((1, 0.88, 0.5), p["su"], 0.25), 1); c.fill()

def _es_desierto(F, c, g, t, x, piso, rep, loma, p):
    sx, sy = 660, piso - 330                                                         # sol con franjas
    c.save(); c.arc(sx, sy, 210, 0, 6.3); c.clip(); c.set_source(lgrad(0, sy - 210, 0, sy + 210, [(0, (1, 0.9, 0.5, 1)), (1, (1, 0.42, 0.42, 1))])); c.paint()
    for i in range(5): c.set_source_rgba(*_mezcla(p["ca"], p["ci"], 0.2), 1); c.rectangle(sx - 220, sy + 30 + i * 38 + (t * 6) % 6, 440, 6 + i * 4); c.fill()
    c.restore(); g.arc(sx, sy, 200, 0, 6.3); g.set_source_rgba(1, 0.6, 0.3, 0.35); g.fill()
    for n, q in rep(430, 0.12):                                                      # mesetas
        h = 150 + 150 * _ez(0, n); w = 130 + 90 * _ez(1, n); c.move_to(q - w - 40, piso); c.line_to(q - w, piso - h); c.line_to(q + w, piso - h); c.line_to(q + w + 40, piso); c.close_path()
        c.set_source_rgba(*p["le"], 1); c.fill()
        c.set_source_rgba(*_mezcla(p["le"], p["lz"], 0.28), 1); c.rectangle(q - w, piso - h, 2 * w, 18); c.fill()
        c.set_source_rgba(*_mezcla(p["le"], p["me"], 0.6), 1); c.rectangle(q - w - 15, piso - h * 0.6, 2 * w + 30, 14); c.fill()
    loma(0.35, 60, 46, p["me"], 0.7)
    for n, q in rep(520, 0.6):                                                       # cactus
        xx = q + 190 * _ez(2, n); h = 190 + 110 * _ez(3, n); col = hx("2C7A5C")[:3]
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for w, cc, o in ((62, _mezcla(col, (0.1, 0, 0.15), 0.75), 0), (46, col, 0), (12, _mezcla(col, (0.8, 1, 0.6), 0.45), -12)):
            c.move_to(xx + o, piso + 10); c.line_to(xx + o, piso - h); c.move_to(xx + o, piso - h * 0.38); c.line_to(xx - 72 + o, piso - h * 0.38); c.line_to(xx - 72 + o, piso - h * 0.68)
            c.move_to(xx + o, piso - h * 0.55); c.line_to(xx + 68 + o, piso - h * 0.55); c.line_to(xx + 68 + o, piso - h * 0.82); c.set_line_width(w); c.set_source_rgba(*cc, 1); c.stroke()
    _es_suelo(c, piso, p, rep)

def _es_ciudad(F, c, g, t, x, piso, rep, loma, p):
    if p.get("dia"): _sol_dia(c, g, t, rep, piso - 700)
    for capa, (paso, vel, col, hmin, hvar) in enumerate(((150, 0.12, p["le"], 330, 330), (210, 0.3, p["me"], 240, 300), (300, 0.55, p["ce"], 140, 240))):
        for n, q in rep(paso, vel):
            h = hmin + hvar * _ez(capa, n); w = paso * (0.78 + 0.2 * _ez(capa + 1, n)); y = piso - h
            c.set_source_rgba(*col, 1); c.rectangle(q, y, w, h + 10); c.fill()
            c.set_source_rgba(*_mezcla(col, p["lz"], 0.25), 1); c.rectangle(q, y, w, 8); c.rectangle(q, y, 7, h); c.fill()
            if _ez(capa + 2, n) > 0.6: c.set_source_rgba(*col, 1); c.rectangle(q + w * 0.45, y - 70, 9, 70); c.fill(); c.arc(q + w * 0.45 + 4, y - 74, 9, 0, 6.3); c.set_source_rgba(1, 0.3, 0.4, 0.5 + 0.5 * math.sin(t * 4 + n)); c.fill()
            vw, vh = 20 + 5 * capa, 26 + 6 * capa; cols = int((w - 24) // (vw * 2)); filas = int((h - 40) // (vh * 1.9))
            for i in range(cols):
                for j in range(filas):
                    z = _ez(i + j + n, i * 7 + j * 13 + n * 3)
                    if z < 0.42: continue
                    cc = ((1, 0.85, 0.42) if z < 0.8 else (0.4, 0.9, 1)) if not p.get("dia") else ((0.62, 0.85, 1) if z < 0.85 else (1, 1, 1))
                    if z > 0.95 and math.sin(t * 2 + i + j) < 0: continue                 # unas ventanas se apagan y prenden
                    c.set_source_rgba(*_mezcla(cc, col, 0.50 - 0.16 * capa), 1); c.rectangle(q + 18 + i * vw * 2, y + 30 + j * vh * 1.9, vw, vh); c.fill()
    _es_suelo(c, piso, p, rep, piedras=False)
    for n, q in rep(300, 1.0): rrect(c, q, piso + 230, 150, 26, 6); c.set_source_rgba(1, 0.85, 0.4, 0.75); c.fill()

def _es_oficina(F, c, g, t, x, piso, rep, loma, p):
    x *= 0.2; pared = p["le"]
    c.set_source(lgrad(0, 200, 0, piso, [(0, (*_mezcla(pared, p["ci"], 0.75), 1)), (1, (*_mezcla(pared, p["ci"], 0.12), 1))])); c.rectangle(-500, -900, W + 1000, piso + 900); c.fill()
    for n, q in rep(180, 0.2): c.set_source_rgba(0, 0, 0.05, 0.10); c.rectangle(q, -900, 90, piso + 900); c.fill()
    vx, vy, vw, vh = 70 - x * 0.2, 760, 430, 400                                       # ventana con ciudad de noche
    rrect(c, vx - 22, vy - 22, vw + 44, vh + 44, 12); c.set_source_rgba(*hx("C9B6F2")[:3], 1); c.fill()
    c.save(); c.rectangle(vx, vy, vw, vh); c.clip(); c.set_source(lgrad(0, vy, 0, vy + vh, [(0, hx("0B1038")), (1, hx("7A3FA8"))])); c.paint()
    c.arc(vx + 320, vy + 90, 44, 0, 6.3); c.set_source_rgba(1, 0.96, 0.8, 1); c.fill()
    for i in range(8):
        h = 90 + 170 * _ez(0, i); c.set_source_rgba(*hx("1A1648")[:3], 1); c.rectangle(vx + i * 58, vy + vh - h, 52, h); c.fill()
        for j in range(int(h // 36)):
            if _ez(1, i * 5 + j) > 0.4: c.set_source_rgba(1, 0.85, 0.45, 0.9); c.rectangle(vx + i * 58 + 10 + 18 * (j % 2), vy + vh - h + 12 + j * 34, 13, 17); c.fill()
    c.restore(); c.set_source_rgba(*hx("C9B6F2")[:3], 1); c.rectangle(vx + vw / 2 - 8, vy, 16, vh); c.rectangle(vx, vy + vh / 2 - 8, vw, 16); c.fill()
    ex, ey = 640 - x * 0.2, 740                                                        # librero
    _pieza(c, lambda cc: rrect(cc, ex, ey, 400, piso - ey + 6, 10), hx("8A4E3C"), (ex, ey, ex + 400, piso), lw=9, brillo=False)
    for f in range(4):
        y0 = ey + 24 + f * 142; c.set_source_rgba(*hx("2A1430")[:3], 1); c.rectangle(ex + 22, y0, 356, 118); c.fill(); q = ex + 30; i = 0
        while q < ex + 340:
            w = 22 + 20 * _ez(f, i); h = 72 + 36 * _ez(f + 1, i); col = [hx(v)[:3] for v in ("FF5D73", "FFC23A", "3FC8E8", "8B6BFF", "5BE08A", "F2E6FF")][int(_ez(f + 2, i) * 6) % 6]
            if _ez(f + 3, i) > 0.16: c.set_source_rgba(*_mezcla(col, (0.1, 0.05, 0.2), 0.25), 1); c.rectangle(q, y0 + 118 - h, w, h); c.fill(); c.set_source_rgba(*_mezcla(col, (1, 1, 1), 0.35), 1); c.rectangle(q, y0 + 118 - h, 5, h); c.rectangle(q, y0 + 118 - h + 16, w, 6); c.fill()
            q += w + 4; i += 1
    _es_suelo(c, piso, p, rep, piedras=False)
    for f, yy in enumerate((60, 140, 250, 400)): c.set_source_rgba(0, 0, 0.05, 0.28); c.rectangle(-500, piso + yy, W + 1000, 7 + 3 * f); c.fill()

# 3) OBJETOS Y NATURALEZA (todo genérico; k=entra(lt, t0) para la entrada con rebote):
#   arbol(F, x, y_suelo, tam=620, tipo="redondo"|"pino"|"palma", col="menta", t, k, a)   tam = alto; las hojas se mecen
#   roca(F, x, y_suelo, tam=360, col="gris", t, k, a, musgo=True)                          tam = ancho
#   carpeta(F, x, y_suelo, tam=520, col="oro", t, k, a, abre=0→1, texto="ARCHIVO")         se abre y salen hojas; devuelve (x, y) de lo que sale
#   casilla(F, x, y_suelo, tam=300, col="cielo", t, k, a, num=None, brilla=0→1)             pedestal con marco: se dibuja ANTES y encima va la criatura
#   flecha(F, x, y, tam=120, col="oro", rot=0.0, t, k, a)                                   rot 0 = a la derecha; late sola
#   barra(F, x, y, w=640, h=84, p=0→1, col="lima", texto=None, t, k, a)                     barra de vida/memoria por segmentos; roja al llenarse con lleno_rojo=True
#   rayo(F, x0, y0, x1, y1, p=0→1, ancho=26, semilla=int(t*10)%4)                           relámpago
#   balanza(F, x, y, ang, k)                                                               la de siempre (misma llamada), ahora de oro con volumen
def arbol(F, x, y, tam=620, tipo="redondo", col="menta", t=0.0, k=1.0, a=1.0):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 2; _ob_sombra(F.c, x, y, s * 0.55 * k, s * 0.10 * k, a); base = _ob_col(col, "menta")
    hoja = _mezcla(base, (0.05, 0.45, 0.25), 0.45); tr = _ob_col("madera"); m = 0.02 * math.sin(t * 1.4); c = _ob_inicio(F, x, y, s, k, a)
    if tipo == "palma":
        def tronco(q): q.move_to(-0.14, 0); q.curve_to(-0.10, -0.6, 0.0, -1.0, 0.16 + m, -1.45); q.line_to(0.30 + m, -1.42); q.curve_to(0.16, -0.9, 0.12, -0.5, 0.16, 0); q.close_path()
        _pieza(c, tronco, tr, (-0.15, -1.45, 0.3, 0), lw=0.035, brillo=False)
        for i in range(6): c.move_to(-0.12 + i * 0.03, -0.2 - i * 0.2); c.line_to(0.12 + i * 0.02, -0.16 - i * 0.2); c.set_source_rgba(*_ob_tonos(tr)[2], 0.7); c.set_line_width(0.03); c.stroke()
        for i, an in enumerate((-2.9, -0.25, -2.35, -0.8, -1.55)):
            an += m * 2; L = 0.85; cx_, cy_ = 0.23 + m, -1.45
            def fr(q, an=an): q.move_to(cx_, cy_); ex, ey = cx_ + L * math.cos(an), cy_ + L * math.sin(an) * 0.6 + 0.28; q.curve_to(cx_ + L * 0.4 * math.cos(an), cy_ + L * 0.6 * math.sin(an) - 0.22, cx_ + L * 0.8 * math.cos(an), cy_ + L * 0.6 * math.sin(an) - 0.12, ex, ey); q.curve_to(cx_ + L * 0.7 * math.cos(an), cy_ + L * 0.5 * math.sin(an) + 0.12, cx_ + L * 0.3 * math.cos(an), cy_ + 0.08, cx_, cy_ + 0.06); q.close_path()
            _pieza(c, fr, hoja, (cx_ - 0.7, cy_ - 0.5, cx_ + 0.7, cy_ + 0.3), lw=0.035, brillo=False)
        for dx in (-0.06, 0.1): _pieza(c, _elipse(0.23 + m + dx, -1.36, 0.1, 0.1), hx("A0603A"), (0.1 + dx, -1.46, 0.35 + dx, -1.26), lw=0.03)
    else:
        def tronco(q): q.move_to(-0.24, 0); q.curve_to(-0.12, -0.12, -0.12, -0.4, -0.10, -0.75); q.line_to(0.10, -0.75); q.curve_to(0.12, -0.4, 0.12, -0.12, 0.26, 0); q.close_path()
        _pieza(c, tronco, tr, (-0.24, -0.75, 0.26, 0), lw=0.04, brillo=False)
        for dx, y0, y1 in ((-0.04, -0.15, -0.45), (0.05, -0.28, -0.6)): c.move_to(dx, y0); c.line_to(dx, y1); c.set_source_rgba(*_ob_tonos(tr)[2], 0.6); c.set_line_width(0.025); c.stroke()
        if tipo == "pino":
            for z in range(3):
                yb = -0.45 - 0.44 * z; w = 0.72 - 0.17 * z; mm = m * (1 + z)
                def piso_(q, yb=yb, w=w, mm=mm):
                    q.move_to(mm * 1.4, yb - 0.72); q.curve_to(w * 0.3, yb - 0.4, w * 0.7, yb - 0.15, w + mm, yb)
                    for i in range(5): q.curve_to(w - (i + 0.2) * w * 0.4, yb + 0.11, w - (i + 0.8) * w * 0.4, yb + 0.11, w - (i + 1) * w * 0.4 + mm, yb)
                    q.curve_to(-w * 0.7, yb - 0.15, -w * 0.3, yb - 0.4, mm * 1.4, yb - 0.72); q.close_path()
                _pieza(c, piso_, hoja, (-w, yb - 0.7, w, yb + 0.1), lw=0.04, brillo=False)
        else:
            bolas = ((-0.42, -0.95, 0.36), (0.42, -0.92, 0.36), (-0.24, -1.36, 0.37), (0.26, -1.34, 0.36), (0.0, -1.06, 0.48))
            def copa(q):
                for bx, by, r in bolas: q.new_sub_path(); q.arc(bx + m * (1 - by), by, r, 0, 2 * math.pi)
            _pieza(c, copa, hoja, (-0.8, -1.75, 0.8, -0.5), lw=0.045, brillo=False, luz_borde=0)
            c.save(); c.new_path(); copa(c); c.clip()
            for bx, by, r in bolas:                            # cada mechón con su luz
                c.arc(bx + m * 2 - 0.07, by - 0.09, r * 0.72, 0, 6.3); c.set_source_rgba(*_mezcla(hoja, (0.85, 1, 0.6), 0.34), 0.55); c.fill()
            for i in range(9): c.save(); c.translate(-0.6 + 1.2 * _ez(0, i), -1.6 + 1.0 * _ez(1, i)); c.rotate(i); c.scale(0.07, 0.035); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*_mezcla(hoja, (0.9, 1, 0.6), 0.6), 0.9); c.fill()
            c.restore()
            for bx, by in ((-0.45, -0.85), (0.3, -1.05), (0.02, -1.42), (0.55, -0.8)): _pieza(c, _elipse(bx + m * 2, by, 0.075, 0.08), hx("FF5D5D"), (bx - 0.08, by - 0.08, bx + 0.08, by + 0.08), lw=0.022)
    _ob_fin(c, a)

def roca(F, x, y, tam=360, col="gris", t=0.0, k=1.0, a=1.0, musgo=True):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 2; _ob_sombra(F.c, x, y, s * 1.1 * k, s * 0.16 * k, a); b = _ob_col(col, "gris"); luz, osc, linea = _ob_tonos(b); c = _ob_inicio(F, x, y, s, k, a)
    P_ = [(-1, 0), (-0.94, -0.42), (-0.62, -0.86), (-0.12, -1.06), (0.42, -0.92), (0.82, -0.52), (1, 0)]
    def sil(q): [q.line_to(*v) for v in P_]; q.close_path()
    _pieza(c, sil, b, (-1, -1.06, 1, 0), lw=0.05, brillo=False)
    c.save(); c.new_path(); sil(c); c.clip()                    # facetas: cara de arriba clara, cara derecha oscura
    for pts, cc, al in ((((-0.62, -0.86), (-0.12, -1.06), (0.42, -0.92), (0.18, -0.62), (-0.42, -0.58)), luz, 0.75), (((0.18, -0.62), (0.42, -0.92), (0.82, -0.52), (1, 0), (0.34, 0)), osc, 0.7),
                        (((-0.94, -0.42), (-0.62, -0.86), (-0.42, -0.58), (-0.55, 0), (-1, 0)), luz, 0.30)):
        c.new_path(); [c.line_to(*v) for v in pts]; c.close_path(); c.set_source_rgba(*cc, al); c.fill()
    c.set_source_rgba(*linea, 0.8); c.set_line_width(0.03); c.move_to(-0.1, -0.42); c.line_to(0.02, -0.28); c.line_to(-0.06, -0.12); c.stroke()
    if musgo:
        v = _ob_col("menta"); v = _mezcla(v, (0.1, 0.5, 0.25), 0.45)
        c.new_path(); c.move_to(-0.8, -0.6); c.curve_to(-0.6, -0.5, -0.5, -0.72, -0.36, -0.62); c.curve_to(-0.2, -0.45, -0.05, -0.72, 0.1, -0.66); c.curve_to(0.25, -0.55, 0.4, -0.78, 0.6, -0.72); c.line_to(0.4, -1.2); c.line_to(-0.8, -1.2); c.close_path()
        c.set_source_rgba(*v, 1); c.fill(); c.translate(0, -0.11); c.new_path(); c.move_to(-0.7, -0.64); c.curve_to(-0.4, -0.78, 0.1, -0.8, 0.45, -0.8); c.set_source_rgba(*_mezcla(v, (1, 1, 0.7), 0.45), 1); c.set_line_width(0.07); c.stroke()
    c.restore(); _ob_fin(c, a)

def carpeta(F, x, y, tam=520, col="oro", t=0.0, k=1.0, a=1.0, abre=0.0, texto="ARCHIVO"):
    if k <= 0.01 or a <= 0.01: return x, y - tam * 0.6
    s = tam / 2; ab = max(0.0, min(1.0, abre)); _ob_sombra(F.c, x, y, s * 1.1 * k, s * 0.13 * k, a); b = _ob_col(col, "oro"); osc = _mezcla(b, (0.5, 0.2, 0.05), 0.35); c = _ob_inicio(F, x, y, s, k, a)
    def atras(q): q.move_to(-1, 0); q.line_to(-1, -1.28); q.curve_to(-1, -1.38, -0.95, -1.4, -0.9, -1.4); q.line_to(-0.42, -1.4); q.line_to(-0.28, -1.22); q.line_to(0.92, -1.22); q.curve_to(1, -1.22, 1, -1.15, 1, -1.1); q.line_to(1, 0); q.close_path()
    _pieza(c, atras, osc, (-1, -1.4, 1, 0), lw=0.045, brillo=False)
    for i, (dx, rot, sube) in enumerate(((-0.22, -0.10, 0.42), (0.26, 0.09, 0.50), (0.0, 0.0, 0.30))):       # hojas que asoman
        c.save(); c.translate(dx * ab, -0.1 - sube * ab); c.rotate(rot * ab)
        _pieza(c, lambda q: rrect(q, -0.78, -1.02, 1.56, 1.0, 0.04), hx("F4F1FF"), (-0.78, -1.02, 0.78, 0), lw=0.03, brillo=False)
        for j in range(4): rrect(c, -0.62, -0.88 + j * 0.15, 1.2 - 0.3 * (j % 2), 0.055, 0.02); c.set_source_rgba(0.55, 0.55, 0.78, 1); c.fill()
        c.restore()
    c.save(); c.transform(cairo.Matrix(1, 0, -0.30 * ab, 1 - 0.34 * ab, 0, 0))                                  # la tapa se inclina hacia adelante
    _pieza(c, lambda q: rrect(q, -1, -1.06, 2, 1.06, 0.07), b, (-1, -1.06, 1, 0), lw=0.05)
    if texto:
        rrect(c, -0.62, -0.70, 1.24, 0.36, 0.05); c.set_source_rgba(1, 0.98, 0.92, 1); c.fill_preserve(); c.set_source_rgba(*_ob_tonos(b)[2], 1); c.set_line_width(0.03); c.stroke()
    c.restore(); _ob_fin(c, a)
    if texto and k > 0.5:
        q = 1 - 0.34 * ab; globals()["texto"](F.c, texto, x + s * 0.30 * 0.52 * ab, y - s * 0.52 * q, min(s * 0.26 * q, s * 1.45 / max(1, len(texto))), (0.16, 0.08, 0.2, a))
    return x, y - s * (1.2 + 0.5 * ab)

def casilla(F, x, y, tam=300, col="cielo", t=0.0, k=1.0, a=1.0, num=None, brilla=0.0):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 2; b = _ob_col(col); luz, osc, linea = _ob_tonos(b); lat = 0.6 + 0.4 * math.sin(t * 6)
    if brilla > 0: F.g.set_source(rgrad(x, y - s * 1.1, 0, s * 2, [(0, (*b, 0)), (0.42, (*b, 0)), (0.58, (*b, 0.6 * brilla * lat * a)), (1, (*b, 0))])); F.g.arc(x, y - s * 1.1, s * 2, 0, 6.3); F.g.fill()
    _ob_sombra(F.c, x, y + s * 0.30, s * 1.15 * k, s * 0.16 * k, a); c = _ob_inicio(F, x, y, s, k, a)
    rrect(c, -0.98, -2.12, 1.96, 2.2, 0.12); c.set_source_rgba(*linea, 1); c.fill()                              # vitrina
    rrect(c, -0.90, -2.04, 1.80, 2.04, 0.08); c.set_source(lgrad(0, -2.04, 0, 0, [(0, (*_mezcla(b, (0.02, 0.02, 0.10), 0.82), 1)), (1, (*_mezcla(b, (0.05, 0.02, 0.15), 0.50 - 0.2 * brilla * lat), 1))])); c.fill()
    c.save(); rrect(c, -0.90, -2.04, 1.80, 2.04, 0.08); c.clip(); c.set_source_rgba(1, 1, 1, 0.10); c.move_to(-0.9, -1.1); c.line_to(0.1, -2.04); c.line_to(0.5, -2.04); c.line_to(-0.9, -0.7); c.close_path(); c.fill(); c.restore()
    rrect(c, -0.94, -2.08, 1.88, 2.12, 0.10); c.set_source_rgba(*_mezcla(b, (1, 1, 1), 0.5 * brilla * lat), 1); c.set_line_width(0.115 if RETRO["on"] else 0.075); c.stroke()
    _pieza(c, lambda q: rrect(q, -1.08, -0.06, 2.16, 0.40, 0.10), b, (-1.08, -0.06, 1.08, 0.34), lw=0.05, brillo=False)
    if num is not None:
        c.arc(0, 0.14, 0.27, 0, 6.3); c.set_source_rgba(*linea, 1); c.fill(); c.arc(0, 0.14, 0.215, 0, 6.3); c.set_source_rgba(1, 1, 1, 1); c.fill()
    _ob_fin(c, a)
    if num is not None and k > 0.5: texto(F.c, str(num), x, y + s * 0.14, s * 0.36, (*linea, a))

def flecha(F, x, y, tam=120, col="oro", rot=0.0, t=0.0, k=1.0, a=1.0):
    if k <= 0.01 or a <= 0.01: return
    c = _ob_inicio(F, x + math.cos(rot) * 0.06 * tam * math.sin(t * 6), y + math.sin(rot) * 0.06 * tam * math.sin(t * 6), tam / 2, k, a); c.rotate(rot)
    def f(q): [q.line_to(*v) for v in ((-1, -0.34), (0.08, -0.34), (0.08, -0.82), (1, 0), (0.08, 0.82), (0.08, 0.34), (-1, 0.34))]; q.close_path()
    _pieza(c, f, _ob_col(col, "oro"), (-1, -0.8, 1, 0.8), lw=0.10, brillo=False); _ob_fin(c, a)

def barra(F, x, y, w=640, h=84, p=0.5, col="lima", texto=None, t=0.0, k=1.0, a=1.0, lleno_rojo=False, seg=12):
    """(x, y) = centro"""
    if k <= 0.01 or a <= 0.01: return
    p = max(0.0, min(1.0, p)); b = _ob_col(col)
    if lleno_rojo: b = _mezcla(_mezcla(b, hx("FFC23A"), eio(p / 0.7)), hx("FF3B4E"), eio((p - 0.6) / 0.35))
    if lleno_rojo and p > 0.99: x += 5 * math.sin(t * 45)
    c = _ob_inicio(F, x, y, 1.0, k, a); u = h * 0.14
    rrect(c, -w / 2 - u * 1.6, -h / 2 - u * 1.6, w + u * 3.2, h + u * 3.2, h * 0.28); c.set_source_rgba(0.92, 0.94, 1, 1); c.fill()
    rrect(c, -w / 2 - u * 0.6, -h / 2 - u * 0.6, w + u * 1.2, h + u * 1.2, h * 0.2); c.set_source_rgba(0.05, 0.04, 0.12, 1); c.fill()
    sw = w / seg
    for i in range(seg):
        if i < math.ceil(p * seg - 1e-6):
            q = -w / 2 + i * sw + 4; rrect(c, q, -h / 2 + 4, sw - 8, h - 8, 7); c.set_source_rgba(*b, 1); c.fill()
            rrect(c, q, -h / 2 + 4, sw - 8, h * 0.30, 7); c.set_source_rgba(*_mezcla(b, (1, 1, 1), 0.55), 1); c.fill()
            c.rectangle(q, h / 2 - h * 0.22, sw - 8, h * 0.14); c.set_source_rgba(*_mezcla(b, (0, 0, 0.1), 0.35), 1); c.fill()
    _ob_fin(c, a)
    if texto: globals()["texto"](F.c, texto, x, y - h * 0.95, h * 0.62, (1, 1, 1, a))

def balanza(F, x, y, ang, k=1.0):
    """balanza de dos platos, de oro con volumen (misma llamada que antes). (x, y) = eje; mide ~800 de ancho y 550 de alto;
    devuelve el punto donde se apoya lo que va en cada plato [izquierdo, derecho]"""
    c = F.c; oro = OBJETO_COLORES["oro"][:3]; mad = _ob_col("violeta"); linea = _ob_tonos(oro)[2]
    _ob_sombra(c, x, y + 560, 250, 34)
    _pieza(c, lambda q: rrect(q, x - 190, y + 506, 380, 50, 18), mad, (x - 190, y + 506, x + 190, y + 556), lw=8, brillo=False)
    _pieza(c, lambda q: rrect(q, x - 120, y + 466, 240, 44, 16), _mezcla(mad, (1, 1, 1), 0.15), (x - 120, y + 466, x + 120, y + 510), lw=8, brillo=False)
    def poste(q): q.move_to(x - 15, y); q.curve_to(x - 10, y + 160, x - 34, y + 250, x - 26, y + 300); q.curve_to(x - 14, y + 350, x - 30, y + 430, x - 44, y + 470); q.line_to(x + 44, y + 470); q.curve_to(x + 30, y + 430, x + 14, y + 350, x + 26, y + 300); q.curve_to(x + 34, y + 250, x + 10, y + 160, x + 15, y); q.close_path()
    _pieza(c, poste, oro, (x - 44, y, x + 44, y + 470), lw=8, brillo=False)
    sal = []
    for lado in (-1, 1):
        px = x + math.cos(ang) * 380 * lado; py = y + math.sin(ang) * 380 * lado
        for dx in (-122, 122):                                  # cadenas de eslabones
            for w, cc in ((13, linea), (6, _mezcla(oro, (1, 1, 1), 0.3))):
                c.move_to(px, py); c.line_to(px + dx, py + 222); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*cc, 1); c.stroke()
            for i in range(1, 9): u = i / 9; c.arc(px + dx * u, py + 222 * u, 7, 0, 6.3); c.set_source_rgba(*linea, 1); c.fill_preserve(); c.arc(px + dx * u, py + 222 * u, 3.5, 0, 6.3); c.set_source_rgba(*oro, 1); c.fill()
        def plato(q): q.move_to(px - 158, py + 220); q.curve_to(px - 120, py + 306, px + 120, py + 306, px + 158, py + 220); q.close_path()
        _pieza(c, plato, oro, (px - 158, py + 214, px + 158, py + 290), lw=8, brillo=False)
        c.save(); c.translate(px, py + 220); c.scale(158, 17); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*linea, 1); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgba(*_mezcla(oro, (0.45, 0.2, 0.05), 0.42), 1); c.fill()
        sal.append((px, py + 220))
    c.save(); c.translate(x, y); c.rotate(ang)
    def viga(q): q.move_to(-400, -11); q.curve_to(-200, -14, -80, -30, 0, -34); q.curve_to(80, -30, 200, -14, 400, -11); q.line_to(400, 11); q.curve_to(200, 14, 80, 24, 0, 26); q.curve_to(-80, 24, -200, 14, -400, 11); q.close_path()
    _pieza(c, viga, oro, (-400, -34, 400, 26), lw=8, brillo=False); c.restore()
    for px, py, r in [(x + math.cos(ang) * 380 * l, y + math.sin(ang) * 380 * l, 18) for l in (-1, 1)] + [(x, y, 38)]: _pieza(c, _elipse(px, py, r, r), oro, (px - r, py - r, px + r, py + r), lw=7, brillo=r > 30)
    F.g.set_source_rgba(1, 0.8, 0.3, 0.35); F.g.arc(x, y, 34, 0, 6.3); F.g.fill()
    return sal

# 4) DESARMA: lo que se dibuje adentro se rompe en bloques que saltan y caen con gravedad (p. ej. "lo borraron del juego"):
#       with desarma(F, lt, t0=0.5, caja=(x0, y0, x1, y1)):   ... dibujar el objeto ...
#    Antes de t0 se ve entero. al_reves=True → los bloques llegan volando y se arma (p. ej. "apareció en archivos viejos").
@contextmanager
def desarma(F, lt, t0=0.0, caja=(200, 700, 900, 1400), dur=1.1, px=48, al_reves=False):
    u = (lt - t0) / max(1e-3, dur)
    if al_reves: u = 1 - u
    if u <= 0: yield; return
    for c in F.both(): c.push_group()
    try: yield
    finally:
        pats = [c.pop_group() for c in F.both()]
        x0, y0, x1, y1 = caja; n, m = max(1, int((x1 - x0) / px)), max(1, int((y1 - y0) / px)); cx, T = (x0 + x1) / 2, u * dur
        if u < 1:
            for c, pat in zip(F.both(), pats):
                for i in range(n):
                    for j in range(m):
                        bx, by = x0 + i * px, y0 + j * px; z, w = _ez(i, i * 5 + j * 11), _ez(j + 3, i * 7 + j * 3)
                        r = max(0.0, T - 0.12 * (1 - j / m) - 0.08 * z)                    # los de abajo salen un poco antes
                        dx = (bx - cx) * 1.5 * r + (z - 0.5) * 360 * r; dy = -(420 + 620 * w) * r + 2300 * r * r
                        e = max(0.0, 1 - max(0, u - 0.55) / 0.45)
                        if e <= 0.02: continue
                        c.save(); c.translate(bx + px / 2 + dx, by + px / 2 + dy); c.rotate((z - 0.5) * 9 * r); c.scale(e, e); c.translate(-bx - px / 2, -by - px / 2)
                        c.rectangle(bx - 0.5, by - 0.5, px + 1, px + 1); c.set_source(pat); c.fill(); c.restore()

# 5) SONIDOS NUEVOS generados por el motor (para sfx()): ("trueno", t, 0.3) ("tecla", t, 0.12) ("magia", t, 0.14) ("rompe", t, 0.2) ("salto", t, 0.12)
_rng2 = np.random.default_rng(15)
def _trueno():
    L = int(1.9 * SR); tt = np.arange(L) / SR; n = _rng2.standard_normal(L); k = np.convolve(n, np.ones(90) / 90, "same"); gr = np.convolve(n, np.ones(500) / 500, "same")
    w = 0.9 * n * np.exp(-tt * 38) + 5.5 * k * np.exp(-tt * 4) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * tt)) + 15 * gr * np.exp(-tt * 1.9) * np.minimum(1, tt / 0.05)
    return w / np.abs(w).max()
def _tecla(f0=2100):
    L = int(0.05 * SR); tt = np.arange(L) / SR; return (0.6 * _rng2.standard_normal(L) * np.exp(-tt * 260) + 0.6 * np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * 120)) / 1.6
def _magia():
    L = int(1.0 * SR); w = np.zeros(L)
    for i, m in enumerate((76, 80, 83, 88, 92, 95)):
        s = int(i * 0.055 * SR); tt = np.arange(L - s) / SR; f = 440 * 2 ** ((m - 69) / 12); w[s:] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 7)
    return w / np.abs(w).max()
def _rompe():
    L = int(0.8 * SR); w = np.zeros(L)
    for i in range(26):                                        # muchos bloquitos que caen
        s = int((0.02 + 0.5 * (i / 26) ** 1.4) * SR); D = int(0.07 * SR); tt = np.arange(D) / SR; f = 350 + 1500 * _rng2.random()
        w[s:s + D] += (np.sign(np.sin(2 * np.pi * f * tt)) * 0.5 + 0.4 * _rng2.standard_normal(D)) * np.exp(-tt * 55) * (1 - 0.7 * i / 26)
    return w / np.abs(w).max()
def _salto():
    L = int(0.22 * SR); tt = np.arange(L) / SR; f = 260 + 900 * (tt / 0.22) ** 1.5; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * np.minimum(1, tt / 0.005)
SFX.update(trueno=_trueno, tecla=_tecla, magia=_magia, rompe=_rompe, salto=_salto)

# =====================================================================================================================
# ---------- 15 dic 2026, noche (director de arte; PRIORIDADES de Dany): letrero sin repetir, subtítulos fuertes, sonidos ----------
# ---------- automáticos, Glitch con entrada y salida, dentro(), 9 animales, poder(), objetos para el 16 dic, modo POLÍGONOS ----------
# =====================================================================================================================
import unicodedata
_AHORA = [None, 0.0]                                     # (escena, tiempo) que se está dibujando
_MOM = []                                                # momentos que piden sonido: [tipo, t]
_AVISOS = set()

# 1) CANDADO DE LETREROS (automático): si la mitad o más de las palabras de un letrero de arriba (chip grande, y < 760) ya las dice la
#    línea que suena en esa escena, el letrero no se dibuja y sale un AVISO en la consola para que el guion ponga OTRO dato.
#    Apagar en un guion: motor.LETREROS["candado"] = False
LETREROS = {"candado": True}
_VACIAS = set("a al ante con de del desde e el ella en es esa ese eso esta este esto fue ha hay la las le les lo los me mi muy no nos o para pero por que se si sin son su sus te tu un una uno unos unas y ya asi mas como cuando donde entre hasta ni solo".split())
def _plano(w): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", w.lower()).encode("ascii", "ignore").decode())
def _raices(tx, vacias=True):
    ws = [_plano(w) for w in tx.split()]
    return [w if w.isdigit() else w[:5] for w in ws if w and (not vacias or w not in _VACIAS)]
def _letrero_repetido(s, y, size):
    e, t = _AHORA
    if not LETREROS["candado"] or e is None or size < 66 or y > 760 or not voz: return False
    t = min(max(t, e["ini"]), e["fin"] - 0.02)
    if GANCHO["on"] and t < _gancho_fin(): return False
    seg = next((q for q in voz if q["ini"] <= t < q["fin"]), None)
    if seg is None: return False
    r = _raices(s) or _raices(s, False)
    if not r: return False
    dichas = set(_raices(seg["texto"], False))
    if sum(w in dichas for w in r) / len(r) < 0.5: return False
    _AVISOS.add(f"escena {e['id']}: el letrero «{s}» repite la voz («{seg['texto']}»)"); return True
def _leer_esc():
    out = []
    for i in range(len(ESC)):
        try: out.append(json.load(open(f"esc/{i:02d}.json")))
        except Exception: pass
    return out
def _avisos_letreros():
    av = sorted({a for d in _leer_esc() for a in d["avisos"]})
    if av: print(f"AVISO: {len(av)} cosas por corregir en el guion:\n  - " + "\n  - ".join(av))

# 2) SUBTÍTULOS FUERTES (automáticos): 84 px, máximo 4 palabras por pantalla, sobre caja oscura; la palabra clave de cada frase (número,
#    nombre o la palabra rara) sale en AMARILLO, 16 % más grande y con un rebote. Mandan sobre los subtítulos que traiga el guion, pero
#    respetan su altura (SUB_Y). Para elegir tú las palabras clave: motor.SUBS["claves"] = ["zapato", "pinchos"].
#    Apagar: motor.SUBS["on"] = False
SUBS = {"on": True, "size": 84, "max": 4, "ancho": 880, "y": 640, "claves": None, "col": hx("FFE03A")}
_UNION = set("a la el y de del que en un una las los al con se le lo no te es su sus por si o tu para son mas como eso sin sobre ya muy hasta cuando ni".split())
_COMUNES = set("tenia tiene tienen tenian habia estaba estaban puede pueden podia despues antes todos todas todo toda cada otro otra otros otras sale hace hacia hacen dice dicen iba iban hoy siempre nunca mismo misma juego juegos cosa cosas ningun ninguna algo alguien nadie quitaron llega llegar pensar vez veces".split())
_CX = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))
_SUBS_G = {}
def _subs_prepara(s):
    key = (s["ini"], s["texto"])
    if key in _SUBS_G: return _SUBS_G[key]
    pal = s["pal"]; fin = lambda w: w[-1] in ".?!…:"
    # palabras clave: una por frase (dos si la frase tiene más de 9 palabras)
    claves, i0 = set(), 0
    quiero = [_plano(w) for w in SUBS["claves"] or []]
    for i in range(len(pal)):
        if not (fin(pal[i][0]) or i == len(pal) - 1): continue
        pts = []
        for j in range(i0, i + 1):
            w = pal[j][0]; q = _plano(w)
            if q in quiero: pts.append((500, j)); continue
            if not q or q in _VACIAS: continue
            if q in _COMUNES: pts.append((1, j)); continue
            nombre = w.lstrip("¿¡\"«(")[:1].isupper() and (j > i0 or sum(1 for v in voz for p in v["pal"][1:] if _plano(p[0]) == q and p[0][:1].isupper()) > 0)
            pts.append((200 if re.search(r"\d", w) else 90 if nombre else min(len(q), 10) * 5 + (6 if j > i0 + 1 else 0), j))
        pts.sort(key=lambda v: (-v[0], v[1])); claves |= {j for _, j in pts[:2 if i + 1 - i0 > 9 else 1]}; i0 = i + 1
    ws = [(p, j in claves) for j, p in enumerate(pal)]
    font(_CX, SUBS["size"]); an = lambda g: _CX.text_extents(" ".join(p[0] for p, _ in g)).x_advance
    G, cur = [], []
    for it in ws:
        if cur and (len(cur) >= SUBS["max"] or an(cur + [it]) > SUBS["ancho"]): G.append(cur); cur = []
        cur.append(it)
        if it[0][0][-1] in ".?!…:,": G.append(cur); cur = []
    if cur: G.append(cur)
    for i in range(len(G) - 1):                          # nunca terminar en una palabra de unión
        while len(G[i]) > 1 and len(G[i + 1]) <= SUBS["max"] and _plano(G[i][-1][0][0]) in _UNION and G[i][-1][0][0][-1] not in ".?!…:,": G[i + 1].insert(0, G[i].pop())
    i = 1
    while i < len(G):                                    # una palabra corta sola se junta con la de antes
        if len(G[i]) == 1 and len(G[i - 1]) <= SUBS["max"] and G[i - 1][-1][0][0][-1] not in ".?!…:" and an(G[i - 1] + G[i]) <= SUBS["ancho"]: G[i - 1] += G.pop(i)
        elif len(G[i - 1]) == 1 and _plano(G[i - 1][0][0][0]) in _UNION and len(G[i]) <= SUBS["max"] and G[i - 1][0][0][0][-1] not in ".?!…:,": G[i - 1] += G.pop(i)
        else: i += 1
    _SUBS_G[key] = G; return G
def _subs_fuertes(F, t):
    s = next((s for s in voz if s["ini"] <= t < s["fin"]), voz[-1]); G = _subs_prepara(s)
    g = next((q for q in reversed(G) if q[0][0][1] - 0.05 <= t), G[0])
    c = F.c; S = SUBS["size"]; y = getattr(subtitulos, "__globals__", {}).get("SUB_Y", SUBS["y"]); KG = 1.16
    font(c, S); esp = (c.text_extents("A A").x_advance - c.text_extents("AA").x_advance) * 1.05
    an = [c.text_extents(p[0]).x_advance * (KG if cl else 1) for p, cl in g]
    an = [w + (S * 0.24 if cl and len(g) > 1 else 0) for w, (_, cl) in zip(an, g)]         # aire alrededor de la palabra clave
    tot = sum(an) + esp * (len(g) - 1); sc = min(1.0, 980 / (tot + 72))
    e = ease((t - g[0][0][1] + 0.05) / 0.12); c.save(); c.translate(W / 2, y); c.scale(sc * (0.9 + 0.1 * e), sc * (0.9 + 0.1 * e))
    rrect(c, -tot / 2 - 36, -70, tot + 72, 136, 30); c.set_source_rgba(0.02, 0.02, 0.08, 0.88); c.fill()
    x = -tot / 2; ult = [p for p, _ in g if p[1] - 0.04 <= t]; ult = ult[-1] if ult else g[0][0]
    for (p, cl), w in zip(g, an):
        u = t - p[1] + 0.04; dicha = u >= 0 or p is ult; act = p is ult
        pop = (1 + (0.12 if cl else 0.06) * math.exp(-7 * u) * math.cos(16 * u)) if 0 <= u < 0.7 else 1.0
        z = (KG if cl else 1.0) * pop; c.save(); c.translate(x + w / 2, 4); c.scale(z, z)
        c.move_to(-c.text_extents(p[0]).x_advance / 2, S * 0.36 - 4); c.text_path(p[0]); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(0, 0, 0, 1 if dicha else 0.5); c.set_line_width(12); c.stroke_preserve()
        col = SUBS["col"][:3] if cl and dicha else (1, 1, 1); c.set_source_rgba(*col, 1 if act or (cl and dicha) else 0.9 if dicha else 0.5); c.fill(); c.restore(); x += w + esp
    c.restore()

# 3) SONIDOS AUTOMÁTICOS (además del whoosh de cada escena): "pop" cuando entra un objeto o personaje del motor (mientras su k sube), "ding" en la
#    revelación después del s 20 (cuando camara() empieza a abrirse o, si no hay, al empezar la primera escena) y "glitch" cuando sale Glitch.
#    Volumen bajo y nunca encima de otro sonido del guion. Apagar: motor.SONIDOS["auto"] = False
SONIDOS = {"auto": True, "pop": 0.11, "ding": 0.12, "glitch": 0.13}
def _momento(tipo, x=0):
    e, t = _AHORA
    if e is not None and t <= e["fin"] and _T[0] < e["fin"]: _MOM.append([tipo, round(t, 3), int(x) // 60])
def _glitch_aviso(lt, queda):
    if lt < 0.2 and lt + queda >= 1.5: _momento("glitch")
    if lt < 0.2 and lt + queda < 3.4 and _AHORA[0] is not None and _T[0] < _AHORA[0]["fin"]:
        _AVISOS.add(f"escena {_AHORA[0]['id']}: Glitch sale solo {lt + queda:.1f} s (mínimo 3.5): adelanta su entrada")
def _sonidos_auto(ev):
    if not SONIDOS["auto"]: return ev
    ocup = [v[1] for v in ev] + [e["ini"] for e in ESC]; nuevos, ultimo = [], {}
    libre = lambda t, d: all(abs(t - o) > d for o in ocup)
    def pon(n, t, g, *arg): nuevos.append((n, t, g, *arg)); ocup.append(t)
    mom = sorted([m for d in _leer_esc() for m in d["mom"]], key=lambda m: m[1])
    ini_ = []
    for tipo, t, x in mom:
        if t - ultimo.get((tipo, x), -9) > 0.6: ini_.append((tipo, t))
        ultimo[(tipo, x)] = t
    for tipo, t in ini_:
        if tipo == "glitch" and all(abs(t - n[1]) > 1 for n in nuevos if n[0] == "glitch"): pon("glitch", t, SONIDOS["glitch"])
    tr = next((t for tipo, t in ini_ if tipo == "camara" and t >= 18), None) or next((e["ini"] + 0.12 for e in ESC[:-1] if e["ini"] >= 20), None)
    if tr is not None and all(abs(tr - v[1]) > 0.5 for v in ev): pon("ding", tr, SONIDOS["ding"], 1318)
    for n, (tipo, t) in enumerate(ini_):
        if tipo == "pop" and t > 0.3 and libre(t, 0.3): pon("pop", t, SONIDOS["pop"], (620, 740, 860)[n % 3])
    return ev + nuevos
def _glitch_sfx():
    L = int(0.34 * SR); w = np.zeros(L); r = np.random.default_rng(77)
    for i in range(9):                                   # trocitos de tono y ruido cortados, como una señal que se engancha
        a = int(i * 0.036 * SR); D = int(0.030 * SR); tt = np.arange(D) / SR; f = (320, 980, 520, 1460, 760, 1900, 640, 1240, 1660)[i]
        w[a:a + D] += (np.sign(np.sin(2 * np.pi * f * tt)) * 0.45 + 0.25 * r.standard_normal(D)) * np.minimum(1, (D - np.arange(D)) / 200) * (1 - 0.06 * i)
    w = np.convolve(w, np.ones(5) / 5, "same"); return w / np.abs(w).max()
SFX["glitch"] = _glitch_sfx
import functools
def _con_pop(fn):
    @functools.wraps(fn)
    def f(F, *a, **kw):
        k = kw.get("k")
        if k is not None and 0.02 < k < 0.8 and not _SPRITE[0]:
            x = kw.get("x", next((v for v in a if isinstance(v, (int, float))), 0)); _momento("pop", x)
        return fn(F, *a, **kw)
    return f

# 4) GLITCH con entrada y salida (automático): ver glitch(); GLITCH_VIDA["on"] = False para lo de antes.
GLITCH_VIDA = {"on": True, "tam_min": 260, "cambio": 1.9}
def _glitch_pixeles(c, surf, caja, u, a, entra_):
    """Glitch hecho cuadritos: u 0→1 se arma (entra_) o 1→0 se deshace; con un saltito"""
    n = 13; z = caja / n; e = ease(u); c.translate(0, -(90 if entra_ else 60) * math.sin(math.pi * u))
    for i in range(n):
        for j in range(n):
            az, bz = _ez(i, i * 7 + j * 13), _ez(j + 2, i * 5 + j * 3); v = max(0.0, min(1.0, (u * 1.5 - 0.5 * az)))
            if v <= 0.02: continue
            v = ease(v); bx, by = -caja / 2 + i * z, -caja * 0.66 + j * z
            dx, dy = (bx + z / 2) * 1.5 * (1 - v) + (az - 0.5) * 160 * (1 - v), ((by + caja * 0.3) * 1.3 - 120 * bz) * (1 - v)
            c.save(); c.translate(bx + z / 2 + dx, by + z / 2 + dy); c.scale(0.35 + 0.65 * v, 0.35 + 0.65 * v); c.translate(-bx - z / 2, -by - z / 2)
            c.rectangle(bx - 0.4, by - 0.4, z + 0.8, z + 0.8); c.set_source_surface(surf, -caja / 2, -caja * 0.66); c.save(); c.clip(); c.paint_with_alpha(a * min(1, v * 1.6)); c.restore(); c.restore()

# 5) ANIMALES NUEVOS en animal(): "raton" "ardilla" "zorro" "lagartija" "murcielago" "buho" "cerdo" "oveja" "erizo" (colores naturales; son el
#    animal real, nunca un personaje). El "poder" va aparte:  poder(F, x, y_centro, "chispas"|"fuego"|"agua"|"hojas", t, r=280, k=1)
ANIMAL_COLORES.update(raton=hx("9AA0AE"), ardilla=hx("B8562E"), zorro=hx("F0762E"), lagartija=hx("6FAE3C"), murcielago=hx("6B4A63"),
                      buho=hx("A8744A"), cerdo=hx("F5A3A8"), oveja=hx("F3EEE2"), erizo=hx("8A5F42"))
_AN_PALETA = {"raton": ("F2A0AC", "D98894"), "ardilla": ("F6DDB8", "C98A3E", "7A4A22"), "zorro": ("FFF6E8", "3A2A30", "D8D0C8"), "lagartija": ("E6E08A", "3F7030"),
              "murcielago": ("C98A9A", "40283E", "FFFFFF"), "buho": ("F2DDB4", "FFB52E", "6E4626", "F08A24"), "cerdo": ("E07C88", "B8505E"),
              "oveja": ("4A4048", "6A5C62", "D6CDBE"), "erizo": ("F4DDB8", "5A3A28", "C49A6C", "2E2028")}
def _an_extra(tipo, col):
    """tonos del animal que la paleta del sprite siempre conserva (si no, un ratón gris se sombreaba de rojo)"""
    if tipo not in _AN_NUEVOS: return []
    b = _ob_col(col if col is not None else ANIMAL_COLORES[tipo]); l, o, i = _ob_tonos(b); return [b, l, _mezcla(b, o, 0.5), o, i] + [hx(v)[:3] for v in _AN_PALETA.get(tipo, ())]
def _an_rasgo(c, fn, col, caja, lw=0.032): _pieza(c, fn, col, caja, lw=lw, brillo=False)
def _an_pies(c, col, dx=0.24, rx=0.18, y=0.93): [_an_rasgo(c, _elipse(sd * dx, y, rx, 0.085), col, (sd * dx - rx, y - 0.09, sd * dx + rx, y + 0.09), 0.026) for sd in (-1, 1)]
def _an_panza(c, cuerpo, col, e):
    c.save(); c.new_path(); cuerpo(c); c.clip(); _elipse(*e)(c); c.set_source_rgba(*col, 1); c.fill(); c.restore()
def _an_pera(w=0.5, top=0.1):
    return lambda q: (q.move_to(-w * 0.9, 0.95), q.curve_to(-w * 1.3, 0.55, -w * 0.85, top, 0, top), q.curve_to(w * 0.85, top, w * 1.3, 0.55, w * 0.9, 0.95), q.close_path())
def _an_nariz(c, y, r, col):
    _an_rasgo(c, _elipse(0, y, r * 1.25, r), col, (-r, y - r, r, y + r), 0.018); c.arc(-r * 0.35, y - r * 0.35, r * 0.28, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
def _an_bigotes(c, y, col, x0=0.22, L=0.36):
    c.set_source_rgba(*col, 0.75); c.set_line_width(0.02); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        for j in (-1, 0, 1): c.move_to(sd * x0, y + j * 0.035); c.line_to(sd * (x0 + L), y - 0.03 + j * 0.1); c.stroke()
def _an_manitas(c, col, y=0.42, dx=0.15, r=0.1): [_an_rasgo(c, _elipse(sd * dx, y, r, r * 0.85), col, (sd * dx - r, y - r, sd * dx + r, y + r), 0.024) for sd in (-1, 1)]
def _an_cabeza(w, top, bot, cach=0.0):
    """cabeza de frente más ancha en los cachetes: w = medio ancho, cach = cuánto se afina el hocico"""
    m = (top + bot) / 2
    return lambda q: (q.move_to(0, top), q.curve_to(w * 0.75, top, w * 1.02, m - 0.22, w, m + 0.05), q.curve_to(w * 0.98, bot - 0.1, w * (0.5 - cach), bot, 0, bot),
                      q.curve_to(-w * (0.5 - cach), bot, -w * 0.98, bot - 0.1, -w, m + 0.05), q.curve_to(-w * 1.02, m - 0.22, -w * 0.75, top, 0, top), q.close_path())

def _an_raton(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 2.6 + fase) * nada; rosa = hx("F2A0AC")[:3]
    def cola(q): q.move_to(0.36, 0.86); q.curve_to(0.85, 1.0, 1.02, 0.62, 0.84, 0.42 + 0.05 * mov); q.curve_to(0.7, 0.24, 0.86, 0.02, 1.0, 0.08 + 0.08 * mov)
    _cr_pincel(c, cola, 0.075, rosa, (1, 0.8, 0.84), hx("B8606E")[:3], hx("5E2C3C")[:3], 0.03)
    cu = _an_pera(0.46, 0.08); _pieza(c, cu, base, (-0.6, 0.08, 0.6, 0.95), lw=0.035, brillo=False); _an_panza(c, cu, panza, (0, 0.68, 0.29, 0.36)); _an_pies(c, rosa, 0.25, 0.17)
    tq = 0.05 * math.sin(t * 7) * (1 if (t + fase) % 2.6 < 0.5 else 0)
    for sd in (-1, 1):                                       # orejas redondeadas a los lados, altas e inclinadas
        c.save(); c.translate(sd * 0.5, -0.78); c.rotate(sd * (0.5 + tq))
        _an_rasgo(c, _elipse(0, -0.04, 0.25, 0.32), base, (-0.25, -0.36, 0.25, 0.28)); _elipse(0, 0.0, 0.16, 0.22)(c); c.set_source_rgba(*rosa, 1); c.fill(); c.restore()
    _pieza(c, _an_cabeza(0.62, -0.92, 0.12, 0.2), base, (-0.64, -0.92, 0.64, 0.12), lw=0.035)
    _an_rasgo(c, _elipse(0, -0.06, 0.23, 0.17), _mezcla(base, (1, 1, 1), 0.5), (-0.23, -0.23, 0.23, 0.11), 0.0)
    _an_ojos(c, 0.27, -0.42, 0.135, mira, parp, iris, cara); _an_bigotes(c, -0.06, linea, 0.2, 0.42); _an_nariz(c, -0.16, 0.065, rosa)
    c.rectangle(-0.045, 0.03, 0.09, 0.075); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.set_line_width(0.014); c.stroke()   # dientitos
    _an_boca_frente(c, -0.05, 0.1, cara, iris); _an_manitas(c, rosa, 0.36)

def _an_ardilla(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = 0.06 * math.sin(t * 2.2 + fase) * nada; crema = hx("F6DDB8")[:3]
    def cola(q):                                             # cola enorme y esponjada que se enrosca hacia afuera
        q.move_to(0.12, 0.9); q.curve_to(0.6, 1.05, 1.0, 0.7, 0.92, 0.2); q.curve_to(0.86, -0.15, 0.98, -0.3, 1.18, -0.36 + mov)
        q.curve_to(1.3, -0.75 + mov, 0.95, -1.12 + mov, 0.62, -0.92 + mov); q.curve_to(0.3, -0.7 + mov, 0.34, -0.2, 0.4, 0.1); q.curve_to(0.42, 0.4, 0.3, 0.5, 0.12, 0.55); q.close_path()
    _pieza(c, cola, _mezcla(base, (1, 0.55, 0.2), 0.12), (0.1, -1.1, 1.25, 1.0), lw=0.035, brillo=False)
    def raya(q): q.move_to(0.5, 0.62); q.curve_to(0.78, 0.5, 0.68, 0.0, 0.64, -0.25); q.curve_to(0.6, -0.5, 0.78, -0.75 + mov, 0.96, -0.66 + mov)
    c.new_path(); raya(c); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*_mezcla(base, crema, 0.45), 1); c.set_line_width(0.13); c.stroke()
    cu = _an_pera(0.44, 0.08); _pieza(c, cu, base, (-0.58, 0.08, 0.58, 0.95), lw=0.035, brillo=False); _an_panza(c, cu, crema, (0, 0.68, 0.29, 0.42)); _an_pies(c, _mezcla(base, osc, 0.35), 0.25, 0.19)
    for sd in (-1, 1):
        def oreja(q, sd=sd): q.move_to(sd * 0.16, -0.78); q.curve_to(sd * 0.24, -1.05, sd * 0.36, -1.2, sd * 0.46, -1.26); q.curve_to(sd * 0.56, -1.05, sd * 0.58, -0.85, sd * 0.52, -0.66); q.close_path()
        _an_rasgo(c, oreja, base, (min(sd * 0.16, sd * 0.58), -1.26, max(sd * 0.16, sd * 0.58), -0.66))
        c.move_to(sd * 0.27, -0.8); c.line_to(sd * 0.43, -1.08); c.line_to(sd * 0.47, -0.74); c.close_path(); c.set_source_rgba(*_mezcla(base, crema, 0.6), 1); c.fill()
    _pieza(c, _an_cabeza(0.6, -0.9, 0.14, 0.08), base, (-0.62, -0.9, 0.62, 0.14), lw=0.035)
    for sd in (-1, 1): _elipse(sd * 0.17, -0.1, 0.23, 0.19)(c); c.set_source_rgba(*crema, 1); c.fill()
    _an_ojos(c, 0.28, -0.4, 0.14, mira, parp, iris, cara); _an_nariz(c, -0.2, 0.06, hx("4A2A22")[:3]); _an_boca_frente(c, -0.1, 0.1, cara, iris); _an_mejillas(c, 0.44, -0.16, 0.08, cara)
    _an_rasgo(c, _elipse(0, 0.5, 0.16, 0.19), hx("C98A3E")[:3], (-0.16, 0.31, 0.16, 0.69), 0.026)                     # bellota
    _an_rasgo(c, lambda q: (q.move_to(-0.2, 0.4), q.curve_to(-0.18, 0.2, 0.18, 0.2, 0.2, 0.4), q.close_path()), hx("7A4A22")[:3], (-0.2, 0.22, 0.2, 0.42), 0.026); _an_manitas(c, _mezcla(base, osc, 0.2), 0.5, 0.2, 0.095)

def _an_zorro(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 2.4 + fase) * nada; bl, ne = hx("FFF6E8")[:3], hx("3A2A30")[:3]
    c.save(); c.translate(0.32, 0.82); c.rotate(0.10 * mov)
    def cola(q): q.move_to(-0.05, 0.1); q.curve_to(0.5, 0.22, 0.95, -0.05, 0.84, -0.55); q.curve_to(0.8, -0.78, 0.66, -0.92, 0.5, -1.0); q.curve_to(0.46, -0.7, 0.2, -0.65, 0.14, -0.4); q.curve_to(0.1, -0.2, 0.05, -0.15, -0.05, -0.12); q.close_path()
    _pieza(c, cola, base, (0, -1.0, 0.88, 0.15), lw=0.035, brillo=False)
    c.save(); c.new_path(); cola(c); c.clip(); c.move_to(0.1, -0.62); c.line_to(0.3, -0.5); c.line_to(0.42, -0.62); c.line_to(0.56, -0.48); c.line_to(0.7, -0.6); c.line_to(0.95, -0.5); c.line_to(0.9, -1.2); c.line_to(0.1, -1.2); c.close_path()
    c.set_source_rgba(*bl, 1); c.fill(); c.restore(); c.restore()
    cu = _an_pera(0.44, 0.05); _pieza(c, cu, base, (-0.58, 0.05, 0.58, 0.95), lw=0.035, brillo=False)
    c.save(); c.new_path(); cu(c); c.clip(); c.move_to(-0.34, 0.0); c.line_to(-0.22, 0.4); c.line_to(-0.12, 0.34); c.line_to(0, 0.62); c.line_to(0.12, 0.34); c.line_to(0.22, 0.4); c.line_to(0.34, 0.0); c.close_path(); c.set_source_rgba(*bl, 1); c.fill(); c.restore()
    for j, sd in enumerate((-1, 1)):
        with _paso(c, j): _an_rasgo(c, _pe_traza_rr(sd * 0.2 - 0.12, 0.6, 0.24, 0.38, 0.11), ne, (sd * 0.2 - 0.12, 0.6, sd * 0.2 + 0.12, 0.98), 0.028)
    for sd in (-1, 1):
        tq = 0.05 * mov * sd
        def oreja(q, sd=sd, e=1.0): q.move_to(sd * 0.12, -0.72); q.line_to(sd * 0.56 + tq, -1.34); q.curve_to(sd * 0.68, -1.1, sd * 0.72, -0.8, sd * 0.64, -0.5); q.close_path()
        _an_rasgo(c, oreja, base, (min(sd * 0.12, sd * 0.7), -1.34, max(sd * 0.12, sd * 0.7), -0.5))
        c.save(); c.new_path(); oreja(c); c.clip(); c.rectangle(-1, -1.5, 2, 0.42); c.set_source_rgba(*ne, 1); c.fill(); c.restore()
        c.move_to(sd * 0.3, -0.74); c.line_to(sd * 0.52, -1.04); c.line_to(sd * 0.56, -0.66); c.close_path(); c.set_source_rgba(*bl, 0.9); c.fill()
    def cab(q): q.move_to(0, -0.86); q.curve_to(0.45, -0.86, 0.72, -0.6, 0.84, -0.22); q.curve_to(0.55, -0.16, 0.3, 0.1, 0, 0.2); q.curve_to(-0.3, 0.1, -0.55, -0.16, -0.84, -0.22); q.curve_to(-0.72, -0.6, -0.45, -0.86, 0, -0.86); q.close_path()
    _pieza(c, cab, base, (-0.84, -0.86, 0.84, 0.2), lw=0.035)
    c.save(); c.new_path(); cab(c); c.clip()
    for sd in (-1, 1): c.move_to(0, 0.3); c.line_to(0, -0.12); c.curve_to(sd * 0.2, -0.2, sd * 0.3, -0.26, sd * 0.95, -0.34); c.line_to(sd * 0.95, 0.3); c.close_path(); c.set_source_rgba(*bl, 1); c.fill()
    c.restore(); _an_ojos(c, 0.31, -0.42, 0.13, mira, parp, iris, cara); _an_nariz(c, 0.0, 0.085, ne); _an_boca_frente(c, 0.06, 0.09, cara, iris)

def _an_cerdo(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 3 + fase) * nada; ros = hx("E07C88")[:3]
    _cr_pincel(c, lambda q: (q.move_to(0.55, 0.5), q.curve_to(0.85, 0.5, 0.9, 0.2, 0.75, 0.22 + 0.03 * mov), q.curve_to(0.62, 0.26, 0.74, 0.5, 0.98, 0.3 + 0.05 * mov)), 0.07, ros, luz, osc, linea, 0.028)
    for sd in (-1, 1):
        with _pata(c, sd * 0.36, 0.6, sd > 0): _an_rasgo(c, _pe_traza_rr(sd * 0.36 - 0.14, 0.62, 0.28, 0.36, 0.08), _mezcla(base, osc, 0.12), (sd * 0.36 - 0.14, 0.62, sd * 0.36 + 0.14, 0.98)); c.rectangle(sd * 0.36 - 0.13, 0.9, 0.26, 0.075); c.set_source_rgba(*hx("B8505E")[:3], 1); c.fill()
    cu = _elipse(0, 0.42, 0.7, 0.46); _pieza(c, cu, base, (-0.7, -0.04, 0.7, 0.88), lw=0.035, brillo=False); _an_panza(c, cu, _mezcla(base, (1, 1, 1), 0.35), (0, 0.62, 0.42, 0.3))
    for sd in (-1, 1):                                       # orejas dobladas hacia adelante
        def oreja(q, sd=sd): q.move_to(sd * 0.2, -0.8); q.curve_to(sd * 0.4, -1.06, sd * 0.66, -1.1, sd * 0.78, -1.0); q.curve_to(sd * 0.82, -0.8, sd * 0.76, -0.6 + 0.04 * mov, sd * 0.66, -0.52 + 0.04 * mov); q.curve_to(sd * 0.56, -0.7, sd * 0.4, -0.76, sd * 0.2, -0.8); q.close_path()
        _an_rasgo(c, oreja, ros, (min(sd * 0.2, sd * 0.8), -1.1, max(sd * 0.2, sd * 0.8), -0.5))
    _pieza(c, _an_cabeza(0.68, -0.94, 0.2), base, (-0.68, -0.94, 0.68, 0.2), lw=0.035); _an_ojos(c, 0.34, -0.46, 0.125, mira, parp, iris, cara)
    _an_boca_frente(c, 0.06, 0.12, cara, iris); _an_rasgo(c, _elipse(0, -0.14, 0.27, 0.19), ros, (-0.27, -0.33, 0.27, 0.05), 0.03)
    for sd in (-1, 1): _elipse(sd * 0.1, -0.14, 0.045, 0.075)(c); c.set_source_rgba(*hx("8A3444")[:3], 1); c.fill()
    _an_mejillas(c, 0.48, -0.12, 0.1, cara)

def _an_oveja(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    ca, li2 = hx("4A4048")[:3], _mezcla(base, (0.3, 0.22, 0.2), 0.62); mov = math.sin(t * 2.4 + fase) * nada
    for sd in (-1, 1):
        for dx in (0.22, 0.46):
            with _pata(c, sd * dx, 0.6, (sd > 0) + (dx > 0.3)): _an_rasgo(c, _pe_traza_rr(sd * dx - 0.08, 0.6, 0.16, 0.39, 0.06), ca, (sd * dx - 0.08, 0.6, sd * dx + 0.08, 0.99), 0.024)
    bolas = [(0.78 * math.cos(a_), 0.22 + 0.5 * math.sin(a_), 0.25) for a_ in [i * 2 * math.pi / 11 for i in range(11)]]
    for (bx, by, r) in bolas: c.arc(bx, by, r, 0, 6.3); c.set_source_rgba(*li2, 1); c.set_line_width(0.075); c.stroke()
    _elipse(0, 0.22, 0.82, 0.56)(c); c.set_source(lgrad(-0.7, -0.4, 0.7, 0.9, [(0, (1, 1, 1, 1)), (0.55, (*base, 1)), (1, (*_mezcla(base, (0.55, 0.45, 0.6), 0.42), 1))])); c.fill()
    for (bx, by, r) in bolas: c.arc(bx, by, r, 0, 6.3); c.set_source(rgrad(bx - r * 0.4, by - r * 0.45, 0.02, r * 1.25, [(0, (1, 1, 1, 1)), (0.6, (*base, 1)), (1, (*_mezcla(base, (0.55, 0.45, 0.6), 0.30 if by < 0.3 else 0.5), 1))])); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*_mezcla(base, (0.5, 0.4, 0.5), 0.45), 0.9); c.set_line_width(0.035)
    for (bx, by) in ((-0.45, 0.5), (0.42, 0.42), (0.5, 0.05), (-0.55, 0.08), (0.02, 0.62)): c.new_path(); c.arc(bx, by, 0.11, 0.3, 2.9); c.stroke()
    for sd in (-1, 1):                                       # orejas a los lados
        c.save(); c.translate(sd * 0.36, -0.5); c.rotate(sd * (0.28 + 0.1 * mov)); _an_rasgo(c, _elipse(sd * 0.22, 0, 0.25, 0.115), ca, (sd * 0.22 - 0.25, -0.12, sd * 0.22 + 0.25, 0.12), 0.028); _elipse(sd * 0.22, 0.015, 0.15, 0.055)(c); c.set_source_rgba(*hx("C98A9A")[:3], 1); c.fill(); c.restore()
    _pieza(c, _an_cabeza(0.4, -0.86, 0.14, 0.02), ca, (-0.4, -0.86, 0.4, 0.14), lw=0.035); _an_ojos(c, 0.2, -0.4, 0.135, mira, parp, iris, cara)
    c.set_source_rgba(*_mezcla(ca, (1, 1, 1), 0.65), 1); c.set_line_width(0.03); c.move_to(-0.05, -0.12); c.line_to(0, -0.07); c.line_to(0.05, -0.12); c.move_to(0, -0.07); c.line_to(0, -0.02); c.stroke(); _an_boca_frente(c, -0.03, 0.08, cara, _mezcla(ca, (1, 1, 1), 0.65))
    for (bx, by, r) in ((-0.27, -0.84, 0.17), (0.27, -0.84, 0.17), (0, -0.94, 0.21), (-0.13, -0.78, 0.14), (0.14, -0.78, 0.14)): c.arc(bx, by, r, 0, 6.3); c.set_source_rgba(*li2, 1); c.set_line_width(0.06); c.stroke() if by < -0.8 else c.new_path()
    for (bx, by, r) in ((-0.27, -0.84, 0.17), (0.27, -0.84, 0.17), (0, -0.94, 0.21), (-0.13, -0.78, 0.14), (0.14, -0.78, 0.14)): c.arc(bx, by, r, 0, 6.3); c.set_source(rgrad(bx - 0.06, by - 0.07, 0.01, r * 1.3, [(0, (1, 1, 1, 1)), (0.7, (*base, 1)), (1, (*_mezcla(base, (0.55, 0.45, 0.6), 0.3), 1))])); c.fill()

def _an_buho(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 2 + fase) * nada; cr, am, caf = hx("F2DDB4")[:3], hx("F08A24")[:3], hx("6E4626")[:3]
    for sd in (-1, 1):
        for j in (-1, 0, 1): _an_rasgo(c, _elipse(sd * 0.24 + j * 0.085, 0.93, 0.06, 0.07), am, (sd * 0.24 + j * 0.085 - 0.06, 0.86, sd * 0.24 + j * 0.085 + 0.06, 1.0), 0.02)
    def cu(q): q.move_to(0, -0.82); q.curve_to(0.62, -0.84, 0.76, -0.4, 0.74, 0.12); q.curve_to(0.72, 0.62, 0.46, 0.9, 0, 0.9); q.curve_to(-0.46, 0.9, -0.72, 0.62, -0.74, 0.12); q.curve_to(-0.76, -0.4, -0.62, -0.84, 0, -0.82); q.close_path()
    for sd in (-1, 1):                                       # penachos
        def pen(q, sd=sd): q.move_to(sd * 0.2, -0.76); q.curve_to(sd * 0.4, -0.95, sd * 0.56, -1.08, sd * 0.72, -1.12 + 0.03 * mov); q.curve_to(sd * 0.72, -0.85, sd * 0.68, -0.62, sd * 0.6, -0.46); q.close_path()
        _an_rasgo(c, pen, _mezcla(base, caf, 0.5), (min(sd * 0.2, sd * 0.72), -1.12, max(sd * 0.2, sd * 0.72), -0.46))
    _pieza(c, cu, base, (-0.75, -0.84, 0.75, 0.9), lw=0.035, brillo=False)
    c.save(); c.new_path(); cu(c); c.clip(); _elipse(0, 0.5, 0.48, 0.52)(c); c.set_source_rgba(*cr, 1); c.fill(); c.set_source_rgba(*_mezcla(base, caf, 0.35), 1); c.set_line_width(0.05); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j, n in enumerate((4, 3, 4, 3)):                     # plumitas en V
        for i in range(n): xx, yy = (i - (n - 1) / 2) * 0.23, 0.22 + j * 0.17; c.move_to(xx - 0.055, yy); c.line_to(xx, yy + 0.06); c.line_to(xx + 0.055, yy); c.stroke()
    c.restore()
    for sd in (-1, 1):
        ab = (0.10 + 0.05 * mov) if cara != "sorpresa" else 0.55
        c.save(); c.translate(sd * 0.64, -0.08); c.rotate(-sd * ab)
        def ala(q, sd=sd): q.move_to(-sd * 0.06, -0.12); q.curve_to(sd * 0.28, 0.0, sd * 0.3, 0.5, sd * 0.02, 0.78); q.curve_to(-sd * 0.14, 0.6, -sd * 0.18, 0.2, -sd * 0.06, -0.12); q.close_path()
        _an_rasgo(c, ala, _mezcla(base, caf, 0.55), (-0.3, -0.12, 0.3, 0.78)); c.restore()
    for sd in (-1, 1): _an_rasgo(c, _elipse(sd * 0.29, -0.38, 0.33, 0.33), cr, (sd * 0.29 - 0.33, -0.71, sd * 0.29 + 0.33, -0.05), 0.026)
    for sd in (-1, 1): c.arc(sd * 0.28, -0.38, 0.235, 0, 6.3); c.set_source_rgba(*hx("FFB52E")[:3], 1); c.fill()
    _an_ojos(c, 0.28, -0.38, 0.19, mira, parp, iris, cara)
    _an_rasgo(c, lambda q: (q.move_to(-0.095, -0.28), q.curve_to(-0.05, -0.36, 0.05, -0.36, 0.095, -0.28), q.line_to(0, -0.02), q.close_path()), am, (-0.1, -0.36, 0.1, -0.02), 0.026)

def _an_murcielago(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    al = math.sin(t * 7 + fase) * nada; mem = hx("C98A9A")[:3]
    for sd in (-1, 1):                                       # alas con dedos
        c.save(); c.translate(sd * 0.3, 0.1); c.rotate(-sd * 0.30 * al); c.scale(sd, 1)
        def ala(q): q.move_to(0, -0.1); q.curve_to(0.3, -0.5, 0.55, -0.72, 0.8, -0.78); q.curve_to(1.0, -0.6, 1.12, -0.2, 1.15, 0.2); q.curve_to(1.0, 0.05, 0.88, 0.08, 0.8, 0.28); q.curve_to(0.68, 0.14, 0.54, 0.18, 0.46, 0.42); q.curve_to(0.34, 0.26, 0.16, 0.28, 0, 0.36); q.close_path()
        _pieza(c, ala, _mezcla(base, mem, 0.42), (0, -0.78, 1.15, 0.42), lw=0.035, brillo=False)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w_, col in ((0.085, linea), (0.045, _mezcla(base, luz, 0.25))):
            for ex_, ey_ in ((1.13, 0.16), (0.8, 0.24), (0.46, 0.38)): c.move_to(0.76, -0.72); c.curve_to(0.8, -0.4, (0.76 + ex_) / 2 + 0.05, -0.1, ex_, ey_); c.set_source_rgba(*col, 1); c.set_line_width(w_); c.stroke()
        c.restore()
    for sd in (-1, 1): _an_rasgo(c, _elipse(sd * 0.14, 0.8, 0.09, 0.08), _mezcla(base, osc, 0.3), (sd * 0.14 - 0.09, 0.72, sd * 0.14 + 0.09, 0.88), 0.024)
    cu = _elipse(0, 0.36, 0.4, 0.46); _pieza(c, cu, base, (-0.4, -0.1, 0.4, 0.82), lw=0.035, brillo=False); _an_panza(c, cu, _mezcla(base, (1, 0.9, 0.85), 0.42), (0, 0.5, 0.24, 0.3))
    for sd in (-1, 1):
        def oreja(q, sd=sd): q.move_to(sd * 0.08, -0.66); q.curve_to(sd * 0.16, -1.0, sd * 0.4, -1.22, sd * 0.56, -1.24); q.curve_to(sd * 0.68, -0.96, sd * 0.64, -0.64, sd * 0.52, -0.42); q.close_path()
        _an_rasgo(c, oreja, base, (min(sd * 0.08, sd * 0.66), -1.24, max(sd * 0.08, sd * 0.66), -0.42))
        c.move_to(sd * 0.22, -0.68); c.curve_to(sd * 0.3, -0.92, sd * 0.42, -1.05, sd * 0.51, -1.08); c.curve_to(sd * 0.56, -0.9, sd * 0.54, -0.7, sd * 0.47, -0.55); c.close_path(); c.set_source_rgba(*mem, 1); c.fill()
    _pieza(c, _an_cabeza(0.55, -0.8, 0.1, 0.05), base, (-0.55, -0.8, 0.55, 0.1), lw=0.035); _an_ojos(c, 0.25, -0.36, 0.15, mira, parp, iris, cara)
    _an_rasgo(c, _elipse(0, -0.16, 0.085, 0.06), mem, (-0.09, -0.22, 0.09, -0.1), 0.02); _an_boca_frente(c, -0.08, 0.11, cara, iris)
    if cara != "sorpresa":
        for sd in (-1, 1): c.move_to(sd * 0.1, -0.04); c.line_to(sd * 0.045, -0.04); c.line_to(sd * 0.07, 0.05); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill()

def _an_erizo(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    cr, hue = hx("F4DDB8")[:3], hx("C49A6C")[:3]; er = 1 + 0.03 * math.sin(t * 2 + fase) * nada + (0.1 if cara in ("sorpresa", "enojo") else 0)
    for capa, (n, r0, r1, col) in enumerate(((19, 0.62, 1.0, _mezcla(base, osc, 0.45)), (17, 0.6, 0.86, base))):     # dos hileras de púas cortas y tupidas
        def puas(q, n=n, r0=r0, r1=r1 * er, d=capa * 0.5):
            a0, a1 = math.radians(158), math.radians(382); q.move_to(1.0 * r0 * math.cos(a0), 0.2 + r0 * math.sin(a0))
            for i in range(n):
                a_ = lerp(a0, a1, (i + 0.5 + d * 0.5) / (n + 0.25)); b_ = lerp(a0, a1, (i + 1) / n); q.line_to(1.04 * r1 * math.cos(a_), 0.2 + r1 * math.sin(a_)); q.line_to(1.02 * r0 * math.cos(b_), 0.2 + r0 * math.sin(b_))
            q.curve_to(0.5, 0.95, -0.5, 0.95, 1.0 * r0 * math.cos(a0), 0.2 + r0 * math.sin(a0)); q.close_path()
        _pieza(c, puas, col, (-1, -0.8, 1, 0.9), lw=0.032, brillo=False)
    c.set_source_rgba(*hue, 1); c.set_line_width(0.035); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(11): a_ = math.radians(192 + i * 15.6); c.move_to(0.6 * math.cos(a_), 0.2 + 0.6 * math.sin(a_)); c.line_to(0.74 * math.cos(a_), 0.2 + 0.74 * math.sin(a_)); c.stroke()
    _an_pies(c, _mezcla(cr, osc, 0.35), 0.26, 0.17)
    _pieza(c, _elipse(0, 0.5, 0.5, 0.42), cr, (-0.5, 0.08, 0.5, 0.92), lw=0.03, brillo=False)
    for sd in (-1, 1): _an_rasgo(c, _elipse(sd * 0.46, -0.22, 0.13, 0.14), _mezcla(cr, base, 0.35), (sd * 0.46 - 0.13, -0.36, sd * 0.46 + 0.13, -0.08), 0.028)
    def cab(q): q.move_to(-0.5, 0.05); q.curve_to(-0.5, -0.24, -0.26, -0.3, -0.13, -0.22); q.line_to(0, -0.34); q.line_to(0.13, -0.22); q.curve_to(0.26, -0.3, 0.5, -0.24, 0.5, 0.05); q.curve_to(0.5, 0.32, 0.22, 0.46, 0, 0.46); q.curve_to(-0.22, 0.46, -0.5, 0.32, -0.5, 0.05); q.close_path()
    _pieza(c, cab, cr, (-0.5, -0.34, 0.5, 0.46), lw=0.03, brillo=False); _an_ojos(c, 0.24, 0.02, 0.12, mira, parp, iris, cara)
    _an_nariz(c, 0.2, 0.085, hx("2E2028")[:3]); _an_boca_frente(c, 0.29, 0.09, cara, iris); _an_mejillas(c, 0.36, 0.2, 0.08, cara); _an_manitas(c, _mezcla(cr, osc, 0.2), 0.62, 0.15, 0.09)

def _an_lagartija(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    """de lado, mirando a la izquierda: cuerpo largo y bajo, cuatro patas con dedos, cola larga"""
    mov = math.sin(t * 2.4 + fase) * nada; pan = hx("E6E08A")[:3]; c.save(); c.translate(0, 0.02)
    def pata(px, d, atras):
        col = _mezcla(base, osc, 0.45 if atras else 0.12); yb = 0.9 - (0.05 if atras else 0)
        _cr_pincel(c, lambda q: (q.move_to(px, 0.5), q.curve_to(px + d * 0.26, 0.48, px + d * 0.3, 0.62, px + d * 0.16, yb)), 0.15, col, luz, osc, linea, 0.03)
        for j in (-1, 0, 1): _an_rasgo(c, _elipse(px + d * 0.16 - 0.07 + j * 0.075, yb + 0.03, 0.05, 0.035), col, (px - 0.2, yb, px + 0.2, yb + 0.07), 0.018)
    pata(-0.22, -0.8, True); pata(0.42, 0.8, True)
    def cu(q):
        q.move_to(-0.5, 0.18); q.curve_to(-0.2, 0.1, 0.2, 0.12, 0.5, 0.34); q.curve_to(0.8, 0.6, 1.05, 0.78, 1.2, 0.46 + 0.12 * mov); q.curve_to(1.27, 0.26 + 0.12 * mov, 1.12, 0.18 + 0.12 * mov, 1.04, 0.3 + 0.1 * mov)
        q.curve_to(1.13, 0.24 + 0.1 * mov, 1.2, 0.34 + 0.1 * mov, 1.12, 0.5 + 0.1 * mov); q.curve_to(1.0, 1.02, 0.72, 0.94, 0.42, 0.76); q.curve_to(0.1, 0.84, -0.25, 0.82, -0.5, 0.62); q.close_path()
    _pieza(c, cu, base, (-0.5, 0.1, 1.2, 0.9), lw=0.035, brillo=False)
    c.save(); c.new_path(); cu(c); c.clip(); c.move_to(-0.6, 0.62); c.curve_to(-0.2, 0.7, 0.2, 0.7, 0.5, 0.64); c.line_to(0.5, 1.1); c.line_to(-0.6, 1.1); c.close_path(); c.set_source_rgba(*pan, 1); c.fill()
    for i in range(9): xx = -0.42 + i * 0.16; yy = 0.24 + max(0, (i - 4)) ** 2 * 0.022; _elipse(xx, yy + 0.02, 0.055, 0.04)(c); c.set_source_rgba(*_mezcla(base, osc, 0.75), 1); c.fill()
    for i in range(6): xx = -0.36 + i * 0.16; _elipse(xx, 0.42 + 0.02 * (i % 2), 0.04, 0.03)(c); c.set_source_rgba(*_mezcla(base, luz, 0.5), 1); c.fill()
    c.restore(); pata(-0.34, -1, False); pata(0.3, 1, False)
    c.translate(0, 0.03 * mov)
    def cab(q): q.move_to(-0.36, 0.6); q.curve_to(-0.7, 0.72, -1.12, 0.6, -1.16, 0.36); q.curve_to(-1.16, 0.18, -0.98, 0.1, -0.86, 0.06); q.curve_to(-0.76, -0.12, -0.46, -0.1, -0.36, 0.14); q.close_path()
    if (t + fase) % 2.4 < 0.35 and cara in ("feliz", "neutral", "contento"):
        L = 0.3 * math.sin(math.pi * ((t + fase) % 2.4) / 0.35); c.set_source_rgba(0.92, 0.3, 0.42, 1); c.set_line_width(0.05); c.move_to(-1.1, 0.46); c.line_to(-1.1 - L, 0.44); c.stroke()
    _pieza(c, cab, base, (-1.16, -0.1, -0.36, 0.7), lw=0.035)
    c.save(); c.new_path(); cab(c); c.clip(); c.move_to(-1.3, 0.5); c.curve_to(-0.9, 0.56, -0.6, 0.54, -0.3, 0.46); c.line_to(-0.3, 0.9); c.line_to(-1.3, 0.9); c.close_path(); c.set_source_rgba(*pan, 1); c.fill(); c.restore()
    c.arc(-1.06, 0.28, 0.022, 0, 6.3); c.set_source_rgba(*linea, 1); c.fill()
    _cr_ojo(c, -0.66, 0.12, 0.17, mira, parp, iris, cara, 1); _an_ceja_boca(c, -0.66, 0.12, 0.15, cara, iris, -1.06, 0.47, 0.42, lado=-1); c.restore()
_AN_NUEVOS = {n: globals()["_an_" + n] for n in ("raton", "ardilla", "zorro", "lagartija", "murcielago", "buho", "cerdo", "oveja", "erizo")}

def poder(F, x, y, tipo="chispas", t=0.0, r=280, k=1.0, a=1.0, capa="todo", n=None):
    """el poder de una criatura, como efecto ALREDEDOR del animal (nunca pintado en él). (x, y) = centro del animal; r = radio. capa="atras" antes del
    animal y "frente" después, para que lo rodee de verdad"""
    if k <= 0.01 or a <= 0.01: return
    c, g = F.c, F.g; n = n or {"chispas": 7, "fuego": 11, "agua": 12, "hojas": 12}.get(tipo, 8); paso = int(t * 9)
    luz = {"chispas": hx("8FE8FF"), "fuego": hx("FF8A2E"), "agua": hx("4FC3FF"), "hojas": hx("9BEA4A")}.get(tipo, hx("8FE8FF"))[:3]
    if capa != "frente": g.set_source(rgrad(x, y, r * 0.2, r * 1.45, [(0, (*luz, 0)), (0.45, (*luz, 0)), (0.72, (*luz, 0.13 * a * k)), (1, (*luz, 0))])); g.arc(x, y, r * 1.45, 0, 6.3); g.fill()   # aro de luz: hueco en el centro para no pintar al animal
    for i in range(n):
        z, w = _ez(i % 7, i * 5 + 1), _ez((i + 3) % 7, i * 3 + 2); an = i * 2 * math.pi / n + t * {"chispas": 0.5, "fuego": 0.0, "agua": 1.5, "hojas": 1.2}.get(tipo, 1)
        fr = math.sin(an) >= 0 if tipo != "fuego" else i % 2 == 0
        if (capa == "atras" and fr) or (capa == "frente" and not fr): continue
        if tipo == "chispas":                                # rayitos quebrados que saltan hacia afuera
            if _ez(i % 7, paso * 3 + i) < 0.3: continue
            r0, L = r * k * (0.82 + 0.1 * z), r * (0.26 + 0.2 * w) * k; pts = []
            for j in range(5): q = j / 4; off = (_ez(j, paso + i * 7) - 0.5) * L * 0.75 * (0 if j in (0, 4) else 1); rr_ = r0 + L * q; pts.append((x + math.cos(an) * rr_ - math.sin(an) * off, y + 0.86 * math.sin(an) * rr_ + math.cos(an) * off))
            for cc, w_, col in ((c, 24, (0.06, 0.12, 0.3)), (c, 13, luz), (c, 5, (1, 1, 1)), (g, 18, luz)):
                cc.new_path(); [cc.line_to(*p_) for p_ in pts]; cc.set_line_join(cairo.LINE_JOIN_MITER); cc.set_line_cap(cairo.LINE_CAP_ROUND); cc.set_source_rgba(*col, a * (0.8 if cc is g else 1)); cc.set_line_width(w_ * r / 280); cc.stroke()
        elif tipo == "fuego":
            u = (t * (0.9 + 0.5 * z) + w) % 1.0; px = x + (i / (n - 1) - 0.5) * 2.1 * r * (1 - 0.25 * u) + 10 * math.sin(t * 8 + i); py = y + r * 0.85 - u * r * 1.3; h = r * (0.42 + 0.2 * z) * (1 - u) * k
            if h < 6: continue
            for e_, col in ((1.18, (0.35, 0.05, 0.05)), (1.0, hx("FF5A1E")[:3]), (0.66, hx("FFB52E")[:3]), (0.36, hx("FFF2A0")[:3])):
                q = h * e_; c.move_to(px, py - q); c.curve_to(px + q * 0.15, py - q * 0.5, px + q * 0.62, py - q * 0.2, px + q * 0.42, py + q * 0.25); c.curve_to(px + q * 0.25, py + q * 0.5, px - q * 0.25, py + q * 0.5, px - q * 0.42, py + q * 0.25); c.curve_to(px - q * 0.6, py - q * 0.15, px - q * 0.1, py - q * 0.4, px, py - q); c.close_path(); c.set_source_rgba(*col, a); c.fill()
            g.set_source(rgrad(px, py, 0, h * 0.9, [(0, (1, 0.5, 0.15, 0.22 * a)), (1, (1, 0.5, 0.15, 0))])); g.arc(px, py, h * 1.3, 0, 6.3); g.fill()
        else:
            R = r * (1.02 + 0.14 * math.sin(t * 2 + i * 2)) * k; px, py = x + math.cos(an) * R, y + math.sin(an) * R * 0.42 + (z - 0.5) * r * 1.1; q = r * (0.12 + 0.07 * w) * (1 + 0.22 * math.sin(an)) * k
            c.save(); c.translate(px, py); c.rotate(an + math.pi / 2 + (0 if tipo == "agua" else math.sin(t * 3 + i) * 0.9))
            if tipo == "agua": _pieza(c, lambda v: (v.move_to(0, -q * 1.7), v.curve_to(q * 0.4, -q * 0.7, q, -q * 0.2, q, q * 0.3), v.curve_to(q, q * 1.3, -q, q * 1.3, -q, q * 0.3), v.curve_to(-q, -q * 0.2, -q * 0.4, -q * 0.7, 0, -q * 1.7), v.close_path()), luz, (-q, -q * 1.5, q, q), lw=q * 0.16)
            else:
                _pieza(c, lambda v: (v.move_to(0, -q * 1.6), v.curve_to(q * 1.1, -q * 0.6, q * 0.9, q * 0.8, 0, q * 1.3), v.curve_to(-q * 0.9, q * 0.8, -q * 1.1, -q * 0.6, 0, -q * 1.6), v.close_path()), _mezcla(hx("5CC44A")[:3], hx("C8E85A")[:3], z), (-q, -q * 1.5, q, q * 1.2), lw=q * 0.15, brillo=False)
                c.move_to(0, -q * 1.1); c.line_to(0, q * 1.6); c.set_source_rgba(0.12, 0.3, 0.1, 0.9); c.set_line_width(q * 0.13); c.stroke()
            c.restore()

# 6) PERSONAJE DENTRO O ENCIMA DE UN OBJETO, con capas y proporción (PRIORIDAD 0c):
#       dentro(F, lambda f, x, y, tam: persona(f, "plomero", x, y, tam=tam, t=t, lt=lt), "bota", x, y_suelo, tam=420, t=t, lt=lt, salto=lt)
#    objeto = "bota" "barril" "caja" "carrito" "tubo"; el motor calcula el tamaño del personaje (cabe en la abertura), lo mete hasta la cintura
#    (hundido=0.32 de su alto; 0 = de pie ENCIMA), pone el interior oscuro atrás, el borde de enfrente adelante y la sombra de contacto. Con
#    salto=lt brincan juntos (el de adentro con un leve retraso). Sirve para persona(), animal() y criatura().
_DENTRO = {"bota": (-0.19, -1.80, 0.47, 0.145), "barril": (0, -1.72, 0.66, 0.16), "caja": (0, -1.18, 0.78, 0.17), "carrito": (0, -1.18, 0.98, 0.19), "tubo": (0, -1.46, 0.70, 0.17)}
def dentro(F, quien, objeto="barril", x=560, y=1370, tam=420, t=0.0, lt=0.0, k=1.0, a=1.0, col=None, salto=None, hundido=0.32, escala=1.0, voltea=False):
    if k <= 0.01 or a <= 0.01: return
    ox, oy, rx, ry = _DENTRO.get(objeto, _DENTRO["barril"]); s = tam / 2 * k; ox *= -1 if voltea else 1; c = F.c
    def brinco(u):
        if u is None or u < 0: return 0.0, 0.0
        p = (u % 0.9) / 0.9
        if p < 0.74: q = p / 0.74; return tam * 0.42 * 4 * q * (1 - q), 0.0
        return 0.0, math.sin(math.pi * (p - 0.74) / 0.26)
    dy, ap = brinco(salto); dy2, ap2 = brinco(None if salto is None else max(0.0, salto - 0.055))
    _ob_sombra(c, x, y, s * 1.05 * (1 - 0.35 * dy / tam), s * 0.13, a * (1 - 0.5 * dy / tam))
    ax, ay = 1 + 0.10 * ap, 1 - 0.10 * ap; yb = y - dy; X, Y, RX, RY = x + ox * s * ax, yb + oy * s * ay, rx * s * ax, ry * s * ay
    c.save(); c.translate(x, yb); c.scale(s * ax * (-1 if voltea else 1), s * ay); borde = globals()["_de_" + objeto](c, t, col); c.restore()
    luz, osc, linea = _ob_tonos(borde); lw = max(9 if RETRO["on"] else 5, s * 0.045)
    aro = _elipse(X, Y, RX, RY); hueco = _elipse(X, Y + RY * 0.10, RX * 0.84, RY * 0.72)      # la abertura se ve de 3/4: aro y hueco oscuro
    c.new_path(); aro(c); c.set_source_rgba(*linea, a); c.set_line_width(lw * 2); c.stroke(); aro(c); c.set_source(lgrad(X - RX, Y, X + RX, Y, [(0, (*luz, a)), (0.5, (*borde, a)), (1, (*_mezcla(borde, osc, 0.6), a))])); c.fill()
    hueco(c); c.set_source(lgrad(0, Y - RY, 0, Y + RY, [(0, (*_mezcla(linea, (0, 0, 0), 0.55), a)), (1, (*_mezcla(osc, linea, 0.5), a))])); c.fill_preserve(); c.set_source_rgba(*linea, a); c.set_line_width(lw * 0.7); c.stroke()
    tp = min(2 * RX * 1.72, 1.15 * tam * k) * escala; pie = Y + RY * 0.35 + hundido * tp - (dy2 - dy) + 0.05 * tam * ap2
    c.save()
    if hundido > 0.02:                                       # solo se ve lo que sale por la abertura: arriba del borde de enfrente
        c.new_path(); c.move_to(-900, -900); c.line_to(W + 900, -900); c.line_to(W + 900, Y); c.line_to(X + RX * 0.84, Y + RY * 0.1)
        for i in range(1, 25): an = math.pi * i / 24; c.line_to(X + RX * 0.84 * math.cos(an), Y + RY * 0.10 + RY * 0.72 * math.sin(an))
        c.line_to(-900, Y); c.close_path(); c.clip()
    else: _ob_sombra(c, X, Y + RY * 0.3, RX * 0.62, RY * 0.5, a); pie = Y + RY * 0.45
    kk = k if 0.01 < k < 0.999 else 1.0                      # al entrar se encoge todo junto; el sprite se calcula a tamaño completo (colores fijos)
    F.save(); [(q.translate(X, pie), q.scale(kk, kk), q.translate(-X, -pie)) for q in F.both()]; quien(F, X, pie, tp / kk); F.restore()
    if hundido > 0.02:                                       # sombra de contacto del borde sobre el cuerpo
        hueco(c); c.clip(); c.set_source(lgrad(0, Y - RY * 0.2, 0, Y + RY * 0.8, [(0, (0.02, 0, 0.05, 0)), (1, (0.02, 0, 0.05, 0.62 * a))])); c.paint()
    c.restore(); return X, Y, tp
def _de_bota(c, t, col):
    b = _ob_col(col or "lima"); F_ = _FS(c); o = cairo.Matrix(); c.save(); c.scale(0.005, 0.005)
    sp = _SPRITE[0]; _SPRITE[0] = True
    try: bota.__wrapped__(F_, 0, 0, tam=400, col=b, t=t) if hasattr(bota, "__wrapped__") else bota(F_, 0, 0, tam=400, col=b, t=t)
    finally: _SPRITE[0] = sp; c.restore()
    return _mezcla(b, (1, 1, 1), 0.35)
def _de_barril(c, t, col):
    b = _ob_col(col or "madera"); luz, osc, li = _ob_tonos(b)
    def cu(q): q.move_to(-0.66, -1.72); q.curve_to(-0.92, -1.2, -0.92, -0.5, -0.64, -0.06); q.curve_to(-0.3, 0.05, 0.3, 0.05, 0.64, -0.06); q.curve_to(0.92, -0.5, 0.92, -1.2, 0.66, -1.72); q.close_path()
    _pieza(c, cu, b, (-0.9, -1.75, 0.9, 0.02), lw=0.045, brillo=False); c.save(); c.new_path(); cu(c); c.clip(); c.set_source_rgba(*li, 0.6); c.set_line_width(0.028)
    for q in (-0.6, -0.32, 0, 0.32, 0.6): c.move_to(q * 0.8, -1.8); c.curve_to(q * 1.32, -1.2, q * 1.32, -0.5, q * 0.8, 0.1); c.stroke()
    for yy in (-1.38, -0.42):                                # aros de metal
        for w_, cc in ((0.23, _ob_tonos(hx("8E9AB8")[:3])[2]), (0.15, hx("9AA6C4")[:3])): c.move_to(-1, yy); c.curve_to(-0.5, yy + 0.15, 0.5, yy + 0.15, 1, yy); c.set_source_rgba(*cc, 1); c.set_line_width(w_); c.stroke()
        c.move_to(-1, yy - 0.045); c.curve_to(-0.5, yy + 0.105, 0, yy + 0.11, 0.1, yy + 0.06); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(0.03); c.stroke()
    c.restore(); return _mezcla(b, luz, 0.25)
def _de_caja(c, t, col):
    b = _ob_col(col or hx("D9A066")); luz, osc, li = _ob_tonos(b)
    for sd in (-1, 1): _pieza(c, lambda q: (q.move_to(sd * 0.80, -1.20), q.line_to(sd * 1.20, -0.98), q.line_to(sd * 1.14, -0.80), q.line_to(sd * 0.80, -1.0), q.close_path()), _mezcla(b, luz, 0.3), (min(sd * 0.8, sd * 1.2), -1.2, max(sd * 0.8, sd * 1.2), -0.8), lw=0.04, brillo=False)
    _pieza(c, lambda q: (q.move_to(-0.80, -1.18), q.line_to(0.80, -1.18), q.line_to(0.76, 0), q.line_to(-0.76, 0), q.close_path()), b, (-0.8, -1.2, 0.8, 0), lw=0.045, brillo=False)
    c.rectangle(-0.13, -1.16, 0.26, 1.14); c.set_source_rgba(*_mezcla(b, (1, 0.95, 0.8), 0.55), 0.8); c.fill(); flechas = ((0.42, -0.32), (0.6, -0.32))
    for fx, fy in flechas: c.move_to(fx, fy + 0.18); c.line_to(fx, fy - 0.1); c.move_to(fx - 0.07, fy - 0.02); c.line_to(fx, fy - 0.12); c.line_to(fx + 0.07, fy - 0.02); c.set_source_rgba(*osc, 0.9); c.set_line_width(0.045); c.stroke()
    return _mezcla(b, luz, 0.3)
def _de_carrito(c, t, col):
    b = _ob_col(col or "gris"); luz, osc, li = _ob_tonos(b); cu = lambda q: (q.move_to(-1.0, -1.2), q.line_to(1.0, -1.2), q.line_to(0.78, -0.3), q.line_to(-0.78, -0.3), q.close_path())
    for sd in (-1, 1):
        _pieza(c, _elipse(sd * 0.5, -0.24, 0.26, 0.24), hx("5A6280")[:3], (sd * 0.5 - 0.26, -0.48, sd * 0.5 + 0.26, 0.0), lw=0.04, brillo=False); c.save(); c.translate(sd * 0.5, -0.24); c.rotate(t * 7); c.set_source_rgba(*hx("C8D0E4")[:3], 1); c.set_line_width(0.05)
        for j in range(3): c.rotate(math.pi / 3); c.move_to(-0.17, 0); c.line_to(0.17, 0); c.stroke()
        c.restore()
    _pieza(c, cu, b, (-1, -1.2, 1, -0.3), lw=0.045, brillo=False); c.rectangle(-0.86, -0.78, 1.72, 0.13); c.set_source_rgba(*osc, 0.75); c.fill()
    for i in range(6): c.arc(-0.72 + i * 0.288, -0.715, 0.04, 0, 6.3); c.set_source_rgba(*luz, 1); c.fill()
    return _mezcla(b, luz, 0.25)
def _de_tubo(c, t, col):
    b = _ob_col(col or hx("C97B4A")); luz, osc, li = _ob_tonos(b); _pieza(c, lambda q: rrect(q, -0.56, -1.2, 1.12, 1.2, 0.03), b, (-0.56, -1.2, 0.56, 0), lw=0.045, brillo=False)
    for yy in (-0.8, -0.28): c.rectangle(-0.56, yy, 1.12, 0.08); c.set_source_rgba(*osc, 0.6); c.fill(); [(c.arc(q, yy + 0.04, 0.035, 0, 6.3), c.set_source_rgba(*luz, 1), c.fill()) for q in (-0.42, 0, 0.42)]
    _pieza(c, lambda q: (q.move_to(-0.7, -1.46), q.line_to(-0.7, -1.16), q.curve_to(-0.4, -1.04, 0.4, -1.04, 0.7, -1.16), q.line_to(0.7, -1.46), q.close_path()), b, (-0.7, -1.5, 0.7, -1.05), lw=0.045, brillo=False); return _mezcla(b, luz, 0.2)

# 7) OBJETOS PARA LOS SHORTS DEL 16 DIC (canción escondida / zapatos de Santa), todos genéricos:
#    control(F, x, y_centro, tam=560, col="violeta", t, telarana=0→1)      nota(F, x, y_centro, tam=300, col="oro", t, doble=False)
#    portatil(F, x, y_suelo, tam=560, col="violeta", t, texto1="GAME", texto2="OVER", encendida=1)       partitura(F, x, y, w=860, n=19, p=0→1, t, firma=0→1)
#    cronometro(F, x, y_centro, r=240, seg=150, t)                         gorro_navidad(F, x, y_suelo, tam=620, t, nieve=True)
#    cubeta(F, x, y_suelo, tam=320, col="rojo", t, vuelca=0→1)             vinilo(F, x, y_centro, r=300, col="rojo", t)
#    bota_moto(F, x, y_suelo, tam=420, t, correas=1)
def control(F, x, y, tam=560, col="violeta", t=0.0, k=1.0, a=1.0, telarana=0.0, late=0.0):
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); luz, osc, li = _ob_tonos(b); s = tam / 2 * (1 + 0.03 * late * math.sin(t * 8)); _ob_sombra(F.c, x, y + s * 0.78, s * 0.95 * k, s * 0.1 * k, a); c = _ob_inicio(F, x, y, s, k, a)
    for sd in (-1, 1): _pieza(c, lambda q: rrect(q, sd * 0.55 - 0.25, -0.56, 0.5, 0.2, 0.09), _mezcla(b, osc, 0.5), (sd * 0.55 - 0.25, -0.56, sd * 0.55 + 0.25, -0.36), lw=0.03, brillo=False)
    def cu(q): q.move_to(-0.55, -0.44); q.curve_to(-0.2, -0.38, 0.2, -0.38, 0.55, -0.44); q.curve_to(0.95, -0.46, 1.02, 0.1, 1.0, 0.45); q.curve_to(0.98, 0.78, 0.68, 0.74, 0.5, 0.4); q.curve_to(0.42, 0.26, 0.2, 0.28, 0, 0.28); q.curve_to(-0.2, 0.28, -0.42, 0.26, -0.5, 0.4); q.curve_to(-0.68, 0.74, -0.98, 0.78, -1.0, 0.45); q.curve_to(-1.02, 0.1, -0.95, -0.46, -0.55, -0.44); q.close_path()
    _pieza(c, cu, b, (-1, -0.46, 1, 0.75), lw=0.035); cr = hx("2A2F4C")[:3]
    _pieza(c, lambda q: rrect(q, -0.78, -0.15, 0.46, 0.15, 0.04), cr, (-0.78, -0.15, -0.32, 0), lw=0.022, brillo=False); _pieza(c, lambda q: rrect(q, -0.625, -0.305, 0.15, 0.46, 0.04), cr, (-0.625, -0.3, -0.475, 0.155), lw=0.022, brillo=False)
    c.rectangle(-0.74, -0.14, 0.38, 0.12); c.set_source_rgba(*cr, 1); c.fill()
    for i, (dx, dy, cc) in enumerate(((0.55, -0.24, "turquesa"), (0.72, -0.07, "naranja"), (0.38, -0.07, "rosa"), (0.55, 0.1, "lima"))): _pieza(c, _elipse(dx, dy, 0.085, 0.085), _ob_col(cc), (dx - 0.085, dy - 0.085, dx + 0.085, dy + 0.085), lw=0.022, brillo=False)
    for q in (-0.12, 0.06): rrect(c, q, -0.09, 0.1, 0.05, 0.025); c.set_source_rgba(*li, 0.9); c.fill()
    if telarana > 0.02:                                      # telaraña en la esquina de arriba, entre el cuerpo y la palanca
        c.set_source_rgba(1, 1, 1, 0.85 * telarana); c.set_line_width(max(0.016, 10 / s) if RETRO["on"] else 0.016); cx_, cy_ = 1.0, -0.62; R = 0.95 * telarana; an = [math.radians(q) for q in (92, 116, 140, 164, 186)]
        for q in an: c.move_to(cx_, cy_); c.line_to(cx_ + R * math.cos(q), cy_ + R * math.sin(q)); c.stroke()
        for rr_ in (0.22, 0.42, 0.62, 0.82):
            c.new_path()
            for j, q in enumerate(an):
                px, py = cx_ + R * rr_ * math.cos(q), cy_ + R * rr_ * math.sin(q)
                if j == 0: c.move_to(px, py); continue
                m = (an[j - 1] + q) / 2; c.curve_to(cx_ + R * rr_ * 0.86 * math.cos(m), cy_ + R * rr_ * 0.86 * math.sin(m), cx_ + R * rr_ * 0.86 * math.cos(m), cy_ + R * rr_ * 0.86 * math.sin(m), px, py)
            c.stroke()
        ya = 0.1 + 0.06 * math.sin(t * 1.5); c.move_to(0.86, -0.5); c.line_to(0.86, ya); c.stroke(); c.arc(0.86, ya + 0.05, 0.055, 0, 6.3); c.set_source_rgba(0.1, 0.06, 0.16, 1); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 0.8); c.stroke()
    _ob_fin(c, a)
def _nota_camino(q, x, y, s, doble=False, b=0.0):
    for dx in ((0, 0.95) if doble else (0,)):
        q.save(); q.translate(x + dx * s, y); q.rotate(-0.38); q.scale(0.36 * s, 0.26 * s); q.new_sub_path(); q.arc(0, 0, 1, 0, 2 * math.pi); q.restore()
def nota(F, x, y, tam=300, col="oro", t=0.0, k=1.0, a=1.0, doble=False, late=1.0, brillo=1.0):
    """nota musical grande con volumen; late=1 pulsa como un latido"""
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); luz, osc, li = _ob_tonos(b); p = max(0.0, math.sin(t * 2 * math.pi * 1.6)) ** 3 * late; s = tam / 2 * (1 + 0.09 * p); c = _ob_inicio(F, x, y, s, k, a); c.rotate(0.07 * math.sin(t * 3)); ox = -0.48 if doble else -0.2
    def cu(q):
        for dx in ((0, 0.98) if doble else (0,)): q.new_sub_path(); q.rectangle(ox + dx + 0.22, -0.92, 0.17, 1.55)
        if doble: q.move_to(ox + 0.22, -0.98); q.line_to(ox + 1.37, -1.1); q.line_to(ox + 1.37, -0.72); q.line_to(ox + 0.22, -0.6); q.close_path()
        else: q.move_to(ox + 0.22, -1.0); q.curve_to(ox + 0.4, -0.6, ox + 0.98, -0.6, ox + 0.84, 0.05); q.curve_to(ox + 0.78, -0.24, ox + 0.6, -0.3, ox + 0.39, -0.36); q.close_path()
    cab = lambda q: _nota_camino(q, ox, 0.66, 1.03, doble); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if not _PLG[0]: c.new_path(); cu(c); cab(c); c.set_source_rgba(*li, 1); c.set_line_width(0.16); c.stroke()
    _pieza(c, cu, b, (-0.8, -1.1, 0.9, 0.9), contorno=False, brillo=False, lw=0.05); _pieza(c, cab, b, (-0.9, 0.35, 0.9, 1.0), contorno=False, brillo=False, lw=0.05)
    for dx in ((0, 0.98) if doble else (0,)): c.save(); c.translate(ox + dx - 0.12, 0.55); c.rotate(-0.4); c.scale(0.12, 0.05); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    _ob_fin(c, a); F.g.set_source(rgrad(x, y, 0, tam * 0.9, [(0, (*b, (0.30 + 0.3 * p) * brillo * a * min(1, k))), (1, (*b, 0))])); F.g.arc(x, y, tam * 0.9, 0, 6.3); F.g.fill()
def portatil(F, x, y, tam=560, col="violeta", t=0.0, k=1.0, a=1.0, texto1="GAME", texto2="OVER", encendida=1.0, col_pantalla="B6E86A"):
    """consola portátil inventada, apaisada y con asas; tam = ancho. Devuelve la pantalla (x0, y0, w, h)"""
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); luz, osc, li = _ob_tonos(b); s = tam / 2; _ob_sombra(F.c, x, y, s * k, s * 0.1 * k, a); c = _ob_inicio(F, x, y, s, k, a)
    for sd in (-1, 1): _pieza(c, lambda q: rrect(q, sd * 0.78 - 0.26, -1.36, 0.52, 1.34, 0.24), _mezcla(b, osc, 0.28), (sd * 0.78 - 0.26, -1.36, sd * 0.78 + 0.26, -0.02), lw=0.035, brillo=False)
    _pieza(c, lambda q: rrect(q, -0.74, -1.46, 1.48, 1.4, 0.12), b, (-0.74, -1.46, 0.74, -0.06), lw=0.035); _pieza(c, lambda q: rrect(q, -0.64, -1.35, 1.28, 1.04, 0.07), hx("23233C")[:3], (-0.64, -1.35, 0.64, -0.31), lw=0.025, brillo=False)
    ph = hx(col_pantalla)[:3]; pa = _mezcla(hx("1B2A22")[:3], ph, encendida); rrect(c, -0.55, -1.26, 1.1, 0.86, 0.03); c.set_source(lgrad(-0.5, -1.26, 0.5, -0.4, [(0, (*_mezcla(pa, (1, 1, 1), 0.28), 1)), (1, (*_mezcla(pa, (0, 0.15, 0.05), 0.25), 1))])); c.fill()
    c.move_to(-0.5, -1.22); c.line_to(-0.2, -1.22); c.line_to(-0.46, -0.6); c.line_to(-0.5, -0.6); c.close_path(); c.set_source_rgba(1, 1, 1, 0.16); c.fill()
    cr = hx("2A2F4C")[:3]
    for (w_, h_) in ((0.26, 0.09), (0.09, 0.26)): rrect(c, -0.85 - w_ / 2, -0.78 - h_ / 2, w_, h_, 0.02); c.set_source_rgba(*cr, 1); c.fill()
    for dx, dy, cc in ((0.86, -0.9, "rosa"), (0.86, -0.64, "turquesa")): _pieza(c, _elipse(dx, dy, 0.085, 0.085), _ob_col(cc), (dx - 0.09, dy - 0.09, dx + 0.09, dy + 0.09), lw=0.02, brillo=False)
    for i in range(4): rrect(c, -0.3 + i * 0.17, -0.22, 0.1, 0.05, 0.02); c.set_source_rgba(*li, 0.7); c.fill()
    _ob_fin(c, a)
    if k > 0.9 and encendida > 0.4:
        ti = _mezcla(ph, (0.03, 0.12, 0.08), 0.86)
        for tx, yy in ((texto1, -0.98 if texto2 else -0.83), (texto2, -0.66)):
            if tx: font(F.c, 100); w_ = F.c.text_extents(tx).x_advance; texto(F.c, tx, x, y + yy * s, min(0.36 * s, 100 * 0.98 * s / max(1, w_)), (*ti, a))
    return x - 0.55 * s, y - 1.26 * s, 1.1 * s, 0.86 * s
def partitura(F, x, y, w=860, n=19, p=1.0, t=0.0, k=1.0, a=1.0, firma=0.0, col="papel"):
    """hoja con pentagrama: p 0→1 va escribiendo n notas; firma 0→1 = garabato al final. Melodía inventada (no es ninguna canción)"""
    if k <= 0.01 or a <= 0.01: return
    h = w * 0.58; c = _ob_inicio(F, x, y, 1.0, k, a); pap = hx("FFF6DF")[:3]; tin = hx("2A1E4A")[:3]; c.rotate(0.012 * math.sin(t * 1.4))
    _pieza(c, lambda q: rrect(q, -w / 2, -h / 2, w, h, 18), pap, (-w / 2, -h / 2, w / 2, h * 1.4), lw=9, brillo=False); fil = (-0.22, 0.14); mitad = math.ceil(n / 2); hechas = p * n
    for yy in fil:
        for j in range(5): c.rectangle(-w * 0.45, h * yy + (j - 2) * h * 0.055, w * 0.9, (8 if RETRO["on"] else max(3.0, w * 0.004))); c.set_source_rgba(*tin, 0.55); c.fill()
    for i in range(n):
        if i >= hechas: break
        f, q = divmod(i, mitad); nx = -w * 0.40 + q * w * 0.8 / max(1, mitad - 1); ny = h * fil[f] + h * 0.0275 * ((0, 2, -1, 3, 1, -3, 0, 2, -2, 1)[(i * 3 + f) % 10]); e = back(min(1, hechas - i)); col_ = hx(("FF4D7A", "7A4BFF", "129FC4", "F08A24")[i % 4])[:3]
        c.save(); c.translate(nx, ny); c.scale(e, e); c.rectangle(w * 0.0125, -h * 0.17, w * 0.0065, h * 0.17); c.set_source_rgba(*tin, 1); c.fill(); c.rotate(-0.35); c.scale(w * 0.021, w * 0.0155); c.arc(0, 0, 1, 0, 6.3); c.set_source_rgba(*col_, 1); c.fill_preserve(); c.identity_matrix(); c.set_source_rgba(*tin, 1); c.set_line_width(4); c.stroke(); c.restore()
    if firma > 0.01:
        pts = [(w * (0.10 + 0.30 * u_), h * 0.39 + h * 0.055 * math.sin(u_ * 23) * (1 - 0.5 * u_) - h * 0.03 * math.sin(u_ * 7)) for u_ in [i / 60 for i in range(int(60 * firma) + 1)]]
        [c.line_to(*q) for q in pts]; c.set_source_rgba(*hx("E0264E")[:3], 1); c.set_line_width(w * 0.0105); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    _ob_fin(c, a)
def cronometro(F, x, y, r=240, seg=0.0, t=0.0, k=1.0, a=1.0, col="rojo", total=150, numeros=True):
    """reloj de mano: la aguja y el arco avanzan hasta 'total' segundos; en el centro, m:ss"""
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); luz, osc, li = _ob_tonos(b); c = _ob_inicio(F, x, y, r, k, a); pl = hx("B8C4E0")[:3]
    _pieza(c, lambda q: rrect(q, -0.13, -1.34, 0.26, 0.32, 0.05), pl, (-0.13, -1.34, 0.13, -1.02), lw=0.035, brillo=False); _pieza(c, lambda q: rrect(q, -0.24, -1.5, 0.48, 0.2, 0.08), b, (-0.24, -1.5, 0.24, -1.3), lw=0.035, brillo=False)
    c.save(); c.rotate(0.75); _pieza(c, lambda q: rrect(q, -0.09, -1.24, 0.18, 0.22, 0.04), pl, (-0.09, -1.24, 0.09, -1.02), lw=0.03, brillo=False); c.restore()
    _pieza(c, _elipse(0, 0, 1.06, 1.06), b, (-1.06, -1.06, 1.06, 1.06), lw=0.035); _pieza(c, _elipse(0, 0, 0.86, 0.86), hx("FDF8EC")[:3], (-0.86, -0.86, 0.86, 1.6), lw=0.03, brillo=False); u = max(0.0, min(1.0, seg / total))
    c.move_to(0, 0); c.arc(0, 0, 0.80, -math.pi / 2, -math.pi / 2 + 2 * math.pi * u + 1e-4); c.close_path(); c.set_source_rgba(*_mezcla(b, (1, 1, 1), 0.25), 0.55); c.fill()
    for i in range(12): c.save(); c.rotate(i * math.pi / 6); c.rectangle(-0.02, -0.8, 0.04, 0.15 if i % 3 == 0 else 0.09); c.set_source_rgba(*hx("2A1E4A")[:3], 1); c.fill(); c.restore()
    c.save(); c.rotate(2 * math.pi * u); c.move_to(-0.045, 0.14); c.line_to(0, -0.72); c.line_to(0.045, 0.14); c.close_path(); c.set_source_rgba(*hx("2A1E4A")[:3], 1); c.fill(); c.restore(); c.arc(0, 0, 0.085, 0, 6.3); c.set_source_rgba(*b, 1); c.fill(); _ob_fin(c, a)
    if numeros and k > 0.9: rrect(F.c, x - r * 0.46, y + r * 0.2, r * 0.92, r * 0.42, r * 0.1); F.c.set_source_rgba(*hx("2A1E4A")[:3], a); F.c.fill(); texto(F.c, f"{int(seg) // 60}:{int(seg) % 60:02d}", x, y + r * 0.41, r * 0.36, (1, 0.9, 0.35, a))
def gorro_navidad(F, x, y, tam=620, t=0.0, k=1.0, a=1.0, nieve=True, sacude=0.0, col="rojo"):
    """gorro de Navidad con borde de peluche y bola que bota; tam = ancho"""
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(hx("E3263C") if col == "rojo" else col); s = tam / 2; bo = 0.09 * math.sin(t * 3.4); _ob_sombra(F.c, x, y, s * 0.95 * k, s * 0.1 * k, a)
    if nieve:
        for i in range(26): z = _ez(i % 7, i * 3); yy = (z * 1500 + t * (120 + 110 * _ez(2, i))) % 1500 + 250; xx = _ez(4, i * 2) * 1080 + 26 * math.sin(t * 1.4 + i); r_ = 5 + 9 * _ez(5, i); F.c.arc(xx, yy, r_, 0, 6.3); F.c.set_source_rgba(1, 1, 1, 0.85 * a); F.c.fill()
    c = _ob_inicio(F, x, y, s, k, a); c.rotate(0.05 * math.sin(t * 22) * sacude)
    def cono(q): q.move_to(-0.74, -0.3); q.curve_to(-0.66, -1.05, -0.2, -1.55, 0.24, -1.5); q.curve_to(0.62, -1.46, 0.92, -1.2 + bo, 1.02, -0.86 + bo); q.curve_to(0.78, -1.04 + bo * 0.6, 0.62, -1.0, 0.56, -0.92); q.curve_to(0.66, -0.7, 0.72, -0.5, 0.74, -0.3); q.close_path()
    _pieza(c, cono, b, (-0.75, -1.5, 1.0, -0.2), lw=0.035); c.save(); c.new_path(); cono(c); c.clip(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for pts in (((0.56, -0.92), (0.4, -1.05), (0.2, -1.1), (0.02, -1.02)), ((0.5, -0.42), (0.46, -0.7), (0.36, -0.8), (0.24, -0.84)), ((-0.5, -0.36), (-0.46, -0.66), (-0.36, -0.86), (-0.24, -0.98))): c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); c.set_source_rgba(*_ob_tonos(b)[1], 0.75); c.set_line_width(0.05); c.stroke()
    c.restore(); bl, li2 = hx("FBF7F2")[:3], hx("6B5F86")[:3]
    def mota(puntos):
        for (px, py, r_) in puntos: c.arc(px, py, r_, 0, 6.3); c.set_source_rgba(*li2, 1); c.set_line_width(0.075); c.stroke()
        for (px, py, r_) in puntos: c.arc(px, py, r_, 0, 6.3); c.set_source(rgrad(px - r_ * 0.4, py - r_ * 0.5, 0.01, r_ * 1.35, [(0, (1, 1, 1, 1)), (0.6, (*bl, 1)), (1, (*hx("C9C2DC")[:3], 1))])); c.fill()
    mota([(-0.82 + i * 0.182, -0.16 - 0.035 * math.sin(i * math.pi / 9) + 0.012 * (i % 2), 0.175) for i in range(10)]); mota([(1.05 + 0.1 * math.cos(q), -0.78 + bo * 1.5 + 0.1 * math.sin(q), 0.14) for q in [j * 1.2566 for j in range(5)]] + [(1.05, -0.78 + bo * 1.5, 0.17)]); _ob_fin(c, a)
def cubeta(F, x, y, tam=320, col="rojo", t=0.0, k=1.0, a=1.0, vuelca=0.0, voltea=False, chorro=420):
    """cubeta de pintura; vuelca 0→1 la inclina y cae un chorro de pintura de 'chorro' px"""
    if k <= 0.01 or a <= 0.01: return
    p = _ob_col(hx("F7F7FB") if col == "blanco" else hx("E3263C") if col == "rojo" else col); s = tam / 2; sg = -1 if voltea else 1; v = eio(vuelca); c0 = F.c
    if v < 0.2: _ob_sombra(c0, x, y, s * 0.8 * k, s * 0.1 * k, a * (1 - v * 4 if v < 0.25 else 0))
    if v > 0.45:
        e = ease((v - 0.45) / 0.55); bx, by = x + sg * s * 0.98, y - s * 1.02; L = chorro * e; w_ = s * 0.34; pico = [0.0, 0.5, 0.15, 0.7, 0.3]; li = _ob_tonos(p)[2]
        def ch(q):
            q.move_to(bx - w_, by - s * 0.1); q.curve_to(bx - w_ * 0.4, by - s * 0.3, bx + w_, by - s * 0.2, bx + w_, by + s * 0.2); q.line_to(bx + w_ * 0.92, by + L * 0.8)
            for j in range(5): xa = bx + w_ * (0.92 - 0.37 * j); yb_ = by + L * (0.78 + 0.22 * abs(math.sin(j * 2.1 + t * 1.5)) * (0.6 + pico[j])); q.curve_to(xa, yb_ + 24, xa - w_ * 0.36, yb_ + 24, xa - w_ * 0.37, by + L * 0.7)
            q.close_path()
        _pieza(c0, ch, p, (bx - w_, by, bx + w_, by + max(40, L)), lw=7, brillo=False)
    c = _ob_inicio(F, x, y - s * 0.7, s, k, a); c.scale(sg, 1); c.rotate(1.9 * v); c.translate(0, 0.7); m = hx("AEB8D4")[:3]
    c.new_path(); c.arc(0, -1.25, 0.72, math.pi * 1.04, math.pi * 1.96); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*_ob_tonos(m)[2], 1); c.set_line_width(0.13); c.stroke(); c.arc(0, -1.25, 0.72, math.pi * 1.04, math.pi * 1.96); c.set_source_rgba(*_mezcla(m, (1, 1, 1), 0.4), 1); c.set_line_width(0.055); c.stroke()
    _pieza(c, lambda q: (q.move_to(-0.76, -1.3), q.line_to(-0.58, -0.06), q.curve_to(-0.3, 0.04, 0.3, 0.04, 0.58, -0.06), q.line_to(0.76, -1.3), q.close_path()), m, (-0.76, -1.3, 0.76, 0.02), lw=0.045, brillo=False); c.move_to(-0.7, -0.98); c.line_to(0.7, -0.98); c.line_to(0.63, -0.44); c.line_to(-0.63, -0.44); c.close_path(); c.set_source_rgba(*p, 1); c.fill()
    _pieza(c, _elipse(0, -1.3, 0.76, 0.17), _mezcla(m, (1, 1, 1), 0.2), (-0.76, -1.47, 0.76, -1.13), lw=0.04, brillo=False); _elipse(0, -1.28, 0.64, 0.115)(c); c.set_source_rgba(*_mezcla(p, _ob_tonos(p)[0], 0.25), 1); c.fill()
    for j, (dx, L_) in enumerate(((-0.42, 0.3), (-0.2, 0.46), (0.34, 0.36))): rrect(c, dx - 0.075, -1.2, 0.15, L_, 0.07); c.set_source_rgba(*p, 1); c.fill()
    _ob_fin(c, a)
def vinilo(F, x, y, r=300, col="rojo", t=0.0, k=1.0, a=1.0, gira=1.0, funda=False, texto1=None):
    """disco de vinilo genérico que gira; funda=True lo asoma de una funda lisa"""
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); c = _ob_inicio(F, x, y, r, k, a)
    if funda: _pieza(c, lambda q: rrect(q, -1.75, -1.08, 2.0, 2.16, 0.05), _mezcla(b, (0.1, 0.05, 0.25), 0.45), (-1.75, -1.08, 0.25, 1.08), lw=0.03); _estrella_camino(c, -0.95, 0, 0.5); c.set_source_rgba(1, 1, 1, 0.22); c.fill()
    _pieza(c, _elipse(0, 0, 1, 1), hx("2B2A3E")[:3], (-1, -1, 1, 1), lw=0.03, brillo=False)
    for q in (0.92, 0.84, 0.76, 0.68, 0.6, 0.52): c.new_path(); c.arc(0, 0, q, 0, 6.3); c.set_source_rgba(0.02, 0.01, 0.06, 0.55); c.set_line_width(0.018); c.stroke()
    for q in (0.0, math.pi):                                 # reflejos en abanico (fijos: la luz no gira)
        for d, al in ((0.30, 0.10), (0.18, 0.16), (0.08, 0.26)): c.move_to(0, 0); c.arc(0, 0, 0.97, q - 0.8 - d, q - 0.8 + d); c.close_path(); c.set_source_rgba(0.8, 0.85, 1, al); c.fill()
    c.save(); c.rotate(t * 3.4 * gira); _pieza(c, _elipse(0, 0, 0.38, 0.38), b, (-0.38, -0.38, 0.38, 0.38), lw=0.02, brillo=False)
    for j in range(3): c.rotate(2.094); rrect(c, -0.12, -0.28, 0.24, 0.05, 0.02); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    _estrella_camino(c, 0, 0.0, 0.0001); c.new_path(); c.restore(); c.arc(0, 0, 0.055, 0, 6.3); c.set_source_rgba(0.02, 0.01, 0.06, 1); c.fill(); _ob_fin(c, a)
def bota_moto(F, x, y, tam=420, col="negro", t=0.0, k=1.0, a=1.0, correas=1.0, voltea=False):
    """bota de motociclista genérica: caña alta, tres correas con hebilla, suela gruesa; correas 0→1 las va cerrando"""
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(hx("3A3850") if col == "negro" else col); luz, osc, li = _ob_tonos(b); s = tam / 2; _ob_sombra(F.c, x + s * 0.15, y, s * 0.95 * k, s * 0.12 * k, a); c = _ob_inicio(F, x, y, s, k, a); c.scale(-1 if voltea else 1, 1)
    def cu(q): q.move_to(-0.6, -2.02); q.curve_to(-0.3, -1.94, 0.0, -1.94, 0.26, -2.0); q.curve_to(0.22, -1.5, 0.2, -1.1, 0.3, -0.86); q.curve_to(0.55, -0.76, 0.96, -0.66, 1.02, -0.36); q.curve_to(1.04, -0.22, 0.98, -0.16, 0.9, -0.16); q.line_to(-0.6, -0.16); q.curve_to(-0.7, -0.4, -0.5, -0.8, -0.54, -1.1); q.close_path()
    _pieza(c, cu, b, (-0.7, -2.0, 1.03, -0.1), lw=0.045); pl, oro = hx("D5DCF0")[:3], hx("FFC23A")[:3]
    for j, yy in enumerate((-1.62, -1.2, -0.74)):
        u = ease(correas * 3 - j)
        if u <= 0.02: continue
        x0, x1 = (-0.56, 0.22) if j < 2 else (-0.5, 0.5); c.save(); c.new_path(); cu(c); c.clip(); d = 0.0 if j < 2 else 0.1
        for w_, cc in ((0.23, li), (0.15, _mezcla(b, (1, 1, 1), 0.3))): c.move_to(x0 - 0.1, yy - d); c.line_to(lerp(x0, x1, u) + 0.2 * u, yy + 0.05 + d); c.set_source_rgba(*cc, 1); c.set_line_width(w_); c.stroke()
        c.restore(); hx0 = lerp(x0, x1, 0.55); _pieza(c, lambda q: rrect(q, hx0 - 0.13, yy - 0.11, 0.26, 0.27, 0.04), pl, (hx0 - 0.13, yy - 0.11, hx0 + 0.13, yy + 0.16), lw=0.03, brillo=False); rrect(c, hx0 - 0.065, yy - 0.045, 0.13, 0.14, 0.02); c.set_source_rgba(*li, 1); c.fill()
    _pieza(c, lambda q: (q.move_to(-0.66, -0.2), q.line_to(1.06, -0.2), q.line_to(1.06, -0.06), q.line_to(0.02, -0.06), q.line_to(-0.04, 0.02), q.line_to(-0.66, 0.02), q.close_path()), hx("8A5A3A")[:3], (-0.66, -0.2, 1.06, 0.02), lw=0.04, brillo=False); _ob_fin(c, a)

# 8) MODO POLÍGONOS para juegos de Nintendo 64 / PlayStation / Saturn (1995-2001): una línea en el guion, motor.POLIGONOS["on"] = True
#    · personas, animales, criaturas y objetos del motor salen armados con pocas caras planas, cada una de un solo tono según la luz
#      (arriba-izquierda), sin contorno negro; las curvas de lo que dibuje el guion también se vuelven aristas
#    · escenario() cambia a montañas, árboles y piedras de pocas caras, suelo de cuadros grandes borrosos y niebla hacia el horizonte
#    · la imagen baja a 1/3 de resolución y se agranda suave (textura borrosa) con tramado leve, a 20 dibujos por segundo
#    · textos, letreros, subtítulos, Glitch y la mascota siguen nítidos
POLIGONOS = {"on": False, "fps": 20, "baja": 3, "caras": 1.0, "niebla": 1.0}
_PLG = [False]
def _facetas(c, traza, base, tono=0.0):
    """rellena la figura como un modelo de pocas caras: anillo de caras según hacia dónde miran + una cara central en abanico"""
    tl = c.get_tolerance(); c.new_path(); traza(c); x0, y0, x1, y1 = c.path_extents(); sx = c.user_to_device_distance(x1 - x0, 0); sy = c.user_to_device_distance(0, y1 - y0)
    d = max(math.hypot(*sx), math.hypot(*sy)); c.set_tolerance(max(0.6, 0.026 * d / max(0.2, POLIGONOS["caras"])))
    c.new_path(); traza(c); subs, cur = [], []
    for tipo, p in c.copy_path_flat():
        if tipo == cairo.PATH_MOVE_TO:
            if len(cur) > 2: subs.append(cur)
            cur = [p]
        elif tipo == cairo.PATH_LINE_TO: cur.append(p)
    if len(cur) > 2: subs.append(cur)
    c.set_tolerance(tl); c.new_path(); base = tuple(base[:3]); luz = _mezcla(base, (1, 1, 0.96), 0.55); osc = _mezcla(tuple(v * 0.42 for v in base), (0.12, 0.08, 0.3), 0.25); m = c.get_matrix()
    tam_ = max(x1 - x0, y1 - y0, 1e-6); fx, fy = (1 if m.xx >= 0 else -1), (1 if m.yy >= 0 else -1)
    suave = 0.4 if any(max(abs(base[j] - v[j]) for j in range(3)) < 0.02 for v in PIEL.values()) else 0.55 if min(base) > 0.78 else 1.0   # piel y papel: sombras leves
    if suave == 0.4 and _BLOQUES[0]: suave = 0.14                  # sin "barba" en la cara (19 dic)
    def tinte(I):
        I = I * suave if I < 0 else I
        return _mezcla(base, luz, min(1, I)) if I >= 0 else _mezcla(base, osc, min(1, -I))
    for pts in subs:
        q = [pts[0]]
        for p in pts[1:]:
            if math.hypot(p[0] - q[-1][0], p[1] - q[-1][1]) > tam_ * 0.035: q.append(p)
        if len(q) > 3 and math.hypot(q[0][0] - q[-1][0], q[0][1] - q[-1][1]) < tam_ * 0.035: q.pop()
        n = len(q)
        if n < 3: continue
        ar = sum(q[i][0] * q[(i + 1) % n][1] - q[(i + 1) % n][0] * q[i][1] for i in range(n)); sg = 1 if ar >= 0 else -1
        gx, gy = sum(p[0] for p in q) / n - 0.05 * tam_ * fx, sum(p[1] for p in q) / n - 0.06 * tam_ * fy
        c.new_path(); [c.line_to(*p) for p in q]; c.close_path(); c.set_source_rgba(*base, 1); c.fill_preserve(); c.save(); c.clip()
        den = [(gx + (p[0] - gx) * 0.52, gy + (p[1] - gy) * 0.52) for p in q]; w_ = tam_ * 0.006; c.set_line_join(cairo.LINE_JOIN_ROUND)
        def cara(tri, I):
            c.new_path(); [c.line_to(*p) for p in tri]; c.close_path(); col = tinte(I + tono); c.set_source_rgba(*col, 1); c.set_line_width(w_); c.fill_preserve(); c.stroke()
        for i in range(n):
            a_, b_ = q[i], q[(i + 1) % n]; e, f = den[i], den[(i + 1) % n]; nx, ny = (b_[1] - a_[1]) * sg * fx, -(b_[0] - a_[0]) * sg * fy; L = math.hypot(nx, ny) or 1; I = (-0.55 * nx - 0.83 * ny) / L
            cara((a_, b_, f), I * 0.72 - 0.06); cara((a_, f, e), I * 0.58 + 0.04); cara((e, f, (gx, gy)), I * 0.26 + 0.14)
        c.restore(); c.new_path()
def _tubo_poligonos(c, camino, w, base):
    """brazo, pierna o cola de pocas caras: dos tiras planas (luz y sombra) con quiebres"""
    tl = c.get_tolerance(); base = tuple(base[:3]); d = math.hypot(*c.user_to_device_distance(w, 0)); c.set_tolerance(max(0.8, d * 0.16)); c.set_line_join(cairo.LINE_JOIN_BEVEL); c.set_line_cap(cairo.LINE_CAP_SQUARE)
    for dx, g_, col in ((0, 1.0, _mezcla(base, tuple(v * 0.42 for v in base), 0.55)), (-0.10, 0.78, base), (-0.24, 0.34, _mezcla(base, (1, 1, 0.96), 0.4))):
        c.save(); c.translate(w * dx, w * dx); c.new_path(); camino(c); c.set_source_rgba(*col, 1); c.set_line_width(w * g_); c.stroke(); c.restore()
    c.set_tolerance(tl); c.set_line_join(cairo.LINE_JOIN_ROUND)
def _escena_poligonos(F, e, t):
    fps = POLIGONOS["fps"]; tq = max(math.floor(t * fps + 1e-6) / fps, e["ini"]); _AHORA[1] = tq
    ov = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); _NITIDO[0] = (F.c, cairo.Context(ov)); z, dx = _cam_auto(e, tq); cx, cy = CAMARA["centro"]; t0 = F.c.get_tolerance(); F.c.set_tolerance(5.0); _PLG[0] = True
    F.save(); [(c.translate(cx + dx, cy), c.scale(z, z), c.translate(-cx, -cy)) for c in F.both()]
    try: _llama_escena(F, e, tq)
    finally: _NITIDO[0] = None; _PLG[0] = False; F.restore(); F.c.set_tolerance(t0)
    F.surf.flush(); arr = np.ndarray((H, W, 4), np.uint8, F.surf.get_data()); b = int(POLIGONOS["baja"]); h, w = H // b, W // b
    ch = arr.reshape(h, b, w, b, 4).astype(np.float32).mean((1, 3)); by = np.tile(_BAYER4, (h // 4 + 1, w // 4 + 1))[:h, :w][:, :, None]
    ch[:, :, :3] = np.round((ch[:, :, :3] + by * 9) / 7.0) * 7.0                  # ~5 bits por color con tramado, como aquellas consolas
    arr[:] = np.asarray(Image.fromarray(np.clip(ch, 0, 255).astype(np.uint8), "RGBA").resize((W, H), Image.BICUBIC)); F.surf.mark_dirty()
    F.c.save(); F.c.identity_matrix(); F.c.set_source_surface(ov, 0, 0); F.c.paint(); F.c.restore()
def _tri(c, p, col): c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); c.set_source_rgba(*col, 1); c.fill_preserve(); c.set_line_width(1.5); c.stroke()
def _escenario_poligonos(F, t, tipo, x, piso):
    ci, ca, lz, le, me, ce, su, bo = [hx(v)[:3] for v in _ESC_PAL[tipo]]; c = F.c; nb = _mezcla(ca, lz, 0.30); X0, X1 = -420, W + 420; fog = POLIGONOS["niebla"]
    ci, su, bo = _mezcla(ci, ca, 0.18), _mezcla(su, bo, 0.22), _mezcla(bo, su, 0.1)
    c.set_source(lgrad(0, 150, 0, piso, [(0, (*ci, 1)), (0.55, (*_mezcla(ci, ca, 0.6), 1)), (1, (*nb, 1))])); c.rectangle(X0, -900, X1 - X0, H + 1800); c.fill()
    interior = tipo in ("cueva", "oficina", "circuito", "castillo", "arcade", "autopista")
    def capa(paso, alto, vel, col, nieb, sem, picos=1.0):    # montañas (o edificios) de tres caras
        d = x * vel; n0 = int(math.floor((d + X0) / paso)) - 1; lu, so = _mezcla(_mezcla(col, lz, 0.30), nb, nieb * fog), _mezcla(_mezcla(col, (0.03, 0.02, 0.1), 0.35), nb, nieb * fog); me_ = _mezcla(col, nb, nieb * fog)
        for n in range(n0, n0 + int((X1 - X0) / paso) + 4):
            q = n * paso - d; h = alto * (0.6 + 0.4 * _ez(sem, n)); w_ = paso * (0.72 + 0.25 * _ez(sem + 1, n)); px = q + (0.5 - _ez(sem + 2, n)) * paso * 0.3
            if tipo in ("ciudad", "oficina", "circuito", "castillo", "arcade", "autopista", "playa", "mar"):
                w_ *= 0.55; hh = h * 1.25; lat = w_ * 0.42; _tri(c, ((q - w_ / 2, piso), (q - w_ / 2, piso - hh), (q + w_ / 2, piso - hh), (q + w_ / 2, piso)), me_); _tri(c, ((q + w_ / 2, piso), (q + w_ / 2, piso - hh), (q + w_ / 2 + lat, piso - hh - lat * 0.45), (q + w_ / 2 + lat, piso)), so); _tri(c, ((q - w_ / 2, piso - hh), (q - w_ / 2 + lat, piso - hh - lat * 0.45), (q + w_ / 2 + lat, piso - hh - lat * 0.45), (q + w_ / 2, piso - hh)), lu)
                for f in range(int(hh // 74)):
                    for g_ in range(3):
                        if _ez(f, n * 3 + g_) > 0.42: c.rectangle(q - w_ * 0.36 + g_ * w_ * 0.27, piso - hh + 34 + f * 74, w_ * 0.17, 38); c.set_source_rgba(*_mezcla(lz, nb, 0.25 * nieb), 1); c.fill()
            else:
                k1 = (px - w_ * 0.12, piso - h * 0.46); _tri(c, ((q - w_, piso), (px, piso - h), k1), lu); _tri(c, ((q - w_, piso), k1, (q + w_ * 0.1, piso)), me_); _tri(c, ((px, piso - h), (q + w_, piso), (q + w_ * 0.1, piso), k1), so)
                if tipo == "cueva": yt = 250 + 0 * h; _tri(c, ((q - w_ * 0.5, -200), (px, yt + h * 0.9), (px - w_ * 0.1, -200)), lu); _tri(c, ((px - w_ * 0.1, -200), (px, yt + h * 0.9), (q + w_ * 0.5, -200)), so)
    capa(330, 560, 0.10, le, 0.62, 0); capa(250, 330, 0.28, me, 0.30, 3)
    # suelo: cuadros grandes en perspectiva, textura borrosa y niebla al fondo
    filas = [0, 14, 34, 62, 102, 158, 238, 350, 520, 780, 1200]; av = x * 1.0 / 260.0
    for i in range(len(filas) - 1):
        ya, yb = piso + filas[i], piso + filas[i + 1]; za, zb = 0.26 + filas[i] / 330.0, 0.26 + filas[i + 1] / 330.0; nf = max(0.0, 1 - i / 5.0) * 0.75 * fog
        for j in range(-9, 11):
            f0, f1 = j - (av % 2), j + 1 - (av % 2); p = ((540 + f0 * 250 * za, ya), (540 + f1 * 250 * za, ya), (540 + f1 * 250 * zb, yb), (540 + f0 * 250 * zb, yb))
            if max(q[0] for q in p) < X0 or min(q[0] for q in p) > X1: continue
            osc_ = min(0.55, i * 0.06); col = _mezcla(_mezcla(su, bo, 0.42) if (i + j) % 2 else su, (0.02, 0.02, 0.08), osc_); _tri(c, p[:3], _mezcla(col, nb, nf)); _tri(c, (p[0], p[2], p[3]), _mezcla(_mezcla(col, (0, 0, 0.05), 0.10), nb, nf))
    if not interior and tipo != "ciudad":                    # pinos de pirámides y piedras
        for sem, paso, vel, es, nf in ((5, 300, 0.55, 0.8, 0.35), (2, 560, 0.9, 1.35, 0.0)):
            d = x * vel; n0 = int(math.floor((d + X0) / paso))
            for n in range(n0, n0 + int((X1 - X0) / paso) + 2):
                q = n * paso - d + paso * 0.5 * _ez(sem, n); b = piso + 14 + 26 * es; h = (230 + 120 * _ez(sem + 1, n)) * es; v_ = _mezcla(bo, ce, 0.45 if tipo == "bosque" else 0.75); lu, so = _mezcla(_mezcla(v_, lz, 0.25), nb, nf * fog), _mezcla(_mezcla(v_, (0.02, 0.02, 0.1), 0.5), nb, nf * fog)
                if 250 < q < 830 and es > 1: continue        # deja libre el centro para el protagonista
                if tipo in ("desierto", "tormenta", "espacio", "submarino", "playa", "mar"): r_ = h * 0.34; _tri(c, ((q - r_, b), (q - r_ * 0.5, b - r_ * 0.9), (q + r_ * 0.2, b)), lu); _tri(c, ((q - r_ * 0.5, b - r_ * 0.9), (q + r_ * 0.5, b - r_ * 0.75), (q + r_ * 0.2, b)), _mezcla(lu, so, 0.5)); _tri(c, ((q + r_ * 0.5, b - r_ * 0.75), (q + r_, b), (q + r_ * 0.2, b)), so); continue
                _tri(c, ((q - 12 * es, b), (q - 12 * es, b - h * 0.3), (q + 14 * es, b - h * 0.3), (q + 14 * es, b)), _mezcla(hx("5A3A2A")[:3], nb, nf * fog))
                for z in range(3): yb = b - h * (0.2 + 0.24 * z); w_ = h * (0.30 - 0.07 * z); ap = yb - h * 0.40; _tri(c, ((q - w_, yb), (q, ap), (q - w_ * 0.1, yb + h * 0.05)), lu); _tri(c, ((q - w_ * 0.1, yb + h * 0.05), (q, ap), (q + w_, yb)), so)
    c.set_source(lgrad(0, piso - 230, 0, piso + 130, [(0, (*nb, 0)), (0.55, (*nb, 0.5 * fog)), (1, (*nb, 0))])); c.rectangle(X0, piso - 230, X1 - X0, 360); c.fill()

# "pop" automático: todas las figuras y objetos del motor avisan cuando entran (mientras k sube)
for _n in ("persona criatura animal cartucho consola moneda cofre trofeo reloj_arena templo pin bota arbol roca carpeta casilla flecha barra planta_dientes pinchos dentro "
           "control nota portatil partitura cronometro gorro_navidad cubeta vinilo bota_moto").split(): globals()[_n] = _con_pop(globals()[_n])
_camara0 = camara
@contextmanager
def camara(F, lt, desde=2.4, hasta=1.0, centro=(540, 900), t0=0.0, dur=1.3):
    if t0 <= lt < t0 + 0.12: _momento("camara")
    with _camara0(F, lt, desde, hasta, centro, t0, dur) as z: yield z

# =====================================================================================================================
# ---------- 17 dic 2026 (director de arte): AIRE (los dibujos ya no quedan tapados por los subtítulos), de_cabeza(), animales ----------
# ---------- que caminan, 6 animales, persona zombi y programador, etiqueta(), chat(), escritorio(), 4 escenarios nuevos ----------
# =====================================================================================================================

# 1) DE CABEZA y PATAS QUE SE MUEVEN
#       with de_cabeza(F, lt, x, y_suelo, alto, t0=0.6, dur=0.5):        # da la vuelta en el aire y cae parado de cabeza
#           animal(F, x, y_suelo, "cerdo", tam=700, t=t, camina=1)       # alto = alto de la figura en px (animales de frente: ≈ tam)
#       lt=None → ya está de cabeza desde el cuadro 0. Patalea solo (cerdo, oveja, vaca, lobo, conejo, gallina, araña, persona).
#    animal(..., camina=1): mueve las patas y se mece; úsalo con escenario(x=300*lt).
_SIN_SOMBRA = [False]
_PATAS = [0.0, 0.0]                                      # (cuánto, tiempo) del movimiento de patas
@contextmanager
def _pata(c, px, py, i, fuerza=1.0):
    """gira lo que se dibuje adentro alrededor de la cadera (px, py): patas que caminan o patalean"""
    c.save()
    if _PATAS[0]: c.translate(px, py); c.rotate(0.34 * fuerza * _PATAS[0] * math.sin(_PATAS[1] * 10 + i * math.pi)); c.translate(-px, -py)
    try: yield
    finally: c.restore()
@contextmanager
def de_cabeza(F, lt, x, y, alto, t0=0.0, dur=0.5, patalea=1.0):
    u = 1.0 if lt is None else max(0.0, min(1.0, (lt - t0) / max(1e-3, dur))); tt = _AHORA[1]
    q = 1e9 if lt is None else lt - t0 - dur; e = eio(u); salto = alto * 0.42 * math.sin(math.pi * u) if 0 < u < 1 else 0.0
    ap = 0.16 * math.exp(-7 * q) * math.cos(19 * q) if 0 <= q < 1.2 else 0.0             # se aplasta al caer
    an = math.pi * e + (0.05 * math.sin(tt * 5.0) if u >= 1 else 0.0)
    if not _SPRITE[0]: _ob_sombra(F.c, x, y, alto * 0.36 * (1 - 0.4 * salto / max(1, alto * 0.42)), alto * 0.05, 1.0)
    F.save()
    for c in F.both():
        if RETRO["on"]:                                  # los sprites no giran: se voltean de golpe a media vuelta
            c.translate(0, -salto)
            if e >= 0.5: c.translate(x, y - alto / 2); c.scale(1, -1); c.translate(-x, -(y - alto / 2))
        else:
            c.translate(x, y); c.scale(1 + ap, 1 - ap); c.translate(0, -alto / 2 * (1 if u < 1 else 1) - salto); c.rotate(an); c.translate(-x, -(y - alto / 2))
    s0, p0 = _SIN_SOMBRA[0], list(_PATAS); _SIN_SOMBRA[0] = True
    if u > 0.2: _PATAS[0], _PATAS[1] = patalea, tt
    try: yield
    finally: _SIN_SOMBRA[0] = s0; _PATAS[:] = p0; F.restore()

# 2) ANIMALES NUEVOS en animal(): "vaca" "gallina" "lobo" "arana" "calamar" "conejo" (el animal real, en sus colores)
ANIMAL_COLORES.update(vaca=hx("F6F1EA"), gallina=hx("FBF6EC"), lobo=hx("8E98AC"), arana=hx("5A4658"), calamar=hx("E8705A"), conejo=hx("B98A62"))
_AN_PALETA.update(vaca=("3A2E38", "F2A8AC", "D98088", "E8D8B4", "B5A79C"), gallina=("E6394A", "FFB02E", "D98A1E", "E4D6C2", "B82838"),
                  lobo=("EEF0F4", "4A5266", "2A2A36", "C3C9D6"), arana=("3A2A3C", "8A6E84", "FFFFFF", "E0504A"), calamar=("F7B29C", "B8463C", "FFD9C4"), conejo=("F7E9D4", "F2A0AC", "8A6244"))
def _recorte(c, forma, fn):
    c.save(); c.new_path(); forma(c); c.clip(); fn(c); c.restore()
def _mancha(c, x, y, rx, ry, rot, col):
    """mancha irregular (pelaje)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_path()
    for i in range(25): an = i * 2 * math.pi / 24; r = 1 + 0.16 * math.sin(an * 3 + x * 9) + 0.08 * math.sin(an * 5 + y * 7); (c.move_to if i == 0 else c.line_to)(r * math.cos(an), r * math.sin(an))
    c.close_path(); c.restore(); c.set_source_rgba(*col, 1); c.fill()

def _an_vaca(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    ne, ro, cu_ = hx("3A2E38")[:3], hx("F2A8AC")[:3], hx("E8D8B4")[:3]; mov = math.sin(t * 2.6 + fase) * nada
    _cr_pincel(c, lambda q: (q.move_to(0.6, 0.3), q.curve_to(0.95, 0.2, 0.92, 0.6, 0.98 + 0.05 * mov, 0.74)), 0.06, base, luz, osc, linea, 0.026); _an_rasgo(c, _elipse(0.98 + 0.05 * mov, 0.78, 0.075, 0.11), ne, (0.9, 0.66, 1.06, 0.9), 0.026)
    for j, dx in enumerate((-0.48, 0.48, -0.26, 0.26)):
        with _pata(c, dx, 0.6, j):
            p = _pe_traza_rr(dx - 0.115, 0.55, 0.23, 0.43, 0.07); _an_rasgo(c, p, _mezcla(base, osc, 0.16 if j < 2 else 0.0), (dx - 0.115, 0.55, dx + 0.115, 0.98)); _recorte(c, p, lambda q: (q.rectangle(dx - 0.2, 0.87, 0.4, 0.2), q.set_source_rgba(*ne, 1), q.fill()))
    cu = _elipse(0, 0.26, 0.72, 0.42); _pieza(c, cu, base, (-0.72, -0.16, 0.72, 0.7), lw=0.035, brillo=False)
    _recorte(c, cu, lambda q: (_mancha(q, -0.55, 0.22, 0.26, 0.32, 0.3, ne), _mancha(q, 0.5, 0.5, 0.28, 0.22, -0.4, ne), _mancha(q, 0.42, 0.02, 0.2, 0.14, 0.2, ne)))
    _an_rasgo(c, _elipse(0, 0.6, 0.18, 0.11), ro, (-0.2, 0.48, 0.2, 0.72), 0.026); [_an_rasgo(c, _elipse(dx, 0.7, 0.035, 0.05), ro, (dx - 0.04, 0.65, dx + 0.04, 0.75), 0.018) for dx in (-0.08, 0.08)]
    for sd in (-1, 1):
        _an_rasgo(c, lambda q, sd=sd: (q.move_to(sd * 0.26, -0.86), q.curve_to(sd * 0.34, -1.0, sd * 0.4, -1.12, sd * 0.36, -1.24), q.curve_to(sd * 0.56, -1.12, sd * 0.6, -0.92, sd * 0.46, -0.76), q.close_path()), cu_, (min(sd * 0.26, sd * 0.6), -1.24, max(sd * 0.26, sd * 0.6), -0.76), 0.028)
        c.save(); c.translate(sd * 0.5, -0.64); c.rotate(sd * (0.16 + 0.1 * mov)); _an_rasgo(c, _elipse(sd * 0.22, 0, 0.27, 0.13), ne if sd < 0 else base, (sd * 0.22 - 0.27, -0.13, sd * 0.22 + 0.27, 0.13), 0.028); _elipse(sd * 0.22, 0.02, 0.16, 0.06)(c); c.set_source_rgba(*ro, 1); c.fill(); c.restore()
    cb = _an_cabeza(0.55, -0.96, 0.16, -0.12); _pieza(c, cb, base, (-0.55, -0.96, 0.55, 0.16), lw=0.035); _recorte(c, cb, lambda q: _mancha(q, -0.4, -0.5, 0.32, 0.34, 0.2, ne))
    _pieza(c, _elipse(0, -0.02, 0.47, 0.26), ro, (-0.47, -0.28, 0.47, 0.24), lw=0.032)
    for sd in (-1, 1): _elipse(sd * 0.19, -0.1, 0.055, 0.07)(c); c.set_source_rgba(*hx("A8505E")[:3], 1); c.fill()
    _an_ojos(c, 0.25, -0.5, 0.14, mira, parp, iris, cara); _an_boca_frente(c, 0.07, 0.13, cara, iris)
    _an_rasgo(c, lambda q: (q.move_to(-0.16, -0.9), q.curve_to(-0.14, -1.08, 0.1, -1.12, 0.2, -0.94), q.curve_to(0.1, -0.9, 0.06, -0.78, -0.04, -0.76), q.curve_to(-0.08, -0.84, -0.12, -0.86, -0.16, -0.9), q.close_path()), ne, (-0.16, -1.1, 0.2, -0.76), 0.024)

def _an_gallina(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    ro, am = hx("E6394A")[:3], hx("FFB02E")[:3]; mov = math.sin(t * 3.2 + fase) * nada; pl = _mezcla(base, (0.62, 0.45, 0.35), 0.2)
    for j, sd in enumerate((-1, 1)):
        with _pata(c, sd * 0.2, 0.62, j):
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            for w, col in ((0.12, linea), (0.07, am)):
                c.move_to(sd * 0.2, 0.6); c.line_to(sd * 0.2, 0.9)
                for dx in (-0.13, 0.0, 0.13): c.move_to(sd * 0.2, 0.88); c.line_to(sd * 0.2 + dx, 0.96)
                c.set_source_rgba(*col, 1); c.set_line_width(w); c.stroke()
    for i, a_ in enumerate((-0.5, -0.1, 0.32)):           # cola de plumas
        c.save(); c.translate(0.46, 0.1); c.rotate(0.9 + a_ + 0.05 * mov); _an_rasgo(c, _elipse(0, -0.34, 0.15, 0.36), (pl, base, pl)[i], (-0.15, -0.7, 0.15, 0.02), 0.03); c.restore()
    cu = lambda q: (q.move_to(0, -0.3), q.curve_to(0.5, -0.3, 0.8, 0.1, 0.66, 0.42), q.curve_to(0.52, 0.76, -0.52, 0.76, -0.66, 0.42), q.curve_to(-0.8, 0.1, -0.5, -0.3, 0, -0.3), q.close_path())
    _pieza(c, cu, base, (-0.75, -0.3, 0.75, 0.72), lw=0.035, brillo=False)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*_mezcla(base, (0.6, 0.45, 0.4), 0.42), 1); c.set_line_width(0.028)
    for j in range(3):
        for i in range(4 - j % 2): xx = (i - (3 - j % 2) / 2) * 0.2; c.new_path(); c.arc(xx, 0.16 + j * 0.15, 0.085, 0.3, 2.84); c.stroke()
    for sd in (-1, 1):                                     # alas que aletean
        c.save(); c.translate(sd * 0.56, 0.02); c.rotate(sd * (-0.12 - 0.22 * max(0, mov) - 0.6 * _PATAS[0] * abs(math.sin(_PATAS[1] * 12))))
        _an_rasgo(c, lambda q, sd=sd: (q.move_to(0, -0.1), q.curve_to(sd * 0.3, 0.0, sd * 0.26, 0.4, sd * 0.06, 0.5), q.curve_to(sd * 0.04, 0.4, sd * -0.06, 0.4, sd * -0.1, 0.34), q.curve_to(sd * -0.16, 0.2, sd * -0.14, 0.0, 0, -0.1), q.close_path()), pl, (-0.28, -0.1, 0.28, 0.5), 0.03); c.restore()
    _an_rasgo(c, lambda q: (q.move_to(-0.2, -0.82), q.curve_to(-0.34, -1.06, -0.14, -1.16, -0.1, -1.0), q.curve_to(-0.1, -1.26, 0.12, -1.26, 0.1, -1.0), q.curve_to(0.16, -1.16, 0.34, -1.04, 0.2, -0.82), q.close_path()), ro, (-0.3, -1.22, 0.3, -0.82), 0.03)
    _pieza(c, _elipse(0, -0.52, 0.43, 0.42), base, (-0.43, -0.94, 0.43, -0.1), lw=0.035)
    for sd in (-1, 1): _an_rasgo(c, _elipse(sd * 0.07, -0.2, 0.075, 0.13), ro, (sd * 0.07 - 0.075, -0.33, sd * 0.07 + 0.075, -0.07), 0.024)
    ab = 0.07 if cara == "sorpresa" else 0.02 * max(0, mov)
    _an_rasgo(c, lambda q: (q.move_to(-0.13, -0.42), q.line_to(0.13, -0.42), q.line_to(0, -0.24 + ab), q.close_path()), _mezcla(am, (0.6, 0.25, 0), 0.35), (-0.13, -0.42, 0.13, -0.2), 0.024)
    _an_rasgo(c, lambda q: (q.move_to(-0.15, -0.43), q.curve_to(-0.08, -0.54, 0.08, -0.54, 0.15, -0.43), q.line_to(0, -0.32), q.close_path()), am, (-0.15, -0.54, 0.15, -0.32), 0.026)
    _an_ojos(c, 0.2, -0.6, 0.115, mira, parp, iris, cara); _an_mejillas(c, 0.29, -0.42, 0.07, cara)

def _an_lobo(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    cl, ne, os2 = hx("EEF0F4")[:3], hx("2A2A36")[:3], hx("4A5266")[:3]; mov = math.sin(t * 2.4 + fase) * nada
    c.save(); c.translate(0.36, 0.7); c.rotate(0.12 * mov)
    co = lambda q: (q.move_to(-0.05, 0.12), q.curve_to(0.4, 0.2, 0.62, 0.0, 0.62, -0.5), q.line_to(0.5, -0.4), q.line_to(0.46, -0.62), q.line_to(0.34, -0.42), q.line_to(0.26, -0.56), q.curve_to(0.2, -0.3, 0.1, -0.16, -0.05, -0.14), q.close_path())
    _pieza(c, co, base, (-0.05, -0.6, 0.62, 0.2), lw=0.035, brillo=False); _recorte(c, co, lambda q: (q.rectangle(0, -0.8, 1, 0.42), q.set_source_rgba(*os2, 1), q.fill())); c.restore()
    for j, dx in enumerate((-0.34, 0.34)):
        with _pata(c, dx, 0.6, j): _an_rasgo(c, _pe_traza_rr(dx - 0.13, 0.5, 0.26, 0.48, 0.1), _mezcla(base, osc, 0.2), (dx - 0.13, 0.5, dx + 0.13, 0.98), 0.03)
    cu = _an_pera(0.46, 0.0); _pieza(c, cu, base, (-0.6, 0.0, 0.6, 0.95), lw=0.035, brillo=False)
    _recorte(c, cu, lambda q: ([q.line_to(*v) for v in ((-0.42, -0.1), (-0.34, 0.26), (-0.22, 0.2), (-0.16, 0.48), (0, 0.4), (0.0, 0.62), (0.16, 0.48), (0.22, 0.2), (0.34, 0.26), (0.42, -0.1))], q.close_path(), q.set_source_rgba(*cl, 1), q.fill()))
    for j, dx in enumerate((-0.15, 0.15)):
        with _pata(c, dx, 0.6, j + 1): _an_rasgo(c, _pe_traza_rr(dx - 0.11, 0.54, 0.22, 0.44, 0.1), _mezcla(base, cl, 0.3), (dx - 0.11, 0.54, dx + 0.11, 0.98), 0.03)
    for sd in (-1, 1):
        tq = 0.04 * mov; ore = lambda q, sd=sd: (q.move_to(sd * 0.14, -0.72), q.line_to(sd * 0.46 + tq, -1.32), q.curve_to(sd * 0.62, -1.06, sd * 0.66, -0.8, sd * 0.58, -0.52), q.close_path())
        _an_rasgo(c, ore, os2, (min(sd * 0.14, sd * 0.64), -1.32, max(sd * 0.14, sd * 0.64), -0.52)); c.move_to(sd * 0.28, -0.76); c.line_to(sd * 0.44, -1.08); c.line_to(sd * 0.52, -0.66); c.close_path(); c.set_source_rgba(*hx("C98A9A")[:3], 1); c.fill()
    cab = lambda q: (q.move_to(0, -0.9), q.curve_to(0.42, -0.9, 0.6, -0.66, 0.64, -0.44), q.line_to(0.82, -0.3), q.line_to(0.68, -0.22), q.line_to(0.78, -0.04), q.line_to(0.56, -0.04), q.curve_to(0.4, 0.14, 0.2, 0.24, 0, 0.24),
                     q.curve_to(-0.2, 0.24, -0.4, 0.14, -0.56, -0.04), q.line_to(-0.78, -0.04), q.line_to(-0.68, -0.22), q.line_to(-0.82, -0.3), q.line_to(-0.64, -0.44), q.curve_to(-0.6, -0.66, -0.42, -0.9, 0, -0.9), q.close_path())
    _pieza(c, cab, base, (-0.8, -0.9, 0.8, 0.24), lw=0.035)
    def masc(q):
        for sd in (-1, 1): q.move_to(0, -0.2); q.curve_to(sd * 0.1, -0.5, sd * 0.2, -0.7, sd * 0.4, -0.66); q.curve_to(sd * 0.5, -0.5, sd * 0.6, -0.3, sd * 0.95, -0.28); q.line_to(sd * 0.8, 0.3); q.line_to(0, 0.3); q.close_path(); q.set_source_rgba(*cl, 1); q.fill()
        q.move_to(-0.1, -0.95); q.line_to(0.1, -0.95); q.line_to(0.045, -0.5); q.line_to(-0.045, -0.5); q.close_path(); q.set_source_rgba(*os2, 1); q.fill()
    _recorte(c, cab, masc); _an_rasgo(c, _elipse(0, -0.04, 0.24, 0.17), _mezcla(cl, base, 0.12), (-0.24, -0.21, 0.24, 0.13), 0.0)
    _an_ojos(c, 0.29, -0.44, 0.125, mira, parp, iris, cara); _an_nariz(c, -0.14, 0.085, ne); _an_boca_frente(c, -0.01, 0.12, cara, iris)
    if cara in ("enojo", "sorpresa"):
        for sd in (-1, 1): c.move_to(sd * 0.07, 0.05); c.line_to(sd * 0.1, 0.14); c.line_to(sd * 0.13, 0.05); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.set_line_width(0.014); c.stroke()

def _an_arana(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    cl, ab = hx("8A6E84")[:3], _mezcla(base, osc, 0.15); kk = _PATAS[0]
    _pieza(c, _elipse(0, -0.16, 0.6, 0.52), ab, (-0.6, -0.68, 0.6, 0.36), lw=0.035)                    # abdomen atrás
    for yy, w in ((-0.48, 0.2), (-0.34, 0.3)): c.move_to(-w, yy); c.curve_to(-w * 0.4, yy - 0.09, w * 0.4, yy - 0.09, w, yy); c.set_source_rgba(*cl, 0.9); c.set_line_width(0.05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for sd in (-1, 1):                                     # 8 patas con rodilla
        for i, (rx, ry, fx, fy) in enumerate(((0.62, -0.62, 1.0, 0.18), (0.78, -0.36, 1.12, 0.52), (0.74, -0.04, 1.02, 0.8), (0.54, 0.22, 0.72, 0.95))):
            m = 0.035 * math.sin(t * 3 + i * 1.6 + sd) * nada + 0.13 * kk * math.sin(_PATAS[1] * 13 + i * 2.1 + sd)
            cam = lambda q: (q.move_to(sd * 0.3, 0.3), q.line_to(sd * rx, ry + m), q.line_to(sd * (fx + m * 0.6), fy + m))
            c.set_line_join(cairo.LINE_JOIN_ROUND); _cr_pincel(c, cam, 0.095, base, luz, osc, linea, 0.028)
            for u in (0.35, 0.7): qx, qy = lerp(sd * rx, sd * fx, u), lerp(ry, fy, u) + m; c.move_to(qx - 0.04, qy); c.line_to(qx + 0.04, qy); c.set_source_rgba(*cl, 1); c.set_line_width(0.045); c.stroke()
    cb = _elipse(0, 0.32, 0.48, 0.42); _pieza(c, cb, base, (-0.48, -0.1, 0.48, 0.74), lw=0.035)
    for sd in (-1, 1): _an_rasgo(c, _elipse(sd * 0.1, 0.72, 0.075, 0.12), ab, (sd * 0.1 - 0.08, 0.6, sd * 0.1 + 0.08, 0.84), 0.026)
    _an_ojos(c, 0.17, 0.26, 0.15, mira, parp, iris, cara)
    for ex, ey, r in ((-0.37, 0.14, 0.06), (0.37, 0.14, 0.06), (-0.11, 0.0, 0.05), (0.11, 0.0, 0.05)):
        c.arc(ex, ey, r, 0, 6.3); c.set_source_rgba(*iris, 1); c.fill(); c.arc(ex - r * 0.3, ey - r * 0.3, r * 0.36, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    _an_boca_frente(c, 0.5, 0.1, cara, (0.95, 0.85, 0.9))

def _an_calamar(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    cr, os2 = hx("F7B29C")[:3], hx("B8463C")[:3]; pu = 0.03 * math.sin(t * 3 + fase) * nada
    def tent(i, atras):
        x0 = -0.35 + i * 0.1; f = t * 3.2 + i * 0.9 + fase; ab = (i - 3.5) / 3.5; L = 0.56 + (0.14 if i in (1, 6) else 0)
        pts = [(x0 + ab * 0.42 * u + 0.09 * math.sin(f - u * 3.4) * u * (1 + 0.6 * _PATAS[0]), 0.28 + L * u) for u in [j / 9 for j in range(10)]]
        izq = [(px - 0.072 * (1 - 0.72 * j / 9), py) for j, (px, py) in enumerate(pts)]; der = [(px + 0.072 * (1 - 0.72 * j / 9), py) for j, (px, py) in enumerate(pts)][::-1]
        _an_rasgo(c, lambda q: ([q.line_to(*v) for v in izq + der], q.close_path()), _mezcla(base, osc, 0.25) if atras else base, (x0 - 0.2, 0.28, x0 + 0.2, 0.95), 0.028)
        if not atras:
            for j in (3, 5, 7): c.arc(pts[j][0], pts[j][1], 0.026 - 0.002 * j, 0, 6.3); c.set_source_rgba(*cr, 1); c.fill()
    for i in (0, 2, 5, 7): tent(i, True)
    for i in (1, 3, 4, 6): tent(i, False)
    for sd in (-1, 1): _an_rasgo(c, lambda q, sd=sd: (q.move_to(sd * 0.1, -1.16 + pu), q.curve_to(sd * 0.5, -1.18, sd * 0.8 , -0.92 + pu * 2, sd * 0.74, -0.68), q.curve_to(sd * 0.6, -0.6, sd * 0.4, -0.5, sd * 0.3, -0.46), q.close_path()), _mezcla(base, osc, 0.12), (min(0, sd * 0.8), -1.18, max(0, sd * 0.8), -0.46), 0.03)
    ma = lambda q: (q.move_to(0, -1.3 + pu), q.curve_to(0.22, -1.16 + pu, 0.5, -0.6, 0.5, -0.08), q.curve_to(0.5, 0.2, 0.46, 0.4, 0.3, 0.4), q.curve_to(0.1, 0.44, -0.1, 0.44, -0.3, 0.4), q.curve_to(-0.46, 0.4, -0.5, 0.2, -0.5, -0.08), q.curve_to(-0.5, -0.6, -0.22, -1.16 + pu, 0, -1.3 + pu), q.close_path())
    _pieza(c, ma, base, (-0.5, -1.3, 0.5, 0.42), lw=0.035)
    _recorte(c, ma, lambda q: [(_elipse(x_, y_, r, r * 0.8)(q), q.set_source_rgba(*os2, 0.55), q.fill()) for x_, y_, r in ((0.1, -0.95, 0.06), (-0.12, -0.8, 0.08), (0.2, -0.68, 0.07), (-0.28, -0.54, 0.05), (0.04, -0.56, 0.045), (0.34, -0.42, 0.04))])
    _an_ojos(c, 0.24, -0.1, 0.17, mira, parp, iris, cara); _an_boca_frente(c, 0.16, 0.12, cara, iris); _an_mejillas(c, 0.37, 0.12, 0.08, cara)

def _an_conejo(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    cr, ro = hx("F7E9D4")[:3], hx("F2A0AC")[:3]; mov = math.sin(t * 2.2 + fase) * nada; tq = 0.12 * math.sin(t * 8) if (t + fase) % 2.8 < 0.5 else 0
    _an_rasgo(c, _elipse(0.52, 0.68, 0.19, 0.19), cr, (0.33, 0.49, 0.71, 0.87), 0.03)
    cu = _an_pera(0.46, 0.08); _pieza(c, cu, base, (-0.6, 0.08, 0.6, 0.95), lw=0.035, brillo=False); _an_panza(c, cu, cr, (0, 0.66, 0.3, 0.38))
    for j, sd in enumerate((-1, 1)):
        with _pata(c, sd * 0.28, 0.7, j): _an_rasgo(c, _elipse(sd * 0.3, 0.9, 0.24, 0.1), _mezcla(base, cr, 0.25), (sd * 0.3 - 0.24, 0.8, sd * 0.3 + 0.24, 1.0), 0.028)
    for sd in (-1, 1):                                     # orejas: una derecha, otra doblada a media altura
        c.save(); c.translate(sd * 0.24, -0.72); c.rotate(sd * (0.16 + 0.03 * mov) + (tq if sd > 0 else 0))
        _an_rasgo(c, _elipse(0, -0.3, 0.155, 0.4), base, (-0.155, -0.7, 0.155, 0.1)); _elipse(0, -0.28, 0.08, 0.29)(c); c.set_source_rgba(*ro, 1); c.fill(); c.restore()
    cb = _an_cabeza(0.56, -0.84, 0.16, 0.0); _pieza(c, cb, base, (-0.56, -0.84, 0.56, 0.16), lw=0.035)
    _recorte(c, cb, lambda q: (_elipse(0, 0.0, 0.3, 0.22)(q), q.set_source_rgba(*cr, 1), q.fill()))
    c.rectangle(-0.05, 0.0, 0.1, 0.1); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); c.set_source_rgba(*iris, 1); c.set_line_width(0.014); c.stroke()
    _an_ojos(c, 0.28, -0.36, 0.14, mira, parp, iris, cara); _an_bigotes(c, -0.04, linea, 0.18, 0.4); _an_nariz(c, -0.15, 0.055, ro); _an_boca_frente(c, -0.07, 0.11, cara, iris); _an_mejillas(c, 0.42, -0.12, 0.08, cara); _an_manitas(c, _mezcla(base, cr, 0.25), 0.36)
_AN_NUEVOS.update({n: globals()["_an_" + n] for n in ("vaca", "gallina", "lobo", "arana", "calamar", "conejo")})

# 3) PERSONAS NUEVAS: "zombi" (genérico: piel lila, ropa rota, vendas; gesto="zombi" = brazos al frente) y "programador" (sudadera,
#    audífonos y lentes; gesto="teclea"). Los gestos nuevos sirven para todos los oficios.
PIEL["zombi"] = hx("B7A3DE"); PELO["morado"] = hx("4A3468")
OFICIOS.update(zombi=dict(ropa=hx("D98A4A"), ropa2=hx("6A5A78"), som="vendas", prop=None, piel="zombi", pelo="morado"),
               programador=dict(ropa=hx("3F6FE0"), ropa2=hx("3A3F5C"), som="audifonos", prop=None, piel="media", pelo="negro"))

# 4) OBJETOS para "Minecraft voltea a quien se llame así":
#   etiqueta(F, x, y_centro, tam=760, texto="?????", p=1.0, t=t, k=1, rot=0, col="oro", cuelga=True, gira=0→1, brilla=0→1)
#       etiqueta de papel con ojal y cordón; p 0→1 = letras ya escritas (con cursor); la primera letra sale en rojo con clave=True
#   chat(F, x, y_centro, w=860, h=620, t=t, lt=lt, nombre="JUGADOR", retrato=lambda f, x, y, tam: …, giro=0→1, globos=3, k=1)
#       ventana de chat genérica; el retrato gira 180° con giro
#   escritorio(F, x, y_suelo, tam=820, t=t, quien=lambda f, x, y, tam: persona(f, "programador", x, y, tam=tam, t=t, gesto="teclea"), volteado=0→1)
#       escritorio con computadora, taza y silla; la persona queda sentada detrás (volteado=1 → de cabeza, con los pies arriba)
def etiqueta(F, x, y, tam=760, texto="?????", p=1.0, t=0.0, k=1.0, a=1.0, rot=0.0, col="oro", cuelga=True, gira=1.0, brilla=0.0, clave=False):
    if k <= 0.01 or a <= 0.01: return
    b = _mezcla(_ob_col(col), (1, 0.96, 0.84), 0.62); s = tam / 2; c = _ob_inicio(F, x, y, s, k, a); luz, osc, li = _ob_tonos(_mezcla(b, (0.5, 0.25, 0.05), 0.35))
    c.rotate(rot + 0.045 * math.sin(t * 2.6)); c.scale(1, 1); gx = abs(math.cos(math.pi * (1 - max(0.0, min(1.0, gira))))); c.scale(max(0.05, gx), 1)
    if cuelga:
        for w, cc in ((0.075, li), (0.042, hx("E2543E")[:3])):
            c.move_to(-0.84, 0); c.curve_to(-1.02, -0.25, -0.86, -0.46, -0.64, -0.62); c.curve_to(-0.5, -0.72, -0.9, -0.78, -0.94, -0.5); c.curve_to(-0.98, -0.3, -0.92, -0.1, -0.84, 0); c.set_source_rgba(*cc, 1); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    cu = lambda q: (q.move_to(-0.74, -0.32), q.line_to(0.92, -0.32), q.curve_to(0.98, -0.32, 1.0, -0.3, 1.0, -0.24), q.line_to(1.0, 0.24), q.curve_to(1.0, 0.3, 0.98, 0.32, 0.92, 0.32), q.line_to(-0.74, 0.32), q.line_to(-1.0, 0.14), q.line_to(-1.0, -0.14), q.close_path())
    _pieza(c, cu, b, (-1, -0.32, 1, 0.6), lw=0.028, brillo=False); c.save(); c.new_path(); cu(c); c.clip()
    c.set_source_rgba(*_mezcla(b, (0.45, 0.22, 0.05), 0.5), 0.55); c.set_line_width(0.012); c.set_dash([0.04, 0.03]); rrect(c, -0.67, -0.25, 1.6, 0.5, 0.04); c.stroke(); c.set_dash([]); _ob_brillo_pasa(c, (-1, -0.32, 1, 0.32), t, periodo=2.0, al=0.6); c.restore()
    _an_rasgo(c, _elipse(-0.84, 0, 0.085, 0.085), hx("C8662A")[:3], (-0.92, -0.085, -0.75, 0.085), 0.02); c.arc(-0.84, 0, 0.042, 0, 6.3); c.set_source_rgba(0.08, 0.04, 0.1, 1); c.fill()
    n = len(texto); m = int(round(n * max(0.0, min(1.0, p)))); font(c, 0.4); sz = 0.4 * min(1.0, 1.4 / max(0.01, c.text_extents(texto).x_advance)); font(c, sz); xx = 0.13 - c.text_extents(texto).x_advance / 2 - (sz * 0.05 if clave else 0)
    for i, L in enumerate(texto[:m]):
        e = c.text_extents(L).x_advance; dy = 0.03 * math.sin(t * 5 + i * 0.8) * (1 if "?" in texto else 0.35); c.move_to(xx, sz * 0.36 + dy); c.text_path(L); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if clave and i == 0: c.set_source_rgba(0.12, 0.05, 0.16, 1); c.set_line_width(sz * 0.16); c.stroke_preserve(); c.set_source_rgba(*hx("FF3D5E")[:3], 1); c.fill()
        else: c.set_source_rgba(0.14, 0.06, 0.2, 1); c.fill()
        xx += e + (sz * 0.1 if clave and i == 0 else 0)
    if m < n and (t * 3) % 1 < 0.6: c.rectangle(xx + 0.01, -sz * 0.4, 0.025, sz * 0.8); c.set_source_rgba(0.85, 0.2, 0.3, 1); c.fill()
    _ob_fin(c, a)
    if brilla > 0.01: g = F.g; g.save(); g.translate(x, y); g.rotate(rot); rrect(g, -s * 1.02, -s * 0.36, s * 2.04, s * 0.72, s * 0.06); g.set_source_rgba(1, 0.85, 0.3, 0.5 * brilla * a); g.set_line_width(s * 0.05); g.stroke(); g.restore()
def chat(F, x, y, w=860, h=620, t=0.0, lt=0.0, nombre="JUGADOR", retrato=None, giro=0.0, globos=3, k=1.0, a=1.0, col="violeta"):
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); F.save()
    for c in F.both(): sx, sy, r_ = _entrada(k); c.translate(x, y); c.rotate(r_); c.scale(sx, sy); c.translate(-x, -y)
    c = F.c; x0, y0 = x - w / 2, y - h / 2; _pieza(c, _pe_traza_rr(x0, y0, w, h, 34), hx("F1EEFF")[:3], (x0, y0, x0 + w, y0 + h * 2.2), lw=9, brillo=False)
    c.save(); _pe_traza_rr(x0, y0, w, h, 34)(c); c.clip(); c.set_source(lgrad(x0, y0, x0 + w, y0, [(0, (*_mezcla(b, (1, 1, 1), 0.2), 1)), (1, (*b, 1))])); c.rectangle(x0, y0, w, 82); c.fill()
    for i, cc in enumerate(("FF5D73", "FFC23A", "5BE08A")): c.arc(x0 + 46 + i * 46, y0 + 41, 15, 0, 6.3); c.set_source_rgba(*hx(cc)); c.fill()
    R = min(h * 0.30, w * 0.21); px, py = x0 + R + 46, y0 + 82 + (h - 82) * 0.46
    c.arc(px, py, R + 12, 0, 6.3); c.set_source_rgba(*_ob_tonos(b)[2], 1); c.fill(); c.arc(px, py, R, 0, 6.3); c.set_source(rgrad(px - R * 0.4, py - R * 0.4, 0, R * 1.7, [(0, hx("9CF0FF")), (1, hx("2E7BD6"))])); c.fill(); c.restore()
    if retrato:
        c.save(); c.arc(px, py, R, 0, 6.3); c.clip(); g_ = math.pi * eio(giro) + 0.06 * math.sin(t * 4) * (giro > 0.98); s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True; F.save(); [(q.translate(px, py), q.rotate(g_), q.translate(-px, -py)) for q in F.both()]
        try: retrato(F, px, py + R * 2.02, R * 2.9)
        finally: F.restore(); _SIN_SOMBRA[0] = s0; c.restore()
    texto(c, nombre, px, py + R + 48, min(50, 2.3 * R / max(1, len(nombre)) * 1.5), hx("2A1E4A")); bx = px + R + 44; bw = x0 + w - 34 - bx; bh = (h - 82) / (globos + 0.35)
    for i in range(globos):
        e = back((lt - 0.15 - 0.32 * i) / 0.3)
        if e <= 0.02: continue
        yb = y0 + 108 + i * bh; mio = i % 2; ww = bw * (0.94 if i % 3 == 0 else 0.76); qx = bx + (bw - ww if mio else 0); cc = hx("FFD447")[:3] if mio else _mezcla(b, (1, 1, 1), 0.45); c.save(); c.translate(qx + (ww if mio else 0), yb + bh * 0.6); c.scale(e, e); c.translate(-qx - (ww if mio else 0), -yb - bh * 0.6)
        rrect(c, qx, yb, ww, bh * 0.74, 24); c.set_source_rgba(*cc, 1); c.fill_preserve(); c.set_source_rgba(*_ob_tonos(cc)[2], 1); c.set_line_width(5); c.stroke()
        for j in range(2): rrect(c, qx + 26, yb + bh * (0.18 + 0.24 * j), (ww - 52) * (1 - 0.38 * j), bh * 0.11, bh * 0.05); c.set_source_rgba(*_ob_tonos(cc)[2], 0.55); c.fill()
        c.restore()
    F.restore()
def escritorio(F, x, y, tam=820, t=0.0, quien=None, volteado=0.0, k=1.0, a=1.0, col="madera"):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; _ob_sombra(c, x, y, tam * 0.54 * k, tam * 0.06 * k, a); F.save(); [(q.translate(x, y), q.scale(s * k, s * k)) for q in F.both()]; md = _ob_col(col, "madera")
    P = lambda tr, cc, caja, lw=2.0, br=False: _pieza(c, tr, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br)
    P(_pe_traza_rr(-50, -116, 62, 80, 16), "6A4BD8", (-50, -116, 12, -36)); P(_pe_traza_rr(-41, -107, 44, 60, 11), "8A6BF2", (-41, -107, 3, -47), 1.2)                # respaldo
    if quien:
        s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True; pt = 118; v = eio(volteado); F.save(); yb = lerp(-14, -62, v)
        if volteado > 0: [(q.translate(-19, yb - pt / 2 - 30 * math.sin(math.pi * v)), q.rotate(math.pi * v), q.translate(19, -yb + pt / 2)) for q in F.both()]
        p0 = list(_PATAS)
        if v > 0.5: _PATAS[0], _PATAS[1] = 1.0, t
        try: quien(F, -19, yb, pt)
        finally: F.restore(); _SIN_SOMBRA[0] = s0; _PATAS[:] = p0
    for px in (-88, 74): P(_pe_traza_rr(px, -52, 14, 52, 3), _mezcla(md, (0, 0, 0), 0.2), (px, -52, px + 14, 0))
    P(_pe_traza_rr(-78, -52, 156, 34, 3), _mezcla(md, (0.1, 0.02, 0.1), 0.25), (-78, -52, 78, -10)); P(_pe_traza_rr(20, -47, 46, 13, 3), md, (20, -47, 66, -34), 1.2); c.arc(43, -40.5, 2.2, 0, 6.3); c.set_source_rgba(1, 0.8, 0.35, 1); c.fill()
    P(_pe_traza_rr(-100, -62, 200, 13, 4), _mezcla(md, (1, 0.7, 0.4), 0.2), (-100, -62, 100, -46)); c.rectangle(-96, -61, 192, 2.4); c.set_source_rgba(1, 1, 1, 0.3); c.fill()
    P(_pe_traza_rr(48, -72, 12, 12, 2), "8C93C8", (48, -72, 60, -60), 1.4); P(_pe_traza_rr(38, -65, 34, 5, 2.4), "B4BAE6", (38, -65, 72, -60), 1.4)                  # monitor de tres cuartos
    mon = lambda q: (q.move_to(18, -126), q.line_to(93, -134), q.curve_to(96, -134, 97, -133, 97, -130), q.line_to(97, -70), q.curve_to(97, -67, 96, -66, 93, -66), q.line_to(18, -72), q.close_path()); P(mon, "D7DCFF", (18, -134, 97, -66), 2.4)
    pan = lambda q: (q.move_to(23, -121), q.line_to(92, -128), q.line_to(92, -72), q.line_to(23, -77), q.close_path()); pan(c); c.set_source(lgrad(20, -128, 92, -70, [(0, hx("1B1450")), (1, hx("0D3A5C"))])); c.fill()
    c.save(); pan(c); c.clip(); c.transform(cairo.Matrix(1, -0.09, 0, 1, 0, 0))
    for i in range(9):
        yy = -118 + ((i * 7 - t * 9) % 63); ind = 4 * (int(_ez(1, i) * 3)); w1, w2 = 8 + 20 * _ez(2, i), 6 + 16 * _ez(3, i); rrect(c, 28 + ind, yy + 2, w1, 3, 1.5); c.set_source_rgba(*hx(("FF6FB0", "6BF178", "FFD447")[i % 3])); c.fill(); rrect(c, 31 + ind + w1, yy + 2, w2, 3, 1.5); c.set_source_rgba(*hx("7FD4FF")); c.fill()
    c.restore(); pan(F.g); F.g.set_source_rgba(0.2, 0.5, 1, 0.30); F.g.fill()
    P(_pe_traza_rr(-44, -67, 50, 7, 2.6), "E6E9FF", (-44, -67, 6, -60), 1.4)
    for i in range(7): rrect(c, -41 + i * 6.5, -66 + 1.0 * (math.sin(t * 22 + i * 2.4) > 0.55), 5, 3.4, 1); c.set_source_rgba(*hx("8F97D6")); c.fill()
    P(_pe_traza_rr(-84, -80, 17, 19, 4), "FF6A5A", (-84, -80, -67, -61), 1.6); c.arc(-86, -71, 5, 1.4, 4.9); c.set_source_rgba(*hx("5E1F2A")); c.set_line_width(4.6); c.stroke(); c.arc(-86, -71, 5, 1.4, 4.9); c.set_source_rgba(*hx("FF6A5A")); c.set_line_width(2.2); c.stroke()
    for i in range(2): u = (t * 0.6 + i * 0.5) % 1; c.move_to(-78 + i * 6, -84 - 16 * u); c.curve_to(-82 + i * 6, -89 - 16 * u, -74 + i * 6, -92 - 16 * u, -78 + i * 6, -97 - 16 * u); c.set_source_rgba(1, 1, 1, 0.5 * math.sin(math.pi * u)); c.set_line_width(2.2); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    F.restore()

# 5) ESCENARIOS NUEVOS en escenario(): "espacio" (planetas y suelo de luna), "submarino" (rayos de sol, algas, peces), "castillo" (salón de
#    piedra con antorchas y estandartes) y "arcade" (sala de maquinitas genéricas con neón)
_ESC_PAL.update(espacio=("05051C", "2A1C66", "9F8BFF", "2E2466", "231B52", "17123A", "6A6590", "C9C2F0"), submarino=("042048", "0E86A8", "9CF7F0", "0D5E86", "0A4468", "062C4A", "C79A5E", "FFE0A0"),
                castillo=("0E0A22", "4A3A6E", "FFB45C", "3B3160", "2C2450", "1C1638", "43365E", "9A86C8"), arcade=("0A0522", "3A1466", "FF5FC8", "2A1456", "1E0E44", "140A30", "1E1040", "FF5FC8"))
def _es_espacio(F, c, g, t, x, piso, rep, loma, p):
    for i in range(90):
        xx = (_ez(i, i * 3) * 1500 - x * (0.03 + 0.03 * (i % 3))) % 1500 - 200; yy = 180 + (piso - 200) * _ez(i + 2, i * 5); al = 0.35 + 0.6 * abs(math.sin(t * (1 + i % 3) + i)); r = 2.5 + 3.5 * _ez(i + 1, i); c.arc(xx, yy, r, 0, 6.3); c.set_source_rgba(1, 0.97, 0.9, al); c.fill()
    for (px, py, r, col, aro) in ((215 - x * 0.05, 890, 118, "FF8A5C", True), (905 - x * 0.08, 800, 66, "3FC8E8", False)):
        pl = lambda q: q.arc(px, py, r, 0, 6.3); b = hx(col)[:3]
        def anillo(a0, a1):
            for w, cc in ((r * 0.3, _ob_tonos(hx("FFD98A"))[2]), (r * 0.19, hx("FFD98A")[:3])): c.save(); c.translate(px, py); c.rotate(-0.35); c.scale(1.75, 0.45); c.new_path(); c.arc(0, 0, r, a0, a1); c.restore(); c.set_source_rgba(*cc, 1); c.set_line_width(w); c.stroke()
        if aro: anillo(math.pi, 2 * math.pi)
        _pieza(c, pl, b, (px - r, py - r, px + r, py + r), lw=7)
        _recorte(c, pl, lambda q: [(q.save(), q.translate(px, py), q.rotate(-0.35), q.rectangle(-r * 1.2, dy * r, r * 2.4, hh * r), q.restore(), q.set_source_rgba(*_mezcla(b, (0.3, 0, 0.25), 0.4), 0.55), q.fill()) for dy, hh in ((-0.5, 0.16), (-0.05, 0.24), (0.45, 0.14))])
        if aro: anillo(0, math.pi)
    u = (t * 0.5) % 1.6                                    # estrella fugaz
    if u < 0.5: xx, yy = 250 + 1100 * u, 760 + 360 * u; c.set_source(lgrad(xx - 190, yy - 62, xx, yy, [(0, (1, 1, 1, 0)), (1, (1, 1, 1, 0.95))])); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(xx - 190, yy - 62); c.line_to(xx, yy); c.stroke()
    loma(0.15, 120, 60, _mezcla(p["le"], p["ca"], 0.2), 0.8); loma(0.4, 46, 34, p["me"], 2.4); _es_suelo(c, piso, p, rep, piedras=False)
    for f, (yy, es) in enumerate(((62, 0.45), (140, 0.75), (262, 1.15), (440, 1.7))):
        for n, q in rep(330 + 120 * f, 0.8 + 0.2 * f):     # cráteres en perspectiva
            xx = q + 160 * _ez(f, n); w = (70 + 60 * _ez(f + 1, n)) * es; hh = w * 0.27
            for dy, cc in ((0, _mezcla(p["su"], (1, 1, 1), 0.28)), (-5 * es, _mezcla(p["su"], (0.02, 0, 0.1), 0.5 + 0.06 * f))): c.save(); c.translate(xx, piso + yy + (6 * es if dy == 0 else 0)); c.scale(w, hh); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*cc, 1); c.fill()
def _es_submarino(F, c, g, t, x, piso, rep, loma, p):
    for i in range(6):                                     # rayos de sol
        xx = -60 + 230 * i + 40 * math.sin(t * 0.5 + i); w = 70 + 50 * _ez(0, i); c.move_to(xx - 70, -100); c.line_to(xx + w - 70, -100); c.line_to(xx + w * 2.4 + 190, piso); c.line_to(xx + 90, piso); c.close_path(); c.set_source(lgrad(0, 260, 0, piso, [(0, (0.6, 1, 0.95, 0)), (0.4, (0.6, 1, 0.95, 0.26 + 0.08 * math.sin(t + i * 2))), (1, (0.6, 1, 0.95, 0))])); c.fill()
    loma(0.12, 230, 90, _mezcla(p["le"], p["ca"], 0.35), 0.5)
    for n, q in rep(260, 0.2):                             # pececitos al fondo
        d = 1 if n % 2 else -1; xx = q + (t * 50 * d) % 260; yy = 800 + 330 * _ez(1, n) + 14 * math.sin(t * 2 + n); r = 20 + 14 * _ez(2, n); c.save(); c.translate(xx, yy); c.scale(d, 1); c.save(); c.scale(r, r * 0.55); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.move_to(-r * 0.8, 0); c.line_to(-r * 1.7, -r * 0.55); c.line_to(-r * 1.7, r * 0.55); c.close_path(); c.restore(); c.set_source_rgba(*_mezcla(hx(("FFB45C", "FF7FA8", "FFE36A")[n % 3]), p["ca"], 0.35), 1); c.fill()
    loma(0.35, 90, 50, p["me"], 2.1)
    def alga(xx, b, h, col, w):
        for ww, cc in ((w + 9, _ob_tonos(col)[2]), (w, col), (w * 0.3, _mezcla(col, (0.9, 1, 0.5), 0.45))):
            c.move_to(xx, b)
            for j in range(1, 13): u = j / 12; c.line_to(xx + 34 * math.sin(t * 1.5 + xx * 0.02 + u * 4.2) * u, b - h * u)
            c.set_source_rgba(*cc, 1); c.set_line_width(ww); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for n, q in rep(250, 0.55): [alga(q + dx, piso + 20, (200 + 230 * _ez(3, n)) * e_, hx(("1FA07A", "2FB86A")[n % 2])[:3], 24) for dx, e_ in ((0, 1.0), (40, 0.7), (-36, 0.55))]
    _es_suelo(c, piso, p, rep)
    for n, q in rep(470, 0.8):                             # corales
        col = hx(("FF6F91", "FF9A4A", "B07CFF")[n % 3])[:3]; xx = q + 120 * _ez(4, n)
        for w, cc in ((44, _ob_tonos(col)[2]), (28, col), (8, _mezcla(col, (1, 1, 1), 0.5))):
            for dx, hh in ((0, 150), (-52, 100), (54, 112)): c.move_to(xx, piso + 36); c.curve_to(xx + dx * 0.3, piso - hh * 0.2, xx + dx, piso - hh * 0.3, xx + dx, piso - hh); c.set_source_rgba(*cc, 1); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for i in range(16):                                    # burbujas
        u = (t * (0.12 + 0.1 * _ez(5, i)) + _ez(6, i)) % 1; xx = 1080 * _ez(0, i + 9) + 22 * math.sin(t * 2 + i); yy = piso + 60 - (piso - 640) * u; r = 8 + 16 * _ez(1, i + 5); al = min(1, (1 - u) * 4); c.arc(xx, yy, r, 0, 6.3); c.set_source_rgba(0.75, 1, 1, 0.18 * al); c.fill_preserve(); c.set_source_rgba(0.85, 1, 1, 0.85 * al); c.set_line_width(3.5); c.stroke(); c.arc(xx - r * 0.35, yy - r * 0.35, r * 0.22, 0, 6.3); c.set_source_rgba(1, 1, 1, al); c.fill()
def _es_castillo(F, c, g, t, x, piso, rep, loma, p):
    x *= 0.3; pa = p["le"]
    for f in range(17):                                    # muro de bloques
        y0 = piso - 78 * (f + 1); osc = min(0.72, 0.06 * max(0, f - 6))
        for n, q in rep(170, 0.3):
            xx = q + (85 if f % 2 else 0); v = _ez(f, n * 3 + f); cc = _mezcla(_mezcla(pa, p["ca"], 0.35 * v), p["ci"], osc); rrect(c, xx + 3, y0 + 3, 164, 72, 8); c.set_source_rgba(*cc, 1); c.fill(); rrect(c, xx + 3, y0 + 3, 164, 10, 5); c.set_source_rgba(*_mezcla(cc, (1, 0.9, 1), 0.13 * (1 - osc)), 1); c.fill()
    for n, q in rep(640, 0.3):                             # ventana con noche, estandarte y antorcha
        vx, vy = q + 120, piso - 520; arco = lambda z=0: (c.new_path(), c.arc(vx, vy, 82 + z, math.pi, 0), c.line_to(vx + 82 + z, vy + 190 + z), c.line_to(vx - 82 - z, vy + 190 + z), c.close_path())
        arco(22); c.set_source_rgba(*_mezcla(pa, (1, 1, 1), 0.28), 1); c.fill(); arco(); c.set_source(lgrad(0, vy - 80, 0, vy + 190, [(0, hx("0B1240")), (1, hx("4A58C8"))])); c.fill(); c.arc(vx + 22, vy - 14, 26, 0, 6.3); c.set_source_rgba(1, 0.97, 0.82, 1); c.fill(); c.rectangle(vx - 5, vy - 82, 10, 272); c.rectangle(vx - 82, vy + 60, 164, 10); c.set_source_rgba(*_mezcla(pa, (1, 1, 1), 0.28), 1); c.fill()
        ex = q + 440; col = hx(("D9304E", "2F7BD6")[n % 2])[:3]; m = 7 * math.sin(t * 1.6 + n); ban = lambda v: (v.move_to(ex - 74, piso - 640), v.line_to(ex + 74, piso - 640), v.curve_to(ex + 74 + m, piso - 500, ex + 74 - m, piso - 400, ex + 74 + m, piso - 300), v.line_to(ex + m, piso - 360), v.line_to(ex - 74 + m, piso - 300), v.curve_to(ex - 74 - m, piso - 400, ex - 74 + m, piso - 500, ex - 74, piso - 640), v.close_path()); _pieza(c, ban, col, (ex - 74, piso - 640, ex + 74, piso - 300), lw=6, brillo=False); c.new_path(); _estrella_camino(c, ex, piso - 500, 44); c.set_source_rgba(*hx("FFD447")); c.fill()
        rrect(c, ex - 92, piso - 654, 184, 18, 9); c.set_source_rgba(*hx("C88A3A")); c.fill()
        tx, ty = q + 285, piso - 330; fl = 1 + 0.14 * math.sin(t * 17 + n) + 0.08 * math.sin(t * 29); c.save(); c.translate(tx, ty - 40); c.set_source(rgrad(0, 0, 0, 270, [(0, (1, 0.6, 0.2, 0.62 * fl)), (0.4, (1, 0.5, 0.15, 0.26 * fl)), (1, (1, 0.4, 0.1, 0))])); c.arc(0, 0, 270, 0, 6.3); c.fill(); c.restore(); rrect(c, tx - 11, ty, 22, 92, 8); c.set_source_rgba(*hx("7A4A2A")); c.fill(); rrect(c, tx - 21, ty - 8, 42, 22, 6); c.set_source_rgba(*hx("2A2238")); c.fill()
        for e_, cc in ((1.0, "FF6A1E"), (0.68, "FFB52E"), (0.38, "FFF4B0")): h_ = 92 * e_ * fl; c.move_to(tx, ty - h_); c.curve_to(tx + 12, ty - h_ * 0.55, tx + 36 * e_, ty - h_ * 0.4, tx + 26 * e_, ty - 4); c.line_to(tx - 26 * e_, ty - 4); c.curve_to(tx - 38 * e_, ty - h_ * 0.4, tx - 8, ty - h_ * 0.5, tx, ty - h_); c.set_source_rgba(*hx(cc)); c.fill()
        g.arc(tx, ty - 40, 30, 0, 6.3); g.set_source_rgba(1, 0.5, 0.15, 0.35); g.fill()      # el resplandor grande va en el muro (c), detrás de las figuras
    _es_suelo(c, piso, p, rep, piedras=False); filas = (0, 46, 112, 206, 340, 590)
    for i in range(5):                                     # losas en perspectiva
        z0, z1 = 0.5 + filas[i] / 330, 0.5 + filas[i + 1] / 330
        for j in range(-7, 8):
            if (i + j) % 2: continue
            c.move_to(540 + j * 190 * z0, piso + 30 + filas[i]); c.line_to(540 + (j + 1) * 190 * z0, piso + 30 + filas[i]); c.line_to(540 + (j + 1) * 190 * z1, piso + 30 + filas[i + 1]); c.line_to(540 + j * 190 * z1, piso + 30 + filas[i + 1]); c.close_path(); c.set_source_rgba(*_mezcla(p["su"], (0.04, 0.02, 0.1), 0.38), 1); c.fill()
    c.move_to(400, piso + 8); c.line_to(680, piso + 8); c.line_to(1040, H + 300); c.line_to(40, H + 300); c.close_path(); c.set_source(lgrad(0, piso, 0, H, [(0, hx("C42A4A")), (1, hx("5E1030"))])); c.fill()
    for s_ in (-1, 1): c.move_to(540 + s_ * 128, piso + 8); c.line_to(540 + s_ * 450, H + 300); c.set_source_rgba(*hx("FFC85A")); c.set_line_width(9); c.stroke()
def _es_arcade(F, c, g, t, x, piso, rep, loma, p):
    x *= 0.4
    for n, q in rep(420, 0.15):                            # tubos de neón en la pared
        cc = hx(("FF5FC8", "3FE3FF", "FFE14A")[n % 3])[:3]; on = 0.85 + 0.15 * math.sin(t * 9 + n * 3); y0 = 790 + 60 * (n % 2); pts = ((q, y0 + 90), (q + 90, y0), (q + 180, y0 + 90), (q + 270, y0), (q + 360, y0 + 90))
        for k_, w, al in ((c, 62, 0.10), (c, 36, 0.18), (c, 12, 1), (g, 12, 0.22)): k_.new_path(); [k_.line_to(*v) for v in pts]; k_.set_line_join(cairo.LINE_JOIN_ROUND); k_.set_line_cap(cairo.LINE_CAP_ROUND); k_.set_source_rgba(*cc, al * on); k_.set_line_width(w); k_.stroke()
    for n, q in rep(310, 0.4):                             # maquinitas genéricas con juego inventado en pantalla
        col = hx(("7A4BFF", "FF4D7A", "129FC4", "F08A24", "2FA37A")[n % 5])[:3]; col = _mezcla(col, p["ci"], 0.22); w, h = 236, 470; y0 = piso - h + 12; x0 = q + 30; li = _ob_tonos(col)[2]
        cue = lambda v: (v.move_to(x0, y0 + 26), v.curve_to(x0, y0 + 6, x0 + 8, y0, x0 + 26, y0), v.line_to(x0 + w - 26, y0), v.curve_to(x0 + w - 8, y0, x0 + w, y0 + 6, x0 + w, y0 + 26), v.line_to(x0 + w - 12, y0 + 92), v.line_to(x0 + w - 12, y0 + 262), v.line_to(x0 + w + 8, y0 + 310), v.line_to(x0 + w, y0 + h), v.line_to(x0, y0 + h), v.line_to(x0 - 8, y0 + 310), v.line_to(x0 + 12, y0 + 262), v.line_to(x0 + 12, y0 + 92), v.close_path()); _pieza(c, cue, col, (x0, y0, x0 + w, y0 + h), lw=8, brillo=False)
        ma = hx(("FFE14A", "3FE3FF", "FF8FD0")[n % 3])[:3]; rrect(c, x0 + 22, y0 + 20, w - 44, 56, 10); c.set_source(lgrad(0, y0 + 20, 0, y0 + 76, [(0, (*_mezcla(ma, (1, 1, 1), 0.5), 1)), (1, (*ma, 1))])); c.fill(); [(_estrella_camino(c, x0 + w / 2 + dx, y0 + 49, 17), c.set_source_rgba(*li, 1), c.fill()) for dx in (-52, 0, 52)]; rrect(g, x0 + 22, y0 + 20, w - 44, 56, 10); g.set_source_rgba(*ma, 0.10); g.fill()
        sx_, sy_, sw_, sh_ = x0 + 30, y0 + 100, w - 60, 146; rrect(c, sx_ - 7, sy_ - 7, sw_ + 14, sh_ + 14, 12); c.set_source_rgba(0.05, 0.03, 0.1, 1); c.fill(); c.save(); rrect(c, sx_, sy_, sw_, sh_, 8); c.clip(); c.set_source_rgba(*hx(("08123E", "2A0636", "04302E")[n % 3])); c.paint_with_alpha(1)
        for i in range(10): b_ = 14; xx = sx_ + ((_ez(1, i + n) * sw_ + (t * 46 if i % 2 else -t * 30)) % sw_); yy = sy_ + 10 + (i * 14) % (sh_ - 34); c.rectangle(int(xx // 7) * 7, int(yy // 7) * 7, b_ * (1 + i % 2), b_); c.set_source_rgba(*hx(("FFE14A", "FF5F8A", "5CF2B0", "7FD4FF")[(i + n) % 4])); c.fill()
        c.rectangle(sx_ + sw_ * (0.5 + 0.36 * math.sin(t * 1.7 + n)) - 17, sy_ + sh_ - 20, 34, 10); c.set_source_rgba(1, 1, 1, 1); c.fill(); c.restore(); rrect(g, sx_, sy_, sw_, sh_, 8); g.set_source_rgba(0.3, 0.5, 1, 0.07); g.fill()
        c.move_to(x0 + 4, y0 + 268); c.line_to(x0 + w - 4, y0 + 268); c.line_to(x0 + w + 14, y0 + 314); c.line_to(x0 - 14, y0 + 314); c.close_path(); c.set_source_rgba(*_mezcla(col, (1, 1, 1), 0.25), 1); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(7); c.stroke()
        an = 0.3 * math.sin(t * 4 + n); c.move_to(x0 + 64, y0 + 294); c.line_to(x0 + 64 + 34 * an, y0 + 256); c.set_source_rgba(*li, 1); c.set_line_width(10); c.stroke(); c.arc(x0 + 64 + 34 * an, y0 + 252, 14, 0, 6.3); c.set_source_rgba(*hx("FF4D5E")); c.fill(); [(c.arc(x0 + 130 + 32 * i, y0 + 292, 11, 0, 6.3), c.set_source_rgba(*hx(("FFE14A", "5CF2B0", "7FD4FF")[i])), c.fill()) for i in range(3)]
        rrect(c, x0 + w / 2 - 48, y0 + 350, 96, 74, 8); c.set_source_rgba(*li, 1); c.fill(); [(rrect(c, x0 + w / 2 - 28 + 34 * i, y0 + 368, 20, 36, 5), c.set_source_rgba(1, 0.75, 0.2, 0.95), c.fill()) for i in range(2)]
    _es_suelo(c, piso, p, rep, piedras=False)
    for f, (yy, es) in enumerate(((60, 0.5), (126, 0.75), (222, 1.05), (350, 1.45), (510, 1.9))):      # alfombra de figuras de neón
        for n, q in rep(170 * es + 30, 0.6 + 0.2 * f):
            cc = hx(("FF5FC8", "3FE3FF", "FFE14A", "8A6BFF")[int(_ez(f, n) * 4) % 4])[:3]; xx = q + 60 * _ez(f + 1, n); r = 26 * es; c.save(); c.translate(xx, piso + yy); c.scale(1, 0.42); c.rotate(n + f); z = int(_ez(f + 2, n) * 3) % 3
            if z == 0: c.arc(0, 0, r, 0, 6.3)
            elif z == 1: [c.line_to(r * 1.25 * math.cos(v * 2.094), r * 1.25 * math.sin(v * 2.094)) for v in range(3)]; c.close_path()
            else: c.move_to(-r * 1.4, 0); c.line_to(-r * 0.5, -r * 0.7); c.line_to(r * 0.5, r * 0.7); c.line_to(r * 1.4, 0)
            c.set_source_rgba(*_mezcla(cc, p["su"], 0.25), 1); c.set_line_width(9 * es); c.stroke(); c.restore()

# 6) AIRE (automático): los dibujos dejan libre la caja de subtítulos. Antes de dibujar una escena, el motor la ensaya cuadro por cuadro, mide
#    hasta dónde llega la parte de arriba de cada figura del motor ya quieta y, si queda debajo de los subtítulos, encoge TODA la toma lo justo
#    desde el suelo (mínimo AIRE["min"]), así nada se separa de nada. El tamaño es fijo en toda la toma. No toca el gancho, el escenario, los
#    letreros, Glitch ni la mascota, ni las escenas con zoom propio (camara). Apagar: motor.AIRE["on"] = False
AIRE = {"on": True, "min": 0.70, "margen": 22}
_AIRE = {"seco": None, "m": None, "nivel": 0, "plan": {}, "medidas": {}}
def _sub_y(): return getattr(subtitulos, "__globals__", {}).get("SUB_Y", SUBS["y"]) if SUBS["on"] else 280
class _FM:
    """lienzo falso para ensayar: dos contextos"""
    def __init__(s, w, h): s.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); s.gs = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4); s.c = cairo.Context(s.surf); s.g = cairo.Context(s.gs)
    both, cam, save, restore = Fr.both, Fr.cam, Fr.save, Fr.restore
def _mide(fn, clave, F, a, kw):
    """caja con tinta de una figura ya entrada (k = 1), relativa a su (x, y); se mide una vez"""
    x, y = a[0], a[1]
    if clave not in _AIRE["medidas"]:
        q = 8; M = _FM(400, 480); kw2 = dict(kw); kw2["k"] = 1.0
        for n_ in ("salto", "cae"):
            if n_ in kw2: kw2[n_] = 0.0 if n_ == "salto" and fn.__name__ == "persona" else None if n_ in ("salto", "cae") and fn.__name__ != "criatura" else 0.0
        for c in M.both(): c.scale(1 / q, 1 / q); c.translate(1600 - x, 2400 - y)
        r0 = RETRO["on"]; RETRO["on"] = False
        try: fn(M, *a, **kw2)
        finally: RETRO["on"] = r0
        M.surf.flush(); al = np.ndarray((480, 400, 4), np.uint8, M.surf.get_data())[:, :, 3] > 165; nuc = Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)); mk = al & (np.asarray(nuc) > 0)
        for _ in range(60): mk = al & (np.asarray(Image.fromarray((mk * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0)      # sin copos, chispas ni gotas sueltas: solo lo unido al cuerpo
        al = mk if mk.any() else al; f_, c_ = np.where(al.any(1))[0], np.where(al.any(0))[0]
        _AIRE["medidas"][clave] = None if len(f_) == 0 else (c_[0] * q - 1600, f_[0] * q - 2400, (c_[-1] + 1) * q - 1600, (f_[-1] + 1) * q - 2400)
    return _AIRE["medidas"][clave]
_AIRE_NO = {"pinchos", "barra", "flecha", "pin"}
def _con_aire(fn):
    @functools.wraps(fn)
    def f(F, *a, **kw):
        if _AIRE["nivel"] or _AIRE["seco"] is None: 
            _AIRE["nivel"] += 1
            try: return fn(F, *a, **kw)
            finally: _AIRE["nivel"] -= 1
        _AIRE["nivel"] += 1
        try:
            q = list(a); tipo = ""
            if fn.__name__ == "persona" : tipo = str(q.pop(0) if q and isinstance(q[0], str) else kw.get("oficio", ""))
            if fn.__name__ == "dentro": q = q[1:]; tipo = str(q.pop(0) if q and isinstance(q[0], str) else kw.get("objeto", ""))
            if len(q) >= 2 and isinstance(q[0], (int, float)) and isinstance(q[1], (int, float)) and fn.__name__ not in _AIRE_NO:
                x, y = q[0], q[1]; tipo = tipo or (q[2] if len(q) > 2 and isinstance(q[2], str) else ""); tam = kw.get("tam", kw.get("r", kw.get("w", next((v for v in q[2:] if isinstance(v, (int, float))), 0)))) or 0
                cl = (fn.__name__, tipo, int(round(tam / 12)), str(kw.get("gesto")), kw.get("voltea", False), kw.get("pisos"), kw.get("doble"), round(float(kw.get("volteado", 0)) * 2))
                def medible(M, xx, yy, **k2):
                    b = list(a); i = next(i for i, v in enumerate(b) if isinstance(v, (int, float)) and not isinstance(v, bool)); b[i], b[i + 1] = xx, yy
                    return fn(M, *b, **k2)
                medible.__name__ = fn.__name__; caja = _mide(medible, cl, F, (x, y), kw)
                if caja and kw.get("a", 1.0) > 0.3:
                    p = [F.c.user_to_device(x + cx, y + cy) for cx in (caja[0], caja[2]) for cy in (caja[1], caja[3])]; m = F.c.get_matrix()
                    _AIRE["seco"].append((fn.__name__ + tipo, min(v[0] for v in p), min(v[1] for v in p), max(v[0] for v in p), max(v[1] for v in p), math.hypot(m.yx, m.yy), x, tam))
            return fn(F, *a, **kw)
        finally: _AIRE["nivel"] -= 1
    return f
def _aire_plan(e):
    """ensaya la escena y devuelve, por cuadro, (escala, y del suelo) o None"""
    key = (e["id"], e["ini"])
    if key in _AIRE["plan"]: return _AIRE["plan"][key]
    n0, n1 = int(round(e["ini"] * FPS)), int(round(e["fin"] * FPS)); N = max(1, n1 - n0); plan = [None] * N; _AIRE["plan"][key] = plan
    if not AIRE["on"] or (ESC and e is ESC[0] and GANCHO["on"]): return plan
    g0 = (list(_MOM), set(_AVISOS), list(_AHORA), _T[0], RETRO["on"], POLIGONOS["on"], _NITIDO[0], _PLG[0], _ESCENARIO[0]); regs = []
    RETRO["on"] = POLIGONOS["on"] = False; _NITIDO[0] = None; _PLG[0] = False
    try:
        for i in range(N):
            t = (n0 + i) / FPS; M = _FM(4, 4); _AIRE["seco"] = []; _AHORA[0], _AHORA[1] = e, t; _T[0] = t; _ESCENAS[e["id"]](M, t, t - e["ini"], e); regs.append(_AIRE["seco"])
    except Exception as ex: print("aviso: AIRE no pudo ensayar la escena", e["id"], repr(ex)); return plan
    finally:
        _AIRE["seco"] = None; _MOM[:] = g0[0]; _AVISOS.clear(); _AVISOS.update(g0[1]); _AHORA[:] = g0[2]; _T[0] = g0[3]; RETRO["on"], POLIGONOS["on"] = g0[4], g0[5]; _NITIDO[0], _PLG[0], _ESCENARIO[0] = g0[6], g0[7], g0[8]
    def sigue(A, B):                                      # ¿la misma toma? alguna figura sigue en su lugar y de su tamaño
        if not A and not B: return True
        return any(p[0] == q[0] and abs(p[6] - q[6]) < 90 and abs(p[7] - q[7]) <= 0.12 * max(p[7], 1) and abs(p[4] - q[4]) < 170 for p in A for q in B)
    lim = _sub_y() + 66 + AIRE["margen"]; i = 0
    while i < N:
        j = i
        while j + 1 < N and sigue(regs[j], regs[j + 1]): j += 1
        figs = {}
        for fr in regs[i:j + 1]:
            vis = {}
            for r in fr: n_ = vis.get(r[0], 0); vis[r[0]] = n_ + 1; figs.setdefault((r[0], n_), []).append(r)
        cajas = []; figs = {n_: [r for r in v if 0.9 < r[5] <= 1.03] for n_, v in figs.items()}; figs = {n_: v for n_, v in figs.items() if v}      # con camara(): se mide cuando el zoom ya se abrió
        for v in figs.values():
            fondo = max(r[4] for r in v); q = [r for r in v if r[4] >= fondo - 25]; cajas.append((min(r[2] for r in q), fondo, min(r[1] for r in q), max(r[3] for r in q)))
        P = max([b for _, b, _, _ in cajas] or [0]); s = 1.0
        for top, b, xa, xb in cajas:
            if top < lim and (top + b) / 2 > lim and xb > 140 and xa < 940 and P - top > 60: s = min(s, (P - lim) / (P - top))
        if s < 0.985: plan[i:j + 1] = [(max(AIRE["min"], s), P)] * (j + 1 - i)
        i = j + 1
    return plan
@contextmanager
def _sin_aire(F):
    """dibuja adentro como si AIRE no existiera (fondos, letreros y Glitch no se encogen)"""
    if _AIRE["m"] is None: yield; return
    m = _AIRE["m"]; _AIRE["m"] = None; F.save()
    for c, (base, con) in zip(F.both(), m): inv = cairo.Matrix(*con); inv.invert(); c.set_matrix(c.get_matrix().multiply(inv).multiply(base))
    try: yield
    finally: F.restore(); _AIRE["m"] = m
def _llama_escena(F, e, t):
    """llama a la función de la escena con AIRE puesto"""
    fn = _ESCENAS[e["id"]]; pl = _aire_plan(e); q = pl[min(len(pl) - 1, max(0, int(round(t * FPS)) - int(round(e["ini"] * FPS))))]
    if q is None: return fn(F, t, t - e["ini"], e)
    s, P = q; bases = [c.get_matrix() for c in F.both()]; F.save(); [(c.translate(W / 2, P), c.scale(s, s), c.translate(-W / 2, -P)) for c in F.both()]; _AIRE["m"] = list(zip(bases, [c.get_matrix() for c in F.both()]))
    try: fn(F, t, t - e["ini"], e)
    finally: _AIRE["m"] = None; F.restore()
    F.surf.flush(); d = np.ndarray((H, W, 4), np.uint8, F.surf.get_data()); op = (d[::8, :, 3] > 250).mean(0) > 0.97        # si el fondo del guion no alcanzó las orillas, se extiende
    if not (op[0] and op[-1]) and op.any():
        a_, b_ = int(np.argmax(op)), W - 1 - int(np.argmax(op[::-1])); d[:, :a_] = d[:, a_:a_ + 1]; d[:, b_ + 1:] = d[:, b_:b_ + 1]; F.surf.mark_dirty()
def _fuera_de_aire(fn):
    @functools.wraps(fn)
    def f(F, *a, **kw):
        with _sin_aire(F): return fn(F, *a, **kw)
    return f
chip, escenario, glitch, chipb = [_fuera_de_aire(v) for v in (chip, escenario, glitch, chipb)]

for _n in "etiqueta chat escritorio".split(): globals()[_n] = _con_pop(globals()[_n])
for _n in ("persona criatura animal cartucho consola moneda cofre trofeo reloj_arena templo pin bota arbol roca carpeta casilla flecha barra planta_dientes pinchos dentro "
           "control nota portatil partitura cronometro gorro_navidad cubeta vinilo bota_moto etiqueta chat escritorio").split(): globals()[_n] = _con_aire(globals()[_n])

# =====================================================================================================================
# ---------- 18 dic 2026 (director de arte): piezas, bolsa, torre y dado (Short de Tetris), y la semana de GTA VI: coches con ----------
# ---------- llantas que giran, helicóptero, lancha, policía y ladrones, cocodrilo, flamenco y tiburón, playa y autopista ----------
# =====================================================================================================================
# 1) BLOQUES 3D (perspectiva 3/4: cara de frente, de arriba y de lado). Colores PROPIOS del canal, distintos a los del juego.
#   pieza(F, x, y_centro, "larga"|"cuadro"|"te"|"ele"|"jota"|"ese"|"zeta", cel=100, rot=0.0, t, k, a, col=None)      cel = lado de cada cubo
#   torre(F, x, y_suelo, cel=84, cols=8, filas=5, hueco=6, limpia=0→1, t, k)     montón de cubos con un hueco; limpia = las filas se borran.
#                                                              Devuelve (x del hueco, y del fondo del hueco) para soltar ahí la pieza larga
#   bolsa(F, x, y_suelo, tam=620, col="violeta", t, k, a, sacude=0→1, lleno=1→0, ver=0→1, piezas=None, icono=None|"$"|"estrella")
#       bolsa de tela con boca abierta, pliegues y cordón; ver=1 deja ver lo que hay adentro (piezas=["larga", "te", …]);
#       lleno=0 la deja aguada y vacía. Devuelve (x, y) de la boca. Con icono="$" y col="menta" es un costal de dinero.
#   arco(lt, t0, x0, y0, x1, y1, alto=260, dur=0.6, vueltas=1) → (x, y, rot, k)     salto en arco de un punto a otro (lo que sale de la bolsa)
#   dado(F, x, y_centro, tam=300, t, col="blanco", num=5, rueda=0.0, tacha=0→1, k)  dado en 3/4; tacha = círculo rojo de prohibido
PIEZAS = {"larga": ((-1.5, 0), (-0.5, 0), (0.5, 0), (1.5, 0)), "cuadro": ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)),
          "te": ((-1, 0.5), (0, 0.5), (1, 0.5), (0, -0.5)), "ele": ((-1, 0.5), (0, 0.5), (1, 0.5), (1, -0.5)), "jota": ((-1, 0.5), (0, 0.5), (1, 0.5), (-1, -0.5)),
          "ese": ((-1, 0.5), (0, 0.5), (0, -0.5), (1, -0.5)), "zeta": ((-1, -0.5), (0, -0.5), (0, 0.5), (1, 0.5))}
PIEZA_COL = {"larga": hx("FF4FA8"), "cuadro": hx("8E63FF"), "te": hx("FFC93A"), "ele": hx("5FD65A"), "jota": hx("25C7B4"), "ese": hx("FF8A3D"), "zeta": hx("4C9BFF")}
def _bloques(c, celdas, z=1.0, prof=0.24, luz_al=None):
    """cubos con volumen: celdas = [(i, j, color)], una unidad por cubo (i a la derecha, j hacia abajo)"""
    ocup = {(round(i * 2), round(j * 2)) for i, j, _ in celdas}; c.set_line_join(cairo.LINE_JOIN_ROUND); h = 0.5; d = prof
    for paso in (0, 1):                                        # 0 = contorno de todo el bulto; 1 = caras de arriba y de lado
        for i, j, col in celdas:
            luz, osc, li = _ob_tonos(col[:3]); ar = (round(i * 2), round(j * 2) - 2) not in ocup; de = (round(i * 2) + 2, round(j * 2)) not in ocup
            caras = []
            if ar: caras.append((((i - h, j - h), (i - h + d, j - h - d * 0.8), (i + h + d, j - h - d * 0.8), (i + h, j - h)), _mezcla(col, (1, 1, 1), 0.42)))
            if de: caras.append((((i + h, j - h), (i + h + d, j - h - d * 0.8), (i + h + d, j + h - d * 0.8), (i + h, j + h)), _mezcla(col, osc, 0.75)))
            if paso == 0: caras.append((((i - h, j - h), (i + h, j - h), (i + h, j + h), (i - h, j + h)), col))
            for p, cc in caras:
                c.new_path(); [c.line_to(*q) for q in p]; c.close_path()
                if paso == 0: c.set_source_rgba(*li, 1); c.set_line_width(0.15); c.stroke_preserve(); c.fill()
                else: c.set_source_rgba(*cc[:3], 1); c.fill_preserve(); c.set_source_rgba(*li, 0.75); c.set_line_width(0.035); c.stroke()
    for i, j, col in celdas:                                   # frente: bisel, luz arriba-izquierda y brillo
        luz, osc, li = _ob_tonos(col[:3]); x0, y0 = i - h, j - h
        c.rectangle(x0, y0, 1, 1); c.set_source_rgba(*li, 1); c.fill()
        rrect(c, x0 + 0.035, y0 + 0.035, 0.93, 0.93, 0.13); c.set_source(lgrad(x0, y0, x0 + 1, y0 + 1, [(0, (*_mezcla(col, (1, 1, 1), 0.55), 1)), (0.4, (*col[:3], 1)), (1, (*_mezcla(col, osc, 0.75), 1))])); c.fill()
        rrect(c, x0 + 0.17, y0 + 0.17, 0.66, 0.66, 0.09); c.set_source(lgrad(x0, y0 + 0.1, x0, y0 + 0.9, [(0, (*_mezcla(col, (1, 1, 1), 0.24), 1)), (1, (*_mezcla(col, osc, 0.18), 1))])); c.fill()
        c.save(); c.translate(x0 + 0.3, y0 + 0.27); c.rotate(-0.5); c.scale(0.11, 0.05); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
def pieza(F, x, y, tipo="te", cel=100, rot=0.0, t=0.0, k=1.0, a=1.0, col=None, brilla=0.0):
    if k <= 0.01 or a <= 0.01: return
    cc = _ob_col(col) if col is not None else PIEZA_COL.get(tipo, PIEZA_COL["te"])[:3]; c = _ob_inicio(F, x, y, cel, k, a); cs, sn = math.cos(rot), math.sin(rot)
    q = rot / (math.pi / 2)
    if abs(q - round(q)) < 0.02:                               # vuelta entera: los cubos se acomodan y la luz sigue arriba a la izquierda
        n = int(round(q)) % 4; celdas = [(*[(i, j), (-j, i), (-i, -j), (j, -i)][n], cc) for i, j in PIEZAS[tipo]]
    else: celdas = [(i, j, cc) for i, j in PIEZAS[tipo]]; c.rotate(rot)
    _bloques(c, celdas); _ob_fin(c, a)
    if brilla > 0.01:
        g = F.g; g.save(); g.translate(x, y); g.rotate(rot); g.scale(cel * k, cel * k); [g.rectangle(i - 0.5, j - 0.5, 1, 1) for i, j in PIEZAS[tipo]]; g.set_source_rgba(*cc, 0.55 * brilla * a); g.fill(); g.restore()
def torre(F, x, y, cel=84, cols=8, filas=5, hueco=6, limpia=0.0, t=0.0, k=1.0, a=1.0, semilla=0, llena=False):
    xh = x + (hueco - (cols - 1) / 2) * cel
    if k <= 0.01 or a <= 0.01: return xh, y
    nom = list(PIEZA_COL); c = F.c; u = max(0.0, min(1.0, limpia)); _ob_sombra(c, x, y, cols * cel * 0.56 * k, cel * 0.28 * k, a * (1 - u)); c = _ob_inicio(F, x, y, cel, k, a); celdas = []
    for f in range(filas):
        for n in range(cols):
            if n == hueco and not llena: continue
            if f == filas - 1 and _ez(5, n * 3 + semilla) < 0.35 and u <= 0: continue          # orilla de arriba dispareja
            z = _ez((f * 2 + n) % 7, n // 2 + (f // 2) * 5 + semilla * 7); cc = PIEZA_COL[nom[1 + int(z * 6) % 6]][:3]; e = 1.0
            if u > 0:
                w = max(0.0, min(1.0, u * 1.7 - 0.7 * abs(n - hueco) / cols)); cc = _mezcla(cc, (1, 1, 1), min(1, w * 3)); e = 1 - ease((w - 0.35) / 0.65)
            if e > 0.04: celdas.append((n - (cols - 1) / 2, -0.5 - f, cc, e))
    if u <= 0: _bloques(c, sorted([(i, j, cc) for i, j, cc, _ in celdas], key=lambda q: (-q[1], q[0])))
    else:
        for i, j, cc, e in celdas: c.save(); c.translate(i, j); c.scale(e, e); _bloques(c, [(0, 0, cc)], prof=0.12); c.restore()
    _ob_fin(c, a)
    if 0 < u < 1:
        g = F.g; g.rectangle(x - cols * cel / 2, y - filas * cel, cols * cel, filas * cel); g.set_source_rgba(1, 1, 1, 0.5 * math.sin(math.pi * u) * a); g.fill()
    return xh, y
def arco(lt, t0, x0, y0, x1, y1, alto=260, dur=0.6, vueltas=1.0):
    u = max(0.0, min(1.0, (lt - t0) / max(1e-3, dur))); return lerp(x0, x1, u), lerp(y0, y1, u) - alto * 4 * u * (1 - u), vueltas * 2 * math.pi * (1 - (1 - u) ** 1.6), (0.0 if lt < t0 else min(1.0, 0.35 + u * 1.3))
_BOLSA_PZ = ("te", "larga", "cuadro", "ese", "ele", "zeta", "jota")
def bolsa(F, x, y, tam=620, col="violeta", t=0.0, k=1.0, a=1.0, sacude=0.0, lleno=1.0, ver=0.0, piezas=None, icono=None, abierta=1.0):
    """tam = alto; ver el comentario de arriba"""
    s = tam / 2.0; L = max(0.0, min(1.0, lleno)); top = -lerp(1.42, 1.62, L); boca = (x, y + (top - 0.02) * s * k)
    if k <= 0.01 or a <= 0.01: return boca
    b = _ob_col(col, "violeta"); luz, osc, li = _ob_tonos(b); w = lerp(0.60, 0.80, L); sh = sacude * math.sin(t * 26); sq = sacude * 0.05 * math.sin(t * 13)
    _ob_sombra(F.c, x, y, s * w * 1.25 * k, s * 0.15 * k, a); c = _ob_inicio(F, x, y, s, k, a); c.transform(cairo.Matrix(1 + sq, 0, -0.07 * sh, 1 - sq, 0, 0)); P = lambda fn, cc, caja, lw=0.03: _pieza(c, fn, cc, caja, lw=lw, brillo=False)
    cw = 0.40 * abierta + 0.10; rx, ry = cw * 1.32, 0.15 * abierta + 0.03       # cuello (amarre) y boca
    cu_y = top + 0.36
    # solapa de atrás y hueco oscuro de la boca
    onda = lambda q, y0, e, f0, f1, amp: [q.line_to(e * rx * math.cos(an), y0 + e * ry * math.sin(an) + amp * math.sin(an * 7 + 1)) for an in [f0 + (f1 - f0) * j / 40 for j in range(41)]]
    P(lambda q: (onda(q, top, 1.0, math.pi, 2 * math.pi, 0.02), q.line_to(cw, cu_y), q.line_to(-cw, cu_y), q.close_path()), _mezcla(b, osc, 0.5), (-rx, top - ry, rx, cu_y))
    c.new_path(); onda(c, top + 0.015, 0.9, 0, 2 * math.pi, 0.0); c.close_path(); c.set_source(rgrad(0, top, 0, rx, [(0, (*_mezcla(osc, (0, 0, 0.05), 0.75), 1)), (1, (*_mezcla(osc, (0, 0, 0.05), 0.3), 1))])); c.fill()
    # cuerpo de tela, más panzón abajo cuando está lleno
    def cuerpo(q):
        ar = lerp(0.12, 0.0, L)
        q.move_to(-cw, cu_y); q.curve_to(-w * 0.86, cu_y + 0.16, -w * 1.08 - ar * 0.3, -0.78, -w * 1.03, -0.36); q.curve_to(-w * 1.02, -0.06, -w * 0.82, 0.0, -w * 0.5, 0.0)
        q.curve_to(-w * 0.2, 0.025, w * 0.2, 0.025, w * 0.5, 0.0); q.curve_to(w * 0.82, 0.0, w * 1.02, -0.06, w * 1.03, -0.36); q.curve_to(w * 1.08 + ar * 0.3, -0.78, w * 0.86, cu_y + 0.16, cw, cu_y); q.close_path()
    caja = (-w, cu_y, w, 0.05); nv = max(0.0, min(1.0, ver))
    if nv > 0.01:                                              # por dentro: fondo oscuro y las piezas amontonadas
        c.new_path(); cuerpo(c); c.set_source_rgba(*li, 1); c.set_line_width(0.07); c.stroke_preserve(); c.set_source(lgrad(0, cu_y, 0, 0, [(0, (*_mezcla(osc, (0, 0, 0.08), 0.75), 1)), (1, (*_mezcla(osc, (0, 0, 0.08), 0.45), 1))])); c.fill()
        c.save(); c.new_path(); cuerpo(c); c.clip(); sitio = ((-0.34, -0.2, 0), (0.30, -0.16, 0), (-0.02, -0.46, 0.4), (0.42, -0.52, 1.2), (-0.42, -0.62, -0.5), (0.12, -0.86, -0.2), (-0.26, -0.98, 0.5))
        for n, nm in enumerate(list(piezas if piezas is not None else _BOLSA_PZ)[:7]):
            if not nm: continue                                 # None = esa ya salió
            xx, yy, ro = sitio[n]; c.save(); c.translate(xx * w / 0.8, yy + 0.012 * math.sin(t * 9 + n) * (1 + 3 * sacude)); c.rotate(ro); c.scale(0.165, 0.165); _bloques(c, [(i, j, PIEZA_COL[nm][:3]) for i, j in PIEZAS[nm]]); c.restore()
        c.restore()
    if nv < 0.99:
        c.push_group(); P(cuerpo, b, caja, 0.034); c.save(); c.new_path(); cuerpo(c); c.clip(); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i, (px, dx, y1) in enumerate(((-0.82, -0.2, -0.55), (-0.5, -0.12, -0.85), (-0.12, -0.03, -1.0), (0.26, 0.05, -0.92), (0.6, 0.16, -0.72), (0.88, 0.24, -0.5))):      # pliegues que bajan del amarre
            x0 = px * cw; c.move_to(x0, cu_y); c.curve_to(x0 + dx * 0.4, cu_y + 0.12, x0 + dx, y1 - 0.12, x0 + dx * 1.35, y1); c.set_source_rgba(*_mezcla(b, osc, 0.85), 0.6); c.set_line_width(0.035); c.stroke()
            c.move_to(x0 + 0.035, cu_y); c.curve_to(x0 + dx * 0.4 + 0.035, cu_y + 0.12, x0 + dx + 0.035, y1 - 0.16, x0 + dx * 1.3 + 0.035, y1 - 0.08); c.set_source_rgba(*luz, 0.4); c.set_line_width(0.02); c.stroke()
        if L < 0.7:
            for yy, ww in ((-0.34, 0.75), (-0.58, 0.6), (-0.15, 0.85)): c.move_to(-w * ww, yy); c.curve_to(-w * 0.3, yy + 0.1, w * 0.1, yy - 0.06, w * ww, yy + 0.05); c.set_source_rgba(*_mezcla(b, osc, 0.8), 0.55 * (1 - L)); c.set_line_width(0.04); c.stroke()
        c.save(); c.translate(-w * 0.55, -0.62); c.rotate(0.2); c.scale(0.11, 0.3); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.2); c.fill()
        c.set_dash([0.05, 0.04]); c.move_to(-w * 1.1, -0.1); c.curve_to(-w * 0.4, -0.04, w * 0.4, -0.04, w * 1.1, -0.1); c.set_source_rgba(*luz, 0.6); c.set_line_width(0.018); c.stroke(); c.set_dash([])
        if icono:
            c.arc(0.02, -0.56, 0.31, 0, 6.3); c.set_source_rgba(*_mezcla(b, (1, 1, 0.9), 0.75), 1); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(0.035); c.stroke()
            if icono == "estrella": _estrella_camino(c, 0.02, -0.55, 0.22); c.set_source_rgba(*hx("FFB52E")); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(0.03); c.stroke()
            else: font(c, 0.46); e = c.text_extents(icono); c.move_to(0.02 - e.x_advance / 2, -0.56 + 0.165); c.text_path(icono); c.set_source_rgba(*_mezcla(b, (0, 0.1, 0.05), 0.65), 1); c.fill()
        c.restore(); c.pop_group_to_source(); c.paint_with_alpha(1 - 0.97 * nv)
    # solapa de enfrente, cordón y borlas
    P(lambda q: (onda(q, top, 1.0, math.pi, 0, 0.02), q.curve_to(rx * 0.95, top + 0.16, cw * 1.02, cu_y - 0.1, cw, cu_y), q.line_to(-cw, cu_y), q.curve_to(-cw * 1.02, cu_y - 0.1, -rx * 0.95, top + 0.16, -rx, top), q.close_path()), _mezcla(b, (1, 1, 1), 0.12), (-rx, top, rx, cu_y))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6): xx = (-0.8 + i * 0.32) * cw; c.move_to(xx * 1.15, top + ry + 0.05); c.line_to(xx, cu_y - 0.03); c.set_source_rgba(*_mezcla(b, osc, 0.8), 0.5); c.set_line_width(0.025); c.stroke()
    cor = hx("FFC23A")[:3]; m = 0.05 * math.sin(t * 2.4) + 0.12 * sh
    for dx, ln in ((0.10, 0.36), (0.24, 0.27)): _cr_pincel(c, lambda q, dx=dx, ln=ln: (q.move_to(cw * 0.55, cu_y), q.curve_to(cw * 0.6 + dx, cu_y + 0.05, cw * 0.6 + dx + m, cu_y + ln * 0.6, cw * 0.6 + dx + m * 1.5, cu_y + ln)), 0.042, cor, *_ob_tonos(cor), 0.022); P(_elipse(cw * 0.6 + dx + m * 1.5, cu_y + ln + 0.04, 0.045, 0.06), hx("FF5D73")[:3], (cw * 0.6 + dx - 0.05, cu_y + ln - 0.02, cw * 0.6 + dx + 0.09, cu_y + ln + 0.1), 0.02)
    _cr_pincel(c, lambda q: (q.move_to(-cw * 1.02, cu_y - 0.02), q.curve_to(-cw * 0.4, cu_y + 0.07, cw * 0.4, cu_y + 0.07, cw * 1.02, cu_y - 0.02)), 0.065, cor, *_ob_tonos(cor), 0.024); P(_elipse(cw * 0.5, cu_y + 0.035, 0.065, 0.055), cor, (cw * 0.5 - 0.06, cu_y - 0.02, cw * 0.5 + 0.06, cu_y + 0.09), 0.022)
    _ob_fin(c, a); return boca
_PUNTOS = {1: ((0, 0),), 2: ((-1, -1), (1, 1)), 3: ((-1, -1), (0, 0), (1, 1)), 4: ((-1, -1), (1, -1), (-1, 1), (1, 1)), 5: ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)), 6: ((-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1))}
def dado(F, x, y, tam=300, t=0.0, col="blanco", num=5, rueda=0.0, tacha=0.0, k=1.0, a=1.0):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 2; b = _ob_col(col, "blanco"); luz, osc, li = _ob_tonos(b); _ob_sombra(F.c, x, y + s * 1.04, s * 0.9 * k, s * 0.12 * k, a); c = _ob_inicio(F, x, y, s, k, a); c.save(); c.rotate(rueda * 2 * math.pi + 0.05 * math.sin(t * 2.2)); c.set_line_join(cairo.LINE_JOIN_ROUND)
    n = num if rueda == 0 else 1 + int(t * 14) % 6; caras = (((0, -0.98, -0.86, -0.55, 0.86, -0.55), _mezcla(b, (1, 1, 1), 0.6), n), ((-0.86, -0.55, 0, -0.1, -0.86, 0.46), b, 1 + (n + 1) % 6), ((0, -0.1, 0.86, -0.55, 0, 0.92), _mezcla(b, osc, 0.6), 1 + (n + 3) % 6))
    sil = ((0, -0.98), (0.86, -0.55), (0.86, 0.46), (0, 0.92), (-0.86, 0.46), (-0.86, -0.55)); c.new_path(); [c.line_to(*v) for v in sil]; c.close_path(); c.set_source_rgba(*li, 1); c.set_line_width(0.16); c.stroke_preserve(); c.fill()
    for (ox, oy, ux, uy, vx, vy), cc, m in caras:               # cada cara es un cuadrado inclinado con sus puntos
        c.save(); c.transform(cairo.Matrix(ux - ox, uy - oy, vx - ox, vy - oy, ox, oy)); rrect(c, 0.015, 0.015, 0.97, 0.97, 0.12); c.set_source(lgrad(0, 0, 1, 1, [(0, (*_mezcla(cc, (1, 1, 1), 0.35), 1)), (1, (*_mezcla(cc, osc, 0.15), 1))])); c.fill()
        for px, py in _PUNTOS[m]: c.arc(0.5 + 0.27 * px, 0.5 + 0.27 * py, 0.1, 0, 6.3); c.set_source_rgba(*(hx("FF3D5E")[:3] if m == 1 else (0.13, 0.08, 0.24)), 1); c.fill(); c.arc(0.47 + 0.27 * px, 0.47 + 0.27 * py, 0.028, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
        c.restore()
    c.restore(); u = max(0.0, min(1.0, tacha))
    if u > 0:
        z = 1 + 0.5 * (1 - ease(u)); c.scale(z, z)
        for w_, cc in ((0.30, (0.16, 0.02, 0.06)), (0.19, hx("FF3048")[:3])): c.new_path(); c.arc(0, 0, 1.12, -0.8, -0.8 + 2 * math.pi * ease(u)); c.set_source_rgba(*cc, 1); c.set_line_width(w_); c.stroke(); c.move_to(-0.78, -0.78); c.line_to(lerp(-0.78, 0.78, ease(u)), lerp(-0.78, 0.78, ease(u))); c.stroke()
    _ob_fin(c, a)
for _n in "pieza torre bolsa dado".split(): globals()[_n] = _con_pop(globals()[_n])
for _n in "bolsa dado".split(): globals()[_n] = _con_aire(globals()[_n])

# 2) VEHÍCULOS genéricos (sin marcas ni modelos reales). Miran a la derecha; voltea=True = a la izquierda. tam = largo.
#   coche(F, x, y_suelo, tam=760, tipo="deportivo"|"sedan"|"patrulla"|"camioneta", col=None, t, k, a, vel=1.0, voltea=False, sirena=True,
#         quien=f, copiloto=f, humo=0→1, luces=True, frena=0→1)
#       las llantas giran y la carrocería se mece con vel (0 = estacionado); frena=1 = se clava de nariz y echa humo de llanta.
#       quien / copiloto = lambda f, x, y, tam: persona(f, "civil", x, y, tam=tam, t=t)   van sentados adentro (el deportivo es descapotable)
#   helicoptero(F, x, y_centro, tam=640, col="cielo", t, k, a, voltea=False, faro=0→1)       hélice que gira; faro = reflector hacia abajo
#   lancha(F, x, y_agua, tam=700, col="rojo", t, k, a, vel=1.0, voltea=False, quien=f, copiloto=f)       salta y deja espuma; con escenario "mar"
def _llanta(c, x, y, r, ang, vel):
    c.save(); c.translate(x, y); c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(0.05, 0.04, 0.1, 1); c.fill(); c.arc(0, 0, r * 0.9, 0, 6.3); c.set_source(lgrad(-r, -r, r, r, [(0, hx("4A4E68")), (0.5, hx("23253A")), (1, hx("12121F"))])); c.fill()
    c.arc(0, 0, r * 0.64, 0, 6.3); c.set_source_rgba(0.06, 0.05, 0.12, 1); c.fill(); c.arc(0, 0, r * 0.58, 0, 6.3); c.set_source(lgrad(-r, -r, r, r, [(0, hx("FFFFFF")), (0.5, hx("AEB8D6")), (1, hx("5E6788"))])); c.fill()
    c.save(); c.rotate(ang)
    for j in range(5): c.rotate(2 * math.pi / 5); c.move_to(r * 0.15, -r * 0.07); c.line_to(r * 0.5, -r * 0.2); c.arc(0, 0, r * 0.52, -0.38, 0.38); c.line_to(r * 0.15, r * 0.07); c.close_path(); c.set_source_rgba(0.13, 0.13, 0.24, 0.9); c.fill()
    c.restore()
    if vel > 0.5:                                              # barrido de las llantas en movimiento
        for q in range(3): c.arc(0, 0, r * (0.3 + 0.12 * q), ang * 0.7 + q * 2, ang * 0.7 + q * 2 + 1.5); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(r * 0.06); c.stroke()
    c.arc(0, 0, r * 0.15, 0, 6.3); c.set_source_rgba(*hx("FFC23A")); c.fill_preserve(); c.set_source_rgba(0.1, 0.06, 0.14, 1); c.set_line_width(r * 0.05); c.stroke(); c.arc(0, 0, r * 0.78, 3.5, 4.5); c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(r * 0.07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
_COCHES = {  # carrocería (sin llantas), cabina, ventanas, llantas (x, r), línea de la cintura
    "deportivo": dict(col=hx("FF4F8B"), r=((-60, 17), (59, 17)), cin=-38), "sedan": dict(col=hx("2EB8C9"), r=((-58, 16.5), (58, 16.5)), cin=-43),
    "patrulla": dict(col=hx("34408F"), r=((-58, 16.5), (58, 16.5)), cin=-43), "camioneta": dict(col=hx("F2A02E"), r=((-58, 20), (62, 20)), cin=-52),
    "taxi": dict(col=hx("FFC62E"), r=((-58, 16.5), (58, 16.5)), cin=-43)}
def _co_cuerpo(q, tipo):
    if tipo == "deportivo":
        q.move_to(-97, -14); q.curve_to(-101, -24, -100, -38, -94, -46); q.curve_to(-78, -50, -62, -48, -50, -45); q.line_to(18, -43); q.curve_to(48, -42, 78, -36, 94, -28); q.curve_to(101, -24, 101, -16, 99, -11)
    elif tipo == "camioneta":
        q.move_to(-98, -20); q.line_to(-99, -54); q.line_to(-12, -55); q.line_to(46, -55); q.curve_to(66, -55, 84, -54, 94, -48); q.curve_to(101, -42, 101, -26, 100, -18)
    else:
        q.move_to(-97, -14); q.curve_to(-101, -26, -100, -40, -95, -46); q.curve_to(-84, -50, -72, -50, -60, -49); q.line_to(40, -48); q.curve_to(66, -47, 86, -42, 95, -34); q.curve_to(101, -28, 101, -18, 99, -11)
    for x, r in _COCHES[tipo]["r"][::-1]: q.line_to(x + r * 1.18, -11); q.arc_negative(x, -r, r * 1.22, 0.3, math.pi - 0.3)
    q.line_to(-92, -11); q.close_path()
def coche(F, x, y, tam=760, tipo="deportivo", col=None, t=0.0, k=1.0, a=1.0, vel=1.0, voltea=False, sirena=True, quien=None, copiloto=None, humo=0.0, luces=True, frena=0.0):
    if k <= 0.01 or a <= 0.01: return
    tipo = tipo if tipo in _COCHES else "sedan"; D = _COCHES[tipo]; b = _ob_col(col) if col is not None else D["col"][:3]; luz, osc, li = _ob_tonos(b); s = tam / 200.0; c = F.c
    _ob_sombra(c, x, y, tam * 0.56 * k, tam * 0.055 * k, a); sx, sy, ro = _entrada(k); F.save(); [(q.translate(x, y), q.rotate(ro), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.7, br=False: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br)
    ang = t * 13 * vel; v = min(1.0, abs(vel)); salto = v * (0.9 * math.sin(t * 17) + 0.6 * math.sin(t * 29 + 1)) + (0 if v > 0.05 else 0.35 * math.sin(t * 22) * 0.5)
    if humo > 0.01 or frena > 0.01:                            # nubes de humo: del escape y de las llantas
        for i in range(9):
            u = (t * 1.7 + i / 9) % 1; m = max(humo, frena); xx = -92 - 62 * u * (0.5 + v) if frena <= 0.01 or i % 2 else 40 - 70 * u; r = (4 + 15 * u) * m; c.arc(xx, -7 - 17 * u * (0.5 + _ez(1, i)), r, 0, 6.3); c.set_source_rgba(0.95, 0.94, 1, 0.75 * (1 - u)); c.fill()
    if luces:                                                  # haz de los faros
        for q, al in ((c, 0.34), (F.g, 0.28)): q.move_to(94, -31); q.line_to(196, -50); q.line_to(206, 2); q.line_to(94, -22); q.close_path(); q.set_source(lgrad(94, 0, 200, 0, [(0, (1, 0.95, 0.6, al)), (1, (1, 0.95, 0.6, 0))])); q.fill()
    for xx, r in D["r"]: c.arc(xx, -r, r * 1.2, 0, 6.3); c.set_source_rgba(0.06, 0.04, 0.11, 1); c.fill()
    F.save(); [(q.translate(60, 0), q.rotate(0.035 * frena - 0.012 * v), q.translate(-60, salto)) for q in F.both()]
    s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
    def gente(recorte=None):
        for f, px in ((copiloto, {"deportivo": -43, "camioneta": -10}.get(tipo, -33)), (quien, {"deportivo": -7, "camioneta": 22}.get(tipo, 12))):
            if not f: continue
            F.save()
            if recorte: [(q.new_path(), recorte(q), q.clip()) for q in F.both()]
            rs = RETRO.get("sprite", True); RETRO["sprite"] = False                                          # en RETRO se pixelan junto con el coche
            try: f(F, px, {"deportivo": -14, "camioneta": -20}.get(tipo, -14), {"deportivo": 82, "camioneta": 66}.get(tipo, 62))
            finally: F.restore(); RETRO["sprite"] = rs
    if tipo == "deportivo":                                    # descapotable: respaldos, gente, parabrisas y espejo
        for px in (-60, -25): P(_pe_traza_rr(px - 7, -62, 13, 30, 5), "F4EBDD", (px - 7, -62, px + 6, -32))
        gente(lambda q: q.rectangle(-120, -150, 240, 124))
        vd = lambda q: (q.move_to(20, -42), q.line_to(6, -68), q.line_to(10, -69.5), q.line_to(38, -42), q.close_path()); vd(c); c.set_source(lgrad(8, -70, 34, -42, [(0, (0.8, 1, 1, 0.75)), (1, (0.4, 0.75, 0.95, 0.45))])); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2.6); c.stroke()
    else:
        if tipo == "camioneta": cab = lambda q: (q.move_to(-32, -52), q.line_to(-30, -84), q.curve_to(-29, -90, -26, -92, -20, -92), q.line_to(22, -92), q.curve_to(30, -92, 33, -90, 37, -82), q.line_to(50, -52), q.close_path()); ven = [lambda q: (q.move_to(-24, -56), q.line_to(-23, -85), q.line_to(4, -85), q.line_to(4, -56), q.close_path()), lambda q: (q.move_to(9, -56), q.line_to(9, -85), q.line_to(23, -85), q.line_to(40, -56), q.close_path())]
        else: cab = lambda q: (q.move_to(-66, -45), q.curve_to(-58, -60, -50, -76, -38, -80), q.curve_to(-20, -83, 6, -83, 16, -78), q.curve_to(28, -72, 38, -58, 48, -45), q.close_path()); ven = [lambda q: (q.move_to(-56, -48), q.curve_to(-50, -60, -44, -71, -34, -74), q.line_to(-14, -75.5), q.line_to(-14, -48), q.close_path()), lambda q: (q.move_to(-9, -48), q.line_to(-9, -75.5), q.curve_to(2, -75.5, 8, -75, 13, -71), q.curve_to(22, -64, 29, -56, 35, -48), q.close_path())]
        P(cab, "F3F5FF" if tipo == "patrulla" else _mezcla(b, (1, 1, 1), 0.12), (-66, -92, 50, -45), 2.0, True)
        todo = lambda q: [w(q) for w in ven]
        c.new_path(); todo(c); c.set_source(lgrad(-50, -85, 40, -48, [(0, hx("2B3F78")), (1, hx("152048"))])); c.fill(); gente(todo)
        c.new_path(); todo(c); c.set_source(lgrad(-50, -85, 40, -48, [(0, (0.75, 0.95, 1, 0.42)), (0.5, (0.6, 0.85, 1, 0.12)), (1, (0.5, 0.8, 1, 0.25))])); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2.4); c.stroke()
        c.save(); c.new_path(); todo(c); c.clip()
        for dx in (-34, 12): c.move_to(dx, -46); c.line_to(dx + 16, -94); c.line_to(dx + 23, -94); c.line_to(dx + 7, -46); c.close_path(); c.set_source_rgba(1, 1, 1, 0.26); c.fill()
        c.restore()
    _SIN_SOMBRA[0] = s0
    cu = lambda q: _co_cuerpo(q, tipo); P(cu, b, (-100, -55, 100, -8), 2.2); ci = D["cin"]; c.save(); c.new_path(); cu(c); c.clip()
    if tipo == "patrulla": c.rectangle(-30, -60, 62, 60); c.set_source(lgrad(0, -50, 0, -10, [(0, hx("FFFFFF")), (1, hx("B9C2E2"))])); c.fill()
    c.rectangle(-110, -20, 220, 14); c.set_source_rgba(*_mezcla(b, osc, 0.9), 0.75); c.fill()
    c.move_to(-110, ci + 4); c.curve_to(-40, ci + 1, 40, ci + 1, 110, ci + 14); c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(1.8); c.stroke()
    _ob_brillo_pasa(c, (-100, -55, 100, -8), t, periodo=2.3, al=0.45); c.set_source_rgba(*li, 0.85); c.set_line_width(1.5)     # puertas y manijas
    for px in ((-30, 24) if tipo == "deportivo" else (-32, 8) if tipo == "camioneta" else (-40, -11, 32)): c.move_to(px, ci - 6); c.curve_to(px - 2, ci + 10, px, -20, px + 3, -12); c.stroke()
    for px in ((-22,) if tipo == "deportivo" else (-4,) if tipo == "camioneta" else (-35, -5)): rrect(c, px, ci + 6, 10, 3, 1.5); c.set_source_rgba(*_mezcla(luz, (1, 1, 1), 0.5), 1); c.fill()
    if tipo == "taxi":                                         # cuadritos de taxi de cualquier ciudad (19 dic)
        for i in range(28):
            for j in range(2): c.rectangle(-104 + i * 7.6, ci + 9 + j * 5.2, 7.6, 5.2); c.set_source_rgba(*((0.12, 0.1, 0.2) if (i + j) % 2 else (1, 1, 1)), 1); c.fill()
    if tipo == "patrulla":                                     # escudo genérico, sin letras
        c.move_to(11, -35); c.curve_to(15, -33, 18, -34, 20, -36); c.curve_to(22, -34, 25, -33, 29, -35); c.curve_to(30, -26, 26, -20, 20, -17); c.curve_to(14, -20, 10, -26, 11, -35); c.close_path(); c.set_source_rgba(*hx("FFC23A")); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(1.3); c.stroke(); _estrella_camino(c, 20, -26.5, 4.5); c.set_source_rgba(*li, 1); c.fill()
    c.restore()
    P(_pe_elipse(92, -28 if tipo != "camioneta" else -40, 5, 6), "FFF6C2", (87, -34, 97, -20), 1.4); P(_pe_traza_rr(-100, (-42 if tipo != "camioneta" else -48), 6.5, 11, 2.5), "FF3048", (-100, -44, -94, -30), 1.4); P(_pe_traza_rr(88, -18, 14, 8, 3.5), "C9D2EC", (88, -18, 102, -10), 1.4); P(_pe_traza_rr(-103, -18, 13, 8, 3.5), "C9D2EC", (-103, -18, -90, -10), 1.4)
    if tipo in ("deportivo",): P(lambda q: (q.move_to(-96, -47), q.line_to(-102, -58), q.line_to(-74, -56), q.line_to(-78, -48), q.close_path()), _mezcla(b, osc, 0.3), (-102, -58, -74, -47), 1.6)
    if luces: F.g.arc(92, -28 if tipo != "camioneta" else -40, 5, 0, 6.3); F.g.set_source_rgba(1, 0.95, 0.6, 0.8); F.g.fill(); F.g.rectangle(-100, -42, 6, 10); F.g.set_source_rgba(1, 0.15, 0.2, 0.5 + 0.5 * frena); F.g.fill()
    if tipo == "taxi":                                         # letrero del techo encendido
        P(_pe_traza_rr(-26, -93, 34, 13, 3), "FFF6D8", (-26, -93, 8, -80), 1.5); c.save(); font(c, 10.5); e_ = c.text_extents("TAXI"); c.move_to(-9 - e_.x_advance / 2, -82.6); c.text_path("TAXI"); c.set_source_rgba(0.14, 0.1, 0.2, 1); c.fill(); c.restore()
        F.g.rectangle(-26, -93, 34, 13); F.g.set_source_rgba(1, 0.85, 0.4, 0.5); F.g.fill()
    if tipo == "patrulla":                                     # torreta que destella
        P(_pe_traza_rr(-28, -87, 36, 6, 2), "3A3F5C", (-28, -87, 8, -81), 1.4); z = int(t * 7) % 2 if sirena else 2
        for i, (px, cc) in enumerate(((-27, "FF2F4F"), (-8, "2F7BFF"))):
            on = z == i; qc = hx(cc)[:3]; P(_pe_traza_rr(px, -94, 15, 8.5, 3.5), _mezcla(qc, (1, 1, 1), 0.35) if on else _mezcla(qc, (0, 0, 0.1), 0.4), (px, -94, px + 15, -86), 1.4)
            if on:
                for q, al in ((c, 0.5), (F.g, 0.42)): q.set_source(rgrad(px + 7, -91, 1, 46, [(0, (*qc, al)), (1, (*qc, 0))])); q.arc(px + 7, -91, 46, 0, 6.3); q.fill()
    F.restore()
    for xx, r in D["r"]: _llanta(c, xx, -r, r, ang, v)
    if v > 0.6:                                                # rayas de velocidad
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(5): u = (t * 2.6 + _ez(2, i)) % 1; xx = -104 - 70 * u; c.move_to(xx, -14 - 15 * i); c.line_to(xx - 14 - 20 * _ez(3, i), -14 - 15 * i); c.set_source_rgba(1, 1, 1, 0.6 * math.sin(math.pi * u) * v); c.set_line_width(1.8); c.stroke()
    F.restore()
def helicoptero(F, x, y, tam=640, col="cielo", t=0.0, k=1.0, a=1.0, voltea=False, faro=0.0):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = _ob_col(col); luz, osc, li = _ob_tonos(b); sx, sy, ro = _entrada(k); F.save(); [(q.translate(x, y + 10 * math.sin(t * 2.1)), q.rotate(ro + 0.05 * math.sin(t * 1.5) + 0.05), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.8, br=False: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br)
    if faro > 0.01:
        for q, al in ((c, 0.55), (F.g, 0.25)): q.move_to(44, 32); q.line_to(20 + 22 * math.sin(t), 260); q.line_to(128 + 22 * math.sin(t), 260); q.line_to(56, 32); q.close_path(); q.set_source(lgrad(0, 32, 0, 250, [(0, (1, 0.97, 0.7, al * faro)), (1, (1, 0.97, 0.7, 0))])); q.fill()
    for px in (-8, 34): c.move_to(px, 24); c.line_to(px - 4, 40); c.set_source_rgba(*li, 1); c.set_line_width(4); c.stroke()
    P(_pe_traza_rr(-32, 38, 92, 5, 2.5), "8E9AB8", (-32, 38, 60, 43), 1.5)
    P(lambda q: (q.move_to(-20, -14), q.line_to(-92, -12), q.line_to(-98, -36), q.line_to(-86, -36), q.line_to(-76, -20), q.line_to(-14, -26), q.close_path()), _mezcla(b, osc, 0.25), (-98, -36, -14, -8))
    c.save(); c.translate(-91, -22); c.rotate(t * 31); P(_pe_traza_rr(-14, -1.6, 28, 3.2, 1.5), "DDE4FF", (-14, -2, 14, 2), 1.0); c.restore()
    cu = lambda q: (q.move_to(-32, -8), q.curve_to(-30, -32, 0, -36, 22, -33), q.curve_to(50, -30, 66, -10, 64, 6), q.curve_to(62, 22, 40, 27, 14, 27), q.curve_to(-14, 27, -30, 14, -32, -8), q.close_path()); P(cu, b, (-32, -36, 66, 27), 2.2, True)
    vi = lambda q: (q.move_to(20, -27), q.curve_to(44, -25, 57, -10, 58, 2), q.line_to(22, 3), q.close_path()); vi(c); c.set_source(lgrad(20, -27, 58, 4, [(0, hx("D8FBFF")), (0.5, hx("6EC6F0")), (1, hx("2A6FB0"))])); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2); c.stroke(); c.move_to(27, -22); c.curve_to(38, -19, 44, -14, 47, -8); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(2.4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _recorte(c, cu, lambda q: (q.rectangle(-40, 10, 120, 6), q.set_source_rgba(1, 1, 1, 0.85), q.fill())); rrect(c, -12, -18, 24, 24, 5); c.set_source_rgba(*_mezcla(b, osc, 0.6), 1); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(1.8); c.stroke()
    P(_pe_traza_rr(-4, -46, 18, 13, 4), _mezcla(b, osc, 0.4), (-4, -46, 14, -33)); P(_pe_elipse(50, 30, 7, 5.5), "FFF3B0", (43, 24, 57, 36), 1.4)
    w = math.cos(t * 34); P(_pe_traza_rr(5 - 88 * abs(w) - 8, -53, 176 * abs(w) + 16, 4.4, 2.2), "DDE4FF", (-90, -53, 100, -48), 1.2); c.save(); c.translate(5, -51); c.scale(96, 7); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0.9, 0.95, 1, 0.28); c.fill()
    if int(t * 3) % 2: F.g.arc(-92, -38, 5, 0, 6.3); F.g.set_source_rgba(1, 0.2, 0.25, 0.9); F.g.fill(); c.arc(-92, -38, 3.5, 0, 6.3); c.set_source_rgba(1, 0.3, 0.35, 1); c.fill()
    F.restore()
def lancha(F, x, y, tam=700, col="rojo", t=0.0, k=1.0, a=1.0, vel=1.0, voltea=False, quien=None, copiloto=None):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = _ob_col(col); luz, osc, li = _ob_tonos(b); v = min(1.0, abs(vel)); sal = abs(math.sin(t * 3.4)) * 9 * v; sx, sy, ro = _entrada(k); F.save(); [(q.translate(x, y), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.8, br=False: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br)
    for i in range(16):                                        # estela de espuma
        u = (t * 1.6 + i / 16) % 1; c.arc(-82 - 66 * u, -3 - 30 * math.sin(math.pi * u) * (0.4 + _ez(1, i)) * v, 4 + 11 * u, 0, 6.3); c.set_source_rgba(0.93, 1, 1, 0.85 * (1 - u)); c.fill()
    F.save(); [(q.translate(0, -sal), q.rotate(-0.10 * v + 0.05 * math.sin(t * 3.4) * v)) for q in F.both()]; s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
    P(_pe_traza_rr(-98, -34, 14, 26, 4), "3A3F5C", (-98, -34, -84, -8)); [P(_pe_traza_rr(px - 7, -52, 13, 26, 5), "FFF3E0", (px - 7, -52, px + 6, -26)) for px in (-50, -18)]
    for f, px in ((copiloto, -38), (quien, -5)):
        if f:
            rs = RETRO.get("sprite", True); RETRO["sprite"] = False
            try: f(F, px, 3, 74)
            finally: RETRO["sprite"] = rs
    _SIN_SOMBRA[0] = s0; vd = lambda q: (q.move_to(18, -30), q.line_to(8, -52), q.line_to(12, -53), q.line_to(40, -30), q.close_path()); vd(c); c.set_source_rgba(0.7, 0.95, 1, 0.6); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2.2); c.stroke()
    cu = lambda q: (q.move_to(-88, -34), q.line_to(40, -32), q.curve_to(66, -32, 90, -36, 104, -42), q.curve_to(94, -16, 70, 2, 40, 6), q.line_to(-74, 6), q.curve_to(-86, -2, -90, -20, -88, -34), q.close_path()); P(cu, b, (-90, -42, 104, 6), 2.2)
    _recorte(c, cu, lambda q: (q.move_to(-100, -20), q.curve_to(0, -14, 70, -18, 110, -34), q.line_to(110, 20), q.line_to(-100, 20), q.close_path(), q.set_source(lgrad(0, -20, 0, 6, [(0, hx("FFFFFF")), (1, hx("B4C4E8"))])), q.fill())); _recorte(c, cu, lambda q: _ob_brillo_pasa(q, (-90, -42, 104, 6), t)); F.restore()
    for i in range(12):                                        # agua que corta la proa
        u = (t * 2 + i / 12) % 1; c.arc(66 - 120 * u, 4 - 7 * math.sin(math.pi * u) * v, 3 + 4 * u, 0, 6.3); c.set_source_rgba(0.95, 1, 1, 0.9 * (1 - u)); c.fill()
    rrect(c, -104, 1, 190, 9, 4.5); c.set_source_rgba(0.9, 1, 1, 0.75); c.fill(); F.restore()

# 3) PERSONAS NUEVAS (arquetipos genéricos): "policia" "ladron" "ladrona" "turista". Son el oficio de siempre (gorra y placa lisa; antifaz y
#    playera a rayas; camisa de flores y cámara), nunca los protagonistas de un juego. Gestos nuevos para todos: "maneja" y "corre" (con camina=1).
OFICIOS.update(policia=dict(ropa=hx("3D5BC4"), ropa2=hx("2A3468"), som="gorra_policia", prop="silbato", piel="morena", pelo="negro"), ladron=dict(ropa=hx("F2EFEA"), ropa2=hx("3A3F5C"), som="gorro_antifaz", prop="botin", piel="clara", pelo="cafe"),
               ladrona=dict(ropa=hx("F2EFEA"), ropa2=hx("4A3A6E"), som="antifaz", prop=None, piel="media", pelo="rojo"), turista=dict(ropa=hx("12B5A6"), ropa2=hx("F0C27A"), som="sombrero_paja", prop="camara", piel="clara", pelo="rubio"))
_LARGO = {"ladrona"}
def _ropa_nueva(c, oficio, ropa, ropa2):
    if oficio in ("ladron", "ladrona"):
        for yy in range(-52, -14, 9): c.move_to(-23, yy + 1); c.curve_to(-8, yy + 4, 8, yy + 4, 23, yy + 1); c.set_source_rgba(*hx("2E2A4A" if oficio == "ladron" else "C22E5E")); c.set_line_width(4.4); c.stroke()
        c.rectangle(-22, -18, 44, 5); c.set_source_rgba(0.2, 0.13, 0.2, 1); c.fill()
    elif oficio == "policia":
        c.move_to(-8, -55); c.line_to(0, -45); c.line_to(8, -55); c.close_path(); c.set_source_rgba(*_mezcla(ropa, (1, 1, 1), 0.55), 1); c.fill(); c.move_to(-1.8, -50); c.line_to(1.8, -50); c.line_to(2.6, -32); c.line_to(0, -29); c.line_to(-2.6, -32); c.close_path(); c.set_source_rgba(0.1, 0.1, 0.24, 1); c.fill()
        c.rectangle(-22, -23, 44, 5.5); c.set_source_rgba(0.1, 0.09, 0.18, 1); c.fill(); c.rectangle(-4, -23.5, 8, 6.5); c.set_source_rgba(*hx("FFC23A")); c.fill(); _estrella_camino(c, 11, -41, 5.5); c.set_source_rgba(*hx("FFC23A")); c.fill_preserve(); c.set_source_rgba(0.35, 0.2, 0.05, 1); c.set_line_width(0.8); c.stroke(); c.rectangle(-16, -44, 9, 7); c.set_source_rgba(*_mezcla(ropa, (0, 0, 0.1), 0.35), 1); c.fill()
    elif oficio == "turista":
        for i, (px, py) in enumerate(((-14, -46), (12, -48), (-4, -36), (15, -32), (-15, -27), (4, -21))):
            for j in range(5): an = j * 1.257 + i; c.arc(px + 2.7 * math.cos(an), py + 2.7 * math.sin(an), 2.1, 0, 6.3); c.set_source_rgba(*hx(("FFE36A", "FF7FA8", "FFFFFF")[i % 3])); c.fill()
            c.arc(px, py, 1.5, 0, 6.3); c.set_source_rgba(*hx("F0762E")); c.fill()
        c.move_to(0, -54); c.line_to(0, -14); c.set_source_rgba(*_mezcla(ropa, (0, 0.1, 0.1), 0.4), 1); c.set_line_width(1.3); c.stroke(); c.move_to(-15, -54); c.line_to(0, -32); c.line_to(15, -54); c.set_source_rgba(0.2, 0.12, 0.2, 1); c.set_line_width(1.8); c.stroke()
def _antifaz(c, lw, hy):
    c.push_group(); _pieza(c, lambda q: (q.move_to(-20.5, hy - 5), q.curve_to(-10, hy - 9, 10, hy - 9, 20.5, hy - 5), q.curve_to(22, hy + 4, 14, hy + 11, 6, hy + 8), q.curve_to(3, hy + 6, -3, hy + 6, -6, hy + 8), q.curve_to(-14, hy + 11, -22, hy + 4, -20.5, hy - 5), q.close_path()), hx("2A2444")[:3], (-21, hy - 9, 21, hy + 10), lw=lw * 0.8, brillo=False)
    c.set_operator(cairo.OPERATOR_CLEAR); [(c.save(), c.translate(sd * 8.4, hy + 1.2), c.scale(6.6, 6.9), c.arc(0, 0, 1, 0, 6.3), c.restore(), c.fill()) for sd in (-1, 1)]; c.pop_group_to_source(); c.paint()
_pe_sombrero0 = _pe_sombrero
def _pe_sombrero(c, som, lw, t, pelo):
    P = _pieza; hy = -74
    if som == "gorra_policia":
        P(c, lambda q: (q.move_to(-21, hy - 10), q.curve_to(-32, hy - 22, -24, hy - 33, 0, hy - 33), q.curve_to(24, hy - 33, 32, hy - 22, 21, hy - 10), q.close_path()), hx("3D5BC4"), (-30, hy - 33, 30, hy - 10), lw=lw); P(c, _pe_traza_rr(-21, hy - 15, 42, 6.5, 2), hx("1E2448"), (-21, hy - 15, 21, hy - 8), lw=lw * 0.8, brillo=False)
        P(c, lambda q: (q.move_to(-20, hy - 9), q.curve_to(-12, hy - 1, 12, hy - 1, 20, hy - 9), q.close_path()), hx("2A2F55"), (-20, hy - 9, 20, hy - 2), lw=lw * 0.8, brillo=False); c.new_path(); _estrella_camino(c, 0, hy - 21, 6.2); c.set_source_rgba(*hx("FFC23A")); c.fill_preserve(); c.set_source_rgba(0.35, 0.2, 0.05, 1); c.set_line_width(1); c.stroke()
    elif som == "gorro_antifaz":
        _antifaz(c, lw, hy); P(c, lambda q: (q.move_to(-23, hy - 7), q.curve_to(-25, hy - 36, 25, hy - 36, 23, hy - 7), q.close_path()), hx("4A4F7A"), (-24, hy - 32, 24, hy - 7), lw=lw); P(c, _pe_traza_rr(-25, hy - 13, 50, 8, 3.5), hx("6A70A4"), (-25, hy - 13, 25, hy - 5), lw=lw * 0.8, brillo=False)
        for i in range(8): c.move_to(-20 + i * 5.7, hy - 12); c.line_to(-20 + i * 5.7, hy - 6); c.set_source_rgba(0.2, 0.2, 0.4, 0.7); c.set_line_width(1); c.stroke()
    elif som == "antifaz":
        _antifaz(c, lw, hy); m = math.sin(t * 3) * 2
        for dy in (0, 4): _cr_pincel(c, lambda q, dy=dy: (q.move_to(21, hy + 1), q.curve_to(28, hy + dy, 31 + m, hy + 5 + dy, 36 + m, hy + 3 + dy * 1.8)), 2.6, hx("2A2444")[:3], *_ob_tonos(hx("2A2444")[:3]), 0.8)
        P(c, lambda q: (q.move_to(-22, hy - 2), q.curve_to(-25, hy - 27, 20, hy - 34, 22, hy - 4), q.curve_to(14, hy - 17, 2, hy - 17, -6, hy - 18), q.curve_to(-10, hy - 12, -17, hy - 9, -22, hy - 2), q.close_path()), pelo, (-23, hy - 29, 23, hy - 2), lw=lw * 0.9)
    elif som == "sombrero_paja":
        P(c, _pe_elipse(0, hy - 11, 35, 8), hx("F2CF86"), (-35, hy - 19, 35, hy - 3), lw=lw, brillo=False); P(c, lambda q: (q.move_to(-19, hy - 12), q.curve_to(-20, hy - 37, 20, hy - 37, 19, hy - 12), q.close_path()), hx("FBE2A6"), (-19, hy - 33, 19, hy - 12), lw=lw); P(c, _pe_traza_rr(-19.5, hy - 18, 39, 6, 2), hx("FF5D73"), (-19, hy - 18, 19, hy - 12), lw=lw * 0.7, brillo=False)
        for i in range(9): c.move_to(-30 + i * 7.5, hy - 8); c.line_to(-27 + i * 6.8, hy - 5.5); c.set_source_rgba(0.6, 0.42, 0.15, 0.6); c.set_line_width(1); c.stroke()
    else: _pe_sombrero0(c, som, lw, t, pelo)
_pe_prop0 = _pe_prop
def _pe_prop(c, prop, x, y, lw, t, arriba=False):
    P = _pieza
    if prop == "botin":                                        # costalito de dinero
        c.save(); c.translate(x + 3, y + 2); c.rotate(0.06 * math.sin(t * 5)); v = hx("6FD98A")[:3]; P(c, lambda q: (q.move_to(-4, -4), q.curve_to(-18, 6, -16, 25, 0, 25), q.curve_to(16, 25, 18, 6, 4, -4), q.close_path()), v, (-15, -4, 15, 25), lw=lw); P(c, lambda q: (q.move_to(-4, -4), q.line_to(-8, -12), q.line_to(0, -9), q.line_to(8, -12), q.line_to(4, -4), q.close_path()), v, (-8, -12, 8, -4), lw=lw * 0.8, brillo=False); P(c, _pe_traza_rr(-5.5, -6, 11, 3.6, 1.6), hx("FFC23A"), (-5, -6, 5, -2), lw=lw * 0.6, brillo=False); font(c, 17); e = c.text_extents("$"); c.move_to(-e.x_advance / 2, 17); c.text_path("$"); c.set_source_rgba(0.06, 0.3, 0.16, 1); c.fill(); c.restore()
    elif prop == "silbato":                                    # macana corta
        c.save(); c.translate(x, y); c.rotate(2.6 if not arriba else 0.3); P(c, _pe_traza_rr(-2.8, -30, 5.6, 36, 2.8), hx("3A3F5C"), (-3, -30, 3, 6), lw=lw * 0.8, brillo=False); P(c, _pe_traza_rr(-4, -2, 8, 4, 1.6), hx("8E9AB8"), (-4, -2, 4, 2), lw=lw * 0.6, brillo=False); c.restore()
    elif prop == "camara":
        c.save(); c.translate(0, -33); P(c, _pe_traza_rr(-5, -10, 10, 6, 2), hx("3A3F5C"), (-5, -10, 5, -4), lw=lw * 0.7, brillo=False); P(c, _pe_traza_rr(-12, -7, 24, 15, 3), hx("4E5478"), (-12, -7, 12, 8), lw=lw * 0.9, brillo=False); P(c, _pe_elipse(0, 0.5, 6, 6), hx("B8C4E0"), (-6, -6, 6, 7), lw=lw * 0.7, brillo=False); c.arc(0, 0.5, 3.8, 0, 6.3); c.set_source_rgba(0.1, 0.2, 0.45, 1); c.fill(); c.arc(-1.3, -1, 1.2, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); c.rectangle(6.5, -5, 3.5, 2.5); c.set_source_rgba(1, 0.4, 0.4, 1); c.fill(); c.restore()
    else: _pe_prop0(c, prop, x, y, lw, t, arriba)
def _melena(c, pe, lw, t, hy):                                # pelo largo, detrás del cuerpo
    m = math.sin(t * 2.3) * 2
    _pieza(c, lambda q: (q.move_to(-20, hy - 12), q.curve_to(-32, hy + 6, -27 + m, hy + 28, -30 + m, hy + 38), q.curve_to(-18 + m, hy + 42, -8, hy + 34, 0, hy + 34), q.curve_to(8, hy + 34, 18 + m, hy + 42, 30 + m, hy + 38), q.curve_to(27 + m, hy + 28, 32, hy + 6, 20, hy - 12), q.close_path()), _mezcla(pe, (0.1, 0, 0.1), 0.15), (-32, hy - 12, 32, hy + 42), lw=lw, brillo=False)

@contextmanager
def _paso(c, j):
    """animal de frente que camina: levanta un pie y luego el otro"""
    c.save()
    if _PATAS[0]: c.translate(0, -0.13 * _PATAS[0] * max(0.0, math.sin(_PATAS[1] * 10 + j * math.pi)))
    try: yield
    finally: c.restore()

# 4) ANIMALES NUEVOS (los reales, para la costa tropical): "cocodrilo" "flamenco" "tiburon"
ANIMAL_COLORES.update(cocodrilo=hx("6C9A3E"), flamenco=hx("FF7F9E"), tiburon=hx("6F8FB0")); _AN_PALETA.update(cocodrilo=("E9E3A6", "3F6428", "FFFFFF", "A8C46A"), flamenco=("FFC2CC", "D94F74", "2A2238", "FFE9D6"), tiburon=("F1F5FA", "3E5878", "FFFFFF", "B8485A"))
def _an_cocodrilo(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 2.2 + fase) * nada; cr, os2 = hx("E9E3A6")[:3], hx("3F6428")[:3]; ab = {"sorpresa": 0.2, "enojo": 0.16, "feliz": 0.07 + 0.05 * max(0, math.sin(t * 2.4))}.get(cara, 0.04)
    co = lambda q: (q.move_to(0.3, 0.9), q.curve_to(0.85, 0.98, 1.16, 0.72, 1.2, 0.2 + 0.1 * mov), q.curve_to(1.0, 0.42, 0.78, 0.42, 0.42, 0.38), q.close_path()); _pieza(c, co, base, (0.3, 0.1, 1.2, 0.95), lw=0.035, brillo=False)
    for i, (px, py) in enumerate(((0.62, 0.42), (0.82, 0.41), (1.0, 0.36))): _an_rasgo(c, lambda q: (q.move_to(px - 0.1, py + 0.03), q.line_to(px + 0.03, py - 0.17), q.line_to(px + 0.1, py), q.close_path()), os2, (px - 0.1, py - 0.17, px + 0.1, py), 0.022)
    cu = _an_pera(0.5, 0.0); _pieza(c, cu, base, (-0.65, 0, 0.65, 0.95), lw=0.035, brillo=False); _an_panza(c, cu, cr, (0, 0.62, 0.33, 0.42)); _recorte(c, _elipse(0, 0.62, 0.33, 0.42), lambda q: [(q.move_to(-0.4, yy), q.curve_to(-0.1, yy + 0.04, 0.1, yy + 0.04, 0.4, yy), q.set_source_rgba(*_mezcla(cr, os2, 0.35), 1), q.set_line_width(0.022), q.stroke()) for yy in (0.36, 0.5, 0.64, 0.78)])
    for j, sd in enumerate((-1, 1)):
        with _paso(c, j): _an_rasgo(c, _pe_traza_rr(sd * 0.42 - 0.17, 0.74, 0.34, 0.23, 0.11), _mezcla(base, osc, 0.2), (sd * 0.44 - 0.15, 0.6, sd * 0.44 + 0.15, 0.97), 0.03); [(_elipse(sd * 0.42 + dx, 0.93, 0.04, 0.035)(c), c.set_source_rgba(*cr, 1), c.fill()) for dx in (-0.09, 0, 0.09)]
    for sd in (-1, 1): _an_rasgo(c, _elipse(sd * 0.3, -0.82, 0.21, 0.21), base, (sd * 0.3 - 0.21, -1.03, sd * 0.3 + 0.21, -0.61), 0.032)          # bultos de los ojos
    _pieza(c, _elipse(0, -0.58, 0.56, 0.34), base, (-0.56, -0.92, 0.56, -0.24), lw=0.035); man = lambda q: rrect(q, -0.5, -0.26 + ab, 1.0, 0.32, 0.15); _an_rasgo(c, man, _mezcla(cr, base, 0.35), (-0.5, -0.26 + ab, 0.5, 0.06 + ab), 0.032)
    if ab > 0.05: rrect(c, -0.45, -0.26, 0.9, 0.16 + ab, 0.08); c.set_source_rgba(0.45, 0.08, 0.16, 1); c.fill()
    for i in range(6): xx = -0.39 + i * 0.156; c.move_to(xx - 0.045, -0.06 + ab); c.line_to(xx, -0.16 + ab); c.line_to(xx + 0.045, -0.06 + ab); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    ho = lambda q: rrect(q, -0.56, -0.56, 1.12, 0.4, 0.18); _pieza(c, ho, _mezcla(base, luz, 0.12), (-0.56, -0.56, 0.56, -0.16), lw=0.035)
    for i in range(7): xx = -0.45 + i * 0.15; c.move_to(xx - 0.045, -0.17); c.line_to(xx, -0.06); c.line_to(xx + 0.045, -0.17); c.close_path(); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); c.set_source_rgba(*linea, 1); c.set_line_width(0.012); c.stroke()
    for sd in (-1, 1): _elipse(sd * 0.13, -0.46, 0.045, 0.032)(c); c.set_source_rgba(*linea, 1); c.fill()
    _an_ojos(c, 0.3, -0.83, 0.135, mira, parp, iris, cara); _an_mejillas(c, 0.43, -0.3, 0.08, cara)
def _an_flamenco(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 1.8 + fase) * nada; ne, ro, cr = hx("2A2238")[:3], hx("D94F74")[:3], hx("FFE9D6")[:3]; bo = (_mezcla(ro, (1, 1, 1), 0.2), _ob_tonos(ro)[1], _ob_tonos(ro)[2])
    with _pata(c, 0.02, 0.3, 0, 0.7): _cr_pincel(c, lambda q: (q.move_to(0.02, 0.3), q.line_to(0.04, 0.92)), 0.055, ro, *bo, 0.024); _an_rasgo(c, lambda q: (q.move_to(-0.1, 0.97), q.curve_to(-0.02, 0.86, 0.1, 0.86, 0.2, 0.97), q.close_path()), ro, (-0.1, 0.86, 0.2, 0.97), 0.02)
    if _PATAS[0]:
        with _pata(c, 0.2, 0.3, 1, 0.7): _cr_pincel(c, lambda q: (q.move_to(0.2, 0.3), q.line_to(0.22, 0.92)), 0.055, ro, *bo, 0.024)
    else: _cr_pincel(c, lambda q: (q.move_to(0.22, 0.26), q.line_to(0.34, 0.56 + 0.01 * mov), q.line_to(0.08, 0.66)), 0.055, ro, *bo, 0.024)          # la otra pata doblada, como descansan
    for i, an in enumerate((0.95, 1.2, 1.45)): c.save(); c.translate(0.5, 0.02); c.rotate(an + 0.04 * mov); _an_rasgo(c, _elipse(0, -0.2, 0.09, 0.26), (ro, base, ro)[i], (-0.09, -0.46, 0.09, 0.06), 0.026); c.restore()
    cu = lambda q: (q.move_to(-0.46, 0.06), q.curve_to(-0.42, -0.24, 0.3, -0.34, 0.62, -0.04), q.curve_to(0.66, 0.24, 0.3, 0.42, 0.0, 0.4), q.curve_to(-0.28, 0.4, -0.48, 0.26, -0.46, 0.06), q.close_path()); _pieza(c, cu, base, (-0.46, -0.3, 0.64, 0.42), lw=0.035, brillo=False)
    _cr_pincel(c, lambda q: (q.move_to(-0.3, 0.08), q.curve_to(-0.74, -0.02, -0.56, -0.4, -0.3, -0.5), q.curve_to(-0.06, -0.6, -0.12, -0.8, -0.24, -0.92 + 0.01 * mov)), 0.17, base, luz, osc, linea, 0.034)
    al = lambda q: (q.move_to(-0.16, -0.06), q.curve_to(0.1, -0.24, 0.46, -0.16, 0.58, 0.04), q.curve_to(0.5, 0.1, 0.44, 0.1, 0.4, 0.16), q.curve_to(0.32, 0.14, 0.26, 0.18, 0.22, 0.24), q.curve_to(0.04, 0.26, -0.14, 0.14, -0.16, -0.06), q.close_path()); _an_rasgo(c, al, _mezcla(base, ro, 0.4), (-0.16, -0.2, 0.58, 0.26), 0.028)
    for i in range(3): c.move_to(0.02 + i * 0.13, 0.0); c.curve_to(0.06 + i * 0.13, 0.08, 0.14 + i * 0.12, 0.1, 0.22 + i * 0.11, 0.07); c.set_source_rgba(*_mezcla(base, osc, 0.5), 0.8); c.set_line_width(0.022); c.stroke()
    _an_rasgo(c, lambda q: (q.move_to(-0.42, -1.12), q.curve_to(-0.7, -1.16, -0.84, -0.98, -0.8, -0.72), q.curve_to(-0.7, -0.74, -0.62, -0.86, -0.42, -0.88), q.close_path()), cr, (-0.82, -1.14, -0.42, -0.72), 0.03); _recorte(c, lambda q: (q.move_to(-0.42, -1.12), q.curve_to(-0.7, -1.16, -0.84, -0.98, -0.8, -0.72), q.curve_to(-0.7, -0.74, -0.62, -0.86, -0.42, -0.88), q.close_path()), lambda q: (q.rectangle(-1, -0.93, 0.36, 0.4), q.set_source_rgba(*ne, 1), q.fill()))
    _pieza(c, _elipse(-0.28, -1.0, 0.27, 0.245), base, (-0.55, -1.25, -0.01, -0.75), lw=0.034); c.save(); c.translate(-0.28, -1.03); _an_ojos(c, 0.115, 0, 0.088, mira, parp, iris, cara); c.restore()
    [(_elipse(-0.28 + dx, -0.89, 0.04, 0.022)(c), c.set_source_rgba(1, 0.25, 0.45, 0.6), c.fill()) for dx in (-0.16, 0.16)]
    for i, an in enumerate((-0.35, 0.05, 0.45)): c.save(); c.translate(-0.24, -1.22); c.rotate(an + 0.1 * mov); _an_rasgo(c, _elipse(0, -0.05, 0.034, 0.085), ro, (-0.03, -0.13, 0.03, 0.04), 0.018); c.restore()
def _an_tiburon(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 4.2 + fase) * nada; bl = hx("F1F5FA")[:3]; ab = 0.16 if cara in ("sorpresa", "enojo") else 0.09
    c.save(); c.translate(0.62, 0.22); c.rotate(0.16 * mov); _pieza(c, lambda q: (q.move_to(-0.1, -0.12), q.curve_to(0.1, -0.2, 0.24, -0.4, 0.36, -0.62), q.curve_to(0.42, -0.36, 0.34, -0.14, 0.26, 0.0), q.curve_to(0.36, 0.12, 0.4, 0.3, 0.34, 0.42), q.curve_to(0.2, 0.32, 0.06, 0.14, -0.1, 0.12), q.close_path()), base, (-0.1, -0.62, 0.42, 0.42), lw=0.035, brillo=False); c.restore()
    _an_rasgo(c, lambda q: (q.move_to(-0.06, -0.28), q.curve_to(0.06, -0.5, 0.16, -0.72, 0.32, -0.82), q.curve_to(0.3, -0.56, 0.34, -0.36, 0.44, -0.2), q.close_path()), _mezcla(base, osc, 0.15), (-0.06, -0.82, 0.44, -0.2), 0.034)
    cu = lambda q: (q.move_to(-0.98, 0.06), q.curve_to(-0.86, -0.34, -0.3, -0.46, 0.1, -0.34), q.curve_to(0.42, -0.24, 0.6, 0.0, 0.72, 0.16), q.curve_to(0.6, 0.4, 0.2, 0.62, -0.2, 0.62), q.curve_to(-0.62, 0.62, -0.98, 0.42, -0.98, 0.06), q.close_path()); _pieza(c, cu, base, (-0.98, -0.42, 0.72, 0.62), lw=0.036)
    _recorte(c, cu, lambda q: (q.move_to(-1.1, 0.2), q.curve_to(-0.6, 0.1, 0.1, 0.26, 0.8, 0.2), q.line_to(0.8, 0.9), q.line_to(-1.1, 0.9), q.close_path(), q.set_source_rgba(*bl, 1), q.fill())); bo = lambda q: (q.move_to(-0.86, 0.2), q.curve_to(-0.66, 0.26, -0.46, 0.24, -0.3, 0.12), q.curve_to(-0.34, 0.3 + ab, -0.66, 0.36 + ab, -0.86, 0.2), q.close_path()); bo(c); c.set_source_rgba(*hx("8E2A40")); c.fill_preserve(); c.set_source_rgba(*linea, 1); c.set_line_width(0.028); c.stroke()
    def di(q):
        for i in range(6): u = i / 5; xx = lerp(-0.8, -0.38, u); yy = 0.235 + 0.02 * math.sin(math.pi * u) - 0.07 * u ** 3; q.move_to(xx - 0.04, yy - 0.02); q.line_to(xx, yy + 0.075); q.line_to(xx + 0.04, yy - 0.02); q.close_path()
        q.set_source_rgba(1, 1, 1, 1); q.fill()
    _recorte(c, bo, di)
    for i in range(3): c.move_to(0.0 + i * 0.09, -0.06); c.curve_to(-0.04 + i * 0.09, 0.04, -0.03 + i * 0.09, 0.12, 0.02 + i * 0.09, 0.2); c.set_source_rgba(*osc, 0.8); c.set_line_width(0.028); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.save(); c.translate(-0.02, 0.36); c.rotate(0.2 + 0.14 * mov); _an_rasgo(c, lambda q: (q.move_to(-0.14, 0), q.curve_to(0.06, 0.14, 0.2, 0.36, 0.34, 0.42), q.curve_to(0.34, 0.2, 0.24, 0.04, 0.14, -0.06), q.close_path()), _mezcla(base, osc, 0.1), (-0.14, -0.06, 0.34, 0.42), 0.032); c.restore()
    c.save(); c.translate(-0.56, -0.08); _cr_ojo(c, 0, 0, 0.13, mira, parp, iris, cara if cara in ("contento", "concentrado", "mareado") else "neutral", -1); c.restore(); c.set_source_rgba(*iris, 1); c.set_line_width(0.045); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if cara in ("enojo", "concentrado", "neutral"): c.move_to(-0.74, -0.28); c.line_to(-0.44, -0.2); c.stroke()
    elif cara == "sorpresa": c.move_to(-0.7, -0.31); c.curve_to(-0.6, -0.37, -0.5, -0.36, -0.44, -0.3); c.stroke()
_AN_NUEVOS.update({n: globals()["_an_" + n] for n in ("cocodrilo", "flamenco", "tiburon")})
def _an_pies(c, col, dx=0.24, rx=0.18, y=0.93):              # (0c) ratón, ardilla y los demás de pies redondos ya mueven las patas con camina=1
    for j, sd in enumerate((-1, 1)):
        with _paso(c, j): _an_rasgo(c, _elipse(sd * dx, y, rx, 0.085), col, (sd * dx - rx, y - 0.09, sd * dx + rx, y + 0.09), 0.026)

# 5) ESCENARIOS NUEVOS: "playa" (atardecer tropical: sol, mar que brilla, hoteles con neón y palmeras) y "autopista" (carretera de noche junto al
#    mar con ciudad al fondo; "mar" = mar abierto para lancha() con y_agua = piso; usa x=700*lt para que pasen las palmeras y la línea; el coche va en y_suelo = piso + 190). Ciudad tropical inventada.
_ESC_PAL.update(playa=("1B0B4E", "FF7B6E", "FFD98A", "7A3C96", "4E2478", "2A1150", "E9A866", "FFE3AE"), autopista=("0A0A34", "B0428E", "FF9AC2", "3A2A78", "2A1C5E", "170F3E", "262A48", "8C93C8"),
                mar=("1B0B4E", "FF7B6E", "FFD98A", "7A3C96", "4E2478", "2A1150", "2B2A86", "FFC9B0"))
def _palmera(c, xx, b, h, col, lz, t, n, w=1.0):
    m = 10 * math.sin(t * 1.2 + n) * h / 500; d = (1 if n % 2 else -1) * h * 0.14; tx, ty = xx + d + m, b - h; c.set_line_cap(cairo.LINE_CAP_ROUND)
    tr = _mezcla(col, lz, 0.14); c.move_to(xx - 17 * w, b); c.curve_to(xx - 8 * w, b - h * 0.4, tx - 10 * w, b - h * 0.7, tx - 6 * w, ty); c.line_to(tx + 7 * w, ty); c.curve_to(tx + 6 * w, b - h * 0.7, xx + 12 * w, b - h * 0.4, xx + 17 * w, b); c.close_path(); c.set_source_rgba(*tr, 1); c.fill()
    for i in range(1, 9): u = i / 9; yy = b - h * u; xm = xx + d * u * u * 0.9 + m * u * u; c.move_to(xm - 11 * w, yy); c.line_to(xm + 11 * w, yy - 5); c.set_source_rgba(*_mezcla(col, (0, 0, 0.05), 0.4), 0.8); c.set_line_width(4 * w); c.stroke()
    for i, u in enumerate((-0.28, 0.3, -1.0, 1.0, -0.62, 0.66, -0.9, 0.88)):              # hojas en arco con flecos
        L = h * (0.46 if i < 6 else 0.36); baja = 0.16 if i >= 6 else 0.0; ex, ey = tx + L * u, ty + L * (0.50 * u * u - 0.24 + baja) + m * 0.6; qx, qy = tx + L * 0.5 * u, ty - L * (0.46 - 0.2 * abs(u) - baja * 1.5)
        pts = [((1 - v) ** 2 * tx + 2 * v * (1 - v) * qx + v * v * ex, (1 - v) ** 2 * ty + 2 * v * (1 - v) * qy + v * v * ey) for v in [z / 9 for z in range(10)]]; cc = _mezcla(col, lz, 0.06 + 0.16 * (u < 0) + 0.08 * (i < 2))
        c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]
        for z in range(8, 0, -1): fl = L * 0.21 * math.sin(math.pi * (0.12 + 0.8 * z / 9)); dx = L * 0.05 * (1 if u > 0 else -1); c.line_to(pts[z][0] + dx, pts[z][1] + fl); c.line_to(pts[z][0] - dx * 0.4, pts[z][1] + fl * 0.35)
        c.close_path(); c.set_source_rgba(*cc, 1); c.fill(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.set_source_rgba(*_mezcla(cc, lz, 0.28), 1); c.set_line_width(4.5 * w); c.stroke()
    for dx in (-9, 8): c.arc(tx + dx * w, ty + 10 * w, 10 * w, 0, 6.3); c.set_source_rgba(*_mezcla(col, (0.6, 0.25, 0.1), 0.35), 1); c.fill()
def _sol(c, g, x, y, r, al=0.0):
    c.set_source(rgrad(x, y, r * 0.9, r * 2.6, [(0, (1, 0.75, 0.45, 0.55)), (1, (1, 0.6, 0.5, 0))])); c.arc(x, y, r * 2.6, 0, 6.3); c.fill(); c.arc(x, y, r, 0, 6.3); c.set_source(lgrad(0, y - r, 0, y + r, [(0, hx("FFF2A8")), (0.5, hx("FFB45C")), (1, hx("FF5F8A"))])); c.fill()
def _mar(c, t, y0, y1, p, x, sol):
    c.set_source(lgrad(0, y0, 0, y1, [(0, hx("FF9A7E")), (0.25, hx("B04E9C")), (1, hx("2B2A86"))])); c.rectangle(-500, y0, W + 1000, y1 - y0); c.fill(); c.set_line_cap(cairo.LINE_CAP_ROUND); n = max(4, int((y1 - y0) / 15))
    for j in range(n):                                         # destellos: más juntos bajo el sol
        u = (j + 0.5) / n; yy = lerp(y0 + 4, y1 - 6, u)
        for i in range(5): ce = sol + 20 * math.sin(t * 1.6 + j) if i < 2 else ((_ez(i, j * 3) * 1700 - x * 0.1 - 300 + 30 * t) % 1700) - 310; w = (40 + 110 * _ez(i + 1, j)) * (0.5 + u) * (0.7 + 0.3 * math.sin(t * 3 + i * 2 + j)); c.move_to(ce - w / 2, yy); c.line_to(ce + w / 2, yy); c.set_source_rgba(1, 0.86, 0.6, 0.65 if i < 2 else 0.25); c.set_line_width(3 + 4 * u); c.stroke()
_NEON = ("3FF0E0", "FF6FB8", "FFD84A", "9D7BFF")
def _hotel(c, g, q, b, w, h, n, t, p, fuerte=1.0):
    """hotel de estilo art déco inventado: torre central, aletas y franjas de neón, sin letrero"""
    col = _mezcla(hx(("F2A7B5", "8FD6CF", "F4D08A", "B7A2E8")[n % 4])[:3], p["le"], 0.52); ne = hx(_NEON[n % 4])[:3]; nn = hx(_NEON[(n + 1) % 4])[:3]; y = b - h; rrect(c, q, y, w, h + 30, 16); c.set_source(lgrad(q, 0, q + w, 0, [(0, (*_mezcla(col, (1, 1, 1), 0.2), 1)), (1, (*_mezcla(col, p["ce"], 0.35), 1))])); c.fill()
    tw_ = w * 0.26; rrect(c, q + w / 2 - tw_ / 2, y - 78, tw_, h + 100, 12); c.set_source_rgba(*_mezcla(col, (1, 1, 1), 0.16), 1); c.fill(); on = 0.85 + 0.15 * math.sin(t * 7 + n * 2)
    for j in range(int((h - 50) // 62)):
        yy = y + 44 + j * 62; c.rectangle(q + 6, yy + 40, w - 12, 5); c.set_source_rgba(*_mezcla(ne, col, 0.35), 1); c.fill()
        for i in range(6):
            if i in (2, 3): continue
            on_ = _ez(i + n, j * 5 + i) > 0.35; rrect(c, q + 14 + i * (w - 28) / 6, yy, (w - 28) / 6 - 9, 32, 5); c.set_source_rgba(*(hx("FFE9A0")[:3] if on_ else _mezcla(p["ce"], (0.3, 0.4, 0.8), 0.25)), 1); c.fill()
    for dx in (-0.06, 0.06):
        for k_, lw_, al in ((c, 16, 0.22), (c, 6, 1.0), (g, 6, 0.3 * fuerte)): k_.move_to(q + w / 2 + dx * w, y - 56); k_.line_to(q + w / 2 + dx * w, b - 70); k_.set_source_rgba(*nn, al * on); k_.set_line_width(lw_); k_.set_line_cap(cairo.LINE_CAP_ROUND); k_.stroke()
    for k_, lw_, al in ((c, 18, 0.22), (c, 7, 1.0), (g, 7, 0.3 * fuerte)): k_.move_to(q + 12, y + 10); k_.line_to(q + w - 12, y + 10); k_.set_source_rgba(*ne, al * on); k_.set_line_width(lw_); k_.stroke()
def _es_playa(F, c, g, t, x, piso, rep, loma, p):
    hor = piso - 210; _sol(c, g, 560 - x * 0.02, hor - 60, 190)
    for i in range(5): xx = (_ez(0, i) * 1700 + t * 9 * (1 + i % 2) - x * 0.06) % 1700 - 300; yy = hor - 250 - 190 * _ez(1, i); rrect(c, xx, yy, 190 + 170 * _ez(2, i), 22, 11); c.set_source_rgba(1, 0.72, 0.72, 0.55); c.fill(); rrect(c, xx + 50, yy - 17, 130, 20, 10); c.fill()
    for i in range(4): xx = (300 + i * 130 + t * 34) % 1300 - 100; yy = hor - 300 + 40 * (i % 2) + 12 * math.sin(t + i); f = 12 * math.sin(t * 6 + i); c.move_to(xx - 26, yy - f); c.curve_to(xx - 12, yy - 14, xx - 4, yy - 6, xx, yy); c.curve_to(xx + 4, yy - 6, xx + 12, yy - 14, xx + 26, yy - f); c.set_source_rgba(*p["ce"], 0.85); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _mar(c, t, hor, piso + 20, p, x, 560 - x * 0.02)
    for n, q in rep(900, 0.16): [_hotel(c, g, q + dx, piso - 60, w, h, n * 3 + j, t, p) for j, (dx, w, h) in enumerate(((-60, 210, 330), (170, 180, 220), (640, 190, 270)))]
    d = 8 * math.sin(t * 1.3); c.move_to(-500, piso + 30)      # orilla con espuma
    for q in range(-500, W + 501, 40): c.line_to(q, piso - 26 + d + 9 * math.sin(q * 0.02 + t))
    c.line_to(W + 500, piso + 30); c.close_path(); c.set_source_rgba(1, 0.96, 0.92, 0.95); c.fill(); _es_suelo(c, piso, p, rep, piedras=False)
    for f, (yy, es) in enumerate(((80, 0.6), (180, 0.9), (310, 1.3), (480, 1.8))):       # dunas, conchas y estrellas de mar
        for n, q in rep(260 * es + 60, 0.8 + 0.2 * f):
            xx = q + 90 * _ez(f, n); w = 90 * es * (0.6 + _ez(f + 1, n)); c.move_to(xx - w, piso + yy); c.curve_to(xx - w * 0.4, piso + yy - 14 * es, xx + w * 0.4, piso + yy - 14 * es, xx + w, piso + yy); c.set_source_rgba(*_mezcla(p["su"], (0.35, 0.1, 0.3), 0.3 + 0.07 * f), 0.8); c.set_line_width(6 * es); c.stroke()
            if _ez(f + 2, n) > 0.72: c.save(); c.translate(xx, piso + yy + 30 * es); c.scale(1, 0.5); c.new_path(); _estrella_camino(c, 0, 0, 24 * es, n, 0.5); c.restore(); c.set_source_rgba(*hx("FF6F7E")); c.fill()
    for n, q in rep(760, 0.75): _palmera(c, q + 10, piso + 46, 600 + 130 * _ez(2, n), p["ce"], p["lz"], t, n * 2 + 1, 1.25); _palmera(c, q + 130, piso + 34, 420, _mezcla(p["ce"], p["me"], 0.4), p["lz"], t, n * 2, 0.9)
def _es_mar(F, c, g, t, x, piso, rep, loma, p):              # mar abierto con la ciudad a lo lejos: piso = línea de agua de la lancha
    hor = piso - 270; _sol(c, g, 620 - x * 0.02, hor - 50, 170)
    for i in range(5): xx = (_ez(0, i) * 1700 + t * 9 * (1 + i % 2) - x * 0.06) % 1700 - 300; yy = hor - 260 - 190 * _ez(1, i); rrect(c, xx, yy, 190 + 170 * _ez(2, i), 22, 11); c.set_source_rgba(1, 0.72, 0.72, 0.5); c.fill(); rrect(c, xx + 50, yy - 17, 130, 20, 10); c.fill()
    for n, q in rep(250, 0.05): _hotel(c, g, q, hor, 120 + 50 * _ez(1, n), 90 + 190 * _ez(0, n), n, t, p, 0.4)
    _mar(c, t, hor, H + 500, p, x, 620 - x * 0.02)
    for f, (yy, es, vel) in enumerate(((-150, 0.4, 0.3), (-70, 0.65, 0.55), (90, 1.0, 1.0), (230, 1.4, 1.35), (400, 1.9, 1.7))):      # olas con cresta, más grandes cerca
        for n, q in rep(330 * es + 120, vel):
            xx = q + 110 * _ez(f, n); w = 130 * es * (0.7 + 0.5 * _ez(f + 1, n)); y_ = piso + yy + 9 * es * math.sin(t * 2.2 + n + f); c.move_to(xx - w, y_); c.curve_to(xx - w * 0.5, y_ - 26 * es, xx + w * 0.3, y_ - 30 * es, xx + w, y_); c.curve_to(xx + w * 0.3, y_ - 13 * es, xx - w * 0.5, y_ - 10 * es, xx - w, y_); c.close_path(); c.set_source_rgba(0.85, 0.9, 1, 0.55); c.fill()
def _es_autopista(F, c, g, t, x, piso, rep, loma, p):
    for i in range(46): xx = (_ez(i, i * 3) * 1500 - x * 0.01) % 1500 - 200; yy = 180 + 560 * _ez(i + 2, i * 5); c.arc(xx, yy, 2 + 3 * _ez(i + 1, i), 0, 6.3); c.set_source_rgba(1, 0.95, 0.95, 0.3 + 0.5 * abs(math.sin(t + i))); c.fill()
    hor = piso - 120; _sol(c, g, 700 - x * 0.008, hor - 70, 150); _mar(c, t, hor, piso, p, x * 0.3, 700 - x * 0.008)
    for n, q in rep(230, 0.05): _hotel(c, g, q, piso - 70, 170 + 50 * _ez(1, n), 170 + 330 * _ez(0, n), n, t, p, 0.5)
    for n, q in rep(330, 0.28): _palmera(c, q, piso - 10, 300 + 90 * _ez(3, n), _mezcla(p["me"], p["ce"], 0.4), p["lz"], t, n, 0.75)
    for yy, hh, cc in ((-46, 14, "D7DCF5"), (-22, 10, "8E96C4")): c.rectangle(-500, piso + yy, W + 1000, hh); c.set_source_rgba(*hx(cc)); c.fill()             # barandal
    for n, q in rep(120, 1.0): rrect(c, q, piso - 54, 16, 60, 5); c.set_source_rgba(*hx("AEB6DC")); c.fill()
    c.set_source(lgrad(0, piso, 0, piso + 560, [(0, (*_mezcla(p["su"], p["bo"], 0.16), 1)), (0.35, (*p["su"], 1)), (1, (*_mezcla(p["su"], (0.02, 0.01, 0.08), 0.6), 1))])); c.rectangle(-500, piso, W + 1000, H + 900 - piso); c.fill(); c.rectangle(-500, piso, W + 1000, 20); c.set_source_rgba(*p["bo"], 1); c.fill()
    for n, q in rep(110, 1.0): c.rectangle(q, piso, 55, 20); c.set_source_rgba(*_mezcla(hx("FFD84A")[:3], p["bo"], 0.15), 1); c.fill()
    for yy, w, h_, paso, vel in ((84, 130, 10, 300, 1.0), (290, 230, 22, 470, 1.35)):
        for n, q in rep(paso, vel): c.move_to(q, piso + yy); c.line_to(q + w, piso + yy); c.line_to(q + w - h_, piso + yy + h_); c.line_to(q - h_, piso + yy + h_); c.close_path(); c.set_source_rgba(1, 0.96, 0.88, 0.9); c.fill()
    for f, (yy, vel) in enumerate(((50, 1.05), (170, 1.2), (250, 1.3), (400, 1.5), (520, 1.6))):                 # reflejos de neón en el asfalto
        for n, q in rep(400, vel): xx = q + 200 * _ez(f, n); w = 110 + 160 * _ez(f + 1, n); rrect(c, xx, piso + yy, w, 6 + f, 3 + f / 2); c.set_source_rgba(*hx(_NEON[(n + f) % 4])[:3], 0.20); c.fill()
    for n, q in rep(1150, 1.0): _palmera(c, q + 60, piso + 8, 640, p["ce"], p["lz"], t, n, 1.2)

# 6) OBJETOS Y EFECTOS de la semana: celular(F, x, y_suelo, tam=620, t, k, pantalla=f)  ·  billetes(F, t, n=14, x0, x1, y0, y1, fuerza=0→1)
#   celular: tam = alto; pantalla = lambda F, x, y, w, h: … dibuja dentro de la pantalla (x, y = esquina); sin ella sale una red social inventada
#   billetes: lluvia de billetes genéricos que giran al caer
def celular(F, x, y, tam=620, col="negro", t=0.0, k=1.0, a=1.0, pantalla=None, rot=0.0, vibra=0.0):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = _ob_col(col, "negro"); sx, sy, ro = _entrada(k); _ob_sombra(c, x, y, tam * 0.3 * k, tam * 0.035 * k, a); F.save(); [(q.translate(x, y), q.rotate(ro + rot + 0.03 * vibra * math.sin(t * 50)), q.scale(s * sx, s * sy)) for q in F.both()]
    _pieza(c, _pe_traza_rr(-50, -200, 100, 200, 15), b, (-50, -200, 50, 0), lw=2.2, brillo=False); rrect(c, -45, -194, 90, 188, 11); c.set_source_rgba(0.04, 0.03, 0.1, 1); c.fill(); F.save(); [(q.new_path(), rrect(q, -43, -192, 86, 184, 9.5), q.clip()) for q in F.both()]
    if pantalla: pantalla(F, -43, -192, 86, 184)
    else:
        c.set_source(lgrad(0, -192, 0, -8, [(0, hx("5B2BD6")), (1, hx("FF5F9E"))])); c.paint(); u = (t * 22) % 74
        for i in range(-1, 4):
            yy = -176 + i * 74 - u + 40; rrect(c, -37, yy, 74, 66, 6); c.set_source_rgba(1, 1, 1, 0.94); c.fill(); c.arc(-29, yy + 9, 5, 0, 6.3); c.set_source_rgba(*hx(_NEON[i % 4])); c.fill(); rrect(c, -21, yy + 6, 34, 5, 2.5); c.set_source_rgba(0.5, 0.48, 0.65, 1); c.fill(); rrect(c, -33, yy + 18, 66, 36, 4); c.set_source(lgrad(-33, yy + 18, 33, yy + 54, [(0, hx(_NEON[i % 4])), (1, hx(_NEON[(i + 1) % 4]))])); c.fill()
            h_ = 3.6 * (1 + 0.2 * math.sin(t * 6 + i)); c.move_to(-28, yy + 63); c.curve_to(-28 - h_ * 1.6, yy + 58, -28 - h_ * 0.7, yy + 54, -28, yy + 57.5); c.curve_to(-28 + h_ * 0.7, yy + 54, -28 + h_ * 1.6, yy + 58, -28, yy + 63); c.set_source_rgba(*hx("FF3D5E")); c.fill()
    F.restore(); rrect(c, -13, -189, 26, 6.5, 3.2); c.set_source_rgba(0.03, 0.02, 0.07, 1); c.fill(); c.save(); rrect(c, -43, -192, 86, 184, 9.5); c.clip(); c.move_to(-43, -110); c.line_to(18, -200); c.line_to(44, -200); c.line_to(-43, -70); c.close_path(); c.set_source_rgba(1, 1, 1, 0.10); c.fill(); c.restore(); rrect(F.g, -43, -192, 86, 184, 9.5); F.g.set_source_rgba(0.5, 0.35, 1, 0.12); F.g.fill(); F.restore()
def billetes(F, t, n=14, x0=40, x1=1040, y0=760, y1=1500, fuerza=1.0, tam=120):
    c = F.c; v = hx("6FD98A")[:3]; luz, osc, li = _ob_tonos(v)
    for i in range(n):
        u = (t * (0.22 + 0.14 * _ez(1, i)) + _ez(2, i)) % 1; al = min(1, u * 8, (1 - u) * 6) * min(1, max(0, fuerza * n - i))
        if al <= 0.02: continue
        z = 0.7 + 0.6 * _ez(3, i); c.save(); c.translate(lerp(x0, x1, _ez(0, i)) + 46 * math.sin(t * 2.2 + i * 2), lerp(y0, y1, u)); c.rotate(0.6 * math.sin(t * 1.9 + i)); g_ = math.cos(t * 3.4 + i * 1.3); c.scale(z * tam / 120, z * tam / 120 * (0.25 + 0.75 * abs(g_)))
        rrect(c, -60, -30, 120, 60, 7); c.set_source_rgba(*(_mezcla(v, (1, 1, 1), 0.25) if g_ > 0 else _mezcla(v, osc, 0.25)), al); c.fill_preserve(); c.set_source_rgba(*li, al); c.set_line_width(6); c.stroke(); rrect(c, -50, -21, 100, 42, 4); c.set_source_rgba(*_mezcla(v, osc, 0.5), al); c.set_line_width(3); c.stroke(); c.arc(0, 0, 14, 0, 6.3); c.set_source_rgba(*_mezcla(v, osc, 0.65), al); c.fill()
        font(c, 24); e = c.text_extents("$"); c.move_to(-e.x_advance / 2, 8.5); c.text_path("$"); c.set_source_rgba(*_mezcla(v, (1, 1, 1), 0.75), al); c.fill(); c.restore()

# 7) SONIDOS generados por el motor (genéricos): ("sirena", t, 0.10) ("acelera", t, 0.16) ("derrape", t, 0.14) ("caja", t, 0.2)
def _sirena():
    L = int(1.5 * SR); tt = np.arange(L) / SR; f = 820 + 330 * np.sin(2 * np.pi * 1.5 * tt - 1.2); w = np.sin(2 * np.pi * np.cumsum(f) / SR); return np.tanh(1.8 * w) * np.minimum(1, tt / 0.06) * np.minimum(1, (1.5 - tt) / 0.5)
def _acelera():
    L = int(1.2 * SR); tt = np.arange(L) / SR; f = 62 + 120 * (tt / 1.2) ** 0.7 - 48 * (tt > 0.55) * np.exp(-(tt - 0.55) * 3); ph = np.cumsum(f) / SR; w = 0.6 * (2 * (ph % 1) - 1) + 0.4 * (2 * ((ph * 2.01) % 1) - 1) + 0.15 * np.random.default_rng(18).standard_normal(L)
    w = np.convolve(w, np.ones(14) / 14, "same"); w *= np.minimum(1, tt / 0.05) * np.minimum(1, (1.2 - tt) / 0.4); return w / np.abs(w).max()
def _derrape():
    L = int(0.7 * SR); tt = np.arange(L) / SR; r = np.random.default_rng(19).standard_normal(L); f = 1150 - 260 * tt / 0.7 + 35 * np.convolve(r, np.ones(300) / 17, "same"); w = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.4 + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 1.49) / SR) + 0.25 * r; w = np.convolve(w, np.ones(7) / 7, "same") * np.minimum(1, tt / 0.03) * np.exp(-tt * 2.6); return w / np.abs(w).max()
def _caja():
    L = int(0.8 * SR); tt = np.arange(L) / SR; w = np.zeros(L)
    for t0, f in ((0.0, 2093), (0.09, 2637)): q = np.maximum(0, tt - t0); w += (tt >= t0) * (np.sin(2 * np.pi * f * q) + 0.35 * np.sin(2 * np.pi * f * 2.76 * q)) * np.exp(-q * 8)
    w[:int(0.03 * SR)] += 0.6 * np.random.default_rng(20).standard_normal(int(0.03 * SR)); return w / np.abs(w).max()
SFX.update(sirena=_sirena, acelera=_acelera, derrape=_derrape, caja=_caja)
for _n in "coche helicoptero lancha celular".split(): globals()[_n] = _con_pop(globals()[_n])
for _n in "coche lancha celular".split(): globals()[_n] = _con_aire(globals()[_n])

# =====================================================================================================================
# ---------- 19 dic 2026 (director de arte): semana de GTA VI, segunda tanda. Portal que se traga personajes, figuras de 2002 ----------
# ---------- solo en una parte del Short, discoteca y mirador, torres eléctricas con cables, moto, camisa, sobre, maletín, cámara ----------
# =====================================================================================================================
# 1) PORTAL
#   portal(F, x, y_centro, r=300, col="rosa"|"cian"|"lima"|"oro"…, t, k, a, abre=0→1, capa="todo"|"atras"|"frente", destino=lambda F: …)
#       óvalo de energía (r = medio ancho; alto = 2.6 r) con espiral que gira, anillos que se hunden y chispas que entran. destino = lo que se
#       ve del otro lado (se dibuja recortado adentro). Con un personaje que sale o entra: capa="atras", personaje, capa="frente".
#   with traga(F, lt, (x, y_suelo), (px, py), alto, t0=0.0, dur=0.9, hasta=1.0, al_reves=False):  persona(F, "ladron", x, y_suelo, …)
#       el portal se traga lo que se dibuje adentro: se estira hacia él, gira y se encoge. hasta=0.5 = se queda a medio tragar, forcejeando
#       (para el cuadro 0: lt=9). al_reves=True = sale disparado del portal, se pasa un poco y aterriza.
def _portal_camino(c, R, fase, amp, n=160, a0=0.0, a1=2 * math.pi):
    for i in range(n + 1):
        th = a0 + (a1 - a0) * i / n; q = R * (1 + amp * (0.5 * math.sin(5 * th + fase) + 0.3 * math.sin(9 * th - 1.6 * fase) + 0.2 * math.sin(14 * th + 2.3 * fase)))
        (c.line_to if i else c.move_to)(q * math.cos(th), 1.3 * q * math.sin(th))
def portal(F, x, y, r=300, col="rosa", t=0.0, k=1.0, a=1.0, abre=1.0, capa="todo", destino=None):
    if k <= 0.01 or a <= 0.01 or abre <= 0.01: return
    b = _ob_col(col, "rosa"); cl = _mezcla(b, (1, 1, 1), 0.55); bl = _mezcla(b, (1, 1, 1), 0.88); osc = _mezcla(tuple(v * 0.22 for v in b), (0.05, 0.0, 0.16), 0.5); otro = _mezcla((b[2], b[0] * 0.5, 1.0), b, 0.25)
    kk = back(k) if k < 1 else 1.0; ap = back(abre) if abre < 1 else 1.0; s = r * kk * (1 + 0.018 * math.sin(t * 3.1)); c = F.c
    F.save(); [(q.translate(x, y), q.rotate(0.03 * math.sin(t * 0.9)), q.scale(s * ap, s * (0.35 + 0.65 * ap))) for q in F.both()]
    if capa in ("todo", "atras"):
        for q, al in ((c, 0.66), (F.g, 0.12)):                 # resplandor en el aire y en el suelo
            q.save(); q.scale(1, 1.25); q.set_source(rgrad(0, 0, 0.75, 1.85, [(0, (*b, al * a)), (0.45, (*b, al * 0.35 * a)), (1, (*b, 0))])); q.arc(0, 0, 1.85, 0, 6.3); q.fill(); q.restore()
        c.save(); c.translate(0, 1.42); c.scale(1.5, 0.2); c.set_source(rgrad(0, 0, 0, 1, [(0, (*cl, 0.6 * a)), (1, (*b, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()
        c.push_group(); c.set_line_join(cairo.LINE_JOIN_ROUND)
        n = 11                                                 # estelas de energía: salen pegadas al aro, se abren y acaban en punta
        for cc, L, w in ((osc, 0.46, 0.21), (b, 0.40, 0.145), (cl, 0.30, 0.065)):
            for i in range(n):
                th = 2 * math.pi * i / n + t * 1.1; l_ = L * (0.55 + 0.45 * math.sin(t * 2.6 + i * 2.4) ** 2); fu, de_ = [], []
                for j in range(13): u = j / 12; rr = 1.0 + l_ * u ** 1.8; w_ = w * (1 - u) ** 0.75 * 0.5; q_ = th + 1.25 * u; fu.append(((rr + w_) * math.cos(q_), 1.3 * (rr + w_) * math.sin(q_))); de_.append(((rr - w_) * math.cos(q_), 1.3 * (rr - w_) * math.sin(q_)))
                [c.line_to(*q) for q in fu + de_[::-1]]; c.close_path(); c.set_source_rgba(*cc, 1); c.fill()
        for R, cc, amp in ((1.10, osc, 0.05), (1.045, b, 0.045), (0.945, cl, 0.04), (0.905, bl, 0.032)): _portal_camino(c, R, t * 4, amp); c.close_path(); c.set_source_rgba(*cc, 1); c.fill()
        c.save(); _portal_camino(c, 0.87, t * 4 + 0.6, 0.035); c.close_path(); c.clip()                        # por dentro
        c.save(); c.scale(1, 1.3); c.set_source(rgrad(0, 0, 0, 0.95, [(0, (*bl, 1)), (0.16, (*cl, 1)), (0.42, (*otro, 1)), (0.78, (*osc, 1)), (1, (*_mezcla(osc, (0, 0, 0.05), 0.5), 1))])); c.paint(); c.restore()
        if destino:
            F.save(); _portal_camino(F.g, 0.87, t * 4 + 0.6, 0.035); F.g.close_path(); F.g.clip(); [(q.rotate(-0.03 * math.sin(t * 0.9)), q.scale(1 / (s * ap), 1 / (s * (0.35 + 0.65 * ap))), q.translate(-x, -y)) for q in F.both()]
            try: destino(F)
            finally: F.restore()
        for i in range(9):                                     # brazos de la espiral
            c.new_path(); izq, der = [], []
            for j in range(15):
                u = j / 14; ro = 0.06 + 0.92 * u ** 1.25; th = 2 * math.pi * i / 9 - t * 1.7 - 2.6 * (1 - u) ** 1.3 * 1.5; w = (0.42 - 0.10 * u) * math.sin(math.pi * min(1, 0.12 + u * 0.95)) ** 0.6
                izq.append((ro * math.cos(th), 1.3 * ro * math.sin(th))); der.append((ro * math.cos(th + w), 1.3 * ro * math.sin(th + w)))
            [c.line_to(*q) for q in izq + der[::-1]]; c.close_path(); m0 = c.get_matrix(); c.scale(1, 1.3); c.set_source(rgrad(0, 0, 0.05, 0.95, [(0, (*bl, 0.0 if destino else 0.9)), (0.5, (*(cl if i % 3 else _mezcla(otro, (1, 1, 1), 0.2)), 0.16 if destino else 0.72)), (1, (*b, 0.8 if destino else 0.55))])); c.set_matrix(m0); c.fill()
        for i in range(5):                                     # anillos que se hunden hacia el centro
            u = (t * 0.55 + i / 5) % 1; ro = 0.95 * (1 - u) ** 1.5 + 0.03; c.save(); c.scale(1, 1.3); c.arc(0, 0, ro, 0, 6.3); c.restore(); c.set_source_rgba(*bl, 0.75 * math.sin(math.pi * u) * (0.4 if destino else 1)); c.set_line_width(0.035 * ro + 0.006); c.stroke()
        if not destino:
            c.save(); c.scale(1, 1.3); c.set_source(rgrad(0, 0, 0, 0.36, [(0, (1, 1, 1, 0.95)), (0.35, (*bl, 0.6)), (1, (*cl, 0))])); c.arc(0, 0, 0.36, 0, 6.3); c.fill(); c.restore(); (F.g.arc(0, 0, 0.16, 0, 6.3), F.g.set_source_rgba(*cl, 0.4 * a), F.g.fill()) if capa == 'todo' else None
        _portal_camino(c, 0.89, t * 4 + 0.6, 0.035); c.close_path(); c.set_source_rgba(*osc, 0.55); c.set_line_width(0.07); c.stroke(); c.restore()
        c.pop_group_to_source(); c.paint_with_alpha(a)
        _portal_camino(F.g, 0.98, t * 4, 0.04); F.g.close_path(); F.g.set_source_rgba(*b, 0.30 * a); F.g.set_line_width(0.05); F.g.stroke()
        for i in range(22):                                    # chispas que caen en espiral hacia adentro
            u = (t * (0.35 + 0.25 * _ez(1, i)) + _ez(2, i)) % 1; ro = lerp(1.75, 0.35, u * u); th = 6.28 * _ez(3, i) + 3.4 * u + t * 0.3; z = 0.035 * (0.5 + _ez(4, i)) * min(1, 5 * u); px, py = ro * math.cos(th), 1.3 * ro * math.sin(th)
            c.save(); c.translate(px, py); c.rotate(th + 1.3); c.scale(1, 0.4); c.arc(0, 0, z * (1.2 + 1.6 * u), 0, 6.3); c.restore(); c.set_source_rgba(*(bl if i % 3 else cl), a * min(1, 4 * (1 - u))); c.fill()
    if capa in ("todo", "frente") and capa != "todo":          # borde de abajo, por delante del personaje
        for R, cc, w in ((1.03, osc, 0.17), (1.02, b, 0.12), (0.99, cl, 0.06), (0.97, bl, 0.025)): _portal_camino(c, R, t * 4, 0.045, 70, 0.24 * math.pi, 0.76 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*cc, a); c.set_line_width(w); c.stroke()
        for i in range(12):
            u = (t * (0.8 + 0.5 * _ez(5, i)) + _ez(6, i)) % 1; th = math.pi * (0.2 + 0.6 * _ez(1, i + 9)); px, py = math.cos(th) * (1 + 0.3 * u), 1.3 * math.sin(th) - 0.75 * u; _estrella_camino(c, px, py, 0.05 * (1 - u) + 0.008, t * 4 + i, 0.35); c.set_source_rgba(*bl, a * (1 - u)); c.fill()
    F.restore()
@contextmanager
def traga(F, lt, de, a, alto, t0=0.0, dur=0.9, hasta=1.0, al_reves=False):
    x, y = de; px, py = a; u = max(0.0, min(1.0, (lt - t0) / max(1e-3, dur))) * hasta
    if al_reves: u = 1 - u
    if u >= 0.995 or (al_reves and lt < t0): 
        F.save(); [q.scale(1e-4, 1e-4) for q in F.both()]
        try: yield 1.0
        finally: F.restore()
        return
    e = u * u * (0.35 + 0.65 * u); cx, cy = x, y - alto * 0.5; dx, dy = px - cx, py - cy; d = math.hypot(dx, dy); lado = 1 if dx >= 0 else -1
    if al_reves: e = u ** 1.6; cyy = -alto * 0.45 * math.sin(math.pi * min(1, u)); asi = math.sin(math.pi * max(0, min(1, (0.16 - u) / 0.16))) * 0.10
    else: cyy = -alto * 0.10 * math.sin(math.pi * min(1, u * 1.6)); asi = 0.0
    tir = (0.35 * math.sin(math.pi * min(1, u * 1.15))) * (1 if d > 30 else 0.4); th = math.atan2(dy, dx) if d > 1 else -math.pi / 2; esc = (1 - e) ** 0.8; tiem = math.sin(lt * 13) * 0.05 * math.sin(math.pi * u)
    F.save()
    for q in F.both():
        q.translate(cx + dx * e, cy + dy * e + cyy); q.rotate(lado * (2.4 * e + 0.35 * math.sin(math.pi * u)) + tiem); q.rotate(th); q.scale(1 + tir, 1 - 0.45 * tir); q.rotate(-th); q.scale(max(0.03, esc) * (1 + asi), max(0.03, esc) * (1 - asi)); q.translate(-cx, -cy - asi * alto * 0.4)
    s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = s0 or u > 0.06
    try: yield u
    finally: _SIN_SOMBRA[0] = s0; F.restore()

# 2) "COMO EN UN JUEGO DE 2002" SOLO EN UNA PARTE del Short (POLIGONOS es para todo el video; esto es para una figura o una toma):
#       with bloques(F, t) as tq:                       # tq = el tiempo a 15 dibujos por segundo (movimiento tieso)
#           escenario(F, tq, "discoteca"); persona(F, "ladron", 600, 1420, tam=560, t=tq, gesto="baila")
#    lo de adentro sale con pocas caras planas, sin contorno negro, con manos de bloque sin dedos e imagen un poco borrosa; lo de afuera
#    (el portal, otra persona) sigue normal en la misma toma. bloques(F, t, mezcla=0→1) = se va convirtiendo.
@contextmanager
def bloques(F, t=0.0, mezcla=1.0, baja=3, fps=15):
    tq = math.floor(t * fps + 1e-6) / fps
    if _AIRE["seco"] is not None or _PLG[0] or RETRO["on"] or mezcla <= 0.01: yield tq; return          # ensayo, o ya está en polígonos o píxeles
    sup = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c0 = F.c; c1 = cairo.Context(sup); c1.set_matrix(c0.get_matrix()); c1.set_tolerance(3.4); F.c = c1; _PLG[0] = True; _BLOQUES[0] = True
    try: yield tq
    finally: F.c = c0; _PLG[0] = False; _BLOQUES[0] = False
    sup.flush(); arr = np.ndarray((H, W, 4), np.uint8, sup.get_data()); b = int(baja); h, w = H // b, W // b
    ch = arr.reshape(h, b, w, b, 4).astype(np.float32).mean((1, 3)); by = np.tile(_BAYER4, (h // 4 + 1, w // 4 + 1))[:h, :w][:, :, None]; al = ch[:, :, 3:4] / 255
    ch[:, :, :3] = np.minimum(np.round((ch[:, :, :3] + by * 9 * al) / 7.0) * 7.0, ch[:, :, 3:4]); arr[:] = np.asarray(Image.fromarray(np.clip(ch, 0, 255).astype(np.uint8), "RGBA").resize((W, H), Image.BILINEAR)); arr[:, :, :3] = np.minimum(arr[:, :, :3], arr[:, :, 3:4]); sup.mark_dirty()
    c0.save(); c0.identity_matrix(); c0.set_source_surface(sup, 0, 0); c0.paint_with_alpha(min(1.0, mezcla)); c0.restore()

# 3) LUGARES NUEVOS: escenario(F, t, "discoteca") y escenario(F, t, "mirador")
#    discoteca = pista de cuadros de luz que cambian al ritmo, bola de espejos, rayos que barren, bocinas y ecualizador (inventada, sin letrero)
#    mirador   = azotea frente a una ciudad enorme de noche, con mil luces hasta el horizonte (para "buscar en todo el mapa"); piso = la azotea
_ESC_PAL.update(discoteca=("0B0428", "3A1280", "FF6FE0", "32157A", "240E5C", "140738", "1A0B40", "9D6BFF"), mirador=("05082A", "51246E", "FFB27A", "2A2266", "1C184C", "100E30", "2B2C5E", "8F8FD8"))
_PLG_PROPIO.update({"discoteca", "mirador", "playa", "mar", "autopista"})
_DISCO = ("FF3FA0", "35E0FF", "FFD23F", "9B5CFF", "4DF08C", "FF7A3D")
def bola_espejos(F, x, y, r=130, t=0.0, a=1.0, cuelga=True):
    """bola de espejos: losetas en esfera que giran y destellan"""
    c = F.c
    if cuelga: c.move_to(x, y - r); c.line_to(x, -300); c.set_source_rgba(0.75, 0.75, 0.95, a); c.set_line_width(max(4, r * 0.05)); c.stroke(); rrect(c, x - r * 0.22, y - r * 1.16, r * 0.44, r * 0.24, r * 0.06); c.set_source_rgba(0.55, 0.55, 0.8, a); c.fill()
    for q, al in ((c, 0.5), (F.g, 0.2)): q.set_source(rgrad(x, y, r * 0.8, r * 2.1, [(0, (0.85, 0.8, 1, al * a)), (1, (0.7, 0.6, 1, 0))])); q.arc(x, y, r * 2.1, 0, 6.3); q.fill()
    c.arc(x, y, r * 1.04, 0, 6.3); c.set_source_rgba(0.09, 0.05, 0.2, a); c.fill(); nf = 9
    for j in range(nf):
        la0, la1 = math.pi * (j / nf - 0.5), math.pi * ((j + 1) / nf - 0.5); n = max(6, int(20 * math.cos((la0 + la1) / 2))); y0, y1 = r * math.sin(la0), r * math.sin(la1); r0, r1 = r * math.cos(la0), r * math.cos(la1)
        for i in range(n):
            lo0 = (2 * math.pi * i / n + t * 0.7) % (2 * math.pi); lo1 = lo0 + 2 * math.pi / n * 0.86
            if lo0 > math.pi: continue
            lo1 = min(lo1, math.pi); p = [(-r0 * math.cos(lo0), y0), (-r0 * math.cos(lo1), y0), (-r1 * math.cos(lo1), y1 - r * 0.02), (-r1 * math.cos(lo0), y1 - r * 0.02)]; m = (lo0 + lo1) / 2
            luz = max(0, math.sin(m) * 0.55 - math.cos(m) * -0.25 * 1 - math.sin((la0 + la1) / 2) * 0.35); z = math.sin(i * 12.9 + j * 78.2 + math.floor(t * 5 + i * 0.37) * 3.7); tono = hx(_DISCO[(i * 3 + j) % 6])[:3]
            cc = _mezcla(_mezcla((0.16, 0.14, 0.36), (0.80, 0.84, 1.0), min(1, 0.25 + luz)), tono, 0.34 if z > -0.2 else 0.08); cc = (1, 1, 1) if z > 0.86 else cc
            c.new_path(); [c.line_to(x + px, y + py) for px, py in p]; c.close_path(); c.set_source_rgba(*cc, a); c.fill()
    for i in range(3):                                         # destellos en cruz
        an = -2.3 + i * 0.9; u = abs(math.sin(t * 2.4 + i * 1.9)); px, py = x + r * 0.62 * math.cos(an), y + r * 0.62 * math.sin(an); L = r * 0.42 * u
        for q, al in ((c, 1.0), (F.g, 0.5)):
            for dx, dy in ((1, 0), (0, 1)): q.move_to(px - dx * L, py - dy * L); q.line_to(px + dy * L * 0.09, py + dx * L * 0.09); q.line_to(px + dx * L, py + dy * L); q.line_to(px - dy * L * 0.09, py - dx * L * 0.09); q.close_path(); q.set_source_rgba(1, 1, 1, al * a); q.fill()
def _bocina(c, x, b, w, h, t, p, n=0):
    late = 1 + 0.07 * max(0, math.cos(t * 2 * math.pi * 2)) ** 3; rrect(c, x, b - h, w, h, 14); c.set_source(lgrad(x, b - h, x + w, b, [(0, hx("4A3A86")), (0.5, hx("2A1E58")), (1, hx("150C34"))])); c.fill_preserve(); c.set_source_rgba(0.05, 0.02, 0.14, 1); c.set_line_width(8); c.stroke()
    for yy, rr in ((0.2, 0.2), (0.46, 0.33), (0.79, 0.33)):
        cx, cy, q = x + w / 2, b - h + h * yy, w * rr * late
        for m, cc in ((1.14, "0C0624"), (1.0, "6E5AB8"), (0.86, "1B1240"), (0.6, "382A70"), (0.28, "B9A6FF")): c.arc(cx, cy, q * m, 0, 6.3); c.set_source_rgba(*hx(cc)); c.fill()
def _es_discoteca(F, c, g, t, x, piso, rep, loma, p):
    X0, X1 = -500, W + 500; ritmo = t * 2.0; pul = max(0, 1 - 2.2 * (ritmo % 1)); q0 = -x * 0.05 + t * 0.7
    for i in range(-3, 12):                                    # paneles de la pared con neón
        xx = i * 130 + q0 % 130 - 60; cc = hx(_DISCO[(i + 30) % 6])[:3]; on = 0.25 + 0.75 * (0.5 + 0.5 * math.sin(t * 2.4 + i * 1.3)); rrect(c, xx + 8, piso - 780, 114, 800, 12); c.set_source(lgrad(0, piso - 780, 0, piso, [(0, (*_mezcla(p["ci"], p["le"], 0.6), 1)), (1, (*_mezcla(p["le"], cc, 0.22), 1))])); c.fill()
        for q, lw_, al in ((c, 16, 0.25 * on), (c, 6, 0.95 * on)): q.move_to(xx, piso - 760); q.line_to(xx, piso); q.set_source_rgba(*cc, al); q.set_line_width(lw_); q.stroke()
    for i in range(15):                                        # ecualizador
        hq = 60 + 250 * abs(math.sin(t * (3.1 + (i % 4) * 0.9) + i * 1.7)) * (0.6 + 0.4 * pul); xx = 150 + i * 53
        for j in range(int(hq // 26)): rrect(c, xx, piso - 34 - j * 26, 42, 20, 5); c.set_source_rgba(*_mezcla(hx("35E0FF")[:3], hx("FF3FA0")[:3], min(1, j / 9)), 0.85); c.fill()
    for xx in (-70, 890): _bocina(c, xx, piso + 8, 260, 480, t, p)
    for i, (bx, f_) in enumerate(((90, 0.0), (330, 1.7), (560, 3.3), (780, 4.4), (1000, 5.6))):                  # rayos que barren
        an = 0.42 * math.sin(t * 1.15 + f_); cc = hx(_DISCO[i])[:3]; L = piso + 260; xx = bx + math.tan(an) * L
        for q, al in ((c, 0.36), (g, 0.10)): q.move_to(bx - 10, -20); q.line_to(xx - 130, L); q.line_to(xx + 130, L); q.line_to(bx + 10, -20); q.close_path(); q.set_source(lgrad(0, 0, 0, L, [(0, (*_mezcla(cc, (1, 1, 1), 0.4), al)), (0.75, (*cc, al * 0.45)), (1, (*cc, 0))])); q.fill()
    for i in range(26):                                        # puntos de luz de la bola por las paredes
        th = _ez(0, i) * 6.28 + t * 0.55; xx = 540 + 900 * math.cos(th) * (0.4 + 0.6 * _ez(1, i)); yy = 160 + (piso - 260) * _ez(2, i); c.save(); c.translate(xx, yy); c.scale(1, 0.7); c.arc(0, 0, 9 + 10 * _ez(3, i), 0, 6.3); c.restore(); c.set_source_rgba(1, 0.95, 1, 0.30); c.fill()
    bola_espejos(F, 540, 250, 128, t)
    c.set_source_rgba(*_mezcla(p["su"], (0, 0, 0.05), 0.4), 1); c.rectangle(X0, piso, X1 - X0, H + 900 - piso); c.fill(); filas = [0, 26, 60, 104, 162, 238, 338, 470, 650]; pf = [540 - x * 0.0, piso - 170]
    paso = int(ritmo)                                          # pista: cuadros que se prenden con cada golpe
    for j in range(len(filas) - 1):
        ya, yb = piso + filas[j], piso + filas[j + 1]; za, zb = (ya - pf[1]) / 170.0, (yb - pf[1]) / 170.0
        for i in range(-9, 9):
            if 540 + (i + 1) * 118 * zb < -60 or 540 + i * 118 * zb > W + 60: continue
            h_ = _ez((i * 5 + j * 3 + paso) % 7, i * 7 + j * 11 + paso * 13 + 200); cc = hx(_DISCO[int(h_ * 997) % 6])[:3]; on = h_ > 0.42; br = (0.62 + 0.38 * pul) if on else 0.20; m = 0.035
            c.move_to(540 + (i + m) * 118 * za, ya + 2); c.line_to(540 + (i + 1 - m) * 118 * za, ya + 2); c.line_to(540 + (i + 1 - m) * 118 * zb, yb - 3); c.line_to(540 + (i + m) * 118 * zb, yb - 3); c.close_path()
            c.set_source(lgrad(0, ya, 0, yb, [(0, (*_mezcla(p["ce"], _mezcla(cc, (1, 1, 1), 0.28), br), 1)), (1, (*_mezcla(p["ce"], cc, br * 0.82), 1))])); c.fill()
    c.rectangle(X0, piso - 6, X1 - X0, 12); c.set_source_rgba(*_mezcla(p["bo"], (1, 1, 1), 0.35), 1); c.fill(); c.set_source(lgrad(0, piso + 120, 0, piso + 560, [(0, (0.03, 0.0, 0.10, 0)), (1, (0.03, 0.0, 0.10, 0.6))])); c.rectangle(X0, piso + 120, X1 - X0, 1200); c.fill()
def _es_mirador(F, c, g, t, x, piso, rep, loma, p):
    hor = piso - 560; X0, X1 = -500, W + 500
    c.set_source(lgrad(0, 0, 0, hor + 10, [(0, (*p["ci"], 1)), (0.55, (*_mezcla(p["ci"], p["ca"], 0.5), 1)), (1, (*_mezcla(p["ca"], p["lz"], 0.55), 1))])); c.rectangle(X0, -900, X1 - X0, hor + 910); c.fill()
    dia = p.get("dia", False)
    if dia: _sol_dia(c, g, t, rep, hor)
    for i in range(0 if dia else 50): xx = _ez(i, i * 3) * 1300 - 110; yy = 40 + (hor - 200) * _ez(i + 2, i * 5); c.arc(xx, yy, 1.6 + 2.6 * _ez(i + 1, i), 0, 6.3); c.set_source_rgba(1, 0.97, 0.92, 0.3 + 0.55 * abs(math.sin(t * 1.3 + i))); c.fill()
    if not dia:
        c.arc(820, 250, 74, 0, 6.3); c.set_source(lgrad(760, 180, 880, 320, [(0, hx("FFF8DC")), (1, hx("E9C7E8"))])); c.fill(); [(c.arc(820 + a_, 250 + b_, r_, 0, 6.3), c.set_source_rgba(0.75, 0.6, 0.8, 0.35), c.fill()) for a_, b_, r_ in ((-22, -18, 15), (24, 12, 20), (-14, 30, 10))]
    c.set_source(lgrad(0, hor, 0, piso, [(0, (*_mezcla(p["ca"], p["lz"], 0.35), 1)), (0.22, (*p["me"], 1)), (1, (*p["ce"], 1))])); c.rectangle(X0, hor, X1 - X0, piso - hor + 20); c.fill()
    for q, al in ((c, 0.5), (g, 0.12)): q.set_source(lgrad(0, hor - 130, 0, hor + 110, [(0, (*p["lz"], 0)), (0.55, (*p["lz"], al)), (1, (*p["lz"], 0))])); q.rectangle(X0, hor - 130, X1 - X0, 240); q.fill()
    vx = 540 - x * 0.04; B = 4.6
    for i in range(-16, 17):                                   # avenidas de luz que se juntan en el horizonte
        xb = vx + i * 210 * B * 0.5; grande = i % 4 == 0; c.move_to(vx + i * 9, hor + 4); c.line_to(xb, piso + 20); c.set_source(lgrad(0, hor, 0, piso, [(0, (*hx("FFD9A0")[:3], 0.2)), (1, (*hx("FFB45C" if grande else "FF9A8A")[:3], 0.95 if grande else 0.45))]) if not dia else lgrad(0, hor, 0, piso, [(0, (0.85, 0.88, 0.95, 0.25)), (1, (0.92, 0.94, 1, 0.8 if grande else 0.35))])); c.set_line_width(7 if grande else 3); c.stroke()
    zs = [9.0, 7.0, 5.6, 4.6, 3.8, 3.15, 2.6, 2.15, 1.8, 1.5, 1.26, 1.06]
    for f, z in enumerate(zs):
        yy = hor + (piso - hor) / z * 1.0; e = 1 / z; paso = 210 * B * 0.5 * e * 1.0; w = paso * 0.62; nb = max(0.0, min(0.75, (z - 1.2) / 8)); n = int(700 / paso) + 2
        c.move_to(X0, yy + 3 * e); c.line_to(X1, yy + 3 * e); c.set_source_rgba(*hx("FFC98A")[:3], 0.30 + 0.35 * e); c.set_line_width(1 + 5 * e); c.stroke()
        for i in range(-n, n + 1):
            xx = vx + (i + 0.5) * paso - w / 2
            if xx > W + 90 or xx + w < -90: continue
            h_ = (90 + 330 * _ez(f, i + 31) ** 2) * e * (0.85 if abs(xx + w / 2 - 540) < 330 * e + 60 else 1.1); base = _mezcla(_mezcla(p["le"], hx(_DISCO[(i + f) % 6])[:3], 0.13), _mezcla(p["ca"], p["lz"], 0.3), nb); lat = (vx - (xx + w / 2)) * 0.05
            c.rectangle(xx, yy - h_, w, h_); c.set_source(lgrad(0, yy - h_, 0, yy, [(0, (*_mezcla(base, (1, 0.8, 0.9), 0.10), 1)), (1, (*_mezcla(base, p["ce"], 0.5), 1))])); c.fill()
            if abs(lat) > 1: s_ = xx + w if lat > 0 else xx; c.move_to(s_, yy); c.line_to(s_, yy - h_); c.line_to(s_ + lat, yy - h_ - 3 * e); c.line_to(s_ + lat, yy - 6 * e); c.close_path(); c.set_source_rgba(*_mezcla(base, p["ce"], 0.65), 1); c.fill()
            nx = 3 if e < 0.45 else 4; py = max(7, 24 * e); ww = w / nx
            for a_ in range(nx):
                for b_ in range(int(h_ // py)):
                    v = _ez(a_ + b_, i * 7 + f * 5 + a_ * 3 + b_ * 11 + 90)
                    if dia and v > 0.3: c.rectangle(xx + (a_ + 0.22) * ww, yy - h_ + (b_ + 0.25) * py, ww * 0.56, py * 0.5); c.set_source_rgba(*_mezcla(hx("9FD8FF")[:3], (1, 1, 1), 0.5 * (v > 0.85)), (0.55 + 0.3 * v) * (1 - nb * 0.6)); c.fill()
                    elif not dia and v > 0.46: c.rectangle(xx + (a_ + 0.22) * ww, yy - h_ + (b_ + 0.25) * py, ww * 0.56, py * 0.5); c.set_source_rgba(*(hx("FFE4A0")[:3] if v < 0.8 else hx(_DISCO[int(v * 89) % 6])[:3]), (0.95 if v < 0.95 else 0.4 + 0.6 * abs(math.sin(t * 2 + i + b_))) * (1 - nb * 0.5)); c.fill()
            if _ez(f + 3, i + 40) > 0.86 and e > 0.2: c.arc(xx + w / 2, yy - h_ - 8 * e, 3 + 4 * e, 0, 6.3); c.set_source_rgba(1, 0.25, 0.3, 0.5 + 0.5 * math.sin(t * 4 + i)); c.fill()
    for i in range(14):                                        # coches: puntitos que corren por las avenidas
        u = (t * (0.10 + 0.08 * _ez(1, i)) + _ez(2, i)) % 1; u = u if i % 2 else 1 - u; e = u ** 1.6; j = (i % 5 - 2) * 4; xx = lerp(vx + j * 9, vx + j * 210 * B * 0.5, e) + 5 * e * (1 if i % 2 else -1); yy = lerp(hor + 4, piso, e); c.arc(xx, yy, 1.5 + 5 * e, 0, 6.3); c.set_source_rgba(*((1, 1, 0.85) if i % 2 else (1, 0.2, 0.3)), 0.95); c.fill()
    _es_suelo(c, piso, p, rep, piedras=False)                  # azotea con pretil
    c.rectangle(X0, piso - 44, X1 - X0, 52); c.set_source(lgrad(0, piso - 44, 0, piso + 8, [(0, (*_mezcla(p["bo"], (1, 1, 1), 0.2), 1)), (0.3, (*p["bo"], 1)), (1, (*_mezcla(p["su"], p["bo"], 0.3), 1))])); c.fill(); c.rectangle(X0, piso + 6, X1 - X0, 10); c.set_source_rgba(*p["ce"], 0.7); c.fill()
    for n, q in rep(270, 1.0): c.move_to(q, piso - 40); c.line_to(q, piso + 4); c.set_source_rgba(*p["ce"], 0.4); c.set_line_width(4); c.stroke()
    for f, yy in enumerate((70, 170, 310, 500)): c.move_to(X0, piso + yy); c.line_to(X1, piso + yy); c.set_source_rgba(*_mezcla(p["su"], p["ce"], 0.7), 0.8); c.set_line_width(4 + 2 * f); c.stroke()
    for i in range(-7, 8): c.move_to(540 + i * 120, piso + 14); c.line_to(540 + i * 420, piso + 620); c.set_source_rgba(*_mezcla(p["su"], p["ce"], 0.7), 0.8); c.set_line_width(5); c.stroke()

# 4) OBJETOS
#   x2, y2 = torre_electrica(F, x, y_suelo, tam=620, t, k, luz=0→1, letra=None, boton=0→1)     torre de luz con su caja y un botón grande; luz = ya
#                                            tiene corriente (se prende amarilla); devuelve la punta de donde sale el cable
#   cable(F, x0, y0, x1, y1, t, p=0→1, luz=1, cae=60)          cable colgado entre dos torres con pulsos de corriente; p = cuánto ya se conectó
#   moto(F, x, y_suelo, tam=620, col="turquesa", t, vel=0→1, voltea, quien=lambda f, x, y, s: persona(f, "civil", x, y, tam=s, gesto="maneja"))
#   camisa(F, x, y_centro, tam=420, col="coral", t, k)          camisa de flores en su gancho (flores propias)
#   sobre(F, x, y_centro, tam=420, t, k, abre=0→1, num=1)       mensaje que llega: sobre con carta y globito rojo; cabe en celular(pantalla=…)
#   maletin(F, x, y_suelo, tam=480, t, k, abre=0→1)             maletín de billetes     ·   coche(…, tipo="taxi")
#   camara_seguridad(F, x, y, tam=320, t, k, mira=-1→1, voltea)  cámara de vigilancia en la pared, con foco rojo y haz que barre
def torre_electrica(F, x, y, tam=620, t=0.0, k=1.0, a=1.0, luz=0.0, letra=None, boton=None, col="plata"):
    if k <= 0.01 or a <= 0.01: return x, y - tam * 0.86
    s = tam / 200.0; c = F.c; luz = max(0.0, min(1.0, luz)); base = _mezcla(_ob_col(col), hx("FFC83A")[:3], 0.55 * luz); lu, os_, li = _ob_tonos(base); boton = luz if boton is None else boton; sx, sy, ro = _entrada(k)
    _ob_sombra(c, x, y, tam * 0.30 * k, tam * 0.035 * k, a); F.save(); [(q.translate(x, y), q.rotate(ro * 0.4), q.scale(s * sx, s * sy)) for q in F.both()]; c.set_line_cap(cairo.LINE_CAP_ROUND)
    anc = lambda yy: 30 * max(0.0, 1 + yy / 118.0) ** 1.25 + 6.5                    # medio ancho de la torre a cada altura
    vig = []
    for sd in (-1, 1): vig += [((sd * anc(v), v), (sd * anc(w_), w_), 5.0) for v, w_ in zip((0, -30, -58, -84, -108, -130), (-30, -58, -84, -108, -130, -176))]
    nv = (0, -30, -58, -84, -108, -130, -150)
    for v, w_ in zip(nv[:-1], nv[1:]): vig += [((-anc(v), v), (anc(w_), w_), 2.6), ((anc(v), v), (-anc(w_), w_), 2.6), ((-anc(w_), w_), (anc(w_), w_), 3.0)]
    for yy, L in ((-118, 52), (-146, 40)):
        for sd in (-1, 1): vig += [((sd * 6, yy), (sd * L, yy + 3), 4.2), ((sd * 6, yy - 13), (sd * L, yy + 3), 3.0)]
    vig += [((-6.5, -176), (0, -190), 4), ((6.5, -176), (0, -190), 4)]
    for paso in (0, 1, 2):
        for (xa, ya), (xb, yb), w in vig: c.move_to(xa - (0.6 if paso == 2 else 0), ya); c.line_to(xb - (0.6 if paso == 2 else 0), yb); c.set_source_rgba(*(li if paso == 0 else base if paso == 1 else _mezcla(lu, (1, 1, 1), 0.2)), 1); c.set_line_width(w + 2.8 if paso == 0 else w if paso == 1 else w * 0.34); c.stroke()
    for yy, L in ((-118, 52), (-146, 40)):                     # aisladores
        for sd in (-1, 1):
            for j in range(3): _pieza(c, _pe_elipse(sd * L, yy + 7 + j * 4.6, 5.2 - j * 0.5, 2.7), hx("7FE3E8"), (sd * L - 5, yy + 4, sd * L + 5, yy + 18), lw=0.9, brillo=False)
    if luz > 0.02:
        for xx, yy in ((0, -192), (-52, -100), (52, -100), (-40, -128), (40, -128)):
            for q, al in ((c, 0.85), (F.g, 0.5)): r_ = (17 if yy < -190 else 11) * (0.85 + 0.15 * math.sin(t * 9 + xx)); q.set_source(rgrad(xx, yy, 0.5, r_, [(0, (1, 1, 0.85, al * luz)), (0.35, (1, 0.85, 0.3, al * 0.6 * luz)), (1, (1, 0.7, 0.2, 0))])); q.arc(xx, yy, r_, 0, 6.3); q.fill()
    # caja de la subestación con botón grande
    _pieza(c, _pe_traza_rr(-29, -50, 58, 50, 6), hx("4C5AA8"), (-29, -50, 29, 0), lw=2.0, brillo=False); rrect(c, -24, -45, 48, 40, 4); c.set_source_rgba(0.10, 0.11, 0.28, 1); c.fill()
    for i in range(6): c.save(); rrect(c, -24, -10, 48, 5.5, 1); c.clip(); c.move_to(-26 + i * 9, -4); c.line_to(-21 + i * 9, -11); c.line_to(-16.5 + i * 9, -11); c.line_to(-21.5 + i * 9, -4); c.close_path(); c.set_source_rgba(*hx("FFC83A")); c.fill(); c.restore()
    cb = hx("FF3D5E")[:3] if luz < 0.5 else hx("5CF07A")[:3]; hun = 2.4 * boton; r_ = 12.5; _pieza(c, _pe_elipse(0, -27, 16, 15), hx("B8C4E0"), (-16, -42, 16, -12), lw=1.2, brillo=False); _pieza(c, _pe_elipse(0, -27 - 2.4 + hun, r_, r_ * 0.95), cb, (-r_, -42, r_, -16), lw=1.1)
    F.g.arc(0, -29 + hun, r_, 0, 6.3); F.g.set_source_rgba(*cb, 0.35 + 0.25 * luz); F.g.fill()
    if letra: c.save(); font(c, 19); e_ = c.text_extents(letra); c.move_to(-e_.x_advance / 2, -22.8 + hun); c.text_path(letra); c.set_source_rgba(0.05, 0.03, 0.14, 1); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, 1); c.fill(); c.restore()
    F.restore(); return x, y - 0.95 * tam * k
def cable(F, x0, y0, x1, y1, t=0.0, p=1.0, luz=1.0, cae=60, a=1.0):
    c = F.c; p = max(0.0, min(1.0, p))
    if p <= 0.01: return
    P = lambda u: (lerp(x0, x1, u), lerp(y0, y1, u) + cae * 4 * u * (1 - u)); n = 26; pts = [P(p * i / n) for i in range(n + 1)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for q, w, cc in ((c, 15, (0.07, 0.04, 0.16, a)), (c, 8, (*_mezcla((0.42, 0.44, 0.62), hx("FFC83A")[:3], luz), a)), (c, 2.6, (1, 1, 0.9, 0.9 * a * (0.3 + 0.7 * luz))), (F.g, 8, (1, 0.75, 0.25, 0.55 * luz * a))): q.move_to(*pts[0]); [q.line_to(*v) for v in pts[1:]]; q.set_source_rgba(*cc); q.set_line_width(w); q.stroke()
    if luz > 0.1:
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            if u < p:
                px, py = P(u)
                for q, al in ((c, 1.0), (F.g, 0.6)): q.set_source(rgrad(px, py, 1, 26, [(0, (1, 1, 1, al * luz)), (0.4, (1, 0.95, 0.5, al * 0.7 * luz)), (1, (1, 0.8, 0.3, 0))])); q.arc(px, py, 26, 0, 6.3); q.fill()
def moto(F, x, y, tam=620, col="turquesa", t=0.0, k=1.0, a=1.0, vel=0.0, voltea=False, quien=None, luces=True):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = _ob_col(col); lu, os_, li = _ob_tonos(b); v = min(1.0, abs(vel)); ang = t * 14 * vel; br = v * (0.9 * math.sin(t * 19) + 0.5 * math.sin(t * 31)); sx, sy, ro = _entrada(k)
    _ob_sombra(c, x, y, tam * 0.5 * k, tam * 0.045 * k, a); F.save(); [(q.translate(x, y), q.rotate(ro), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.7, bri=False: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=bri)
    if luces:
        for q, al in ((c, 0.34), (F.g, 0.26)): q.move_to(66, -78); q.line_to(190, -106); q.line_to(200, -20); q.line_to(66, -66); q.close_path(); q.set_source(lgrad(66, 0, 196, 0, [(0, (1, 0.95, 0.6, al)), (1, (1, 0.95, 0.6, 0))])); q.fill()
    for xx in (-60, 64): _llanta(c, xx, -25, 25, ang, v)
    F.save(); [q.translate(0, br) for q in F.both()]
    tubo = lambda camino, w, cc: _cr_pincel(c, camino, w, hx(cc)[:3], *_ob_tonos(hx(cc)[:3]), 1.5)
    tubo(lambda q: (q.move_to(64, -25), q.line_to(45, -84)), 6.5, "D5DCF2"); tubo(lambda q: (q.move_to(-60, -25), q.line_to(-18, -34)), 7, "8E9AB8"); tubo(lambda q: (q.move_to(-56, -28), q.line_to(-40, -58)), 5, "D5DCF2")
    P(_pe_traza_rr(-26, -46, 44, 30, 7), "565E86", (-26, -46, 18, -16)); [P(_pe_traza_rr(-20, -44 + i * 6, 32, 3.4, 1.6), "AEB8D6", (-20, -44 + i * 6, 12, -40 + i * 6), 0.8) for i in range(3)]; P(_pe_elipse(-5, -22, 9.5, 9.5), "D5DCF2", (-14, -32, 5, -12), 1.3)
    tubo(lambda q: (q.move_to(12, -24), q.curve_to(0, -10, -20, -12, -40, -13), q.line_to(-84, -17)), 7.5, "E6EBFA")
    P(lambda q: (q.move_to(-92, -62), q.curve_to(-80, -70, -60, -66, -48, -58), q.line_to(-40, -52), q.curve_to(-60, -54, -78, -50, -88, -44), q.close_path()), b, (-92, -70, -40, -44), 1.9)                        # guardabarros de atrás
    P(_pe_traza_rr(-97, -61, 8, 8, 3), "FF3048", (-97, -61, -89, -53), 1.2)
    if quien:
        F.save(); [(q.new_path(), q.rectangle(-140, -240, 280, 186), q.clip()) for q in F.both()]; s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True; rs = RETRO.get("sprite", True); RETRO["sprite"] = False
        try: quien(F, -26, -38, 96)
        finally: F.restore(); _SIN_SOMBRA[0] = s0; RETRO["sprite"] = rs
    P(lambda q: (q.move_to(-76, -66), q.curve_to(-64, -74, -44, -70, -30, -64), q.line_to(-6, -62), q.line_to(-8, -52), q.curve_to(-30, -50, -56, -52, -74, -58), q.close_path()), "3A3450", (-76, -72, -6, -50), 1.8)        # asiento
    P(lambda q: (q.move_to(-14, -52), q.curve_to(-14, -74, 6, -84, 26, -82), q.curve_to(42, -80, 48, -68, 42, -56), q.curve_to(28, -48, 2, -46, -14, -52), q.close_path()), b, (-14, -84, 46, -48), 2.0, True)               # tanque
    _recorte(c, lambda q: (q.move_to(-14, -52), q.curve_to(-14, -74, 6, -84, 26, -82), q.curve_to(42, -80, 48, -68, 42, -56), q.curve_to(28, -48, 2, -46, -14, -52), q.close_path()), lambda q: (q.move_to(-16, -60), q.curve_to(8, -70, 26, -68, 50, -62), q.set_source_rgba(1, 1, 1, 0.9), q.set_line_width(4), q.stroke(), _ob_brillo_pasa(q, (-14, -84, 46, -48), t)))
    P(lambda q: (q.arc(64, -25, 31, math.pi * 1.16, math.pi * 1.74), q.arc_negative(64, -25, 26, math.pi * 1.74, math.pi * 1.16), q.close_path()), b, (34, -56, 90, -30), 1.5)                                                # guardabarros de adelante
    tubo(lambda q: (q.move_to(46, -84), q.line_to(40, -98), q.line_to(24, -102)), 5, "3A3450"); P(_pe_elipse(28, -113, 6, 5), "AEB8D6", (22, -118, 34, -108), 1.2); c.move_to(32, -100); c.line_to(29, -109); c.set_source_rgba(*li, 1); c.set_line_width(2); c.stroke()
    P(_pe_elipse(60, -74, 10, 11), "E6EBFA", (50, -85, 70, -63), 1.6); P(_pe_elipse(64, -74, 6.4, 8.4), "FFF6C2", (58, -83, 71, -65), 0.8)
    if luces: F.g.arc(64, -74, 8, 0, 6.3); F.g.set_source_rgba(1, 0.95, 0.6, 0.8); F.g.fill()
    F.restore()
    if v > 0.6:
        for i in range(5): u = (t * 2.6 + _ez(2, i)) % 1; xx = -98 - 70 * u; c.move_to(xx, -14 - 17 * i); c.line_to(xx - 14 - 20 * _ez(3, i), -14 - 17 * i); c.set_source_rgba(1, 1, 1, 0.6 * math.sin(math.pi * u) * v); c.set_line_width(1.8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    F.restore()
def _flor(c, x, y, r, rot, col, hoja=True):
    """flor tropical de cinco pétalos, inventada"""
    c.save(); c.translate(x, y); c.rotate(rot)
    if hoja:
        for an in (0.6, 2.7, 4.6): c.save(); c.rotate(an); c.move_to(0, 0); c.curve_to(r * 0.6, -r * 0.6, r * 1.4, -r * 0.4, r * 1.75, 0); c.curve_to(r * 1.4, r * 0.4, r * 0.6, r * 0.5, 0, 0); c.close_path(); c.set_source_rgba(*hx("1E8F6A")); c.fill(); c.move_to(r * 0.3, 0); c.line_to(r * 1.5, 0); c.set_source_rgba(*hx("7BE0A0")); c.set_line_width(r * 0.07); c.stroke(); c.restore()
    for i in range(5): c.save(); c.rotate(i * 1.2566); c.move_to(0, 0); c.curve_to(-r * 0.75, -r * 0.5, -r * 0.5, -r * 1.15, 0, -r * 0.98); c.curve_to(r * 0.5, -r * 1.15, r * 0.75, -r * 0.5, 0, 0); c.close_path(); c.set_source(rgrad(0, 0, 0, r, [(0, (*_mezcla(col, (1, 0.2, 0.3), 0.55), 1)), (0.5, (*col, 1)), (1, (*_mezcla(col, (1, 1, 1), 0.45), 1))])); c.fill(); c.restore()
    c.arc(0, 0, r * 0.17, 0, 6.3); c.set_source_rgba(*hx("FFD23F")); c.fill(); c.restore()
def camisa(F, x, y, tam=420, col="coral", t=0.0, k=1.0, a=1.0, gancho=True, rot=0.0):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; b = _ob_col(col, "coral"); lu, os_, li = _ob_tonos(b); c = _ob_inicio(F, x, y, s, k, a); c.rotate(rot + 0.05 * math.sin(t * 2.2)); m = 3 * math.sin(t * 2.2 - 0.8)
    if gancho:
        for w, cc in ((9, li), (5, _ob_col("plata"))): c.move_to(-62, -62); c.line_to(0, -92); c.line_to(62, -62); c.move_to(0, -92); c.curve_to(0, -106, 16, -104, 14, -115); c.curve_to(12, -126, -8, -124, -8, -114); c.set_source_rgba(*cc, 1); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    cu = lambda q: (q.move_to(-26, -84), q.curve_to(-44, -80, -62, -74, -72, -64), q.line_to(-104, -14), q.line_to(-70, 4), q.line_to(-56, -18), q.curve_to(-55, 30, -58 + m, 66, -62 + m, 92), q.curve_to(-30 + m, 100, 30 + m, 100, 62 + m, 92), q.curve_to(58 + m, 66, 55, 30, 56, -18), q.line_to(70, 4), q.line_to(104, -14), q.line_to(72, -64), q.curve_to(62, -74, 44, -80, 26, -84), q.curve_to(12, -74, -12, -74, -26, -84), q.close_path())
    _pieza(c, cu, b, (-104, -84, 104, 98), lw=3.4, brillo=False); c.save(); c.new_path(); cu(c); c.clip()
    for i, (px, py, r_, cc) in enumerate(((-32, -44, 17, "FFF3D6"), (36, -30, 19, "FFD84A"), (-30, 12, 20, "FFD84A"), (30, 30, 17, "FFF3D6"), (-38, 66, 17, "FFF3D6"), (34, 78, 18, "FFD84A"), (-84, -22, 15, "FFD84A"), (84, -20, 15, "FFF3D6"))): _flor(c, px, py, r_, i * 0.8, hx(cc)[:3])
    for px in (-56, 56): c.move_to(px, -20); c.curve_to(px * 0.97, -38, px * 1.05, -52, px * 1.12, -60); c.set_source_rgba(*li, 0.55); c.set_line_width(2.6); c.stroke()
    c.move_to(0, -62); c.line_to(m * 0.6, 100); c.set_source_rgba(*li, 0.8); c.set_line_width(2.8); c.stroke(); c.rectangle(-66, 60, 14, 60); c.set_source_rgba(*os_, 0.25); c.fill(); _ob_brillo_pasa(c, (-104, -84, 104, 98), t); c.restore()
    for i in range(4): c.arc(5 + m * 0.1 * i, -42 + i * 36, 3.6, 0, 6.3); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(1.6); c.stroke()
    c.move_to(-22, -82); c.line_to(0, -58); c.line_to(22, -82); c.curve_to(10, -73, -10, -73, -22, -82); c.close_path(); c.set_source_rgba(*_mezcla(os_, li, 0.6), 1); c.fill()
    for sd in (-1, 1): _pieza(c, lambda q, sd=sd: (q.move_to(sd * 24, -88), q.line_to(0, -60), q.line_to(sd * 20, -46), q.line_to(sd * 44, -74), q.close_path()), _mezcla(b, (1, 1, 1), 0.22), (-44, -88, 44, -46), lw=2.2, brillo=False)
    _ob_fin(c, a)
def sobre(F, x, y, tam=420, t=0.0, k=1.0, a=1.0, abre=0.0, num=1, col="blanco"):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; b = _ob_col(col, "blanco"); lu, os_, li = _ob_tonos(b); li = hx("3A2F6E")[:3]; c = _ob_inicio(F, x, y, s, k, a); c.rotate(0.04 * math.sin(t * 2.6)); ab = eio(abre)
    _pieza(c, _pe_traza_rr(-96, -62, 192, 124, 12), _mezcla(b, (0.55, 0.5, 0.85), 0.35), (-96, -62, 96, 62), lw=3.2, brillo=False)
    if ab > 0.02:                                              # solapa abierta y carta que sale
        _pieza(c, lambda q: (q.move_to(-92, -58), q.line_to(0, -58 - 76 * ab), q.line_to(92, -58), q.close_path()), _mezcla(b, (0.5, 0.45, 0.8), 0.45), (-92, -134, 92, -58), lw=3, brillo=False); sale = 78 * ab
        c.save(); c.rectangle(-120, -260, 240, 318); c.clip(); _pieza(c, _pe_traza_rr(-76, -48 - sale, 152, 120, 7), hx("FFF8E4"), (-76, -48 - sale, 76, 60), lw=2.4, brillo=False)
        for i, w in enumerate((110, 124, 84)): rrect(c, -62, -32 - sale + i * 17, w, 7, 3.5); c.set_source_rgba(*(hx("FF5F9E") if i == 0 else hx("8C84B8"))[:3], 1); c.fill()
        c.restore()
    fr = lambda q: (q.move_to(-96, -50), q.line_to(0, 20), q.line_to(96, -50), q.line_to(96, 50), q.curve_to(96, 58, 92, 62, 84, 62), q.line_to(-84, 62), q.curve_to(-92, 62, -96, 58, -96, 50), q.close_path()); _pieza(c, fr, b, (-96, -50, 96, 62), lw=3.0, brillo=False)
    for sd in (-1, 1): c.move_to(sd * 92, 58); c.line_to(sd * 16, 8); c.set_source_rgba(*li, 0.45); c.set_line_width(3); c.stroke()
    if ab < 0.98: _pieza(c, lambda q: (q.move_to(-92, -58), q.line_to(92, -58), q.line_to(8, 22 - 80 * ab), q.curve_to(3, 27 - 80 * ab, -3, 27 - 80 * ab, -8, 22 - 80 * ab), q.close_path()), _mezcla(b, (1, 1, 1), 0.5), (-92, -58, 92, 26), lw=3, brillo=False); c.arc(0, -6 - 30 * ab, 15, 0, 6.3); c.set_source_rgba(*hx("FF3D7A")); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2.6); c.stroke(); _estrella_camino(c, 0, -6 - 30 * ab, 8.5); c.set_source_rgba(1, 1, 1, 1); c.fill()
    if num:                                                    # globito rojo de mensaje nuevo
        z = 1 + 0.10 * max(0, math.sin(t * 7)); _pieza(c, _pe_elipse(88, -62, 25 * z, 25 * z), hx("FF2F4F"), (63, -87, 113, -37), lw=2.8); font(c, 34); e_ = c.text_extents(str(num)); c.move_to(88 - e_.x_advance / 2, -50); c.text_path(str(num)); c.set_source_rgba(1, 1, 1, 1); c.fill()
    _ob_fin(c, a)
def maletin(F, x, y, tam=480, t=0.0, k=1.0, a=1.0, abre=0.0, col="madera"):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; b = _ob_col(col); lu, os_, li = _ob_tonos(b); ab = eio(abre); _ob_sombra(F.c, x, y, tam * 0.55 * k, tam * 0.05 * k, a); c = _ob_inicio(F, x, y, s, k, a); oro = hx("FFC23A")[:3]
    if ab > 0.02:
        h_ = 96 * ab; _pieza(c, lambda q: (q.move_to(-94, -60), q.line_to(-86, -60 - h_), q.line_to(86, -60 - h_), q.line_to(94, -60), q.close_path()), _mezcla(b, os_, 0.15), (-94, -60 - h_, 94, -60), lw=3, brillo=False); c.move_to(-82, -62); c.line_to(-76, -52 - h_); c.line_to(76, -52 - h_); c.line_to(82, -62); c.close_path(); c.set_source_rgba(*hx("5B2348")); c.fill()
        for f, yy in ((1, -66), (0, -54)):                     # fajos de billetes
            for i in range(5):
                px = -74 + i * 31 + 5 * f; _pieza(c, _pe_traza_rr(px, yy - 12 * ab, 29, 20, 3), hx("6FD98A"), (px, yy - 12, px + 29, yy + 8), lw=1.6, brillo=False); c.rectangle(px + 10, yy - 12 * ab, 9, 20); c.set_source_rgba(*hx("FFF3D6")); c.fill()
        for i in range(5): u = (t * 0.9 + i / 5) % 1; destello = 7 * math.sin(math.pi * u) * ab; _estrella_camino(c, -66 + i * 33, -84 - 40 * u, destello + 0.1, t + i, 0.3); c.set_source_rgba(1, 0.97, 0.7, 1); c.fill()
    _pieza(c, _pe_traza_rr(-96, -62, 192, 62, 9), b, (-96, -62, 96, 0), lw=3.2)
    if ab < 0.5: _pieza(c, _pe_traza_rr(-96, -118, 192, 60, 9), _mezcla(b, lu, 0.2), (-96, -118, 96, -58), lw=3.2); [(c.move_to(-30, -118), c.curve_to(-30, -146, 30, -146, 30, -118), c.set_source_rgba(*cc, 1), c.set_line_width(w), c.stroke()) for w, cc in ((16, li), (9, _mezcla(b, (0, 0, 0.1), 0.35)))]
    for sx_ in (-58, 58): _pieza(c, _pe_traza_rr(sx_ - 10, -66 if ab < 0.5 else -56, 20, 15, 3), oro, (sx_ - 10, -66, sx_ + 10, -50), lw=1.8)
    for px, py in ((-96, 0), (96, 0)): c.save(); _pe_traza_rr(-96, -62, 192, 62, 9)(c); c.clip(); c.arc(px, py, 22, 0, 6.3); c.set_source_rgba(*oro, 1); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2); c.stroke(); c.restore()
    for i in range(16): c.move_to(-82 + i * 11, -9); c.line_to(-76 + i * 11, -9); c.set_source_rgba(*lu, 0.75); c.set_line_width(1.8); c.stroke()
    _ob_fin(c, a)
def camara_seguridad(F, x, y, tam=320, t=0.0, k=1.0, a=1.0, mira=None, voltea=False, haz=1.0):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 100.0; c = F.c; sx, sy, ro = _entrada(k); mira = math.sin(t * 0.9) if mira is None else mira; F.save(); [(q.translate(x, y), q.rotate(ro), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    _pieza(c, _pe_traza_rr(-52, -26, 12, 52, 4), hx("8E9AB8"), (-52, -26, -40, 26), lw=1.8, brillo=False); _cr_pincel(c, lambda q: (q.move_to(-42, 0), q.line_to(-22, 2), q.line_to(-14, -10)), 7, hx("AEB8D6")[:3], *_ob_tonos(hx("AEB8D6")[:3]), 1.5)
    F.save(); [(q.translate(-12, -12), q.rotate(0.40 + 0.26 * mira)) for q in F.both()]
    if haz > 0.01:
        for q, al in ((c, 0.40), (F.g, 0.12)): q.move_to(52, -10); q.line_to(230, -62); q.line_to(230, 66); q.line_to(52, 12); q.close_path(); q.set_source(lgrad(52, 0, 226, 0, [(0, (1, 0.35, 0.4, al * haz)), (1, (1, 0.35, 0.4, 0))])); q.fill()
    _pieza(c, _pe_traza_rr(-26, -17, 72, 34, 8), hx("E9EEFA"), (-26, -17, 46, 17), lw=2.0); _pieza(c, lambda q: (q.move_to(-32, -17), q.line_to(56, -24), q.line_to(58, -16), q.line_to(-30, -9), q.close_path()), hx("5466A8"), (-32, -24, 58, -9), lw=1.6, brillo=False)
    _pieza(c, _pe_traza_rr(44, -13, 10, 27, 4), hx("3A3F5C"), (44, -13, 54, 14), lw=1.6, brillo=False); _pieza(c, _pe_elipse(54, 0.5, 5, 10), hx("3FA8E8"), (49, -10, 59, 11), lw=1.2)
    on = math.sin(t * 6) > -0.2; c.arc(-14, 5, 4, 0, 6.3); c.set_source_rgba(*((1, 0.2, 0.28) if on else (0.45, 0.1, 0.2)), 1); c.fill()
    if on: F.g.arc(-14, 5, 5, 0, 6.3); F.g.set_source_rgba(1, 0.2, 0.25, 0.9); F.g.fill()
    F.restore(); F.restore()

# 5) SONIDOS generados por el motor: ("portal", t, 0.16) ("descarga", t, 0.12) ("mensaje", t, 0.14) ("ritmo", t, 0.12) = 4 golpes de discoteca, 2 s
def _s_portal():
    L = int(1.3 * SR); tt = np.arange(L) / SR; r = np.random.default_rng(21).standard_normal(L); n = np.convolve(r, np.ones(60) / 8, "same"); f = 90 + 330 * (tt / 1.3) ** 2; w = 0.55 * np.sin(2 * np.pi * np.cumsum(f) / SR + 3 * np.sin(2 * np.pi * 7 * tt)) + 0.3 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR) + 0.35 * n * (0.5 + 0.5 * np.sin(2 * np.pi * (5 + 6 * tt) * tt)); w *= np.minimum(1, tt / 0.25) * np.minimum(1, (1.3 - tt) / 0.25); return w / np.abs(w).max()
def _s_descarga():
    L = int(0.5 * SR); tt = np.arange(L) / SR; r = np.random.default_rng(22); comp = np.repeat((r.random(L // 400 + 1) > 0.45).astype(float), 400)[:L]; w = np.tanh(3 * np.sin(2 * np.pi * 110 * tt)) * 0.5 * comp + 0.45 * r.standard_normal(L) * comp * np.exp(-tt * 5); w = np.convolve(w, np.ones(5) / 5, "same") * np.exp(-tt * 4.5); return w / np.abs(w).max()
def _s_mensaje():
    L = int(0.7 * SR); tt = np.arange(L) / SR; w = np.zeros(L)
    for t0, f in ((0.0, 1175), (0.11, 1568), (0.22, 1976)): q = np.maximum(0, tt - t0); w += (tt >= t0) * (np.sin(2 * np.pi * f * q) + 0.25 * np.sin(2 * np.pi * 3 * f * q) * np.exp(-q * 20)) * np.exp(-q * 11)
    return w / np.abs(w).max()
def _s_ritmo():
    L = int(2.0 * SR); tt = np.arange(L) / SR; w = np.zeros(L); r = np.random.default_rng(23).standard_normal(L); alto = r - np.convolve(r, np.ones(6) / 6, "same")
    for i in range(4): q = np.maximum(0, tt - i * 0.5); w += (tt >= i * 0.5) * np.sin(2 * np.pi * (48 * q + 5.5 * (1 - np.exp(-q * 22)))) * np.exp(-q * 9); z = np.maximum(0, tt - i * 0.5 - 0.25); w += (tt >= i * 0.5 + 0.25) * 0.28 * alto * np.exp(-z * 38)
    for i, f in enumerate((110, 110, 131, 98, 110, 147, 131, 98)): q = np.maximum(0, tt - i * 0.25); w += 0.30 * ((tt >= i * 0.25) & (q < 0.22)) * np.tanh(2 * np.sin(2 * np.pi * f * q)) * np.exp(-q * 9)
    return w / np.abs(w).max()
SFX.update(portal=_s_portal, descarga=_s_descarga, mensaje=_s_mensaje, ritmo=_s_ritmo)
for _n in "portal torre_electrica moto camisa sobre maletin camara_seguridad".split(): globals()[_n] = _con_pop(globals()[_n])
for _n in "moto maletin".split(): globals()[_n] = _con_aire(globals()[_n])

# =====================================================================================================================
# ---------- 19 dic 2026: TOMAS 3D hechas en Blender (shorts/motor3d/) dentro de un Short, y transición de 2D a 3D ----------
# =====================================================================================================================
#   clip3d(F, "portal-ladron", lt, fps=24)             pinta a pantalla completa una toma ya renderizada: nombre de shorts/motor3d/tomas/listas/,
#        un .mp4 o una carpeta de cuadros (0000.jpg, 0001.jpg, … de 1080 × 1920).
#        Encima siguen el texto del gancho, chip() y los subtítulos. La mascota 2D no sale en esos cuadros (en 3D va L.Mascota) ni los efectos del dibujo.
#        Si la toma se acaba, se queda en el último cuadro. Devuelve False si la toma no existe, para dibujar la toma en 2D: if not clip3d(F, …): escena_2d(F)
#   losetas3d(F, "portal-ladron", lt, lambda f: escena_2d(f), t, t0=1.2, dur=0.9)      la escena 2D llena la pantalla; en t0 se parte en losetas que
#        se voltean y salen volando, y atrás aparece la toma 3D (que empieza a correr en t0). Úsala solo si la toma 3D muestra LO MISMO que la 2D.
_C3D_L = {}
def _cuadros3d(toma):
    """toma = carpeta con cuadros, un .mp4, o el nombre de una toma guardada en shorts/motor3d/tomas/listas/ ("portal-ladron")"""
    if toma in _C3D_L: return _C3D_L[toma]
    d = toma; mp4 = next((p for p in (toma, os.path.join(os.path.dirname(os.path.abspath(__file__)), "motor3d", "tomas", "listas", toma + ".mp4")) if p.endswith(".mp4") and os.path.isfile(p)), None)
    if mp4:
        d = os.path.abspath(os.path.join("cuadros3d", os.path.basename(mp4)[:-4])); listo = os.path.join(d, "listo")
        if not os.path.exists(listo):
            tmp = d + f".{os.getpid()}"; os.makedirs(tmp, exist_ok=True); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-fps_mode", "passthrough", "-q:v", "2", "-start_number", "0", os.path.join(tmp, "%04d.jpg")], check=True); open(os.path.join(tmp, "listo"), "w").close()
            try: os.rename(tmp, d)
            except OSError: pass                             # otro proceso ya lo sacó
    _C3D_L[toma] = sorted(os.path.join(d, f) for f in os.listdir(d) if re.match(r"\d+\.(jpg|png)$", f)) if os.path.isdir(d) else []; return _C3D_L[toma]
def _pinta_rgb(c, img):
    b = np.empty((H, W, 4), np.uint8); b[:, :, 0], b[:, :, 1], b[:, :, 2], b[:, :, 3] = img[:, :, 2], img[:, :, 1], img[:, :, 0], 255; sup = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H, W * 4); c.save(); c.identity_matrix(); c.set_source_surface(sup, 0, 0); c.paint(); c.restore(); return sup
def clip3d(F, carpeta, lt, fps=24):
    L = _cuadros3d(carpeta)
    if not L: return False
    if _AIRE["seco"] is not None or F.surf.get_width() != W: return True                                 # ensayo
    im = Image.open(L[max(0, min(len(L) - 1, int(lt * fps + 1e-6)))]).convert("RGB"); im = im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS); _pinta_rgb(F.c, np.asarray(im)); _C3D[0] = True; _ESCENARIO[0] = True; return True
def losetas3d(F, carpeta, lt, escena2d, t, t0=1.2, dur=0.9, fps=24, nx=9, ny=16):
    u = (lt - t0) / dur
    if u <= 0 or not _cuadros3d(carpeta): return escena2d(F)
    if not clip3d(F, carpeta, lt - t0, fps) or _AIRE["seco"] is not None or u >= 1 or F.surf.get_width() != W: return
    f2 = Fr(); _C3D[0] = False; escena2d(f2)
    if MASCOTA: mascota(f2, t)
    img = _luces(f2.imagen(), t); _C3D[0] = True; _ESCENARIO[0] = True; b = np.empty((H, W, 4), np.uint8); b[:, :, :3] = img[:, :, ::-1]; b[:, :, 3] = 255; sup = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H, W * 4); c = F.c; w, h = W / nx, H / ny; c.save(); c.identity_matrix(); T = []
    for i in range(nx):
        for j in range(ny):
            x, y = (i + .5) * w, (j + .5) * h; r = math.hypot((x - W / 2) / (W / 2) * .8, (y - H * .52) / (H / 2)); v = max(0.0, min(1.0, (u * 1.75 - r * .55 - .15 * _ez(i, j * 7)) / .6)); T.append((v, i, j, x, y))
    for v, i, j, x, y in sorted(T):                             # las que ya vienen hacia la cámara se pintan al final
        if v >= 1: continue
        e = v * v; z = 1 + 1.5 * e; g = math.cos((2.6 + _ez(i, j)) * e * 1.5); px, py = W / 2 + (x - W / 2) * (1 + .9 * e), H / 2 + (y - H / 2) * (1 + .8 * e) + 90 * e * (_ez(j, i) - .3); rot = (1.6 * _ez(i + 1, j) - .8) * e
        for paso in (0, 1):
            if paso == 0 and v < .02: continue
            c.save(); c.translate(px + (16 * e + 5 if paso == 0 else 0), py + (34 * e + 8 if paso == 0 else 0)); c.rotate(rot); c.scale(z * (g if abs(g) > .04 else .04), z); m_ = .6 if v < .02 else 0; c.rectangle(-w / 2 - m_, -h / 2 - m_, w + 2 * m_, h + 2 * m_)
            if paso == 0: c.set_source_rgba(0.02, 0, 0.05, .45 * min(1, 6 * v) * (1 - e)); c.fill(); c.restore(); continue
            al = min(1, (1 - v) * 3.2)
            if g > 0: c.clip(); c.set_source_surface(sup, -x, -y); c.paint_with_alpha(al); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgba(0, 0, 0, .55 * (1 - abs(g)) * al); c.fill()
            else: c.set_source(lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, (.36, .27, .62, al)), (1, (.10, .07, .24, al))])); c.fill()
            if v > .02: c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgba(1, 1, 1, .35 * al * (1 - abs(g) * .5)); c.set_line_width(2.5 / z); c.stroke()
            c.restore()
    c.restore()

# =====================================================================================================================
# ---------- 20 dic 2026 (director de arte): hoyo negro que se traga una isla, autobús escolar, muro de pantallas (Short de Fortnite) ----------
# =====================================================================================================================
#   hoyo_negro(F, x, y_centro, r=380, col="cielo", t, k, a, fuerza=1.0)      r = radio del disco completo. fuerza 0 = solo el círculo negro con un
#        aro delgado que late ("no hay nada más"); 1 = disco de luz que gira, un lado más brillante, polvo y piedras que caen en espiral.
#   isla(F, x, y_pasto, tam=760, t, k, tipo="vieja"|"nueva", a)              isla flotante inventada (árboles, casas, torre); "nueva" = otros colores, con río y cascada.
#        y_pasto = centro de la parte de arriba; la roca cuelga 0.45 × tam.
#   with despedaza(F, lt, (cx, cy), (px, py), t0, dur, radio=400, n=13, hasta=1.0, al_reves=False):  isla(F, cx, cy, …)
#        lo de adentro se rompe en pedazos que vuelan en espiral hacia (px, py) y se encogen (el hoyo, una aspiradora, un portal).
#        hasta=0.45 con lt=9 = ya a medio romper desde el cuadro 0. al_reves=True = los pedazos salen y se arma.
#   autobus(F, x, y_suelo, tam=760, t, k, vel=1, voltea=False, pasajeros=4)  autobús escolar común, sin letras
#   muro_pantallas(F, t, pantalla, cols=7, filas=11, centro=True)            cientos de teles de borde a borde con lo mismo; pantalla(F, x, y, w, h) se dibuja
#        una vez. Con `with camara(F, lt, desde=6.0, hasta=1.0, centro=(540, 960)):` empieza en una sola y se abre.
def hoyo_negro(F, x, y, r=380, col="cielo", t=0.0, k=1.0, a=1.0, fuerza=1.0):
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); b = _mezcla(b, (0.15, 0.45, 1.0), 0.35); cl = _mezcla(b, (1, 1, 1), 0.6); bl = _mezcla(b, (1, 1, 1), 0.92); osc = tuple(v * 0.30 for v in b); mo = hx("8A4DFF")[:3]; c = F.c
    kk = back(k) if k < 1 else 1.0; f = max(0.0, min(1.0, fuerza)); s = r * kk * (1 + 0.012 * math.sin(t * 2.7)); R0 = lerp(0.60, 0.46, f)
    F.save(); [(q.translate(x, y), q.rotate(-0.16 * f), q.scale(s, s * (1 - 0.10 * f))) for q in F.both()]; c.push_group(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if f > 0.01:
        for q, al in ((c, 0.75), (F.g, 0.16)): q.set_source(rgrad(0, 0, R0 * 0.98, 1.75, [(0, (*b, 0 if q is F.g else al * f)), (0.12, (*b, al * f)), (0.4, (*mo, al * 0.42 * f)), (1, (*mo, 0))])); q.arc(0, 0, 1.75, 0, 6.3); q.fill()
        for i in range(7):                                     # brazos anchos que se enrollan
            iz, de = [], []
            for j in range(26):
                u = j / 25; ro = 0.42 + 0.98 * u ** 1.15; th = 2 * math.pi * i / 7 - t * 1.5 + 3.3 * (1 - u) ** 1.4; w = 0.36 * math.sin(math.pi * min(1, 0.25 + 0.75 * u)) * (1 - u * 0.25)
                iz.append((ro * math.cos(th), ro * math.sin(th))); de.append((ro * math.cos(th + w), ro * math.sin(th + w)))
            c.new_path(); [c.line_to(*q) for q in iz + de[::-1]]; c.close_path(); c.set_source(rgrad(0, 0, 0.44, 1.4, [(0, (*(b if i % 2 else cl), 0.95 * f)), (0.35, (*(b if i % 2 else mo), 0.75 * f)), (1, (*mo, 0))])); c.fill()
        for i in range(150):                                   # hilos del disco: los de adentro giran más rápido
            ro = 0.48 + 0.62 * _ez(1, i) ** 1.3 + 0.05 * _ez(2, i * 3); an = 6.283 * _ez(3, i * 7 + 1) + i * 0.7 - t * (2.9 / (0.35 + ro)); L = 0.22 + 0.75 * _ez(4, i + 5); u = (ro - 0.48) / 0.65
            lado = 0.62 + 0.38 * math.cos(an + L / 2 - 2.6); cc = _mezcla(_mezcla(bl, b, min(1, u * 1.5)), mo, max(0, u - 0.55)); c.arc(0, 0, ro, an, an + L); c.set_source_rgba(*cc, min(1, (1.0 - 0.55 * u) * lado * 1.15) * f); c.set_line_width(0.010 + 0.024 * _ez(5, i)); c.stroke()
        for i in range(44):                                    # piedras y chispas que caen en espiral
            u = (t * (0.22 + 0.25 * _ez(6, i)) + _ez(0, i * 5 + 2)) % 1; ro = lerp(1.75, 0.46, u ** 1.5); an = 6.283 * _ez(1, i * 9) - 4.2 * u ** 1.4 - t * 0.25; q = (0.012 + 0.030 * _ez(2, i)) * (1 - 0.65 * u); al = min(1, 6 * u) * f
            c.save(); c.translate(ro * math.cos(an), ro * math.sin(an)); c.rotate(an + 1.2)
            if i % 3: c.scale(1 + 3.2 * u, 0.55); c.arc(0, 0, q, 0, 6.3); c.set_source_rgba(*bl, al); c.fill()
            else:
                c.rotate(t * 2 + i); [c.line_to(q * 1.7 * (0.75 + 0.35 * _ez(3, i + j)) * math.cos(j * 1.047), q * 1.7 * (0.75 + 0.35 * _ez(4, i + j)) * math.sin(j * 1.047)) for j in range(6)]; c.close_path(); c.set_source_rgba(*_mezcla(hx("6A6AA8")[:3], b, 0.4), al); c.fill_preserve(); c.set_source_rgba(*osc, al); c.set_line_width(0.010); c.stroke()
            c.restore()
        c.set_source(rgrad(0, 0, R0 * 0.94, R0 * 1.34, [(0, (*bl, 1.0 * f)), (0.25, (*cl, 0.85 * f)), (1, (*b, 0))])); c.arc(0, 0, R0 * 1.34, 0, 6.3); c.fill()
    c.arc(0, 0, R0, 0, 6.3); c.set_source(rgrad(0, 0, R0 * 0.55, R0, [(0, (0, 0, 0.005, 1)), (0.8, (0.005, 0.0, 0.03, 1)), (1, (*tuple(v * 0.10 for v in b), 1))])); c.fill()
    late = 0.5 + 0.5 * math.sin(t * 3.0)
    for w_, al, cc in ((0.10, 0.22 + 0.12 * late, b), (0.045, 0.75, cl), (0.018, 1.0, (1, 1, 1))): c.arc(0, 0, R0 * 1.005, 0, 6.3); c.set_source_rgba(*cc, al); c.set_line_width(w_ * lerp(0.75, 1, f)); c.stroke()
    c.arc(0, 0, R0 * 1.005, 2.2, 4.6); c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(0.034); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); F.g.arc(0, 0, R0 * 1.01, 0, 6.3); F.g.set_source_rgba(*b, (0.35 + 0.15 * late) * a); F.g.set_line_width(0.05); F.g.stroke(); F.restore()

_ISLA_COL = {"vieja": ("58CF6E", "2F9E5B", "B07BE0", "7A4FB8", "FF7A5C"), "nueva": ("FFC04A", "E8843A", "4FB7D9", "2F7CB0", "FF5F9E")}      # pasto, árboles, roca clara, roca oscura, techos
def isla(F, x, y, tam=760, t=0.0, k=1.0, tipo="vieja", a=1.0, flota_=1.0):
    if k <= 0.01 or a <= 0.01: return
    pa, ar, r1, r2, te = [hx(v)[:3] for v in _ISLA_COL.get(tipo, _ISLA_COL["vieja"])]; s = tam / 200.0; c = _ob_inicio(F, x, y + 6 * s * math.sin(t * 1.3) * 0.5 * flota_, s, k, a); nueva = tipo == "nueva"; li = _ob_tonos(r2)[2]
    # roca colgante con caras
    xs = [-92, -74, -52, -30, -8, 14, 38, 60, 80, 93]; pr = [10, 34, 52, 76, 92, 84, 66, 46, 28, 8]
    ro = lambda q: (q.move_to(-99, 0), [q.line_to(v, 8 + p_) for v, p_ in zip(xs, pr)], q.line_to(99, 0), q.close_path()); _pieza(c, ro, r1, (-99, 0, 99, 100), lw=2.2, brillo=False)
    c.save(); ro(c); c.clip()
    for i in range(len(xs) - 1):
        for cc, al, dx in ((r2, 0.55, 0), (_mezcla(r1, (1, 1, 1), 0.35), 0.55, -9)): c.move_to(xs[i] + dx, 0); c.line_to(xs[i] + 7 + dx, 8 + pr[i] * 0.55); c.line_to(xs[i + 1] + dx, 8 + pr[i + 1]); c.line_to(xs[i] + 15 + dx, 0); c.close_path(); c.set_source_rgba(*cc, al if i % 2 == (dx == 0) else al * 0.35); c.fill()
    for i, (px, py) in enumerate(((-60, 26), (-18, 48), (24, 38), (56, 24))): _estrella_camino(c, px, py, 5.5 + i % 2 * 2, 0.3 * i, 0.42); c.set_source_rgba(*hx("7DF3FF" if nueva else "FFE36A")[:3], 0.95); c.fill()
    c.restore()
    if nueva:                                                  # cascada que cae por el borde
        c.rectangle(13, 10, 17, 92); c.set_source(lgrad(0, 10, 0, 104, [(0, hx("5FD8FF")), (0.6, (0.75, 0.96, 1, 0.9)), (1, (1, 1, 1, 0))])); c.fill()
        for j in range(5): yy = 14 + ((t * 60 + j * 18) % 86); c.move_to(16 + j * 2.8, yy); c.line_to(16 + j * 2.8, yy + 9); c.set_source_rgba(1, 1, 1, 0.8 * (1 - yy / 110)); c.set_line_width(1.6); c.stroke()
    # pasto: plataforma con orilla que escurre
    pas = lambda q: (q.save(), q.scale(100, 27), q.arc(0, 0, 1, math.pi, 2 * math.pi), q.restore(), [q.curve_to(100 - i * 20, 9 + 7 * (i % 2), 88 - i * 20, 20 + 6 * ((i + 1) % 2), 80 - i * 20, 14 + 4 * (i % 3)) for i in range(9)], q.curve_to(-82, 22, -100, 12, -100, 0), q.close_path()); _pieza(c, pas, pa, (-100, -27, 100, 24), lw=2.2, brillo=False)
    c.save(); pas(c); c.clip(); c.save(); c.translate(0, -2); c.scale(94, 23); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source(lgrad(-90, -24, 60, 24, [(0, (*_mezcla(pa, (1, 1, 1), 0.42), 1)), (1, (*pa, 1))])); c.fill()
    if nueva:                                                  # río
        for w_, cc in ((24, _mezcla(pa, (0.5, 0.2, 0.1), 0.35)), (18, hx("38BDF0")[:3]), (7, hx("9BEBFF")[:3])): c.move_to(-46, -24); c.curve_to(-10, -18, -40, -4, -6, -2); c.curve_to(24, 0, 12, 10, 21, 28); c.set_source_rgba(*cc, 1); c.set_line_width(w_); c.stroke()
    else:                                                      # camino de tierra
        c.move_to(-70, 2); c.curve_to(-30, 14, 0, -4, 34, 4); c.curve_to(50, 8, 60, 2, 78, -4); c.set_source_rgba(*hx("F2D08A")[:3], 1); c.set_line_width(7); c.stroke()
    for i in range(16): px = -82 + i * 11; py = -16 + 30 * _ez(2, i) * (1 - (px / 100) ** 2); c.move_to(px, py); c.line_to(px + 2, py - 4); c.line_to(px + 4, py); c.set_source_rgba(*ar, 0.8); c.set_line_width(1.5); c.stroke()
    c.restore()
    def copa(px, py, e, n):
        m = math.sin(t * 2 + n) * 1.2; _pieza(c, _pe_traza_rr(px - 2.4 * e, py - 16 * e, 4.8 * e, 17 * e, 1.5), hx("9A623E"), (px - 3, py - 16 * e, px + 3, py), lw=1.5, brillo=False)
        if nueva: [_pieza(c, _pe_elipse(px + dx * e + m, py + dy * e, rr * e, rr * e * 0.9), _mezcla(ar, (1, 0.5, 0.3), 0.15 * j), (px - 14 * e, py - 40 * e, px + 14 * e, py - 12 * e), lw=1.5, brillo=False) for j, (dx, dy, rr) in enumerate(((-7, -20, 9), (8, -21, 9), (0, -29, 11)))]
        else: [_pieza(c, lambda q, j=j: (q.move_to(px + m * j * 0.5, py - (26 + 9 * j) * e), q.line_to(px + (13 - 2.6 * j) * e, py - (10 + 9 * j) * e), q.line_to(px - (13 - 2.6 * j) * e, py - (10 + 9 * j) * e), q.close_path()), _mezcla(ar, (1, 1, 0.6), 0.07 * j), (px - 13 * e, py - 45 * e, px + 13 * e, py - 10 * e), lw=1.5, brillo=False) for j in range(3)]
    def casa(px, py, e, cc, tc):
        _pieza(c, _pe_traza_rr(px - 13 * e, py - 20 * e, 26 * e, 20 * e, 1.5), cc, (px - 13 * e, py - 20 * e, px + 13 * e, py), lw=1.6, brillo=False); c.move_to(px + 5 * e, py - 19 * e); c.line_to(px + 13 * e, py - 19 * e); c.line_to(px + 13 * e, py); c.line_to(px + 5 * e, py); c.set_source_rgba(0.15, 0.05, 0.25, 0.22); c.fill()
        _pieza(c, lambda q: (q.move_to(px - 17 * e, py - 18 * e), q.line_to(px - 9 * e, py - 33 * e), q.line_to(px + 9 * e, py - 33 * e), q.line_to(px + 17 * e, py - 18 * e), q.close_path()), tc, (px - 17 * e, py - 33 * e, px + 17 * e, py - 18 * e), lw=1.6, brillo=False)
        rrect(c, px - 4 * e, py - 11 * e, 8 * e, 11 * e, 1.5); c.set_source_rgba(*hx("5A3350")); c.fill(); rrect(c, px - 11 * e, py - 14 * e, 5 * e, 5 * e, 0.8); c.set_source_rgba(*hx("FFF3A6")); c.fill(); rrect(c, px + 6 * e, py - 14 * e, 5 * e, 5 * e, 0.8); c.set_source_rgba(*hx("FFF3A6")); c.fill()
    te2 = hx("4C9BFF" if not nueva else "8E63FF")[:3]; copa(-72, -8, 0.9, 1); copa(70, -10, 0.95, 2); casa(44, -8, 0.95, hx("FFF1DA")[:3], te)
    _pieza(c, lambda q: (q.move_to(-10, -12), q.line_to(-6, -58), q.line_to(14, -58), q.line_to(18, -12), q.close_path()), hx("E6E9F8")[:3], (-10, -58, 18, -12), lw=1.8, brillo=False)                     # torre de vigía
    for i in range(3): c.rectangle(-8.5 + i * 0.6, -26 - 13 * i, 25 - i * 1.6, 5); c.set_source_rgba(*te2, 0.9); c.fill()
    _pieza(c, _pe_traza_rr(-12, -71, 32, 14, 2.5), te2, (-12, -71, 20, -57), lw=1.8, brillo=False); rrect(c, -8, -68, 24, 7, 1.5); c.set_source_rgba(*hx("FFF3A6")); c.fill(); _pieza(c, lambda q: (q.move_to(-15, -70), q.line_to(4, -84), q.line_to(23, -70), q.close_path()), te, (-15, -84, 23, -70), lw=1.8, brillo=False)
    c.move_to(4, -84); c.line_to(4, -100); c.set_source_rgba(*li, 1); c.set_line_width(1.8); c.stroke(); m = 3 * math.sin(t * 6); _pieza(c, lambda q: (q.move_to(4, -100), q.curve_to(12, -103 + m, 16, -97 - m, 24, -99 + m), q.line_to(24, -90 + m), q.curve_to(16, -88 - m, 12, -94 + m, 4, -91), q.close_path()), hx("FFD23E"), (4, -103, 24, -88), lw=1.3, brillo=False)
    casa(-46, 6, 1.12, hx("FFE0E6")[:3], te2); copa(-18, 12, 0.85, 3); copa(80, 4, 0.8, 4); copa(50, 14, 0.72, 5); _ob_fin(c, a)

@contextmanager
def despedaza(F, lt, centro, hacia, t0=0.0, dur=1.2, radio=400, n=13, hasta=1.0, al_reves=False):
    u = max(0.0, min(1.0, (lt - t0) / max(1e-3, dur))) * hasta
    if al_reves: u = 1 - u
    if u <= 0.002 or _AIRE["seco"] is not None: yield u; return
    c0 = F.c; sup = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c1 = cairo.Context(sup); c1.set_matrix(c0.get_matrix()); F.c = c1; g0 = F.g; F.g = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)); F.g.set_matrix(g0.get_matrix()); s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
    try: yield u
    finally: F.c = c0; F.g = g0; _SIN_SOMBRA[0] = s0
    m = c0.get_matrix(); cx, cy = m.transform_point(*centro); px, py = m.transform_point(*hacia); ra = radio * math.hypot(m.yx, m.yy); semi = [(cx, cy)]
    for i in range(1, n): an = i * 2.39996; rr = ra * math.sqrt(i / n) * 0.92; semi.append((cx + rr * math.cos(an), cy + rr * math.sin(an) * 0.8))
    piezas = []
    for i, (sx, sy) in enumerate(semi):                        # celda de Voronoi de cada semilla, recortada contra las demás
        pol = [(sx - 3 * ra, sy - 3 * ra), (sx + 3 * ra, sy - 3 * ra), (sx + 3 * ra, sy + 3 * ra), (sx - 3 * ra, sy + 3 * ra)]
        for j, (qx, qy) in enumerate(semi):
            if i == j or not pol: continue
            mx, my, nx, ny = (sx + qx) / 2, (sy + qy) / 2, qx - sx, qy - sy; d = [(vx - mx) * nx + (vy - my) * ny for vx, vy in pol]; nu = []
            for a_ in range(len(pol)):
                b_ = (a_ + 1) % len(pol)
                if d[a_] <= 0: nu.append(pol[a_])
                if d[a_] * d[b_] < 0: z = d[a_] / (d[a_] - d[b_]); nu.append((lerp(pol[a_][0], pol[b_][0], z), lerp(pol[a_][1], pol[b_][1], z)))
            pol = nu
        piezas.append((math.hypot(sx - px, sy - py), i, sx, sy, pol))
    dm = max(1.0, max(v[0] for v in piezas)); dn = min(v[0] for v in piezas); c0.save(); c0.identity_matrix()
    for d, i, sx, sy, pol in sorted(piezas, reverse=True):     # primero se van los que están más cerca del hoyo
        v = max(0.0, min(1.0, (u * 1.75 - 0.75 * (d - dn) / max(1, dm - dn + 1)) )); e = v ** 1.8
        if v >= 0.985: continue
        an = math.atan2(sy - py, sx - px) + 2.2 * e; rr = d * (1 - e) + 46 * math.sin(math.pi * min(1, v * 1.5)) * (1 - e); z = 1 - 0.88 * e; qx, qy = px + rr * math.cos(an), py + rr * math.sin(an); gi = (1.0 + 1.6 * _ez(2, i)) * (1 if i % 2 else -1) * e * 2
        c0.save(); c0.translate(qx, qy); c0.rotate(gi); c0.scale(z, z); c0.translate(-sx, -sy); ab = 1 - 0.05 * min(1, v * 8)                     # las grietas se abren
        c0.translate(sx, sy); c0.scale(ab, ab); c0.translate(-sx, -sy); c0.new_path(); [c0.line_to(*q) for q in pol]; c0.close_path(); c0.clip(); c0.set_source_surface(sup, 0, 0); c0.paint(); c0.restore()
    c0.restore()

def autobus(F, x, y, tam=760, t=0.0, k=1.0, a=1.0, vel=1.0, voltea=False, pasajeros=4, col="oro"):
    if k <= 0.01 or a <= 0.01: return
    b = _ob_col(col); b = _mezcla(b, (1, 0.72, 0.08), 0.6); lu, os_, li = _ob_tonos(b); s = tam / 200.0; c = F.c; _ob_sombra(c, x, y, tam * 0.55 * k, tam * 0.055 * k, a); sx, sy, ro = _entrada(k); v = min(1, abs(vel)); sal = v * (0.9 * math.sin(t * 16) + 0.5 * math.sin(t * 27))
    F.save(); [(q.translate(x, y), q.rotate(ro), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]; neg = hx("2E2A4A")[:3]; P = lambda fn, cc, caja, lw=1.8, br=False: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br)
    for q, al in ((c, 0.30), (F.g, 0.22)): q.move_to(98, -32); q.line_to(190, -46); q.line_to(196, 0); q.line_to(98, -22); q.close_path(); q.set_source(lgrad(98, 0, 190, 0, [(0, (1, 0.95, 0.6, al)), (1, (1, 0.95, 0.6, 0))])); q.fill()
    for xx in (-56, 66): c.arc(xx, -17, 21, 0, 6.3); c.set_source_rgba(0.06, 0.04, 0.11, 1); c.fill()
    F.save(); [q.translate(0, sal) for q in F.both()]
    cof = lambda q: (q.move_to(56, -58), q.line_to(84, -56), q.curve_to(96, -54, 100, -46, 100, -34), q.line_to(100, -14), q.line_to(56, -14), q.close_path()); P(cof, b, (56, -58, 100, -14), 2.2)
    caj = lambda q: (q.move_to(-98, -14), q.line_to(-98, -88), q.curve_to(-98, -98, -90, -103, -80, -103), q.line_to(48, -103), q.curve_to(60, -103, 64, -97, 65, -88), q.line_to(68, -56), q.line_to(68, -14), q.close_path()); P(caj, b, (-98, -103, 68, -14), 2.4)
    c.save(); caj(c); c.clip(); c.rectangle(-100, -104, 170, 8); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    for yy in (-50, -40, -26): c.rectangle(-100, yy, 172, 2.6); c.set_source_rgba(*neg, 1); c.fill()
    _ob_brillo_pasa(c, (-98, -103, 68, -14), t, periodo=2.4, al=0.4); c.restore()
    for i in range(6):                                         # ventanas con gente
        px = -92 + i * 22.6; P(_pe_traza_rr(px, -90, 19.4, 31, 3.5), "2B3F78", (px, -90, px + 19, -59), 1.5); c.save(); _pe_traza_rr(px, -90, 19.4, 31, 3.5)(c); c.clip()
        if i < pasajeros + 1 and i != 2:
            pi = list(PIEL.values())[(i * 3) % 4][:3]; m = 1.3 * math.sin(t * 7 + i * 1.7); c.arc(px + 9.7, -68 + m, 7, 0, 6.3); c.set_source_rgba(*pi, 1); c.fill(); c.arc(px + 9.7, -70 + m, 7.4, math.pi * 0.95, math.pi * 2.05); c.close_path(); c.set_source_rgba(*list(PELO.values())[(i * 2) % 6][:3], 1); c.fill(); [(c.arc(px + 9.7 + dx, -67 + m, 1.1, 0, 6.3), c.set_source_rgba(0.08, 0.06, 0.15, 1), c.fill()) for dx in (-1, 4)]
            rrect(c, px + 1.5, -61 + m, 16.4, 10, 3); c.set_source_rgba(*hx(("FF7A5C", "3FE0C8", "FFD23E", "9D7BFF", "FF6FB0", "6BD45A")[i])); c.fill()
        c.move_to(px - 2, -58); c.line_to(px + 11, -92); c.line_to(px + 17, -92); c.line_to(px + 4, -58); c.close_path(); c.set_source_rgba(0.8, 0.95, 1, 0.28); c.fill(); c.restore()
    P(_pe_traza_rr(46, -90, 17, 72, 3), "2B3F78", (46, -90, 63, -18), 1.6); c.rectangle(53.6, -89, 2, 70); c.set_source_rgba(*b, 1); c.fill(); c.move_to(48, -50); c.line_to(58, -88); c.line_to(62, -88); c.line_to(52, -50); c.close_path(); c.set_source_rgba(0.8, 0.95, 1, 0.3); c.fill()
    P(_pe_traza_rr(88, -20, 17, 9, 3), neg, (88, -20, 105, -11), 1.5); P(_pe_traza_rr(-104, -20, 14, 9, 3), neg, (-104, -20, -90, -11), 1.5); P(_pe_elipse(96, -36, 5.5, 6.5), "FFF6C2", (90, -43, 102, -29), 1.5); F.g.arc(96, -36, 6, 0, 6.3); F.g.set_source_rgba(1, 0.95, 0.6, 0.8); F.g.fill()
    P(_pe_traza_rr(-101, -44, 6, 10, 2), "FF3048", (-101, -44, -95, -34), 1.3); z = int(t * 4) % 2
    for i, px in enumerate((-88, 40)): P(_pe_elipse(px, -105, 5, 4.5), "FF5A4A" if i == z else "8C2A3A", (px - 5, -110, px + 5, -100), 1.4); (F.g.arc(px, -105, 6, 0, 6.3), F.g.set_source_rgba(1, 0.3, 0.2, 0.9), F.g.fill()) if i == z else None
    F.restore(); [_llanta(c, xx, -16, 16, t * 12 * vel, v) for xx in (-56, 66)]; F.restore()

def muro_pantallas(F, t, pantalla=None, cols=7, filas=11, centro=True, a=1.0):
    _ESCENARIO[0] = True; c = F.c; ew = W / cols; eh = H / filas; R = 6                          # la pantalla se dibuja UNA vez y se repite
    c.set_source(lgrad(0, 0, 0, H, [(0, hx("0A0724")), (1, hx("1B0F45"))])); c.rectangle(-W, -H, 3 * W, 3 * H); c.fill(); tw_, th_ = ew * 0.90, eh * 0.80; f2 = _FM(int(tw_ * R), int(th_ * R)); [q.scale(R, R) for q in f2.both()]
    (pantalla or (lambda f, x, y, w, h: (f.c.set_source_rgba(0, 0, 0, 1), f.c.paint(), hoyo_negro(f, x + w / 2, y + h / 2, min(w, h) * 0.62, t=t, fuerza=0))))(f2, 0, 0, tw_, th_); f2.surf.flush(); ce = (cols // 2, filas // 2)
    for j in range(-1, filas + 1):
        for i in range(-1, cols + 1):
            x, y = (i + 0.05) * ew, (j + 0.08) * eh; n = (i * 7 + j * 13) % 50; cc = hx(("3F4C9E", "7A3FB0", "B0407E", "2F7F9E", "4E3A8E")[n % 5])[:3]
            rrect(c, x - ew * 0.03, y - eh * 0.04, tw_ + ew * 0.06, th_ + eh * 0.10, ew * 0.07); c.set_source(lgrad(x, y, x + tw_, y + th_, [(0, (*_mezcla(cc, (1, 1, 1), 0.35), a)), (0.5, (*cc, a)), (1, (*_mezcla(cc, (0, 0, 0.1), 0.55), a))])); c.fill()
            c.save(); rrect(c, x, y, tw_, th_, ew * 0.05); c.clip(); c.translate(x, y); c.scale(1 / R, 1 / R); c.set_source_surface(f2.surf, 0, 0); c.paint_with_alpha(a); c.restore()
            c.save(); rrect(c, x, y, tw_, th_, ew * 0.05); c.clip(); c.move_to(x, y + th_ * 0.7); c.line_to(x + tw_ * 0.45, y); c.line_to(x + tw_ * 0.62, y); c.line_to(x, y + th_); c.close_path(); c.set_source_rgba(1, 1, 1, 0.07 * a); c.fill(); c.restore()
            c.rectangle(x + tw_ * 0.42, y + th_ + eh * 0.06, tw_ * 0.16, eh * 0.07); c.set_source_rgba(*_mezcla(cc, (0, 0, 0.1), 0.6), a); c.fill()
            if int(t * 3 + n) % 4 == 0 and not (centro and (i, j) == ce): c.arc(x + tw_ * 0.94, y + th_ + eh * 0.028, ew * 0.012, 0, 6.3); c.set_source_rgba(0.4, 1, 0.6, a); c.fill()
for _n in "hoyo_negro isla autobus".split(): globals()[_n] = _con_pop(globals()[_n])
globals()["autobus"] = _con_aire(autobus)

# ---------- 20 dic 2026: MUNDO DE JUEGO EN PÍXELES (PRIORIDAD de Dany: "como la parte plana de retro-cubitos"), hecho de origen en la cuadrícula ----------
#   m = mundo_pixel(F, t, lt, lugar="bosque"|"dia"|"cueva"|"desierto"|"nieve"|"castillo"|"espacio", quien="robot", accion="corre", …)
#     Todo se dibuja con mapas de bloques en 72 × 128 píxeles de 15 px (pixel=15; 20 o 24 = más de cerca): suelo de ladrillo con orilla, plataformas,
#     cerros, árboles, nubes y luna en capas que se mueven distinto; el personaje corre, brinca enemigos y hoyos y toma monedas; 12 dibujos por segundo.
#     quien   = "robot" "plomero" "explorador" "caballero" "ninja" "princesa" "mago" "nino" (personas por oficio) · "erizo" "raton" "rana" "tortuga"
#               "gato" "dragon" (el animal real, en sus colores) · None = solo el lugar
#     accion  = "corre" (recorre el nivel solo) · "quieto" (espera y parpadea: "¿qué pasa si no tocas nada?") · "salta" · "festeja" · "cae" (pierde)
#     enemigo = "gelatina" "murcielago" "fantasma" "caracol" "huesos" | None        vel = píxeles por segundo (22)     x0 = en qué parte del nivel empieza
#     hud     = "PUNTOS" (o None); valor = None (suma solo) o un número o texto      letrero = "GAME OVER" (grande, en letra de píxel) y letrero_y (0-128)
#     extras  = [("cofre", 40, 0), ("puerta", 60, 0), …] en la pantalla: (objeto, x, altura sobre el suelo) en píxeles del mundo: moneda gema corazon
#               llave cofre cofre_abierto puerta bandera bloque ladrillo pinchos letrero cartucho reloj calavera estrella antorcha  + cualquier personaje o enemigo
#     piso    = y (px de pantalla) del suelo: 1290 (así la mascota queda sobre los ladrillos). Devuelve {"x", "y", "arriba", "monedas"} del personaje en px.
#   Sirve con o sin motor.RETRO["on"]; con RETRO, persona() y los demás dibujos de la MISMA toma salen en la misma cuadrícula. Trae rayas de tele vieja.
#   No uses camara() encima: para acercarte, cambia pixel=15 → 24 de golpe.
def _rayas_tele(F):
    """rayas suaves de tele vieja y orillas un poco oscuras"""
    F.surf.flush(); d = np.ndarray((H, W, 4), np.uint8, F.surf.get_data())
    if "f" not in _MP_CACHE:
        f = np.ones(H, np.float32); f[4::5] = 0.80; f[3::5] = 0.92; yy = np.abs(np.linspace(-1, 1, H)) ** 4 * 0.09; xx = np.abs(np.linspace(-1, 1, W)) ** 4 * 0.09; _MP_CACHE["f"] = ((f * 1.05 - yy)[:, None] - xx[None]).clip(0, 1.05)[:, :, None]
    d[:, :, :3] = np.minimum(255, d[:, :, :3] * _MP_CACHE["f"]).astype(np.uint8); F.surf.mark_dirty()
_MP_CACHE = {}
def _mp_hex(h): return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)
_MP_PAL = dict(k="171233", w="FFFFFF", p="F2B98A", q="C97F55", r="E8475F", y="FFD23F", o="FF9A3D", g="4FC46A", v="2C8A55", b="4F8BFF", n="2C3C8C", c="3FE8FF", l="B9A4F5", u="6A3FD0", m="FF6FC8",
               t="B98A5A", z="7A5236", s="C4CEE6", d="7F8BB0", e="4A4F78", i="F4E3B8", f="E8843A", a="2EB8A6", j="1F7F80", x="57606F", h="8C3F2E")
def _mp(filas, pal=None, orilla=True, voltea=False):
    """mapa de letras → imagen con contorno oscuro de un píxel"""
    key = (tuple(filas), tuple(sorted((pal or {}).items())), orilla, voltea)
    if key in _MP_CACHE: return _MP_CACHE[key]
    P = dict(_MP_PAL, **(pal or {})); w = max(map(len, filas)); a = np.zeros((len(filas), w, 4), np.uint8)
    for j, f in enumerate(filas):
        for i, ch in enumerate(f):
            if ch not in ". ": a[j, i] = _mp_hex(P[ch])
    if orilla:
        b = np.zeros((a.shape[0] + 2, w + 2, 4), np.uint8); b[1:-1, 1:-1] = a; op = b[:, :, 3] > 0; q = np.zeros_like(op); q[1:] |= op[:-1]; q[:-1] |= op[1:]; q[:, 1:] |= op[:, :-1]; q[:, :-1] |= op[:, 1:]; b[q & ~op] = _mp_hex(P["k"]); a = b
    if voltea: a = a[:, ::-1]
    _MP_CACHE[key] = a; return a
def _mp_pon(M, a, x, y):
    """pega a con su centro de abajo en (x, y)"""
    h, w = a.shape[:2]; x0, y0 = int(round(x - w / 2)), int(round(y - h)); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(M.shape[1], x0 + w), min(M.shape[0], y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; m = s[:, :, 3] > 0; M[Y0:Y1, X0:X1][m] = s[m][:, :3]
# personas: cabeza (8 filas) + cuerpo (6) + piernas (4) según el paso
_MP_PIER = {"para": ("...ooo.ooo...", "...ooo.ooo...", "...ooo.ooo...", "...zzzzzzzz.."), "p0": ("...ooooooo...", "..ooo..ooo...", ".zooo..oooz..", ".zz......zz.."), "p1": ("....ooooo....", "....ooooo....", "....oooo.....", "....zzzzz...."),
            "salto": ("..oooooooo...", ".oooo..oooz..", ".zoo....zzz..", ".zz.........."), "falda": (".yuuuuuuuuuy.", ".uuuuuuuuuuu.", "uuuuuuuuuuuuu", "...zz...zz...")}
_MP_CARA = ("..ppkpppkpp..", ".pppkpppkppp.", ".ppppppppppp.", "..pppkkpppp..")
_MP_CAB = {"plomero": ("....yyyyy....", "..yywwyyyyy..", "..yyyyyyyyy..", ".fffffffffff."), "explorador": ("....iiiii....", "...iiiiiii...", "..hhhhhhhhh..", "iiiiiiiiiiiii"), "ninja": ("...nnnnnnn...", "..nnnnnnnnn..", ".nnnnnnnnnnn.", ".rrrrrrrrrrr."),
           "princesa": ("......c......", "...sswssss...", "..hhhhhhhhh..", ".hhhpppppphh."), "mago": ("......u......", ".....uuu.....", "....uyuuu....", ".uuuuuuuuuuu."), "nino": ("....hhhhh....", "..hhhhhhhhh..", "..hhhhhhhhh..", "..hhhppphph.."),
           "caballero": ("......r......", "....srrrs....", "..sssssssss..", "..ssswsssss..")}
_MP_CUE = {"plomero": ("...iiaiaii...", "..iiiaaaiii..", ".iiiayayaiii.", ".pp.aaaaa.pp.", "....aaaaa....", "....aaaaa...."), "explorador": ("...tttittt...", "..tttttttht..", ".ttttttthtt..", ".pp.ttthttpp.", "....hhyhh....", "....ttttt...."),
           "ninja": ("...nnnnnnn...", "..nnnnnnnnn..", ".nnnnnnnnnnn.", ".pp.nnnnn.pp.", "....rrrrr....", "....nnnnn...."), "princesa": ("..hlllllllh..", "..lllllllll..", ".lllwlwlwlll.", ".pp.lllll.pp.", "....uuuuu....", "...lllllll..."),
           "mago": ("...sssssss...", "..uusssssuu..", ".uuuusssuuuu.", ".pp.uusuu.pp.", "....yyyyy....", "....uuuuu...."), "nino": ("...ggggggg...", "..ggggggggg..", ".gggwwwwwggg.", ".pp.ggggg.pp.", "....ggggg....", "....ggggg...."),
           "caballero": ("...ddddddd...", "..sssssssss..", ".sssdsssdsss.", ".dd.sssss.dd.", "....zzyzz....", "....ddddd....")}
_MP_BRA = {"arriba": ("pp.........pp", "..")}
_MP_PANT = {"plomero": "a", "explorador": "t", "ninja": "n", "princesa": "l", "mago": "u", "nino": "b", "caballero": "d"}
def _mp_persona(q, pose, t, parp):
    """13 × 18 píxeles"""
    cara = list(_MP_CARA); cu = list(_MP_CUE[q]); pi = {"princesa": "p", "caballero": "d"}.get(q)
    if parp: cara[0] = "..ppppppppp.."
    if q == "ninja": cara[2] = ".nnnnnnnnnnn."; cara[3] = "..nnnnnnnnn.."
    if q == "mago": cara[2] = ".pppsssssppp."; cara[3] = "..sssssssss.."
    if q == "caballero": cara = ["..sekkkkkes..", "..ssskekess..", "..sssssssss..", "...ddddddd..."]
    if q == "princesa": cara = [".hppkpppkpph."] + [".hppkpppkpph.", ".hppppppppph.", ".hhpprrrpphh."]; cara[0] = ".hppppppppph." if parp else cara[0]
    cab = list(_MP_CAB[q]) + cara; pn = pose if pose in _MP_PIER else "para"; pier = [f.replace("o", _MP_PANT[q]) for f in _MP_PIER[pn]]
    if q in ("princesa", "mago") and pn == "para": pier = [f.replace("u", _MP_PANT[q]) for f in _MP_PIER["falda"]]
    if pose in ("salto", "festeja", "cae"): cu[3] = cu[3].replace("p", ".").replace("dd", "..") if q != "caballero" else "....sssss...."; cab[7] = "pp" + cab[7][2:11] + "pp"; cab[6] = "pp" + cab[6][2:11] + "pp" if pose != "cae" else cab[6]
    elif pose == "p0": cu[3] = "pp" + cu[3][2:]; cu[2] = cu[2][:-2] + "pp"; cu[3] = cu[3][:-2] + ".."
    if pose == "p1": cab = ["." * 13] + cab[:]; cu = cu[:5]                         # el cuerpo baja un píxel al pasar
    return _mp(cab + cu + pier)
_MP_ROBOT = [".......y......", ".......l......", ".llllllllllll.", "llllllllllllll", "llkkkkkkkkkkll", "llkkcckkcckkll", "llkkcckkcckkll", "llkkkkkkkkkkll", "llkckkkkkkckll", "llkkcccccckkll", "llkkkkkkkkkkll", "llllllllllllll", ".llllllllllll.", "...uuuuuuuu...", ".l.ubuoumuu.l.", ".l.uuuuuuuu.l.", ".m.uuuuuuuu.m."]
_MP_ROBP = {"para": ("...ll....ll...", "...mm....mm..."), "p0": ("..ll......ll..", "..mm......mm.."), "p1": (".....llll.....", ".....mmmm....."), "salto": ("..ll....ll....", "..mm....mm....")}
_MP_FIG = {   # (mapa, mapa 2) → dos dibujos de andar
 "erizo": ((".....tztz........", "..tzztzztzz......", ".zztzztzztzzz....", "tzztzztzztzzii...", "zztzztzztzziiiii.", "tzztzztzztziikiii", "zztzztzztzziiiiik", ".tzztzztzziiiiii.", "..zziiiiiiiiii...", "...qq..qq..qq...."), ("...qq....qq.qq...",)),
 "raton": ((".........mm..mm..", "........mmsssmms.", ".........sssssss.", "...ssssssskssksss", ".ssssssssssssssmm", "ssssssssssssssss.", "sssssssiiiissss..", "msssssssiiisss...", "m.mm..mm...mm....", "mm..............."), ("m..mm...mm.mm....", "mm...............")),
 "rana": (("...gww....gww....", "...gwk....gwk....", "..gggggggggggg...", ".gggggggggggggg..", ".gvvvvvvvvvvvvg..", ".ggiiiiiiiiiigg..", "gggiiiiiiiiiiggg.", "ggvgiiiiiiiigvgg.", "gggggg....gggggg."), ("gggg..........ggg",)),
 "tortuga": (("......zzzz.......", "....zzttttzz.....", "...zttzttzttz....", "..zttzttttzttz.gg", "..ztzttttttztzggg", ".zttzttzztzttzgkg", ".zzzzzzzzzzzzzggg", "..iiiiiiiiiiigggg", "...ggg.....ggg..."), ("..ggg.......ggg..",)),
 "gato": ((".........o...o...", ".o.......oo.oo...", "o........ooooooo.", "o........okookoo.", "oo..ooooooooomoo.", ".oooofoofooowwww.", "..ooofoofoooowwo.", "..ooooooooooooo..", "..oo.oo..oo.oo...", "..ww.ww..ww.ww..."), ("..oo.oo..oo.oo...", ".ww...ww.ww..ww..")),
 "dragon": (("..........ii..ii.", "...aa......aaaa..", "..aaaa....aaaaaa.", ".ajajaa...akaaka.", ".j.jaaa...aaaaaaa", "....aaaaaaaaaaaaa", "aa..aaaiiiaaakkkk", ".aa.aaiiiiiaaa...", "..aaaaiiiiiaaa...", "....aaaiiiaaa....", "....aa....aa....."), ("...aa......aa....",)),
 "gelatina": (("....ffff....", "..ffffffff..", ".fowwffwwff.", ".ffwkffwkff.", "ffffffffffff", "ffffkkkkffff", "ffffffffffff", "ffffffffffff"), None),
 "murcielago": (("u....u..u....u", "uu..uuuuuu..uu", "uuuuuyuuyuuuuu", "uuuuuuuuuuuuuu", "u.uuuwuuwuuu.u", "....uuuuuu...."), ("u....u..u....u", "....uuuuuu....", "..uuuyuuyuuu..", ".uuuuuuuuuuuu.", "uuuuuwuuwuuuuu", "uu..uuuuuu..uu")),
 "fantasma": (("....wwww....", "..wwwwwwww..", ".wwwwwwwwww.", ".wwkkwwkkww.", ".wwkkwwkkww.", "wwwwwwwwwwww", "wwwwkkkkwwww", "wwwwwkkwwwww", "sswwwwwwwwss", "ssssssssssss", "ss.sss.sss.s"), ("s.sss.sss.ss",)),
 "caracol": (("....rrrrr.....", "..rrooooorr...", ".rroorrroorr.i", ".rorrooorror.i", ".roroorrorrori", ".rorrrrorrorii", ".rroooorrriiki", "..rrrrrriiiiii", "iiiiiiiiiiiii."), (".iiiiiiiiiiiii",)),
 "huesos": (("..wwwwwww..", ".wwwwwwwww.", ".wkkwwwkkw.", ".wkkwwwkkw.", ".wwwwkwwww.", "..wwwwwww..", "..wkwkwkw..", ".....w.....", ".wwwwwwwww.", "w...www...w", "w..wwwww..w", "....www....", "...w...w...", "...w...w...", "..ww...ww.."), ("....w..w...", "....w..w...", "...ww..ww..")),
 "gema": (("...mmmmm...", "..mwmmmmm..", ".mwwmmmmum.", "mwwmmmmmuum", ".mmmmmmuuu.", "..mmmmuuu..", "...mmuuu...", "....muu....", ".....u....."), None), "corazon": ((".rrr...rrr.", "rwwrr.rrrrr", "rwrrrrrrrrr", "rrrrrrrrrrr", ".rrrrrrrrh.", "..rrrrrhh..", "...rrrhh...", "....rhh....", ".....h....."), None),
 "llave": ((".yyy.......", "yy.yy......", "y...yyyyyyy", "yy.yy..y.yy", ".yyy...y..y"), None), "estrella": ((".....y.....", "....yyy....", "....yyy....", "yyyywyyyyyy", ".yyykykyyy.", "..yykykyy..", "..yyyyyyy..", ".yyyyoyyyy.", ".yyo...oyy.", ".o.......o."), None),
 "cofre": ((".hhhhhhhhhhhh.", "hzzzzzzzzzzzzh", "hzzzzzzzzzzzzh", "yyyyyyyyyyyyyy", "hzzzzywwyzzzzh", "hzzzzykkyzzzzh", "hzzzzzyyzzzzzh", "hzzzzzzzzzzzzh", "hhhhhhhhhhhhhh"), None),
 "cofre_abierto": (("hhhhhhhhhhhhhh", "hzzzzzzzzzzzzh", "hzzzzzzzzzzzzh", "h.y.wy..yw.y.h", "hyyyyywyyyyyyh", "yyyyyyyyyyyyyy", "hzzzzywwyzzzzh", "hzzzzzyyzzzzzh", "hzzzzzzzzzzzzh", "hhhhhhhhhhhhhh"), None),
 "puerta": (("...ssssssss...", "..sszzzzzzss..", ".sszzhzzhzzss.", "sszzzhzzhzzzss", "szzzzhzzhzzzzs", "szzzzhzzhzzzzs", "szzzzhzzhzzzzs", "szzzzhzzhyyzzs", "szzzzhzzhyyzzs", "szzzzhzzhzzzzs", "szzzzhzzhzzzzs", "szzzzhzzhzzzzs", "szzzzhzzhzzzzs", "szzzzhzzhzzzzs", "szzzzhzzhzzzzs", "ssssssssssssss"), None),
 "bandera": (("yy...........", "yywwwwww.....", ".dmmwwmmwwmm.", ".dmmwwmmwwmm.", ".dwwmmwwmmww.", ".dwwmmwwmmww.", ".dmmwwmmwwmm.", ".d....mmwwmm.") + (".d...........",) * 14 + ("eee..........",), None),
 "bloque": (("llllllllllll", "luuuuuuuuuul", "luyuuuuuuyul", "luuuuyyuuuul", "luuuyyyyuuul", "luyyyyyyyyul", "luuyyyyyyuul", "luuyyyyyyuul", "luuyyuuyyuul", "luyuuuuuuyul", "luuuuuuuuuul", "llllllllllll"), None),
 "ladrillo": (("ooooooozoooo", "ffffffozffff", "ffffffozffff", "zzzzzzzzzzzz", "ooozoooooooo", "ffozffffffff", "ffozffffffff", "zzzzzzzzzzzz", "ooooooozoooo", "ffffffozffff", "ffffffozffff", "zzzzzzzzzzzz"), None),
 "pinchos": (("...w....w....w..", "...w....w....w..", "..wsd..wsd..wsd.", "..wsd..wsd..wsd.", ".wssdd.wssdd.wsd", ".wssdd.wssdd.wsd", "eeeeeeeeeeeeeeee"), None),
 "letrero": (("ttttttttttttttt", "tiiiiiiiiiiiiit", "tizzzzizzzizzit", "tiiiiiiiiiiiiit", "tizzizzzzizziit", "tiiiiiiiiiiiiit", "ttttttttttttttt", "......zzz......", "......zzz......", "......zzz......", "......zzz......"), None),
 "cartucho": (("ddddddddddddd", "dsssssssssssd", "dsdsdsdsdsdsd", "dsssssssssssd", "dsnnnnnnnnnsd", "dsncnnnynnnsd", "dsnnnnyyynnsd", "dsnnnnnynnnsd", "dsncnnnnncnsd", "dsnnnnnnnnnsd", "dsssssssssssd", "dddsdsdsdsddd", "..dsdsdsdsd.."), None),
 "reloj": (("....yyy....", "...rrrrr...", ".rrwwwwwrr.", ".rwwwkwwwr.", "rwwwwkwwwwr", "rwwwwkwwwwr", "rwwwwkkkwwr", "rwwwwwwwwwr", ".rwwwwwwwr.", ".rrwwwwwrr.", "...rrrrr..."), None),
 "calavera": ((".wwwwwww.", "wwwwwwwww", "wkkwwwkkw", "wkkwwwkkw", "wwwwkwwww", ".wwwwwww.", ".wkwkwkw."), None),
 "antorcha": (("...y...", "..yoy..", ".yoroy.", ".yorry.", "..yry..", "..zzz..", "..zhz..", "...z...", "...z..."), ("..y....", ".yoy...", ".yoroy.", ".yrroy.", "..yry..", "..zzz..", "..zhz..", "...z...", "...z..."))}
_MP_MON = [("..yyyy..", ".yywwyy.", "yyywwyyy", "yywyywyy", "yywyywyy", "yyywwyyo", ".yywwyo.", "..yyoo.."), ("..yyy..", ".yywyy.", ".ywywy.", ".ywywy.", ".ywywy.", ".ywywy.", ".yywyo.", "..yoo.."), (".yo.", ".yo.", ".yo.", ".yo.", ".yo.", ".yo.", ".yo.", ".yo.")]
def _mp_fig(q, pose="para", t=0.0, parp=False, voltea=False):
    if q == "moneda": i = int(t * 8) % 4; return _mp(_MP_MON[(0, 1, 2, 1)[i]], voltea=i == 3)
    if q == "robot":
        f = list(_MP_ROBOT)
        if parp: f[5] = f[7]
        if pose in ("salto", "festeja", "cae"): f[14], f[15], f[16] = "...ubuoumuu...", "...uuuuuuuu...", "...uuuuuuuu..."; f[10] = "m" + f[10][1:-1] + "m"; f[11] = "l" + f[11][1:]
        a = _mp(f + list(_MP_ROBP.get(pose, _MP_ROBP["para"]))); return a[:, ::-1] if voltea else a
    if q in _MP_CAB: a = _mp_persona(q, pose, t, parp); return a[:, ::-1] if voltea else a
    f1, f2 = _MP_FIG[q]; f1 = list(f1)
    if f2 and (pose in ("p1", "salto") if q not in ("murcielago", "fantasma", "caracol", "huesos", "antorcha") else int(t * (8 if q in ("murcielago", "antorcha") else 4)) % 2): f1 = f1[:len(f1) - len(f2)] + list(f2)
    if q in ("gelatina",) and int(t * 4) % 2: f1 = f1[:4] + f1[5:]
    if parp and q in ("erizo", "raton", "rana", "gato", "tortuga", "dragon"): f1 = [r.replace("k", {"erizo": "i", "raton": "s", "rana": "g", "gato": "o", "tortuga": "g", "dragon": "a"}[q]) if j < 6 else r for j, r in enumerate(f1)]
    return _mp(f1, voltea=voltea)
_MP_GL = {c_: f.split() for c_, f in {"0": "111 101 101 101 111", "1": "010 110 010 010 111", "2": "111 001 111 100 111", "3": "111 001 111 001 111", "4": "101 101 111 001 001", "5": "111 100 111 001 111", "6": "111 100 111 101 111", "7": "111 001 001 010 010", "8": "111 101 111 101 111", "9": "111 101 111 001 111",
          "A": "010 101 111 101 101", "B": "110 101 110 101 110", "C": "011 100 100 100 011", "D": "110 101 101 101 110", "E": "111 100 110 100 111", "F": "111 100 110 100 100", "G": "011 100 101 101 011", "H": "101 101 111 101 101", "I": "111 010 010 010 111", "J": "001 001 001 101 010", "K": "101 101 110 101 101", "L": "100 100 100 100 111",
          "M": "10001 11011 10101 10001 10001", "N": "1001 1101 1011 1001 1001", "Ñ": "1111 0000 1101 1011 1001", "O": "111 101 101 101 111", "P": "111 101 111 100 100", "Q": "111 101 101 111 001", "R": "110 101 110 101 101", "S": "011 100 010 001 110", "T": "111 010 010 010 010", "U": "101 101 101 101 111", "V": "101 101 101 101 010",
          "W": "10001 10001 10101 11011 10001", "X": "101 101 010 101 101", "Y": "101 101 010 010 010", "Z": "111 001 010 100 111", " ": "00 00 00 00 00", "!": "1 1 1 0 1", "?": "111 001 011 000 010", "-": "000 000 111 000 000", ":": "0 1 0 1 0", "/": "001 001 010 100 100", "+": "000 010 111 010 000", "%": "101 001 010 100 101", ".": "0 0 0 0 1"}.items()}
def _mp_texto(M, s, x, y, col="w", esc=1, centro=False):
    s = "".join(ch if ch == "Ñ" else unicodedata.normalize("NFD", ch)[0] for ch in str(s).upper()); L = [_MP_GL.get(ch, _MP_GL[" "]) for ch in s]; an = (sum(len(g[0]) + 1 for g in L) - 1) * esc; x = int(round(x - an / 2)) if centro else int(x); y = int(y)
    for dx, dy, cc in (((1, 1, "k"), (0, 1, "k"), (1, 0, "k"), (0, 0, col)) if esc == 1 else ((esc, esc, "k"), (0, esc, "k"), (-1, 0, "k"), (0, -1, "k"), (esc, 0, "k"), (0, 0, col))):
        rgb = _mp_hex(_MP_PAL.get(cc, cc))[:3]; q = x
        for g in L:
            for j, f in enumerate(g):
                for i, v in enumerate(f):
                    if v == "1": X, Y = q + i * esc + dx, y + j * esc + dy; M[max(0, Y):max(0, Y + esc), max(0, X):max(0, X + esc)] = rgb
            q += (len(g[0]) + 1) * esc
    return an
_MP_LUG = {   # cielo (bandas de arriba a abajo), cerros lejos (claro, oscuro), cerca, árbol (hoja clara, hoja, tronco), orilla (2), ladrillo (claro, medio, junta), plataforma (arriba, cuerpo, junta)
 "bosque": (("1B1458", "241A6E", "2E2484"), ("5A6BD0", "3F4FB0"), ("525AC0", "3A3F9C"), ("2FC890", "1FA37A", "8A5A44"), ("4FE08A", "35B870"), ("8F5ED0", "7A4BB8", "5B3590"), ("5FD8FF", "4F7BE6", "3B5FC4")),
 "dia": (("3C9DF0", "62B8FA", "93D4FF"), ("B7E3F7", "97CFEE"), ("7CCB8E", "63B57C"), ("6FD668", "3FAE58", "8A5A44"), ("7FE05A", "4FB648"), ("F0A860", "D98545", "A85A34"), ("FFE08A", "F0A860", "C07038")),
 "cueva": (("0B1030", "101840", "162252"), ("22356E", "1B2A5C"), ("2B4684", "223A70"), ("5FE8E0", "2FA8C0", "2B4684"), ("5FE8E0", "3FB8C8"), ("4A66A8", "3A5290", "283A6C"), ("5FE8E0", "4A66A8", "33497E")),
 "desierto": (("3B1A66", "8A3A86", "F0786A"), ("B0506E", "94406A"), ("D97A58", "BC6050"), ("6CC070", "3F9A60", "3F9A60"), ("FFD888", "F0B45C"), ("E89A58", "D07E48", "A05A3C"), ("FFD888", "E89A58", "B0683C")),
 "nieve": (("1A2A6A", "28439A", "4A72C8"), ("A8C8F4", "86A8E0"), ("C8DEFA", "A0BEEA"), ("E8F4FF", "5FA8B8", "6A5A7A"), ("FFFFFF", "CFE4FA"), ("8FA8DC", "7890C8", "566AA4"), ("FFFFFF", "9FC0F0", "7090D0")),
 "castillo": (("140A26", "1E1038", "2A1648"), ("3E2A62", "322052"), ("4A3474", "3A2860"), None, ("B9C2E6", "8C96C4"), ("6E78A8", "5A6392", "3C4470"), ("C87060", "A04A50", "702E40")),
 "espacio": (("06061C", "0A0A2A", "120F3C"), ("5A4A8E", "45387A"), ("6E5CA8", "54458C"), None, ("D8DCF4", "AEB4DC"), ("8A90C0", "747AAC", "555A88"), ("FF8FC8", "C858A0", "943A7C"))}
_mpr = np.random.default_rng(20).random((9, 97))
def _mp_h(a, i): return float(_mpr[a % 9][int(i) % 97])
def _mp_c(h): return _mp_hex(h)[:3]
def _mp_nivel(x):
    """recorrido del personaje: altura de los pies sobre el suelo y si va en el aire, según lo que ha avanzado (se repite cada 120)"""
    u = x % 120.0; par = lambda a, b, h0, h1, alto: (h0 + (h1 - h0) * (u - a) / (b - a) + 4 * alto * ((u - a) / (b - a)) * (1 - (u - a) / (b - a)), True)
    if 14 <= u < 34: return par(14, 34, 0, 0, 19)                # brinca al enemigo (en 24)
    if 44 <= u < 56: return par(44, 56, 0, 17, 8)                # sube a la plataforma (54-78)
    if 56 <= u < 76: return 17.0, False
    if 76 <= u < 86: return par(76, 86, 17, 0, 3)
    if 92 <= u < 110: return par(92, 110, 0, 0, 15)              # brinca el hoyo (97-105)
    return 0.0, False
_MP_MONX = ((17, 24), (24, 31), (31, 24), (60, 30), (66, 30), (72, 30), (101, 27))
def mundo_pixel(F, t, lt=None, lugar="bosque", quien="robot", accion="corre", enemigo="gelatina", vel=22.0, x0=0.0, hud="PUNTOS", valor=None, letrero=None, letrero_y=60, letrero_col="w",
                extras=(), pixel=15, piso=1290, monedas=True, plataformas=True, hoyos=True, px=None, voltea=False, nubes=True):
    lt = t if lt is None else lt; n = min((10, 12, 15, 20, 24, 30), key=lambda d: abs(d - pixel)); w, h = W // n, H // n; g_ = int(round(piso / n)); px = int(w * 0.36) if px is None else int(px)
    if _AIRE["seco"] is not None or F.surf.get_width() != W: return {"x": px * n, "y": piso, "arriba": piso - 18 * n, "monedas": 0}
    _ESCENARIO[0] = True; _MUNDO[0] = n; tq = math.floor(t * 12 + 1e-6) / 12; lq = max(0.0, math.floor(lt * 12 + 1e-6) / 12); anda = accion == "corre"; av = x0 + (vel * lq if anda else 0.0); cam = int(av) - px
    ci, c1, c2, ar, pa, la, pl = _MP_LUG.get(lugar, _MP_LUG["bosque"]); M = np.zeros((h, w, 3), np.uint8); Y, X = np.mgrid[0:h, 0:w]
    cor = [int(g_ * 0.42), int(g_ * 0.72)]; M[:] = _mp_c(ci[0])                                              # cielo en bandas con orilla tramada
    for y_, cc in zip(cor, ci[1:]): M[y_:] = _mp_c(cc); M[y_ - 2:y_][(X[y_ - 2:y_] + Y[y_ - 2:y_]) % 2 == 0] = _mp_c(cc); M[y_ - 4:y_ - 2][(X[y_ - 4:y_ - 2] % 4 == 0) & (Y[y_ - 4:y_ - 2] % 2 == 0)] = _mp_c(cc)
    if lugar != "dia" and lugar != "castillo":
        for i in range(46 if lugar != "cueva" else 18):
            xx, yy = int(_mp_h(0, i) * w * 1.6 - cam * 0.04) % w, int(_mp_h(1, i) * g_ * 0.62)
            if lugar != "desierto" or yy < g_ * 0.35: M[yy, xx] = _mp_c(("FFFFFF", "BFE8FF", "FFD0F0")[i % 3]) if int(tq * 3 + i) % 7 else M[yy, xx]
    def disco(cx, cy, r, cc, c_2=None, man=()):
        m = (X - cx) ** 2 + (Y - cy) ** 2 <= r * r + r * 0.6; M[m] = _mp_c(cc)
        for dx, dy, q in man: M[m & ((X - cx - dx) ** 2 + (Y - cy - dy) ** 2 <= q * q + 1)] = _mp_c(c_2)
    lx, ly = int(w * 0.74 - cam * 0.03) % (w + 40) if anda else int(w * 0.74), int(g_ * 0.33)
    if lugar in ("bosque", "nieve"): disco(lx, ly, 10 if n <= 15 else 8, "FFE9A0" if lugar == "bosque" else "EAF4FF", "E9C86A" if lugar == "bosque" else "B8CCEE", ((4, -3, 2), (-4, 4, 1.6), (-2, -4, 1)))
    elif lugar == "dia": disco(lx, ly, 9, "FFF6B8"); disco(lx, ly, 7, "FFD84A")
    elif lugar == "desierto": disco(w // 2 + 10, int(g_ * 0.72), 15, "FFD07A"); [M.__setitem__((slice(int(g_ * 0.72) + 2 + j * 4, int(g_ * 0.72) + 3 + j * 4 + j // 2)), np.where(np.all(M[int(g_ * 0.72) + 2 + j * 4:int(g_ * 0.72) + 3 + j * 4 + j // 2] == _mp_c("FFD07A"), -1, keepdims=True), _mp_c("F0786A"), M[int(g_ * 0.72) + 2 + j * 4:int(g_ * 0.72) + 3 + j * 4 + j // 2])) for j in range(3)]
    elif lugar == "espacio": disco(lx - 6, ly, 12, "FF8A6A", "D9605E", ((4, 5, 4), (-5, 2, 3), (0, -6, 3))); M[ly:ly + 2, max(0, lx - 23):max(0, lx + 12)] = _mp_c("FFE0A0"); disco(int(w * 0.16), int(g_ * 0.56), 5, "6AD8E8", "3FA0C8", ((2, 2, 3),))
    def cerros(v, paso, al, an, cc, sem, nieve_):                # montañas escalonadas con cuadros
        d = int(cam * v)
        for i in range((d - an) // paso - 1, (d + w + an) // paso + 2):
            cx = i * paso + int(paso * 0.5 * _mp_h(sem, i)) - d; H_ = int(al * (0.72 + 0.5 * _mp_h(sem + 1, i)))
            for y in range(H_):
                wi = int(an * (1 - (y / H_) ** 1.5)); wi -= wi % 3; yy = g_ - 1 - y; a_, b_ = max(0, cx - wi), min(w, cx + wi + 1)
                if b_ <= a_ or yy < 0 or yy >= h: continue
                xs = np.arange(a_, b_); M[yy, a_:b_] = np.where((((xs - cx + 400) // 4 + y // 4) % 4 == 0)[:, None], _mp_c(cc[0]), _mp_c(cc[1]))
                if nieve_ and y > H_ - 8: ni = y > H_ - 6 - ((xs - cx) % 3); M[yy, a_:b_][ni] = _mp_c("EAF2FF")
                if y > 2: M[yy, a_:min(b_, a_ + 1)] = _mp_c(cc[0])
    if lugar == "castillo":                                     # muro con ventanas, columnas y estandartes
        d = int(cam * 0.35); jy = Y % 6 == 5; jx = (X + d + (Y // 6 % 2) * 6) % 12 == 0; M[:] = np.where(((Y // 6 + (X + d) // 12) % 5 == 0)[:, :, None], _mp_c(c1[0]), _mp_c(c1[1])); M[jy | jx] = _mp_c(ci[1]); d = int(cam * 0.5)
        for i in range(d // 46 - 1, (d + w) // 46 + 2):
            cx = i * 46 + 8 - d; col_ = (X >= cx) & (X < cx + 9); M[col_] = _mp_c(c2[0]); M[(X >= cx + 6) & (X < cx + 9)] = _mp_c(c2[1]); M[(X >= cx - 1) & (X < cx + 10) & (Y > g_ - 5)] = _mp_c(c2[0]); vx = cx + 22; ve = (X >= vx) & (X < vx + 12) & (Y > g_ - 62) & (Y < g_ - 38); M[ve] = _mp_c("3F5FC8"); M[ve & ((X - vx == 6) | ((Y - g_) % 8 == 0))] = _mp_c("140A26"); M[ve & (Y < g_ - 59) & ((X - vx < 2) | (X - vx > 9))] = _mp_c(c1[1]); _mp_pon(M, _mp_fig("antorcha", t=tq + i * 0.3), cx + 4, g_ - 28)
            es = (X >= vx + 1) & (X < vx + 11) & (Y >= g_ - 34) & (Y < g_ - 16 - np.abs(X - vx - 5.5).astype(int) * -1 // 2 - 2); M[es] = _mp_c("C83A5E"); M[es & ((X - vx == 1) | (X - vx == 10) | (Y == g_ - 34))] = _mp_c("FFD23F")
    elif lugar == "cueva":
        cerros(0.15, 34, 30, 24, c1, 2, False); cerros(0.3, 30, 18, 16, c2, 4, False); d = int(cam * 0.4)
        for i in range(d // 11 - 1, (d + w) // 11 + 2):         # estalactitas y cristales
            L = int(8 + 22 * _mp_h(6, i)); cx = i * 11 - d
            for y in range(L): r = int(5 * (1 - y / L)); M[y, max(0, cx - r):max(0, cx + r + 1)] = _mp_c(c2[1]); M[y, max(0, cx - r):max(0, cx - r + 1)] = _mp_c(c2[0])
    else: cerros(0.12, 46, int(g_ * 0.52), 36, c1, 2, lugar in ("bosque", "nieve")); cerros(0.25, 40, int(g_ * 0.33), 28, c2, 4, False)
    if nubes and lugar in ("bosque", "dia", "nieve"):
        for i in range(5):
            cx, cy = int((_mp_h(5, i) * 110 + i * 34 + tq * 2.4 - cam * 0.08) % (w + 50)) - 25, int(g_ * (0.12 + 0.30 * _mp_h(7, i)))
            for dx, dy, r in ((-8, 0, 4), (0, -3, 6), (8, -1, 5), (14, 1, 3), (-14, 1, 3)):
                m = ((X - cx - dx) ** 2 + (Y - cy - dy) ** 2 <= r * r + 1) & (Y <= cy + 2); M[m] = _mp_c("FFFFFF"); M[m & (Y > cy)] = _mp_c("C9C4FF" if lugar != "dia" else "CFE8FF")
    def en_hoyo(q): return hoyos and 97 <= (q % 120) < 105
    if ar:                                                      # árboles, cactus o pinos nevados
        d = int(cam * 0.6)
        for i in range(d // 23 - 1, (d + w) // 23 + 2):
            cx = i * 23 + int(9 * _mp_h(3, i)) - d; H_ = int(20 + 13 * _mp_h(8, i))
            if lugar == "desierto":
                if _mp_h(3, i) < 0.45: continue
                for a_, b_, y0, y1 in ((-2, 2, 0, H_), (-7, -4, 8, 16), (-4, -2, 8, 11), (4, 7, 12, 20), (2, 4, 12, 15)): q_ = (X >= cx + a_) & (X < cx + b_) & (Y <= g_ - 1 - y0) & (Y > g_ - 1 - y1); M[q_] = _mp_c(ar[1]); M[q_ & (X == cx + a_)] = _mp_c(ar[0])
                continue
            M[(X >= cx - 1) & (X < cx + 2) & (Y < g_) & (Y >= g_ - 6)] = _mp_c(ar[2])
            if lugar == "dia":                                  # copa redonda
                for dx, dy, r in ((-4, 0, 5), (4, 0, 5), (0, -4, 6)): m = (X - cx - dx) ** 2 + (Y - (g_ - 12) - dy) ** 2 <= r * r + 1; M[m] = _mp_c(ar[1]); M[m & ((X - cx - dx + 2) ** 2 + (Y - (g_ - 12) - dy + 2) ** 2 <= (r - 2) ** 2)] = _mp_c(ar[0])
            else:
                for y in range(5, H_):
                    r = max(0, int((H_ - y) * 0.36) - (1 if (y % 6) > 3 else 0)) + 1; yy = g_ - 1 - y
                    if 0 <= yy < h: M[yy, max(0, cx - r):max(0, min(w, cx + r + 1))] = _mp_c(ar[0] if (y % 6 == 0 if lugar != "nieve" else y % 6 < 2) else ar[1])
    Xm = X + cam; suelo = Y >= g_; fuera = (Xm % 120 >= 97) & (Xm % 120 < 105) if hoyos else np.zeros_like(suelo)          # suelo de ladrillo con orilla
    M[suelo] = _mp_c(la[1]); yy_ = Y - g_ - 3; ju = (yy_ % 6 == 5) | ((Xm + (yy_ // 6 % 2) * 6) % 12 == 0); M[suelo & ju] = _mp_c(la[2]); M[suelo & ~ju & (((Xm * 7 + Y * 13) % 41) == 0)] = _mp_c(la[0]); M[suelo & ~ju & (yy_ % 6 == 0)] = _mp_c(la[0])
    M[suelo & (Y >= g_ + int(18 * 15 / n)) & ((yy_ // 6) % 2 == 1)] = (M[suelo & (Y >= g_ + int(18 * 15 / n)) & ((yy_ // 6) % 2 == 1)] * 0.86).astype(np.uint8)
    esc_ = 2 + ((Xm * 7) % 5 == 0) + ((Xm // 3) % 4 == 0); ori = suelo & (Y < g_ + esc_); M[ori] = _mp_c(pa[1]); M[suelo & (Y == g_)] = _mp_c(pa[0]); M[suelo & (Y == g_ + 1) & ((Xm // 3) % 2 == 0)] = _mp_c(pa[0])
    if hoyos: ho = suelo & fuera; os_h = [np.array(_mp_c(la[2])) * q_ for q_ in (0.62, 0.45, 0.30)]; M[ho] = os_h[2]; M[ho & (Y < g_ + 8)] = os_h[1]; M[ho & (Y < g_ + 4)] = os_h[0]; bo = suelo & hoyos & (((Xm % 120) == 96) | ((Xm % 120) == 105)); M[bo & (Y > g_ + 2)] = _mp_c(la[2])
    bl = 12; i0 = (cam // 120) - 1
    for k in range(i0, i0 + w // 120 + 4):
        b0 = k * 120 - cam
        if plataformas:                                         # plataforma flotante que se adelgaza abajo
            m = (X >= b0 + 52) & (X < b0 + 80) & (Y >= g_ - 17) & (Y < g_ - 10) & (np.minimum(X - b0 - 52, b0 + 79 - X) >= Y - g_ + 13); M[m] = _mp_c(pl[1]); M[m & (((X - b0) % 7 == 0) | (Y == g_ - 12))] = _mp_c(pl[2]); M[m & (Y <= g_ - 16)] = _mp_c(pl[0])
        if enemigo and b0 + 24 > -14 and (anda or k * 120 + 24 - cam > px + 12): volador = enemigo in ("murcielago", "fantasma"); _mp_pon(M, _mp_fig(enemigo, "p" + str(int(tq * 6) % 2), tq, voltea=enemigo in ("caracol",)), b0 + 24 + int(tq * 3) % 3 - 1, g_ - (3 + int(2 * math.sin(tq * 4)) if volador else 0) + (1 if not volador else 0))
        if monedas:
            for mx, my in _MP_MONX:
                if k * 120 + mx > av + 1 or not anda and k * 120 + mx > av + 12: _mp_pon(M, _mp_fig("moneda", t=tq), b0 + mx, g_ - my + 8)
                elif anda and 0 <= av - k * 120 - mx < 8:          # chispas al tomarla
                    r = 3 + (av - k * 120 - mx) * 0.9
                    for j in range(8): xx, yy = int(round(b0 + mx + r * math.cos(j * 0.785))), int(round(g_ - my + 4 + r * math.sin(j * 0.785))); (M.__setitem__((yy, xx), _mp_c("FFF2A0")) if 0 <= xx < w and 0 <= yy < h else None)
    for q in extras:                                            # objetos puestos a mano
        nom, ex, ey = q[:3]
        if nom in _MP_FIG or nom in _MP_CAB or nom in ("robot", "moneda"): _mp_pon(M, _mp_fig(nom, t=tq, voltea=len(q) > 3 and bool(q[3])), ex, g_ - ey + 1)
    alto = 0.0; pose = "para"; ch = 20
    if quien:
        parp = (tq + 0.4) % 2.4 < 0.17; ex = px
        if anda: alto, aire = _mp_nivel(av); alto = alto if (plataformas or not 44 <= av % 120 < 86) else 0.0; pose = "salto" if aire and alto > 1 else ("p0", "p1", "p0", "para")[int(av / 3.2) % 4]
        elif accion == "salta": u = (lq * 1.25) % 1; alto = 4 * 20 * u * (1 - u); pose = "salto" if alto > 1 else "para"
        elif accion == "festeja": u = (lq * 2.2) % 1; alto = 4 * 5 * u * (1 - u); pose = "festeja"; parp = False
        elif accion == "cae": alto = 55 * lq - 95 * lq * lq; pose = "cae"
        sp = _mp_fig(quien, pose, tq, parp, voltea); ch = sp.shape[0]
        if accion == "quieto" and int(tq * 1.4) % 2: sp = np.concatenate([np.zeros_like(sp[:1]), sp[:ch - 7], sp[ch - 6:]], 0)                          # respira bajando un píxel
        _mp_pon(M, sp[::-1] if accion == "cae" and lq > 0.35 else sp, ex, g_ - int(round(alto)) + 1)
        if anda and alto < 1 and int(av / 3.2) % 2 == 0 and vel > 0: xx = ex - 9 - int(tq * 12) % 3; M[g_ - 2:g_, max(0, xx):max(0, xx + 2)] = _mp_c(pa[0])          # polvito
    gan = 0
    if anda: gan = sum(1 for k in range(int(av // 120) + 1) for mx, _ in _MP_MONX if k * 120 + mx <= av) - sum(1 for k in range(int(x0 // 120) + 1) for mx, _ in _MP_MONX if k * 120 + mx <= x0)
    if hud:                                                     # arriba del letrero (chip en y 450) y debajo del logo
        hy = int(math.ceil(212 / n)); an_h = _mp_texto(M, hud, 4, hy); va = f"{gan * 100:04d}" if valor is None else valor; cabe = 8 + an_h + 4 * len(str(va)) <= w; _mp_texto(M, va, 8 + an_h if cabe else 4, hy if cabe else hy + 7, "y")
    if letrero:
        an_ = lambda z: _mp_texto(np.zeros((1, 1, 3), np.uint8), z, 0, 0) * 2; L_ = str(letrero).split("\n"); L_ = [q for z in L_ for q in ([z] if an_(z) <= w - 3 else z.split(" "))]; e_ = 2 if max(an_(z) for z in L_) <= w - 2 else 1
        for j, z in enumerate(L_): _mp_texto(M, z, w // 2, letrero_y * 15 / n + j * 7 * e_, letrero_col, e_, centro=True)
    if _SPR_BUF[0] is None or _SPR_BUF[0].shape[0] < h: _SPR_BUF[0] = np.zeros((h + 4, w + 4, 4), np.uint8)
    _SPR_BUF[0][:h, :w, :3] = M[:, :, ::-1]; _SPR_BUF[0][:h, :w, 3] = 255                                      # con RETRO, estos colores no se tocan
    _pinta_rgb(F.c, np.repeat(np.repeat(M, n, 0), n, 1)); y_ = (g_ - int(round(alto))) * n; return {"x": px * n, "y": y_, "arriba": y_ - ch * n, "monedas": gan}
mundo_pixel = _fuera_de_aire(mundo_pixel)

# ---------- 20 dic 2026: GTA VI, tercera tanda: tienda, gimnasio, pantano y pizarrón; pelícano e iguana; aerobote, avioneta y moto de agua ----------
#   escenario(F, t, "tienda")    tienda de esquina por dentro: refrigeradores con luz, anaqueles llenos, lámparas y piso de cuadros (sin marcas)
#   escenario(F, t, "gimnasio")  pesas, costal que se mece, espejos y tapete · "pantano" = agua verde con cipreses, niebla, juncos y ojos que se asoman (piso = línea
#                                de agua del aerobote) · "pizarron" = pizarrón verde de escuela con gises y madera, para EXPLICAR algo (en vez de los rayos de color)
#   animal(…, "pelicano") y animal(…, "iguana")  (camina=1 los mueve)
#   aerobote(F, x, y_agua, tam=720, t, k, vel=1, quien=…, copiloto=…)          lancha plana con hélice gigante en jaula
#   avioneta(F, x, y_centro, tam=680, t, k, col="rojo", quien=…, voltea, manta="texto corto")      avión chico de hélice; manta = letrero que arrastra
#   moto_agua(F, x, y_agua, tam=760, t, k, vel=1, quien=…, copiloto=…)         la del Short del perro (20 dic), ahora en el motor. quien(F, x, y, tam)
_ESC_PAL.update(tienda=("241B52", "6A4FB8", "FFF3C4", "3B2F7E", "2C2362", "1C1546", "8E86C8", "C9C2F2"), gimnasio=("1E1238", "A0405E", "FFD0A0", "4A2458", "381A48", "241034", "3A3F62", "FF8A5C"),
                pantano=("08231F", "5C9A5A", "F2F0A0", "2C6A58", "1C4C44", "0E2E2C", "1F5A48", "9BD86A"), pizarron=("1D4A3C", "2F6E57", "FFFFFF", "2F6E57", "2F6E57", "8A5A3A", "8A5A3A", "D9A066"))
_PLG_PROPIO.update({"tienda", "gimnasio", "pantano", "pizarron"})
def _es_tienda(F, c, g, t, x, piso, rep, loma, p):
    X0 = -500; top = piso - 760; c.set_source(lgrad(0, top - 300, 0, piso, [(0, hx("2A2060")), (1, hx("5B479E"))])); c.rectangle(X0, -900, W + 1000, piso + 900); c.fill()
    for n, q in rep(310, 0.45):                                # refrigeradores con puertas de vidrio
        rrect(c, q, top + 60, 296, 720, 16); c.set_source(lgrad(q, 0, q + 296, 0, [(0, hx("F3F5FF")), (1, hx("A9B2DC"))])); c.fill(); rrect(c, q + 16, top + 130, 264, 630, 10); c.set_source(lgrad(0, top + 130, 0, piso, [(0, hx("CFF6FF")), (0.5, hx("6FC2E8")), (1, hx("2F6EA8"))])); c.fill()
        rrect(c, q + 16, top + 74, 264, 44, 8); c.set_source_rgba(*hx(("FF5F8F", "FFC23A", "3FD8B0", "5F8FFF")[n % 4])); c.fill()
        for j in range(4):
            yy = top + 278 + j * 152; c.rectangle(q + 16, yy, 264, 12); c.set_source_rgba(*hx("E8F4FF")); c.fill()
            for i in range(7):
                cc = hx(("FF5A5F", "FFD23F", "4FC46A", "4F8BFF", "FF9A3D", "B07CFF", "FF8FC8")[int(_ez(j + n, i + n * 7) * 7) % 7])[:3]; bx = q + 26 + i * 36; h_ = 78 + 30 * _ez(n + 3, j * 7 + i // 2); lata = _ez(n, j * 5 + i // 3) > 0.5
                if lata: rrect(c, bx, yy - 62, 30, 62, 6); c.set_source(lgrad(bx, 0, bx + 30, 0, [(0, (*_mezcla(cc, (1, 1, 1), 0.45), 1)), (1, (*_mezcla(cc, (0, 0, 0.1), 0.35), 1))])); c.fill(); c.rectangle(bx, yy - 40, 30, 16); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
                else: rrect(c, bx + 2, yy - h_ * 0.72, 26, h_ * 0.72, 7); c.set_source(lgrad(bx, 0, bx + 30, 0, [(0, (*_mezcla(cc, (1, 1, 1), 0.5), 1)), (1, (*cc, 1))])); c.fill(); c.rectangle(bx + 10, yy - h_, 10, h_ * 0.32); c.fill(); c.rectangle(bx + 9, yy - h_ - 8, 12, 12); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.save(); rrect(c, q + 16, top + 130, 264, 630, 10); c.clip()
        for dx in (40, 150): c.move_to(q + dx, piso + 40); c.line_to(q + dx + 190, top + 100); c.line_to(q + dx + 240, top + 100); c.line_to(q + dx + 50, piso + 40); c.close_path(); c.set_source_rgba(1, 1, 1, 0.16); c.fill()
        c.restore(); rrect(c, q + 258, top + 380, 12, 190, 6); c.set_source_rgba(*hx("5A628C")); c.fill()
    for n, q in rep(420, 0.45):                                # lámparas largas
        rrect(c, q, top - 60, 300, 26, 13); c.set_source_rgba(*hx("FFFBE0")); c.fill(); g.rectangle(q, top - 60, 300, 26); g.set_source_rgba(1, 0.95, 0.75, 0.42); g.fill(); c.move_to(q, top - 34); c.line_to(q - 90, top + 260); c.line_to(q + 390, top + 260); c.line_to(q + 300, top - 34); c.close_path(); c.set_source(lgrad(0, top - 34, 0, top + 260, [(0, (1, 0.96, 0.8, 0.22)), (1, (1, 0.96, 0.8, 0))])); c.fill()
    c.set_source(lgrad(0, piso, 0, H, [(0, hx("B8B2E8")), (1, hx("5A5098"))])); c.rectangle(X0, piso, W + 1000, H + 900 - piso); c.fill()
    ys = [piso, piso + 46, piso + 112, piso + 206, piso + 340, piso + 530, piso + 800]                        # piso de cuadros en perspectiva
    for j in range(6):
        z0, z1 = [(y_ - piso + 150) / 150 for y_ in ys[j:j + 2]]; d = (x * 0.8) % 260
        for i in range(-8, 10):
            if (i + j) % 2: continue
            c.move_to(540 + (i * 130 - d) * z0, ys[j]); c.line_to(540 + (i * 130 + 130 - d) * z0, ys[j]); c.line_to(540 + (i * 130 + 130 - d) * z1, ys[j + 1]); c.line_to(540 + (i * 130 - d) * z1, ys[j + 1]); c.close_path(); c.set_source_rgba(0.23, 0.18, 0.47, 0.55); c.fill()
    c.rectangle(X0, piso - 8, W + 1000, 22); c.set_source_rgba(*hx("2A2060")); c.fill()
    for n, q in rep(310, 0.45): c.rectangle(q + 30, piso + 18, 236, 190); c.set_source(lgrad(0, piso + 18, 0, piso + 208, [(0, (0.8, 0.96, 1, 0.34)), (1, (0.8, 0.96, 1, 0))])); c.fill()
def _es_gimnasio(F, c, g, t, x, piso, rep, loma, p):
    X0 = -500; top = piso - 720; c.set_source(lgrad(0, top - 300, 0, piso, [(0, hx("24143E")), (1, hx("7E3558"))])); c.rectangle(X0, -900, W + 1000, piso + 900); c.fill()
    for n, q in rep(520, 0.4):                                 # espejos grandes
        rrect(c, q, top + 40, 490, 470, 10); c.set_source(lgrad(q, top, q + 490, piso, [(0, hx("F2B8A8")), (0.4, hx("9A6FA8")), (1, hx("4E3A78"))])); c.fill_preserve(); c.set_source_rgba(*hx("FFE0C0")); c.set_line_width(8); c.stroke(); c.save(); rrect(c, q, top + 40, 490, 470, 10); c.clip()
        for dx in (60, 170, 360): c.move_to(q + dx, top + 520); c.line_to(q + dx + 180, top + 30); c.line_to(q + dx + 220, top + 30); c.line_to(q + dx + 40, top + 520); c.close_path(); c.set_source_rgba(1, 1, 1, 0.16); c.fill()
        c.restore()
    c.rectangle(X0, top - 10, W + 1000, 18); c.set_source_rgba(*hx("FF8A5C")); c.fill(); g.rectangle(X0, top - 10, W + 1000, 14); g.set_source_rgba(1, 0.45, 0.3, 0.35); g.fill()
    for n, q in rep(640, 0.65):                                # estante de mancuernas
        c.rectangle(q + 20, piso - 190, 14, 200); c.rectangle(q + 406, piso - 190, 14, 200); c.set_source_rgba(*hx("8E9AC8")); c.fill()
        for j in range(2):
            yy = piso - 160 + j * 90; rrect(c, q, yy + 26, 440, 14, 6); c.set_source_rgba(*hx("5A6298")); c.fill()
            for i in range(5): bx = q + 18 + i * 84; cc = hx(("FF5A7A", "FFD23F", "3FD8C0", "7C8CFF", "FF9A4D")[(i + j) % 5])[:3]; rrect(c, bx + 18, yy - 2, 40, 12, 5); c.set_source_rgba(*hx("D8DEF8")); c.fill(); [(rrect(c, bx + dx, yy - 21, 22, 48, 7), c.set_source(lgrad(0, yy - 21, 0, yy + 27, [(0, (*_mezcla(cc, (1, 1, 1), 0.35), 1)), (1, (*_mezcla(cc, (0, 0, 0.1), 0.45), 1))])), c.fill()) for dx in (0, 54)]
    for n, q in rep(760, 0.8):                                 # costal que se mece
        c.save(); c.translate(q + 60, top - 400); c.rotate(0.05 * math.sin(t * 2.2 + n)); c.set_source_rgba(*hx("C9D2EC")); c.set_line_width(6); [(c.move_to(0, -300), c.line_to(dx, 520), c.stroke()) for dx in (-48, 48)]; _pieza(c, _pe_traza_rr(-64, 510, 128, 400, 34), hx("E04A5A"), (-64, 510, 64, 910), lw=6); c.rectangle(-64, 590, 128, 18); c.rectangle(-64, 820, 128, 18); c.set_source_rgba(1, 0.95, 0.9, 0.9); c.fill(); c.restore()
    c.set_source(lgrad(0, piso, 0, H, [(0, hx("4A5080")), (1, hx("1C1E3C"))])); c.rectangle(X0, piso, W + 1000, H + 900 - piso); c.fill(); c.rectangle(X0, piso, W + 1000, 12); c.set_source_rgba(*hx("FF8A5C")); c.fill()
    for f, yy in enumerate((70, 170, 310, 490)):               # tapete de piezas
        c.rectangle(X0, piso + yy, W + 1000, 4 + 2 * f); c.set_source_rgba(0.1, 0.1, 0.22, 0.7); c.fill()
    for i in range(-9, 11): u = i * 130 - (x * 0.8) % 130; c.move_to(540 + u, piso + 12); c.line_to(540 + u * 4.4, piso + 800); c.set_source_rgba(0.1, 0.1, 0.22, 0.7); c.set_line_width(5); c.stroke()
def _es_pantano(F, c, g, t, x, piso, rep, loma, p):
    hor = piso - 230; c.set_source(rgrad(700, hor - 120, 20, 620, [(0, (1, 0.98, 0.7, 0.75)), (0.4, (0.85, 0.95, 0.5, 0.28)), (1, (0.5, 0.8, 0.4, 0))])); c.paint(); c.arc(700, hor - 150, 92, 0, 6.3); c.set_source_rgba(*hx("FFF8C8")); c.fill(); g.arc(700, hor - 150, 92, 0, 6.3); g.set_source_rgba(1, 1, 0.6, 0.35); g.fill()
    def cipres(q, b, h, col, n, e=1.0):
        c.move_to(q - 46 * e, b); c.curve_to(q - 20 * e, b - 60 * e, q - 15 * e, b - h * 0.4, q - 11 * e, b - h); c.line_to(q + 11 * e, b - h); c.curve_to(q + 15 * e, b - h * 0.4, q + 20 * e, b - 60 * e, q + 46 * e, b); c.curve_to(q + 22 * e, b - 16 * e, q + 10 * e, b, q, b - 18 * e); c.curve_to(q - 10 * e, b, q - 22 * e, b - 16 * e, q - 46 * e, b); c.close_path(); c.set_source_rgba(*col, 1); c.fill()
        for i in range(5):
            yy = b - h * (0.62 + 0.11 * i); sd = 1 if (i + n) % 2 else -1; L = (150 - 14 * i) * e; c.move_to(q, yy + 16 * e); c.curve_to(q + sd * L * 0.4, yy - 20 * e, q + sd * L * 0.7, yy - 18 * e, q + sd * L, yy - 30 * e); c.set_source_rgba(*col, 1); c.set_line_width(13 * e); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            for j in range(4): xx = q + sd * L * (0.28 + 0.22 * j); m = 5 * math.sin(t * 1.3 + j + n) * e; l_ = (60 + 60 * _ez(n + i, j)) * e; c.move_to(xx - 12 * e, yy - 22 * e); c.curve_to(xx - 14 * e, yy + l_ * 0.5, xx + m, yy + l_ * 0.8, xx + m, yy + l_); c.curve_to(xx + m + 3 * e, yy + l_ * 0.6, xx + 15 * e, yy + l_ * 0.4, xx + 12 * e, yy - 22 * e); c.close_path(); c.set_source_rgba(*_mezcla(col, p["lz"], 0.13), 1); c.fill()
        for dx, dy, r in ((-70, 0, 78), (60, -12, 84), (0, -54, 92)): c.save(); c.translate(q + dx * e, b - h + dy * e); c.scale(1, 0.62); c.arc(0, 0, r * e, 0, 6.3); c.restore(); c.set_source_rgba(*_mezcla(col, hx("3FA060")[:3], 0.35), 1); c.fill()
    for n, q in rep(230, 0.15): cipres(q + 60 * _ez(0, n), hor + 30, 420 + 120 * _ez(1, n), _mezcla(p["le"], p["ca"], 0.45), n, 0.7)
    for yy, al in ((hor - 60, 0.30), (hor - 10, 0.42)): c.set_source(lgrad(0, yy - 90, 0, yy + 70, [(0, (0.85, 1, 0.8, 0)), (0.6, (0.85, 1, 0.8, al)), (1, (0.85, 1, 0.8, 0))])); c.rectangle(-500, yy - 90, W + 1000, 160); c.fill()
    c.set_source(lgrad(0, hor + 20, 0, H, [(0, hx("A8CF7A")), (0.18, hx("4E9A6A")), (0.55, hx("1F5E50")), (1, hx("0C2E30"))])); c.rectangle(-500, hor + 20, W + 1000, H + 900); c.fill()
    for j in range(26):
        u = j / 26; yy = hor + 34 + 620 * u ** 1.4; xx = (_ez(2, j) * 1800 - x * (0.3 + u) + 22 * math.sin(t + j)) % 1800 - 350; w_ = 60 + 240 * u; rrect(c, xx, yy, w_, 4 + 5 * u, 3); c.set_source_rgba(0.9, 1, 0.75, 0.35); c.fill()
    for n, q in rep(520, 0.42): cipres(q + 90, hor + 92, 640 + 120 * _ez(3, n), p["me"], n + 1, 1.15)
    for f, (dy, es) in enumerate(((70, 0.8), (190, 1.15), (390, 1.8))):                                           # lirios con flor y juncos
        for n, q in rep(330 * es + 90, 0.7 + 0.3 * f):
            xx = q + 120 * _ez(f, n); yy = piso + dy + 4 * math.sin(t * 1.6 + n); c.save(); c.translate(xx, yy); c.scale(es, es * 0.36); c.arc(0, 0, 62, 0.35, 5.9); c.line_to(0, 0); c.close_path(); c.restore(); c.set_source_rgba(*hx("7CC85A")); c.fill_preserve(); c.set_source_rgba(0.1, 0.3, 0.2, 0.9); c.set_line_width(4 * es); c.stroke()
            if n % 3 == 0: [(c.save(), c.translate(xx + 8, yy - 10 * es), c.rotate(-0.9 + i * 0.45), c.scale(8 * es, 22 * es), c.arc(0, -0.8, 1, 0, 6.3), c.restore(), c.set_source_rgba(*hx("FF9FCB" if i % 2 else "FFD3E6")), c.fill()) for i in (0, 4, 1, 3, 2)]
            if n % 3 == 1:
                for i in range(4): a_ = (i - 1.5) * 16 * es + 5 * math.sin(t * 1.4 + i + n); b0 = xx + 110 * es + i * 15 * es; c.move_to(b0, yy + 20); c.curve_to(b0, yy - 60 * es, b0 + a_, yy - 110 * es, b0 + a_, yy - 170 * es); c.set_source_rgba(*p["ce"], 1); c.set_line_width(6 * es); c.stroke(); rrect(c, b0 + a_ - 8 * es, yy - 206 * es, 16 * es, 54 * es, 8 * es); c.set_source_rgba(*hx("8A5230")); c.fill()
    u = (t * 0.35) % 1; ap = min(1, 5 * math.sin(math.pi * u)); xx, yy = 880, piso - 70                         # unos ojos que se asoman
    if ap > 0.05:
        for sd in (-1, 1): c.arc(xx + sd * 26, yy - 12 * ap, 17, math.pi, 2 * math.pi); c.set_source_rgba(*hx("5E9A48")); c.fill(); c.arc(xx + sd * 26, yy - 14 * ap, 8 * ap, math.pi, 2 * math.pi); c.set_source_rgba(*hx("FFE96A")); c.fill(); c.rectangle(xx + sd * 26 - 1.5, yy - 21 * ap, 3, 7 * ap); c.set_source_rgba(0.05, 0.05, 0.1, 1); c.fill()
def _es_pizarron(F, c, g, t, x, piso, rep, loma, p):
    c.set_source(lgrad(0, 0, 0, piso, [(0, hx("E8C48E")), (1, hx("C08A58"))])); c.rectangle(-500, -900, W + 1000, H + 1800); c.fill(); x0, y0, w_, h_ = 26, 190, W - 52, piso - 250
    rrect(c, x0 - 4, y0 + 10, w_ + 14, h_ + 14, 18); c.set_source_rgba(0.2, 0.08, 0.1, 0.4); c.fill(); rrect(c, x0, y0, w_, h_, 18); c.set_source(lgrad(0, y0, 0, y0 + h_, [(0, hx("C98850")), (1, hx("8A5232"))])); c.fill_preserve(); c.set_source_rgba(*hx("5A3022")); c.set_line_width(6); c.stroke()
    rrect(c, x0 + 30, y0 + 30, w_ - 60, h_ - 60, 8); c.set_source(lgrad(x0, y0, x0 + w_, y0 + h_, [(0, hx("2F7A60")), (0.5, hx("276552")), (1, hx("1A4A40"))])); c.fill_preserve(); c.set_source_rgba(0.06, 0.15, 0.14, 1); c.set_line_width(5); c.stroke(); c.save(); rrect(c, x0 + 30, y0 + 30, w_ - 60, h_ - 60, 8); c.clip()
    for i in range(9): c.save(); c.translate(160 + 860 * _ez(0, i), y0 + 80 + (h_ - 160) * _ez(1, i)); c.rotate(-0.3 + 0.5 * _ez(2, i)); c.scale(230, 42); c.set_source(rgrad(0, 0, 0, 1, [(0, (1, 1, 1, 0.10)), (1, (1, 1, 1, 0))])); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()         # borrones de gis
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.30); c.set_line_width(5)                  # dibujitos de gis en las orillas
    for cx, cy, n in ((120, y0 + 150, 3), (960, y0 + 190, 5), (120, piso - 330, 4), (965, piso - 320, 6)): [c.line_to(cx + 44 * math.cos(i * 2 * math.pi / n - 1.57), cy + 44 * math.sin(i * 2 * math.pi / n - 1.57)) for i in range(n)]; c.close_path(); c.stroke()
    c.restore(); rrect(c, x0 + 20, piso - 84, w_ - 40, 30, 8); c.set_source_rgba(*hx("A86A40")); c.fill_preserve(); c.set_source_rgba(*hx("5A3022")); c.set_line_width(4); c.stroke()
    for px, cc, L in ((420, "FFFFFF", 70), (510, "FF8FB8", 54), (590, "FFE36A", 64)): rrect(c, px, piso - 98, L, 16, 7); c.set_source_rgba(*hx(cc)); c.fill()
    rrect(c, 760, piso - 122, 130, 40, 8); c.set_source_rgba(*hx("4F6FD8")); c.fill(); c.rectangle(760, piso - 96, 130, 14); c.set_source_rgba(*hx("F2EDE0")); c.fill()
    c.set_source(lgrad(0, piso, 0, H, [(0, hx("A86E44")), (1, hx("5A3226"))])); c.rectangle(-500, piso, W + 1000, H + 900); c.fill(); c.rectangle(-500, piso, W + 1000, 12); c.set_source_rgba(*hx("E2AE72")); c.fill()
    for i in range(-9, 11): c.move_to(540 + i * 120, piso + 12); c.line_to(540 + i * 520, piso + 800); c.set_source_rgba(0.25, 0.1, 0.1, 0.5); c.set_line_width(5); c.stroke()

def _an_pelicano(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 2.0 + fase) * nada; na = hx("FFB03A")[:3]; no = hx("F08A2E")[:3]; bo = _ob_tonos(no); ala = _mezcla(hx("8E9CC4")[:3], base, 0.25)
    for i, px in enumerate((0.02, 0.28)):
        with _pata(c, px, 0.5, i, 0.7): _cr_pincel(c, lambda q: (q.move_to(px, 0.5), q.line_to(px + 0.01, 0.9)), 0.07, no, *bo, 0.024); _an_rasgo(c, lambda q: (q.move_to(px - 0.17, 0.98), q.curve_to(px - 0.1, 0.84, px + 0.08, 0.84, px + 0.13, 0.98), q.close_path()), no, (px - 0.17, 0.84, px + 0.13, 0.98), 0.022)
    _an_rasgo(c, lambda q: (q.move_to(0.5, 0.1), q.line_to(0.94, 0.16 + 0.03 * mov), q.line_to(0.84, 0.28), q.line_to(0.9, 0.38), q.line_to(0.46, 0.46), q.close_path()), ala, (0.46, 0.1, 0.94, 0.46), 0.03)
    cu = lambda q: (q.move_to(-0.4, 0.1), q.curve_to(-0.36, -0.3, 0.4, -0.3, 0.66, 0.12), q.curve_to(0.66, 0.5, 0.3, 0.64, 0.06, 0.62), q.curve_to(-0.26, 0.6, -0.44, 0.4, -0.4, 0.1), q.close_path()); _pieza(c, cu, base, (-0.4, -0.24, 0.66, 0.64), lw=0.036, brillo=False)
    _cr_pincel(c, lambda q: (q.move_to(-0.14, 0.2), q.curve_to(-0.42, -0.08, 0.06, -0.3, -0.16, -0.62)), 0.25, base, luz, osc, linea, 0.034)
    al = lambda q: (q.move_to(-0.06, 0.04), q.curve_to(0.2, -0.18, 0.56, -0.06, 0.8, 0.2), q.curve_to(0.66, 0.24, 0.66, 0.3, 0.6, 0.36), q.curve_to(0.48, 0.34, 0.44, 0.42, 0.34, 0.44), q.curve_to(0.12, 0.44, -0.06, 0.28, -0.06, 0.04), q.close_path()); _an_rasgo(c, al, ala, (-0.06, -0.1, 0.8, 0.44), 0.03)
    for i in range(3): c.move_to(0.14 + i * 0.14, 0.12); c.curve_to(0.2 + i * 0.14, 0.2, 0.28 + i * 0.13, 0.22, 0.38 + i * 0.12, 0.2); c.set_source_rgba(*_ob_tonos(ala)[1], 0.8); c.set_line_width(0.024); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ab = 0.10 if cara in ("sorpresa", "contento") else 0.0; inf = 0.05 * mov                                     # bolsa del pico y pico largo
    _an_rasgo(c, lambda q: (q.move_to(-0.28, -0.66), q.line_to(-1.06, -0.36 + ab), q.curve_to(-0.86, -0.02 + ab + inf, -0.42, 0.02 + ab + inf, -0.24, -0.42), q.close_path()), na, (-1.06, -0.66, -0.24, 0.0), 0.032)
    for i in range(3): c.move_to(-0.42 - i * 0.16, -0.5 + i * 0.06); c.curve_to(-0.42 - i * 0.17, -0.34, -0.46 - i * 0.16, -0.22, -0.46 - i * 0.14, -0.14 - i * 0.02); c.set_source_rgba(*_ob_tonos(na)[1], 0.55); c.set_line_width(0.02); c.stroke()
    _an_rasgo(c, lambda q: (q.move_to(-0.26, -0.82), q.curve_to(-0.6, -0.74, -0.9, -0.56, -1.1, -0.42), q.curve_to(-1.14, -0.34, -1.08, -0.26, -1.02, -0.3), q.curve_to(-0.8, -0.44, -0.5, -0.56, -0.24, -0.6), q.close_path()), no, (-1.12, -0.82, -0.24, -0.28), 0.03)
    _pieza(c, _elipse(-0.12, -0.78, 0.28, 0.25), base, (-0.4, -1.03, 0.16, -0.53), lw=0.034); [(c.save(), c.translate(0.02 + 0.05 * i, -0.99 + 0.05 * i), c.rotate(0.5 + 0.4 * i + 0.08 * mov), _an_rasgo(c, _elipse(0, -0.07, 0.034, 0.10), base, (-0.03, -0.17, 0.03, 0.03), 0.02), c.restore()) for i in range(3)]
    c.save(); c.translate(-0.15, -0.83); _an_ojos(c, 0.11, 0, 0.09, mira, parp, iris, cara); c.restore()
def _an_iguana(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 2.2 + fase) * nada; cr = _mezcla(base, hx("FF9A3D")[:3], 0.72); bo = (luz, osc, linea)
    _cr_pincel(c, lambda q: (q.move_to(0.36, 0.5), q.curve_to(0.8, 0.5, 0.98, 0.72 + 0.03 * mov, 0.86, 0.36), q.curve_to(0.78, 0.12, 0.98, 0.02, 1.04, 0.12 + 0.04 * mov)), 0.15, base, *bo, 0.034)
    for u in range(4): c.save(); c.translate(0.62 + 0.09 * u, 0.52 + 0.04 * math.sin(u)); c.rotate(0.35 + 0.2 * u); c.restore()
    for i, (px, py) in enumerate(((-0.36, 0.62), (0.3, 0.62))):                                                    # patas de atrás del cuadro
        with _pata(c, px, py, i, 0.8): _cr_pincel(c, lambda q: (q.move_to(px, py), q.curve_to(px + 0.12, py + 0.08, px + 0.1, 0.86, px - 0.02, 0.94)), 0.12, _mezcla(base, osc, 0.4), *bo, 0.028)
    for i in range(9):                                         # cresta de espinas
        u = i / 8; xx = lerp(-0.42, 0.5, u); yy = 0.2 - 0.16 * math.sin(math.pi * (0.2 + 0.75 * u)) + 0.14 * u; h_ = (0.24 - 0.13 * u) * (1 + 0.06 * math.sin(t * 3 + i)); _an_rasgo(c, lambda q: (q.move_to(xx - 0.06, yy + 0.06), q.line_to(xx + 0.05, yy - h_), q.line_to(xx + 0.075, yy + 0.06), q.close_path()), cr, (xx - 0.06, yy - h_, xx + 0.08, yy + 0.06), 0.022)
    cu = lambda q: (q.move_to(-0.56, 0.4), q.curve_to(-0.5, 0.06, 0.2, 0.0, 0.52, 0.36), q.curve_to(0.58, 0.6, 0.34, 0.76, 0.0, 0.76), q.curve_to(-0.36, 0.78, -0.58, 0.66, -0.56, 0.4), q.close_path()); _pieza(c, cu, base, (-0.56, 0.04, 0.56, 0.76), lw=0.036, brillo=False)
    _recorte(c, cu, lambda q: ([(q.move_to(-0.26 + i * 0.22, 0.0), q.curve_to(-0.2 + i * 0.22, 0.2, -0.26 + i * 0.22, 0.4, -0.18 + i * 0.22, 0.56), q.line_to(-0.1 + i * 0.22, 0.54), q.curve_to(-0.16 + i * 0.22, 0.3, -0.12 + i * 0.22, 0.14, -0.14 + i * 0.22, 0.0), q.close_path(), q.set_source_rgba(*osc, 0.5), q.fill()) for i in range(4)], _elipse(0, 0.78, 0.46, 0.16)(q), q.set_source_rgba(*panza, 1), q.fill()))
    for i, (px, py) in enumerate(((-0.3, 0.6), (0.36, 0.6))):
        with _pata(c, px, py, i + 1, 0.8):
            _cr_pincel(c, lambda q: (q.move_to(px, py - 0.04), q.curve_to(px - 0.2, py + 0.06, px - 0.14, 0.88, px - 0.22, 0.93)), 0.135, base, *bo, 0.03)
            for j in range(3): _an_rasgo(c, _elipse(px - 0.34 + j * 0.085, 0.955, 0.06, 0.028), base, (px - 0.4, 0.92, px, 0.98), 0.016)
    _an_rasgo(c, lambda q: (q.move_to(-0.62, 0.18), q.curve_to(-0.72, 0.46, -0.6, 0.6 + 0.03 * mov, -0.44, 0.6 + 0.03 * mov), q.curve_to(-0.34, 0.44, -0.34, 0.3, -0.36, 0.16), q.close_path()), cr, (-0.72, 0.16, -0.34, 0.62), 0.03)      # papada
    ca = lambda q: (q.move_to(-0.24, -0.1), q.curve_to(-0.3, -0.42, -0.72, -0.44, -0.84, -0.18), q.curve_to(-1.04, -0.12, -1.08, 0.06, -1.0, 0.18), q.curve_to(-0.8, 0.32, -0.44, 0.34, -0.26, 0.22), q.curve_to(-0.2, 0.1, -0.2, 0.0, -0.24, -0.1), q.close_path()); _pieza(c, ca, base, (-1.06, -0.4, -0.2, 0.32), lw=0.036)
    _an_rasgo(c, _elipse(-0.36, 0.14, 0.09, 0.085), _mezcla(base, (1, 1, 0.8), 0.45), (-0.45, 0.05, -0.27, 0.23), 0.02); c.arc(-0.98, 0.0, 0.018, 0, 6.3); c.set_source_rgba(*linea, 1); c.fill()
    c.move_to(-1.0, 0.13); c.curve_to(-0.84, 0.22, -0.66, 0.2, -0.5, 0.08 if cara in ("feliz", "contento") else 0.2); c.set_source_rgba(*linea, 1); c.set_line_width(0.032); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for i in range(3): _an_rasgo(c, lambda q: (q.move_to(-0.5 + i * 0.11, -0.28 + i * 0.05), q.line_to(-0.4 + i * 0.1, -0.5 + i * 0.05), q.line_to(-0.36 + i * 0.1, -0.2 + i * 0.06), q.close_path()), cr, (-0.5, -0.5, -0.1, -0.1), 0.022)
    c.save(); c.translate(-0.64, -0.12); _cr_ojo(c, 0, 0, 0.145, mira, parp, iris, cara if cara in ("contento", "concentrado", "mareado") else "neutral", -1); c.restore()
_AN_NUEVOS.update(pelicano=_an_pelicano, iguana=_an_iguana); ANIMAL_COLORES.update(pelicano=hx("F4F1EA"), iguana=hx("7FC24A")); _AN_PALETA.update(pelicano=("FFB03A", "F08A2E", "8E9CC4"), iguana=("FF9A3D", "D8E8B0"))

def aerobote(F, x, y, tam=720, col="cielo", t=0.0, k=1.0, a=1.0, vel=1.0, voltea=False, quien=None, copiloto=None):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = _ob_col(col); lu, os_, li = _ob_tonos(b); v = min(1.0, abs(vel)); sal = abs(math.sin(t * 3.1)) * 5 * v; sx, sy, ro = _entrada(k); F.save(); [(q.translate(x, y), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.8, br=False: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br); me = hx("C9D2EC")[:3]
    for i in range(20): u = (t * 1.6 + i / 20) % 1; c.arc(-92 - 74 * u, -2 - 34 * math.sin(math.pi * u) * (0.4 + _ez(1, i)) * v, 4 + 12 * u, 0, 6.3); c.set_source_rgba(0.93, 1, 0.95, 0.8 * (1 - u)); c.fill()
    F.save(); [(q.translate(0, -sal), q.rotate(-0.05 * v + 0.02 * math.sin(t * 3.1))) for q in F.both()]; s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
    c.save(); c.translate(-66, -74); P(_pe_traza_rr(8, -10, 26, 20, 4), "5A6298", (8, -10, 34, 10)); P(_pe_traza_rr(14, 8, 12, 46, 3), me, (14, 8, 26, 54), 1.5)                       # motor y jaula con hélice
    for w_, cc in ((5.2, li), (2.8, me)):
        c.save(); c.scale(0.34, 1); c.arc(0, 0, 50, 0, 6.3); c.restore(); c.set_source_rgba(*cc, 1); c.set_line_width(w_); c.stroke()
    c.save(); c.scale(0.34, 1); c.arc(0, 0, 47, 0, 6.3); c.restore(); c.set_source_rgba(0.85, 0.95, 1, 0.30 + 0.14 * math.sin(t * 40)); c.fill()
    for i in range(3): an = t * 23 + i * 2.094; c.save(); c.scale(0.34, 1); c.move_to(0, 0); c.arc(0, 0, 45, an, an + 0.34); c.close_path(); c.restore(); c.set_source_rgba(*hx("FF8A3D")); c.fill()
    for i in range(-2, 3): c.move_to(i * 6.4, -48 * math.cos(i * 0.5)); c.line_to(i * 6.4, 48 * math.cos(i * 0.5)); c.set_source_rgba(*me, 0.9); c.set_line_width(1.2); c.stroke()
    c.arc(0, 0, 6, 0, 6.3); c.set_source_rgba(*hx("FFC23A")); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(1.6); c.stroke(); c.restore()
    for px in (-88, -78): P(lambda q, px=px: (q.move_to(px, -112), q.line_to(px + 7, -112), q.line_to(px + 10, -38), q.line_to(px - 3, -38), q.close_path()), "FF5A6A", (px - 3, -112, px + 10, -38), 1.5)                 # timones
    for px, py, h_ in ((-8, -42, 34), (30, -30, 22)): P(_pe_traza_rr(px - 11, py - 24, 9, 28, 4), "FF8A3D", (px - 11, py - 24, px - 2, py + 4), 1.5); P(_pe_traza_rr(px - 8, py, 24, 8, 3.5), "FF8A3D", (px - 8, py, px + 16, py + 8), 1.5); c.rectangle(px + 2, py + 8, 4, h_); c.set_source_rgba(*li, 1); c.fill()
    for f, px, py in ((quien, -2, -20), (copiloto, 36, -8)):
        if f:
            rs = RETRO.get("sprite", True); RETRO["sprite"] = False
            try: f(F, px, py, 72)
            finally: RETRO["sprite"] = rs
    cu = lambda q: (q.move_to(-98, -20), q.line_to(70, -20), q.curve_to(88, -22, 98, -28, 106, -34), q.curve_to(102, -12, 88, 2, 68, 5), q.line_to(-90, 5), q.curve_to(-98, 0, -100, -10, -98, -20), q.close_path()); P(cu, b, (-98, -34, 106, 5), 2.2)
    _recorte(c, cu, lambda q: (q.rectangle(-110, -13, 230, 5), q.set_source_rgba(1, 1, 1, 0.85), q.fill(), _ob_brillo_pasa(q, (-98, -34, 106, 5), t))); _SIN_SOMBRA[0] = s0; F.restore()
    for i in range(14): u = (t * 2 + i / 14) % 1; c.arc(78 - 150 * u, 4 - 8 * math.sin(math.pi * u) * v, 3 + 5 * u, 0, 6.3); c.set_source_rgba(0.95, 1, 0.97, 0.85 * (1 - u)); c.fill()
    rrect(c, -108, 1, 200, 8, 4); c.set_source_rgba(0.9, 1, 0.95, 0.65); c.fill(); F.restore()
def avioneta(F, x, y, tam=680, col="rojo", t=0.0, k=1.0, a=1.0, voltea=False, quien=None, manta=None):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = _ob_col(col); lu, os_, li = _ob_tonos(b); sx, sy, ro = _entrada(k); vo = -1 if voltea else 1; F.save(); [(q.translate(x, y + s * 4 * math.sin(t * 2.1)), q.rotate(ro + vo * (-0.06 + 0.03 * math.sin(t * 1.7))), q.scale(s * sx * vo, s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.9, br=False: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br); cr = _mezcla(b, (1, 1, 1), 0.85)
    if manta:                                                  # manta con letrero que ondea detrás
        font(c, 30); an = c.text_extents(manta).x_advance + 26; c.move_to(-98, -8); c.line_to(-124, 0); c.set_source_rgba(*li, 1); c.set_line_width(1.6); c.stroke(); on = lambda q: 5 * math.sin(q * 0.05 + t * 6) * min(1, (q + 1) / 40)
        c.move_to(-124, -20); [c.line_to(-124 - q, -20 + on(q)) for q in range(0, int(an) + 1, 6)]; [c.line_to(-124 - q, 20 + on(q)) for q in range(int(an) - int(an) % 6, -1, -6)]; c.close_path(); c.set_source_rgba(*hx("FFF8E6")); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2.4); c.stroke(); q = 14
        for ch in (manta if vo > 0 else manta[::-1])[::-1]:
            ad = c.text_extents(ch).x_advance; q += ad; c.save(); c.translate(-124 - q + ad * 0.5, 10.5 + on(q - ad / 2)); c.scale(vo, 1); c.move_to(-ad / 2, 0); c.text_path(ch); c.set_source_rgba(*hx("D8304E")); c.fill(); c.restore()
    P(lambda q: (q.move_to(-30, -4), q.line_to(-2, -4), q.line_to(-14, -30), q.line_to(-28, -30), q.close_path()), _mezcla(b, os_, 0.4), (-30, -30, -2, -4))          # ala del otro lado
    P(lambda q: (q.move_to(-96, -14), q.line_to(-104, -46), q.line_to(-88, -46), q.line_to(-66, -15), q.close_path()), b, (-104, -46, -66, -14)); P(lambda q: (q.move_to(-102, -12), q.line_to(-70, -13), q.line_to(-66, -5), q.line_to(-100, -5), q.close_path()), cr, (-102, -13, -66, -5), 1.5)
    if quien:
        rs, s0 = RETRO.get("sprite", True), _SIN_SOMBRA[0]; RETRO["sprite"] = False; _SIN_SOMBRA[0] = True; F.save(); [(q.new_path(), q.rectangle(-60, -120, 120, 106), q.clip()) for q in F.both()]
        try: quien(F, 4, 14, 64)
        finally: F.restore(); RETRO["sprite"] = rs; _SIN_SOMBRA[0] = s0
    vd = lambda q: (q.move_to(24, -19), q.line_to(19, -38), q.line_to(23, -39), q.line_to(42, -18), q.close_path()); vd(c); c.set_source_rgba(0.7, 0.95, 1, 0.65); c.fill_preserve(); c.set_source_rgba(*li, 1); c.set_line_width(2); c.stroke()
    cu = lambda q: (q.move_to(-100, -12), q.curve_to(-60, -18, -30, -20, -16, -20), q.curve_to(-8, -13, 14, -13, 22, -20), q.curve_to(44, -22, 70, -20, 80, -12), q.curve_to(86, -2, 84, 12, 74, 18), q.curve_to(40, 28, -20, 24, -56, 8), q.curve_to(-80, 0, -96, -4, -100, -12), q.close_path()); P(cu, b, (-100, -20, 84, 24), 2.4, True)
    _recorte(c, cu, lambda q: (q.move_to(-110, -10), q.curve_to(-40, 4, 30, 6, 90, -2), q.line_to(90, 5), q.curve_to(30, 14, -40, 11, -110, -4), q.close_path(), q.set_source_rgba(*cr, 1), q.fill(), q.rectangle(62, -30, 30, 60), q.set_source_rgba(*hx("FFC23A")), q.fill()))
    P(lambda q: (q.move_to(-20, 6), q.line_to(30, 6), q.line_to(8, 38), q.curve_to(-2, 44, -22, 44, -30, 38), q.close_path()), _mezcla(b, (1, 1, 1), 0.18), (-30, 6, 30, 42), 2.2); c.move_to(-25, 32); c.line_to(12, 32); c.set_source_rgba(*cr, 1); c.set_line_width(4); c.stroke()
    for px in (28, 52): c.move_to(40, 18); c.line_to(px, 36); c.set_source_rgba(*li, 1); c.set_line_width(3); c.stroke()
    _llanta(c, 40, 39, 10, t * 3, 0); P(_pe_elipse(87, 3, 7, 8), "FFC23A", (80, -5, 94, 11), 1.8); c.save(); c.translate(93, 3); c.scale(0.2, 1); c.arc(0, 0, 40, 0, 6.3); c.restore(); c.set_source_rgba(0.9, 0.97, 1, 0.40 + 0.15 * math.sin(t * 43)); c.fill()
    for i in range(2): h_ = 40 * math.sin(t * 31 + i * math.pi); c.move_to(92, 3); c.line_to(95, 3 + h_); c.set_source_rgba(*hx("5A3A50")); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for i in range(5): u = (t * 1.9 + _ez(1, i)) % 1; c.move_to(-108 - 70 * u, -30 + 15 * i); c.line_to(-122 - 84 * u, -30 + 15 * i); c.set_source_rgba(1, 1, 1, 0.5 * math.sin(math.pi * u) * (0 if manta else 1)); c.set_line_width(1.8); c.stroke()
    F.restore()
def moto_agua(F, x, y, tam=760, t=0.0, k=1.0, a=1.0, vel=1.0, voltea=False, quien=None, copiloto=None, col="turquesa"):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = _ob_col(col); v = min(1.0, abs(vel)); sal = abs(math.sin(t * 3.4)) * 8 * v; sx, sy, ro = _entrada(k); OS, CR = hx("2E3452")[:3], hx("FFF6E4")[:3]; F.save(); [(q.translate(x, y), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    for i in range(22): u = (t * 1.6 + i / 22) % 1; c.arc(-84 - 60 * u, -2 - 46 * math.sin(math.pi * u) * (0.35 + _ez(1, i)) * v, 4 + 10 * u, 0, 6.3); c.set_source_rgba(0.93, 1, 1, 0.85 * (1 - u) * v); c.fill()
    F.save(); [(q.translate(0, -sal), q.rotate(-0.07 * v + 0.04 * math.sin(t * 3.4) * v)) for q in F.both()]; c.move_to(26, -46); c.line_to(16, -84); c.set_source_rgba(*OS, 1); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); _pieza(c, _pe_traza_rr(-84, -58, 104, 26, 11), OS, (-84, -58, 20, -32), lw=2.4, brillo=False); s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
    for f, px in ((copiloto, -58), (quien, -10)):
        if f:
            rs = RETRO.get("sprite", True); RETRO["sprite"] = False
            try: f(F, px, -18, 92)
            finally: RETRO["sprite"] = rs
    _SIN_SOMBRA[0] = s0; _pieza(c, _pe_traza_rr(6, -90, 26, 9, 4.5), hx("FFD23E"), (6, -90, 32, -81), lw=2.2, brillo=False)
    cu = lambda c: (c.move_to(-92, -36), c.line_to(20, -36), c.curve_to(26, -60, 40, -64, 52, -62), c.curve_to(76, -56, 94, -44, 104, -32), c.curve_to(92, -10, 70, 2, 42, 6), c.line_to(-78, 6), c.curve_to(-90, -4, -94, -20, -92, -36), c.close_path()); _pieza(c, cu, b, (-92, -64, 104, 6), lw=2.6)
    _recorte(c, cu, lambda q: (q.move_to(-100, -18), q.curve_to(0, -12, 60, -16, 110, -36), q.line_to(110, 20), q.line_to(-100, 20), q.close_path(), q.set_source_rgba(*CR, 1), q.fill(), q.move_to(-100, -24), q.curve_to(0, -18, 60, -22, 110, -42), q.set_source_rgba(*hx("FFD23E")), q.set_line_width(6), q.stroke())); F.restore()
    for i in range(22): c.arc(-92 + 178 * i / 21, 6 + 3 * math.sin(t * 9 + i * 1.7), 6 + 4 * _ez(2, i), 0, 6.3); c.set_source_rgba(0.94, 1, 1, 0.9); c.fill()
    F.restore()
for _n in "aerobote avioneta moto_agua".split(): globals()[_n] = _con_pop(globals()[_n])
for _n in "aerobote moto_agua".split(): globals()[_n] = _con_aire(globals()[_n])

# =====================================================================================================================
# 21 dic 2026 (director de arte): complexión en persona() (cuerpo, musculo; gestos "levanta" y "come"; cara "cansado"),
# hamburguesa() y torre de hamburguesas, pesa(), calendario() que pasa hojas, lluvia() y escenarios de día
# ("playa_dia", "autopista_dia", "ciudad_dia"). Todo genérico: sin marcas, logos ni comida de una cadena real.
# =====================================================================================================================
def _hamb_capas(c, x, y, t, mordida=0.0, lw=3.0, aplasta=0.0):
    """una hamburguesa genérica de 200 de ancho centrada en (x, y): pan, carne, queso que escurre, lechuga, jitomate, ajonjolí"""
    c.save(); c.translate(x, y); c.scale(1 + 0.12 * aplasta, 1 - 0.18 * aplasta); c.push_group(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    P = _pieza
    P(c, lambda q: rrect(q, -90, 36, 180, 38, 18), hx("E9A14C"), (-90, 36, 90, 74), lw=lw, brillo=False)
    def carne(q):
        q.move_to(-98, 24)
        for i in range(13): xx = -98 + 196 * i / 12; q.line_to(xx, 14 - 3 * (i % 2))
        q.curve_to(104, 18, 104, 44, 96, 46)
        for i in range(12, -1, -1): xx = -98 + 196 * i / 12; q.line_to(xx, 46 + 3 * (i % 2))
        q.curve_to(-106, 44, -104, 26, -98, 24); q.close_path()
    P(c, carne, hx("7A4128"), (-100, 12, 100, 48), lw=lw, brillo=True)
    for i in range(9): c.arc(-80 + 20 * i, 30 + 4 * math.sin(i * 2.3), 2.2, 0, 6.3); c.set_source_rgba(0.35, 0.17, 0.08, 0.7); c.fill()
    def queso(q):
        q.move_to(-96, 6); q.line_to(96, 6); q.line_to(98, 16); q.line_to(70, 16); q.line_to(62, 34 + 3 * math.sin(t * 2)); q.line_to(54, 16)
        q.line_to(-20, 16); q.line_to(-30, 30 + 2 * math.sin(t * 2.4 + 1)); q.line_to(-40, 16); q.line_to(-98, 16); q.close_path()
    P(c, queso, hx("FFC93A"), (-98, 6, 98, 34), lw=lw, brillo=False)
    def lechuga(q):
        q.move_to(-102, 6)
        for i in range(17): xx = -102 + 204 * i / 16; q.line_to(xx, -2 + 7 * math.sin(i * 1.9 + 0.5))
        q.line_to(102, 6); q.curve_to(60, 12, -60, 12, -102, 6); q.close_path()
    P(c, lechuga, hx("6FD35A"), (-102, -9, 102, 12), lw=lw, brillo=False)
    P(c, lambda q: rrect(q, -84, -12, 168, 13, 6), hx("E8463C"), (-84, -12, 84, 1), lw=lw, brillo=False)
    P(c, lambda q: (q.move_to(-96, -10), q.curve_to(-100, -86, 100, -86, 96, -10), q.curve_to(50, -4, -50, -4, -96, -10), q.close_path()), hx("F0A44A"), (-96, -72, 96, -6), lw=lw, brillo=True)
    for i, (sx_, sy_) in enumerate(((-52, -46), (-20, -58), (16, -52), (50, -42), (-36, -30), (30, -28), (0, -36), (-66, -26), (68, -24))):
        c.save(); c.translate(sx_, sy_); c.rotate(i * 0.8); c.scale(5, 2.6); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 0.95, 0.8, 1); c.fill()
    if mordida > 0.01:                                         # mordidas: se recorta un arco por mordida
        c.set_operator(cairo.OPERATOR_CLEAR)
        for j in range(min(3, int(math.ceil(mordida)))):
            px = 118 - 34 * j                                  # cada mordida entra más: borde de dientes (arcos)
            for dy, r in ((-58, 26), (-28, 30), (4, 30), (36, 28), (66, 24)): c.arc(px - 8 * abs(dy) / 66, dy, r, 0, 6.3); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint(); c.restore()

def hamburguesa(F, x, y, tam=300, t=0.0, k=1.0, a=1.0, n=1, mordida=0.0, bambolea=0.0, aplasta=0.0):
    """hamburguesa genérica (y = base). n > 1: torre que se bambolea (bambolea 0→1); mordida 1, 2 o 3 mordidas; aplasta 0→1 al caer"""
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; _ob_sombra(F.c, x, y, tam * 0.46 * k, tam * 0.07 * k, a)
    c = _ob_inicio(F, x, y, s, k, a)
    yy, xx, ro = 0.0, 0.0, 0.0
    for i in range(max(1, int(n))):
        ro += bambolea * 0.06 * math.sin(t * 3.1 + i * 0.7) * min(1, i * 0.6)
        c.save(); c.translate(xx, yy - 74); c.rotate(ro)
        _hamb_capas(c, 0, 0, t + i, mordida if i == int(n) - 1 else 0.0, aplasta=aplasta if i == 0 else 0.0); c.restore()
        xx += 150 * math.sin(ro) * -1 + 6 * math.sin(i * 2.1); yy -= 140 * math.cos(ro)
    _ob_fin(c, a)

def pesa(F, x, y, tam=420, t=0.0, k=1.0, a=1.0, tipo="barra", col="azul", sube=0.0):
    """pesas genéricas de gimnasio: tipo 'barra' (barra larga con discos) o 'mancuerna'; sube 0→1 la levanta (y = piso)"""
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; b = _ob_col(col); _ob_sombra(F.c, x, y, tam * 0.5 * k, tam * 0.05 * k, a * (1 - 0.6 * sube))
    c = _ob_inicio(F, x, y - (36 + 300 * eio(sube)) * s, s, k, a); c.rotate(0.04 * math.sin(t * 2) * (sube > 0.05))
    L = 100 if tipo == "barra" else 46; c.set_line_cap(cairo.LINE_CAP_ROUND)
    _pieza(c, lambda q: rrect(q, -L, -4, 2 * L, 8, 4), hx("C9CEDC"), (-L, -4, L, 4), lw=2.2, brillo=True)
    discos = ((0, 36, b), (14, 28, _mezcla(b, (1, 1, 1), 0.25))) if tipo == "barra" else ((0, 26, b), (12, 20, _mezcla(b, (1, 1, 1), 0.25)))
    for sd in (-1, 1):
        for dd, hh, col_ in discos:
            px = sd * (L * (0.72 if tipo == "barra" else 0.62) + dd)
            _pieza(c, lambda q, px=px, hh=hh: rrect(q, px - 6, -hh, 12, 2 * hh, 5), col_, (px - 6, -hh, px + 6, hh), lw=2.2, brillo=True)
    if sube > 0.05:
        for i in range(3): c.move_to(-L * 0.6 + i * L * 0.6, 22); c.line_to(-L * 0.6 + i * L * 0.6, 22 + 26 * sube); c.set_source_rgba(1, 1, 1, 0.5 * sube); c.set_line_width(3); c.stroke()
    _ob_fin(c, a)

def calendario(F, x, y, tam=360, t=0.0, k=1.0, a=1.0, dia=1, hojas=0.0, col="rojo", texto_arriba="DÍA"):
    """calendario de pared genérico: aros, franja de color y número grande; hojas (puede ser decimal) va arrancando hojas una por una"""
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; b = _ob_col(col); n_ = int(math.floor(hojas)); fr = hojas - n_
    c = _ob_inicio(F, x, y, s, k, a); c.rotate(0.03 * math.sin(t * 1.3))
    def hoja(cc, num, alpha=1.0):
        _pieza(cc, lambda q: rrect(q, -90, -100, 180, 210, 14), hx("FBF8F0"), (-90, -100, 90, 110), lw=3, brillo=False)
        cc.save(); rrect(cc, -90, -100, 180, 210, 14); cc.clip(); cc.rectangle(-92, -102, 184, 54); cc.set_source(lgrad(0, -100, 0, -46, [(0, (*_ob_tonos(b)[0], 1)), (1, (*b, 1))])); cc.fill(); cc.restore()
        font(cc, 30); e = cc.text_extents(texto_arriba); cc.move_to(-e.x_advance / 2, -62); cc.text_path(texto_arriba); cc.set_source_rgba(1, 1, 1, alpha); cc.fill()
        st = str(num); font(cc, 120); e = cc.text_extents(st); cc.move_to(-e.x_advance / 2 - e.x_bearing, 64); cc.text_path(st); cc.set_source_rgba(0.16, 0.13, 0.25, alpha); cc.fill()
    for j in range(3, 0, -1): rrect(c, -90 + j * 3, -100 + j * 4, 180, 210, 14); c.set_source_rgba(0.8, 0.78, 0.86, 1); c.fill()
    hoja(c, dia + n_ + 1 if fr > 0.02 else dia + n_)
    if fr > 0.02:                                                 # la hoja de encima se levanta, se dobla y sale volando
        u = eio(fr); c.save(); c.translate(160 * u * u, -100 - 140 * u * u); c.rotate(0.9 * u); c.scale(1, max(0.05, math.cos(u * 1.4))); c.translate(0, 100); hoja(c, dia + n_, 1 - 0.3 * u); c.restore()
    for sd in (-1, 1):
        for xx in (sd * 50,): rrect(c, xx - 7, -116, 14, 34, 7); c.set_source_rgba(0.55, 0.58, 0.68, 1); c.fill(); rrect(c, xx - 4, -114, 5, 28, 3); c.set_source_rgba(0.85, 0.88, 0.95, 1); c.fill()
    _ob_fin(c, a)

def lluvia(F, t, fuerza=1.0, piso=1330, viento=0.25, rayos=False, oscurece=0.35):
    """lluvia en 3 capas de profundidad (lejos fina y tenue, cerca gruesa y clara), salpicaduras en el piso y niebla;
    rayos=True agrega relámpagos que iluminan todo. Se llama después del fondo y antes de los personajes (o al final para que moje todo)."""
    if fuerza <= 0.01: return
    c = F.c; c.save()
    if oscurece > 0: c.set_source(lgrad(0, 0, 0, H, [(0, (0.04, 0.06, 0.16, oscurece * fuerza)), (1, (0.04, 0.06, 0.16, oscurece * 0.4 * fuerza))])); c.rectangle(-500, -900, W + 1000, H + 1800); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for capa, (n, largo, grosor, vel, al) in enumerate(((130, 34, 1.6, 1500, 0.3), (80, 64, 2.6, 2100, 0.48), (34, 120, 4.4, 2900, 0.66))):
        for i in range(int(n * fuerza)):
            ph = (_ez(capa + 11, i) + t * vel / (H + 300)) % 1; xx = -100 + (W + 200) * _ez(capa + 21, i) - viento * ph * 300; yy = -150 + (H + 300) * ph
            c.move_to(xx, yy); c.line_to(xx + viento * largo, yy + largo); c.set_source_rgba(0.78, 0.86, 1.0, al * fuerza); c.set_line_width(grosor); c.stroke()
    for i in range(int(36 * fuerza)):                            # salpicaduras: anillos que se abren en el piso
        u = (t * 2.2 + _ez(31, i)) % 1; xx = W * _ez(32, i); yy = piso + 20 + 420 * _ez(33, i) ** 1.6; z = 0.6 + (yy - piso) / 420
        c.save(); c.translate(xx, yy); c.scale(1, 0.32); c.arc(0, 0, (6 + 26 * u) * z, 0, 6.3); c.restore(); c.set_source_rgba(0.8, 0.9, 1, 0.55 * (1 - u) * fuerza); c.set_line_width(2.2 * z); c.stroke()
        if u < 0.25:
            for sd in (-1, 1): c.arc(xx + sd * 10 * u * 4 * z, yy - 18 * math.sin(math.pi * u * 4) * z, 2.2 * z, 0, 6.3); c.set_source_rgba(0.85, 0.92, 1, 0.8 * fuerza); c.fill()
    c.set_source(lgrad(0, piso - 160, 0, piso + 80, [(0, (0.7, 0.78, 0.95, 0)), (0.6, (0.7, 0.78, 0.95, 0.16 * fuerza)), (1, (0.7, 0.78, 0.95, 0))])); c.rectangle(-500, piso - 160, W + 1000, 240); c.fill()
    if rayos:
        ph = t % 4.2
        if ph < 0.32:
            fl = (1 - ph / 0.32) * (0.6 + 0.4 * (ph % 0.1 < 0.05)); c.set_source_rgba(0.9, 0.92, 1, 0.42 * fl * fuerza); c.rectangle(-500, -900, W + 1000, H + 1800); c.fill()
            if ph < 0.2:
                rx = 200 + 680 * _ez(40, int(t / 4.2)); c.move_to(rx, -20); yy = -20
                for j in range(9): yy += 60 + 20 * _ez(41, j + int(t)); c.line_to(rx + 70 * (_ez(42, j + int(t * 3)) - 0.5), yy)
                c.set_source_rgba(1, 1, 1, 0.95 * fl); c.set_line_width(5); c.stroke()
    c.restore()

# escenarios de día (para no repetir el atardecer): mismos dibujos, cielo azul y luz blanca
_ESC_PAL.update(playa_dia=("2E8BE6", "A8E4FF", "FFFBE0", "5FA8D8", "3F86B8", "2A6496", "F2CB8A", "FFF0C8"),
                autopista_dia=("2F7FD8", "B4E2FF", "FFFBE0", "6C9CC8", "56789E", "3C5674", "4A4E62", "D8DCEA"))
_es_playa_dia = lambda F, c, g, t, x, piso, rep, loma, p: _es_playa(F, c, g, t, x, piso, rep, loma, p)
_es_autopista_dia = lambda F, c, g, t, x, piso, rep, loma, p: _es_autopista(F, c, g, t, x, piso, rep, loma, p)
for _n in "hamburguesa pesa calendario".split(): globals()[_n] = _con_pop(globals()[_n])
for _n in "hamburguesa pesa calendario".split(): globals()[_n] = _con_aire(globals()[_n])

# =====================================================================================================================
# 22 dic 2026 (director de arte): pato real (animal "pato" de pie y "pato_vuela" que aletea), sala de los 90
# (escenario "sala" con tele de bulbo, sillón y alfombra) + tele(), sillon(), pistola_juguete(), manual(); y la ciudad
# y el mirador de día ("ciudad_dia", "mirador_dia"). Todo genérico: el pato es el animal real (hembra de pato silvestre,
# café con la banda azul-verde del ala), nunca el pato ni el perro de ningún juego; sin marcas, logos ni letras reales.
# =====================================================================================================================
def _pato_cabeza(c, t, base, linea, iris, cara, parp, mira, hx_, hy_, r, ab=0.0):
    cab = _mezcla(base, (0.25, 0.16, 0.08), 0.22); pico = hx("F2A43A")[:3]
    _pieza(c, _elipse(hx_, hy_, r * 1.08, r), cab, (hx_ - r, hy_ - r, hx_ + r, hy_ + r), lw=0.034)
    c.save(); c.new_path(); _elipse(hx_, hy_, r * 1.08, r)(c); c.clip()                      # raya del ojo y corona más oscura (rasgos del animal real)
    c.move_to(hx_ - r * 1.2, hy_ - r * 0.02); c.curve_to(hx_ - r * 0.5, hy_ - r * 0.22, hx_ + r * 0.4, hy_ - r * 0.1, hx_ + r * 1.2, hy_ + r * 0.12)
    c.set_source_rgba(*_mezcla(cab, (0.12, 0.07, 0.03), 0.55), 0.85); c.set_line_width(r * 0.16); c.stroke()
    _elipse(hx_ + r * 0.1, hy_ - r * 0.95, r * 1.0, r * 0.42)(c); c.set_source_rgba(*_mezcla(cab, (0.12, 0.07, 0.03), 0.5), 0.6); c.fill(); c.restore()
    px0 = hx_ - r * 0.82; py0 = hy_ + r * 0.05                                              # pico plano de pato, ancho en la punta
    sup = lambda q: (q.move_to(px0 + r * 0.1, py0 - r * 0.36), q.curve_to(px0 - r * 0.5, py0 - r * 0.34, px0 - r * 1.05, py0 - r * 0.30, px0 - r * 1.12, py0 - r * 0.06),
                     q.curve_to(px0 - r * 1.14, py0 + r * 0.08, px0 - r * 1.0, py0 + r * 0.12, px0 - r * 0.8, py0 + r * 0.08), q.line_to(px0 + r * 0.14, py0 + r * 0.12), q.close_path())
    inf = lambda q: (q.move_to(px0 + r * 0.1, py0 + r * 0.10), q.line_to(px0 - r * 0.86, py0 + r * 0.10 + ab), q.curve_to(px0 - r * 0.96, py0 + r * 0.22 + ab, px0 - r * 0.6, py0 + r * 0.32 + ab, px0 + r * 0.08, py0 + r * 0.24), q.close_path())
    _an_rasgo(c, inf, _mezcla(pico, (0.6, 0.25, 0.05), 0.3), (px0 - r, py0, px0 + r * 0.1, py0 + r * 0.34), 0.026)
    _an_rasgo(c, sup, pico, (px0 - r * 1.1, py0 - r * 0.36, px0 + r * 0.1, py0 + r * 0.12), 0.026)
    _elipse(px0 - r * 1.0, py0 - r * 0.12, r * 0.12, r * 0.09)(c); c.set_source_rgba(0.25, 0.15, 0.08, 0.7); c.fill()   # uña oscura de la punta
    _elipse(px0 - r * 0.5, py0 - r * 0.2, r * 0.07, r * 0.035)(c); c.set_source_rgba(*linea, 0.8); c.fill()               # fosa nasal
    c.save(); c.translate(hx_ - r * 0.22, hy_ - r * 0.22); _cr_ojo(c, 0, 0, r * 0.36, mira, parp, iris, cara, -1); c.restore()

def _pato_ala(c, t, base, x0, y0, L, ang, lejos=False):
    """ala de pato (vista de lado) que sale de (x0, y0), largo L, girada ang: plumas cafés, banda azul-verde con orillas blancas, primarias oscuras"""
    al = _mezcla(base, (0.2, 0.12, 0.05), 0.25 if not lejos else 0.5); esp = hx("2F8FB0")[:3] if not lejos else _mezcla(hx("2F8FB0")[:3], (0.1, 0.1, 0.2), 0.4)
    c.save(); c.translate(x0, y0); c.rotate(ang)
    fo = lambda q: (q.move_to(0, -0.08), q.curve_to(L * 0.35, -0.2, L * 0.8, -0.16, L, 0.0), q.curve_to(L * 0.92, 0.07, L * 0.8, 0.1, L * 0.7, 0.12),
                    q.curve_to(L * 0.45, 0.2, L * 0.2, 0.2, 0, 0.1), q.close_path())
    _an_rasgo(c, fo, al, (0, -0.2, L, 0.2), 0.03)
    c.save(); c.new_path(); fo(c); c.clip()
    for i in range(5):                                                                       # primarias (puntas oscuras)
        u = 0.62 + 0.08 * i; c.move_to(L * u, -0.2); c.curve_to(L * (u + 0.02), -0.02, L * (u + 0.05), 0.08, L * (u + 0.03), 0.22); c.set_source_rgba(*_mezcla(al, (0.1, 0.06, 0.03), 0.55), 0.8); c.set_line_width(0.022); c.stroke()
    c.rectangle(L * 0.5, -0.3, L * 0.1, 0.6); c.set_source_rgba(*_mezcla(al, (0.1, 0.06, 0.03), 0.45), 0.9); c.fill()
    c.rectangle(L * 0.33, -0.3, L * 0.025, 0.6); c.rectangle(L * 0.475, -0.3, L * 0.025, 0.6); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    c.rectangle(L * 0.355, -0.3, L * 0.12, 0.6); c.set_source(lgrad(0, -0.1, 0, 0.2, [(0, (*_mezcla(esp, (1, 1, 1), 0.35), 1)), (1, (*esp, 1))])); c.fill()   # banda del ala (espejuelo)
    for i in range(3): c.arc(L * (0.12 + 0.08 * i), 0.0 + 0.03 * i, 0.04, 0.3, 2.8); c.set_source_rgba(*_mezcla(al, (0.1, 0.06, 0.03), 0.4), 0.7); c.set_line_width(0.018); c.stroke()
    c.restore(); c.restore()

def _pato_cuerpo(c, base, linea, cx, cy, rx, ry, t):
    pecho = _mezcla(base, hx("E8C28A")[:3], 0.35)
    cu = lambda q: (q.move_to(cx - rx, cy - ry * 0.1), q.curve_to(cx - rx, cy - ry * 1.05, cx + rx * 0.4, cy - ry * 1.0, cx + rx * 0.85, cy - ry * 0.55),
                    q.line_to(cx + rx * 1.28, cy - ry * 0.95), q.curve_to(cx + rx * 1.25, cy - ry * 0.4, cx + rx * 1.05, cy + ry * 0.4, cx + rx * 0.6, cy + ry * 0.8),
                    q.curve_to(cx + rx * 0.1, cy + ry * 1.05, cx - rx * 0.75, cy + ry * 0.95, cx - rx, cy - ry * 0.1), q.close_path())
    _pieza(c, cu, base, (cx - rx, cy - ry, cx + rx * 1.2, cy + ry), lw=0.036, brillo=False)
    c.save(); c.new_path(); cu(c); c.clip()
    _elipse(cx - rx * 0.55, cy + ry * 0.05, rx * 0.6, ry * 0.95)(c); c.set_source(rgrad(cx - rx * 0.7, cy - ry * 0.2, 0.01, rx * 0.8, [(0, (*_mezcla(pecho, (1, 1, 1), 0.2), 0.9)), (1, (*pecho, 0))])); c.fill()
    for j in range(4):                                                                       # plumas en escamas (rasgo del pato real)
        for i in range(7):
            xx = cx - rx * 0.75 + i * rx * 0.28 + (j % 2) * rx * 0.14; yy = cy - ry * 0.45 + j * ry * 0.36
            c.arc(xx, yy, rx * 0.11, 0.25, 2.9); c.set_source_rgba(*_mezcla(base, (0.15, 0.08, 0.03), 0.55), 0.55); c.set_line_width(0.02); c.stroke()
    c.restore()

def _an_pato(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    mov = math.sin(t * 2.4 + fase) * nada; pata = hx("F29A2E")[:3]
    for i, px in enumerate((0.02, 0.26)):                                                    # patas cortas con membranas
        with _pata(c, px, 0.7, i, 0.7):
            _cr_pincel(c, lambda q: (q.move_to(px, 0.68), q.line_to(px - 0.02, 0.9)), 0.075, pata, *_ob_tonos(pata), 0.022)
            _an_rasgo(c, lambda q: (q.move_to(px - 0.02, 0.86), q.line_to(px - 0.24, 0.98), q.curve_to(px - 0.16, 0.95, px - 0.1, 1.0, px - 0.04, 0.97), q.curve_to(px + 0.02, 1.0, px + 0.08, 0.97, px + 0.1, 0.98), q.close_path()), pata, (px - 0.24, 0.86, px + 0.1, 1.0), 0.02)
    cue = _mezcla(base, (0.25, 0.16, 0.08), 0.15)
    _cr_pincel(c, lambda q: (q.move_to(-0.2, 0.3), q.curve_to(-0.34, 0.2, -0.38, 0.06, -0.34 + 0.02 * mov, -0.06)), 0.3, cue, *_ob_tonos(cue), 0.034)
    _pato_cuerpo(c, base, linea, 0.14, 0.42, 0.54, 0.3, t)
    _pato_ala(c, t, base, -0.1, 0.3, 0.86, 0.08 + 0.03 * mov)                               # ala doblada sobre el lomo
    _pato_cabeza(c, t, base, linea, iris, cara, parp, mira, -0.34 + 0.02 * mov, -0.2, 0.28, 0.08 if cara in ("sorpresa", "contento", "feliz") else 0.0)

def _pato_ala_abierta(c, base, x0, y0, f, lejos=False):
    """ala extendida vista de lado: sale del hombro hacia arriba y atrás; f = 1 arriba, 0 de canto, -1 abajo (aleteo)"""
    al = _mezcla(base, (0.2, 0.12, 0.05), 0.2 if not lejos else 0.55); osc_ = _mezcla(al, (0.1, 0.06, 0.03), 0.55)
    esp = hx("2F8FB0")[:3] if not lejos else _mezcla(hx("2F8FB0")[:3], (0.1, 0.1, 0.2), 0.45)
    c.save(); c.translate(x0, y0); c.scale(1, f if abs(f) > 0.08 else 0.08 * (1 if f >= 0 else -1))
    fo = lambda q: (q.move_to(-0.18, 0.02), q.curve_to(-0.24, -0.4, -0.06, -0.8, 0.18, -1.0), q.curve_to(0.3, -0.92, 0.38, -0.86, 0.44, -0.74),
                    q.curve_to(0.5, -0.66, 0.54, -0.56, 0.56, -0.46), q.curve_to(0.58, -0.34, 0.56, -0.2, 0.5, -0.08), q.curve_to(0.36, -0.02, 0.1, 0.04, -0.18, 0.02), q.close_path())
    _an_rasgo(c, fo, al, (-0.24, -1.0, 0.58, 0.04), 0.03)
    c.save(); c.new_path(); fo(c); c.clip()
    c.move_to(-0.4, -0.58); c.curve_to(0.0, -0.52, 0.4, -0.5, 0.8, -0.42); c.line_to(0.8, -1.2); c.line_to(-0.4, -1.2); c.close_path(); c.set_source_rgba(*osc_, 0.9); c.fill()   # primarias oscuras
    for i in range(6):
        u = i / 5; c.move_to(-0.16 + 0.66 * u, -0.5 - 0.02 * u); c.line_to(-0.02 + 0.64 * u, -1.1); c.set_source_rgba(*_mezcla(osc_, (1, 1, 1), 0.25), 0.7); c.set_line_width(0.02); c.stroke()
    c.move_to(-0.3, -0.34); c.curve_to(0.1, -0.3, 0.4, -0.28, 0.8, -0.22); c.line_to(0.8, -0.42); c.curve_to(0.4, -0.5, 0.0, -0.52, -0.3, -0.56); c.close_path()
    c.set_source_rgba(*esp, 1); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(0.035); c.stroke()      # banda azul-verde con orillas blancas
    for j in range(2):
        for i in range(5): c.arc(-0.12 + 0.14 * i + 0.07 * j, -0.12 - 0.1 * j, 0.06, 0.2, 2.9); c.set_source_rgba(*osc_, 0.55); c.set_line_width(0.018); c.stroke()
    c.restore(); c.restore()

def _an_pato_vuela(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    ph = t * 7.5 + fase; f = math.cos(ph) * max(0.3, nada); sube = 0.05 * f              # aleteo: el cuerpo baja un poco cuando las alas suben
    c.save(); c.translate(0, sube - 0.35); c.rotate(-0.08)
    _pato_ala_abierta(c, base, 0.22, -0.08, 0.85 * f + 0.1, lejos=True)                     # ala de atrás
    pata = hx("F29A2E")[:3]
    for i in range(2): _an_rasgo(c, lambda q, i=i: (q.move_to(0.6, 0.14 + i * 0.05), q.line_to(0.86, 0.22 + i * 0.07), q.line_to(0.82, 0.12 + i * 0.07), q.close_path()), pata, (0.6, 0.1, 0.86, 0.29), 0.02)   # patas recogidas
    _pato_cuerpo(c, base, linea, 0.12, 0.08, 0.55, 0.26, t)
    cue = _mezcla(base, (0.25, 0.16, 0.08), 0.15)
    _cr_pincel(c, lambda q: (q.move_to(-0.24, 0.0), q.curve_to(-0.34, -0.06, -0.42, -0.12, -0.5, -0.18)), 0.24, cue, *_ob_tonos(cue), 0.034)   # cuello estirado
    _pato_cabeza(c, t, base, linea, iris, cara, parp, mira, -0.6, -0.24, 0.25, 0.08 if cara == "sorpresa" else 0.0)
    _pato_ala_abierta(c, base, 0.06, -0.02, f)                                                # ala de enfrente
    c.restore()

_AN_NUEVOS.update(pato=_an_pato, pato_vuela=_an_pato_vuela)
ANIMAL_COLORES.update(pato=hx("A9773F"), pato_vuela=hx("A9773F"))
_AN_PALETA.update(pato=("F2A43A", "F29A2E", "2F8FB0", "E8C28A", "FFFFFF", "5A3A1E"), pato_vuela=("F2A43A", "F29A2E", "2F8FB0", "E8C28A", "FFFFFF", "5A3A1E"))

# 2) SALA DE LOS 90 (para los recuerdos de infancia, regla 22): escenario(F, t, "sala") = pared con tapiz, ventana de noche con cortinas,
#    cuadro de paisaje, repisa con cintas de video sin letras, lámpara de pie que da luz cálida y alfombra en perspectiva.
#    Objetos que van encima:
#    (x0, y0, w, h) = tele(F, x, y_suelo, tam=520, t, k, encendida=0→1, pantalla=lambda F, x0, y0, w, h, t: ..., col="madera")
#                       tele de bulbo genérica con mueble de madera, perillas, bocina y antena de conejo; la pantalla brilla en la pared
#    sillon(F, x, y_suelo, tam=820, col="mostaza", t, k, quien=[lambda F: persona(F, ...), ...])   sillón de 3 plazas; quien = los que
#                       se sientan (dibuja la persona con y_suelo ≈ y_suelo - 0.14*tam: el cojín de enfrente tapa sus piernas)
#    pistola_juguete(F, x, y, tam=300, col="azul", t, k, ang=0, dispara=0→1, voltea)   pistola de juguete genérica (gris y azul, punta naranja)
def _es_sala(F, c, g, t, x, piso, rep, loma, p):
    x *= 0.15; X0, X1 = -500, W + 500
    for n, q in rep(90, 0.15): c.set_source_rgba(1, 0.9, 0.85, 0.05 if n % 2 else 0.0); c.rectangle(q, -900, 45, piso + 900); c.fill()   # tapiz a rayas
    for i in range(14):
        for j in range(12):
            xx = (i * 90 + 45 - x) % 1300 - 110; yy = 120 + j * 90 + (45 if i % 2 else 0)
            c.move_to(xx, yy - 9); c.line_to(xx + 7, yy); c.line_to(xx, yy + 9); c.line_to(xx - 7, yy); c.close_path(); c.set_source_rgba(1, 0.85, 0.7, 0.07); c.fill()
    c.set_source(lgrad(0, piso - 330, 0, piso, [(0, (*_mezcla(p["ce"], p["ca"], 0.35), 1)), (1, (*p["ce"], 1))])); c.rectangle(X0, piso - 330, X1 - X0, 330); c.fill()   # lambrín de madera
    for n, q in rep(150, 0.15):
        rrect(c, q + 16, piso - 300, 118, 250, 8); c.set_source_rgba(*_mezcla(p["ce"], (0, 0, 0), 0.3), 0.55); c.set_line_width(5); c.stroke()
        rrect(c, q + 19, piso - 297, 118, 250, 8); c.set_source_rgba(*_mezcla(p["ce"], p["lz"], 0.3), 0.35); c.set_line_width(2); c.stroke()
    c.rectangle(X0, piso - 344, X1 - X0, 18); c.set_source_rgba(*_mezcla(p["le"], (1, 1, 1), 0.2), 1); c.fill(); c.rectangle(X0, piso - 328, X1 - X0, 5); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
    vx, vy, vw, vh = 70 - x, 380, 380, 440                                                   # ventana de noche
    rrect(c, vx - 24, vy - 24, vw + 48, vh + 48, 10); c.set_source_rgba(*_mezcla(p["le"], (1, 1, 1), 0.3), 1); c.fill()
    c.save(); c.rectangle(vx, vy, vw, vh); c.clip(); c.set_source(lgrad(0, vy, 0, vy + vh, [(0, hx("0A0F33")), (1, hx("3A2C78"))])); c.paint()
    for i in range(22): c.arc(vx + vw * _ez(1, i), vy + vh * 0.7 * _ez(2, i), 1.5 + 2 * _ez(3, i), 0, 6.3); c.set_source_rgba(1, 1, 0.9, 0.4 + 0.5 * abs(math.sin(t * 1.5 + i))); c.fill()
    c.arc(vx + vw * 0.7, vy + 110, 46, 0, 6.3); c.set_source_rgba(1, 0.97, 0.85, 1); c.fill()
    for i in range(7): h_ = 60 + 90 * _ez(4, i); c.rectangle(vx + i * 58 - 10, vy + vh - h_, 56, h_); c.set_source_rgba(*hx("151236")[:3], 1); c.fill()
    for i in range(7):
        for j in range(3):
            if _ez(5, i * 3 + j) > 0.5: c.rectangle(vx + i * 58 + 4 + 16 * (j % 2), vy + vh - 40 - j * 30, 10, 13); c.set_source_rgba(1, 0.85, 0.45, 0.9); c.fill()
    c.restore(); c.set_source_rgba(*_mezcla(p["le"], (1, 1, 1), 0.3), 1); c.rectangle(vx + vw / 2 - 7, vy, 14, vh); c.rectangle(vx, vy + vh / 2 - 7, vw, 14); c.fill()
    c.set_source_rgba(1, 1, 1, 0.10); c.move_to(vx + 30, vy + vh); c.line_to(vx + 140, vy); c.line_to(vx + 190, vy); c.line_to(vx + 80, vy + vh); c.close_path(); c.fill()   # reflejo del vidrio
    for sd in (-1, 1):                                                                       # cortinas con pliegues
        cx_ = vx - 40 if sd < 0 else vx + vw + 40; w_ = 120
        cur = lambda q, cx_=cx_, sd=sd: (q.move_to(cx_ - w_ / 2, vy - 50), q.line_to(cx_ + w_ / 2, vy - 50), q.curve_to(cx_ + w_ / 2 - sd * 30, vy + 300, cx_ + w_ / 2 + sd * 10, vy + 470, cx_ + w_ / 2 + sd * 20, vy + vh + 70), q.line_to(cx_ - w_ / 2 + sd * 20, vy + vh + 70), q.curve_to(cx_ - w_ / 2, vy + 400, cx_ - w_ / 2, vy + 200, cx_ - w_ / 2, vy - 50), q.close_path())
        _pieza(c, cur, p["me"], (cx_ - w_ / 2, vy - 50, cx_ + w_ / 2, vy + vh + 70), lw=4, brillo=False)
        c.save(); c.new_path(); cur(c); c.clip()
        for i in range(4): xx = cx_ - w_ / 2 + 15 + i * 30; c.move_to(xx, vy - 50); c.curve_to(xx + 6, vy + 200, xx - 6, vy + 350, xx + sd * 8, vy + vh + 70); c.set_source_rgba(*_mezcla(p["me"], (0, 0, 0), 0.45), 0.5); c.set_line_width(7); c.stroke()
        c.restore()
    rrect(c, vx - 120, vy - 62, vw + 240, 16, 8); c.set_source_rgba(*hx("C9A060")[:3], 1); c.fill()
    fx, fy, fw, fh = 600 - x * 1.1, 470, 300, 220                                            # cuadro de paisaje inventado
    _pieza(c, lambda q: rrect(q, fx - 20, fy - 20, fw + 40, fh + 40, 6), hx("D8A548"), (fx - 20, fy - 20, fx + fw + 20, fy + fh + 20), lw=4)
    c.save(); c.rectangle(fx, fy, fw, fh); c.clip(); c.set_source(lgrad(0, fy, 0, fy + fh, [(0, hx("FF9E6E")), (0.6, hx("FFD9A0")), (1, hx("8FC48A"))])); c.paint()
    c.arc(fx + fw * 0.68, fy + fh * 0.5, 30, 0, 6.3); c.set_source_rgba(1, 0.95, 0.7, 1); c.fill()
    for i, (col_, hh) in enumerate((("8A6FB0", 0.45), ("5E8F6A", 0.3))):
        c.move_to(fx, fy + fh); [c.line_to(fx + q_, fy + fh * (1 - hh) + 26 * math.sin(q_ / 45 + i * 2)) for q_ in range(0, fw + 10, 10)]; c.line_to(fx + fw, fy + fh); c.close_path(); c.set_source_rgba(*hx(col_)[:3], 1); c.fill()
    c.restore()
    sx_ = 640 - x * 1.1; sy_ = 860                                                           # repisa con cintas de video (sin letras)
    _pieza(c, lambda q: rrect(q, sx_, sy_, 380, 22, 4), p["le"], (sx_, sy_, sx_ + 380, sy_ + 22), lw=3, brillo=False)
    cols = ("2B2D4A", "B8434E", "2F6FA8", "2B2D4A", "E0A33A", "3F8A5A", "2B2D4A")
    for i, cc in enumerate(cols):
        h_ = 120 + 10 * (i % 3); rrect(c, sx_ + 20 + i * 40, sy_ - h_, 34, h_, 3); c.set_source_rgba(*hx(cc)[:3], 1); c.fill()
        rrect(c, sx_ + 25 + i * 40, sy_ - h_ + 22, 24, 40, 2); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
    c.save(); c.translate(sx_ + 330, sy_); _pieza(c, lambda q: (q.move_to(-26, 0), q.line_to(-20, -50), q.line_to(20, -50), q.line_to(26, 0), q.close_path()), hx("C8662A"), (-26, -50, 26, 0), lw=3, brillo=False)
    for i in range(6): an = -1.6 + (i - 2.5) * 0.4 + 0.05 * math.sin(t * 1.5 + i); c.save(); c.translate(0, -50); c.rotate(an); _pieza(c, _elipse(48, 0, 50, 13), hx("4FAF5A"), (0, -13, 98, 13), lw=2.5, brillo=False); c.restore()
    c.restore()
    lx = 1000 - x * 1.3                                                                       # lámpara de pie con luz cálida
    for q, al in ((c, 0.12), (g, 0.2)): q.set_source(rgrad(lx, 520, 10, 420, [(0, (*p["lz"], al)), (1, (*p["lz"], 0))])); q.arc(lx, 520, 420, 0, 6.3); q.fill()
    c.rectangle(lx - 6, 560, 12, piso - 560); c.set_source_rgba(*hx("3A2A2A")[:3], 1); c.fill(); _elipse(lx, piso, 60, 14)(c); c.set_source_rgba(*hx("3A2A2A")[:3], 1); c.fill()
    sh = lambda q: (q.move_to(lx - 60, 440), q.line_to(lx + 60, 440), q.line_to(lx + 110, 590), q.line_to(lx - 110, 590), q.close_path())
    _pieza(c, sh, hx("F6D8A0"), (lx - 110, 440, lx + 110, 590), lw=4, brillo=False)
    c.save(); c.new_path(); sh(c); c.clip(); c.set_source(rgrad(lx, 600, 10, 160, [(0, (1, 0.95, 0.7, 0.9)), (1, (1, 0.9, 0.6, 0))])); c.paint(); c.restore()
    _es_suelo(c, piso, p, rep, piedras=False)                                                # piso y alfombra en perspectiva
    c.rectangle(X0, piso - 20, X1 - X0, 22); c.set_source_rgba(*_mezcla(p["ce"], (0, 0, 0), 0.3), 1); c.fill()   # zoclo
    for i in range(-8, 9): c.move_to(540 + i * 70, piso); c.line_to(540 + i * 260, H + 100); c.set_source_rgba(0, 0, 0, 0.14); c.set_line_width(3); c.stroke()   # duelas
    ry0, ry1 = piso + 70, piso + 520; tr = lambda yy: 360 + (yy - ry0) / (ry1 - ry0) * 160
    def alf(q, m):
        q.move_to(540 - tr(ry0) + m, ry0 + m * 0.4); q.line_to(540 + tr(ry0) - m, ry0 + m * 0.4); q.line_to(540 + tr(ry1) - m * 1.3, ry1 - m * 0.6); q.line_to(540 - tr(ry1) + m * 1.3, ry1 - m * 0.6); q.close_path()
    alf(c, 0); c.set_source_rgba(*hx("8C2F3A")[:3], 1); c.fill()
    alf(c, 26); c.set_source_rgba(*hx("E0B060")[:3], 1); c.set_line_width(8); c.stroke()
    alf(c, 46); c.set_source_rgba(*hx("2F3F78")[:3], 1); c.fill()
    for j in range(3):
        for i in range(5):
            u = (j + 0.5) / 3; yy = lerp(ry0 + 60, ry1 - 70, u); ww = tr(yy) - 70; xx = 540 - ww + (i + 0.5) * 2 * ww / 5; s_ = 18 + 14 * u
            c.move_to(xx, yy - s_); c.line_to(xx + s_ * 1.3, yy); c.line_to(xx, yy + s_); c.line_to(xx - s_ * 1.3, yy); c.close_path(); c.set_source_rgba(*hx("E0B060")[:3], 0.8); c.fill()
    c.set_source(lgrad(0, piso, 0, H, [(0, (*p["lz"], 0.0)), (1, (0, 0, 0, 0.35))])); c.rectangle(X0, piso, X1 - X0, H); c.fill()

_ESC_PAL.update(sala=("5A3E64", "8C5C6A", "FFCF85", "D9A45A", "B8434E", "6E3A2A", "7A4A3A", "C88A5A"))

def tele(F, x, y, tam=520, t=0.0, k=1.0, a=1.0, encendida=1.0, pantalla=None, col="madera"):
    """tele de bulbo genérica (sin marca): mueble de madera, pantalla curva, perillas, bocina, antena de conejo; devuelve el rectángulo de la pantalla"""
    s = tam / 2.0; bw, bh = 2.0, 1.5; sx0, sy0, sw, sh_ = -0.88, -1.36, 1.34, 1.06
    rect = (x + sx0 * s, y - 0.12 * s + sy0 * s, sw * s, sh_ * s)
    if k <= 0.01 or a <= 0.01: return rect
    c = F.c; b = _ob_col(col, "madera"); e = max(0.0, min(1.0, encendida))
    if e > 0.02:
        for q, al in ((c, 0.22), (F.g, 0.4)): q.set_source(rgrad(x - 0.2 * s, y - 0.8 * s, 10, s * 1.8, [(0, (0.55, 0.8, 1, al * e)), (1, (0.55, 0.8, 1, 0))])); q.arc(x - 0.2 * s, y - 0.8 * s, s * 1.8, 0, 6.3); q.fill()
    _ob_sombra(c, x, y, s * 1.1 * k, s * 0.1 * k, a); m0 = c.get_matrix(); c = _ob_inicio(F, x, y, s, k, a, 0.12 * s)
    for sd in (-1, 1): c.move_to(sd * 0.1, -1.5); c.line_to(sd * 0.55, -2.25 + 0.02 * math.sin(t * 1.3 + sd)); c.set_source_rgba(0.75, 0.78, 0.85, 1); c.set_line_width(0.035); c.stroke(); c.arc(sd * 0.55, -2.25 + 0.02 * math.sin(t * 1.3 + sd), 0.04, 0, 6.3); c.fill()
    _pieza(c, _elipse(0, -1.5, 0.2, 0.08), hx("3A3F5C"), (-0.2, -1.58, 0.2, -1.42), lw=0.025, brillo=False)
    for sd in (-0.75, 0.75): rrect(c, sd - 0.06, -0.02, 0.12, 0.14, 0.03); c.set_source_rgba(0.15, 0.1, 0.1, 1); c.fill()
    _pieza(c, lambda q: rrect(q, -1.0, -1.46, bw, bh, 0.12), b, (-1, -1.46, 1, 0.04), lw=0.04, brillo=False)
    c.save(); c.new_path(); rrect(c, -1.0, -1.46, bw, bh, 0.12); c.clip()                     # vetas de la madera
    for i in range(9): yy = -1.4 + i * 0.17; c.move_to(-1, yy); c.curve_to(-0.4, yy + 0.04 * math.sin(i), 0.3, yy - 0.05, 1, yy + 0.03); c.set_source_rgba(*_mezcla(b, (0.2, 0.08, 0), 0.5), 0.35); c.set_line_width(0.02); c.stroke()
    c.restore()
    _pieza(c, lambda q: rrect(q, sx0 - 0.07, sy0 - 0.07, sw + 0.14, sh_ + 0.14, 0.16), hx("4A4E62"), (sx0, sy0, sx0 + sw, sy0 + sh_), lw=0.03, brillo=False)
    scr = lambda q: rrect(q, sx0, sy0, sw, sh_, 0.14)
    c.new_path(); scr(c); c.set_source_rgba(0.06, 0.08, 0.1, 1); c.fill()
    if e > 0.02:
        c.save(); c.new_path(); scr(c); c.clip()
        if pantalla is not None:
            m = c.get_matrix(); c.set_matrix(m0); c.push_group(); pantalla(F, *rect, t); c.pop_group_to_source(); c.paint_with_alpha(e); c.set_matrix(m)
        else:
            c.set_source(lgrad(0, sy0, 0, sy0 + sh_, [(0, (0.2, 0.45, 0.95, e)), (1, (0.1, 0.2, 0.6, e))])); c.paint()
        for i in range(int(sh_ / 0.035)): c.rectangle(sx0, sy0 + i * 0.035, sw, 0.012); c.set_source_rgba(0, 0, 0, 0.18 * e); c.fill()   # rayas de tele
        ph = (t * 0.35) % 1; c.rectangle(sx0, sy0 + sh_ * ph - 0.06, sw, 0.12); c.set_source_rgba(1, 1, 1, 0.05 * e); c.fill()
        c.restore()
    c.save(); c.new_path(); scr(c); c.clip()                                                 # vidrio curvo: viñeta y reflejo
    c.set_source(rgrad(sx0 + sw / 2, sy0 + sh_ / 2, 0.2, 0.9, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.55))])); c.paint()
    c.move_to(sx0 + 0.1, sy0 + 0.5); c.curve_to(sx0 + 0.2, sy0 + 0.1, sx0 + 0.6, sy0 + 0.06, sx0 + 0.9, sy0 + 0.08); c.line_to(sx0 + 0.9, sy0 + 0.16); c.curve_to(sx0 + 0.55, sy0 + 0.16, sx0 + 0.25, sy0 + 0.22, sx0 + 0.17, sy0 + 0.5); c.close_path(); c.set_source_rgba(1, 1, 1, 0.22); c.fill()
    c.restore()
    for i in range(6): rrect(c, 0.58, -1.3 + i * 0.09, 0.32, 0.04, 0.02); c.set_source_rgba(0.1, 0.06, 0.05, 0.7); c.fill()   # bocina
    for j, yy in enumerate((-0.62, -0.32)):                                                  # perillas
        _pieza(c, _elipse(0.74, yy, 0.11, 0.11), hx("D8DCEA"), (0.63, yy - 0.11, 0.85, yy + 0.11), lw=0.025, brillo=False)
        an = 0.6 * j + 0.2; c.move_to(0.74, yy); c.line_to(0.74 + 0.09 * math.cos(an - 1.6), yy + 0.09 * math.sin(an - 1.6)); c.set_source_rgba(0.2, 0.2, 0.3, 1); c.set_line_width(0.025); c.stroke()
    c.arc(0.74, -0.08, 0.035, 0, 6.3); c.set_source_rgba(*((1, 0.25, 0.3) if e > 0.5 else (0.3, 0.1, 0.1)), 1); c.fill()
    _ob_fin(c, a); return rect

def sillon(F, x, y, tam=820, col="mostaza", t=0.0, k=1.0, a=1.0, quien=()):
    """sillón de tres plazas de tela; quien = lista de funciones f(F) que dibujan a los que se sientan (se ven del pecho para arriba sobre el cojín)"""
    if k <= 0.01 or a <= 0.01: return
    s = tam / 2.0; c = F.c; b = hx("D9A23A")[:3] if col == "mostaza" else _ob_col(col); osc = _mezcla(b, (0.3, 0.12, 0.05), 0.35)
    _ob_sombra(c, x, y, s * 1.05 * k, s * 0.08 * k, a); c = _ob_inicio(F, x, y, s, k, a)
    _pieza(c, lambda q: rrect(q, -0.98, -0.98, 1.96, 0.7, 0.2), osc, (-0.98, -0.98, 0.98, -0.28), lw=0.03, brillo=False)
    for i in range(3): _pieza(c, lambda q, i=i: rrect(q, -0.86 + i * 0.58, -0.9, 0.56, 0.56, 0.14), b, (-0.86 + i * 0.58, -0.9, -0.3 + i * 0.58, -0.34), lw=0.025, brillo=False)
    _ob_fin(c, a)
    for f in quien: f(F)
    c = _ob_inicio(F, x, y, s, 1.0 if k >= 1 else k, a)
    for i in range(3):                                                                       # cojines del asiento
        _pieza(c, lambda q, i=i: rrect(q, -0.84 + i * 0.56, -0.40, 0.56, 0.24, 0.08), _mezcla(b, (1, 1, 1), 0.08), (-0.84 + i * 0.56, -0.4, -0.28 + i * 0.56, -0.16), lw=0.025, brillo=False)
        c.move_to(-0.8 + i * 0.56, -0.3); c.line_to(-0.32 + i * 0.56, -0.3); c.set_source_rgba(*osc, 0.35); c.set_line_width(0.012); c.stroke()
    _pieza(c, lambda q: rrect(q, -0.9, -0.2, 1.8, 0.16, 0.05), osc, (-0.9, -0.2, 0.9, -0.04), lw=0.025, brillo=False)
    for sd in (-1, 1):
        _pieza(c, lambda q, sd=sd: rrect(q, sd * 0.96 - 0.12, -0.62, 0.24, 0.6, 0.1), b, (sd * 0.96 - 0.12, -0.62, sd * 0.96 + 0.12, -0.02), lw=0.03, brillo=False)
        rrect(c, sd * 0.82 - 0.04, -0.04, 0.08, 0.04, 0.01); c.set_source_rgba(0.25, 0.12, 0.05, 1); c.fill()
    _ob_fin(c, a)

def pistola_juguete(F, x, y, tam=300, col="azul", t=0.0, k=1.0, a=1.0, ang=0.0, dispara=0.0, voltea=False):
    """pistola de juguete genérica de plástico (gris con azul y punta naranja), apunta a la derecha; dispara 0→1 = destello"""
    if k <= 0.01 or a <= 0.01: return
    s = tam / 2.0; c = F.c; b = _ob_col(col); gr = hx("A8B0C4")[:3]; na = hx("FF8A3D")[:3]
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(-1 if voltea else 1, 1); c.translate(-x, -y)
    c = _ob_inicio(F, x, y, s, k, a)
    _pieza(c, lambda q: (q.move_to(-0.35, 0.05), q.line_to(-0.1, 0.05), q.line_to(-0.02, 0.62), q.curve_to(-0.06, 0.7, -0.3, 0.7, -0.36, 0.6), q.close_path()), b, (-0.36, 0.05, -0.02, 0.7), lw=0.03, brillo=False)
    c.arc(-0.04, 0.16, 0.09, 0.3, 2.6); c.set_source_rgba(*_ob_tonos(gr)[2], 1); c.set_line_width(0.025); c.stroke()
    _pieza(c, lambda q: rrect(q, -0.6, -0.22, 1.25, 0.32, 0.12), gr, (-0.6, -0.22, 0.65, 0.1), lw=0.03)
    _pieza(c, lambda q: rrect(q, 0.5, -0.16, 0.4, 0.2, 0.06), b, (0.5, -0.16, 0.9, 0.04), lw=0.03, brillo=False)
    _pieza(c, lambda q: rrect(q, 0.86, -0.19, 0.12, 0.26, 0.05), na, (0.86, -0.19, 0.98, 0.07), lw=0.03, brillo=False)
    for i in range(3): rrect(c, -0.3 + i * 0.2, -0.17, 0.1, 0.22, 0.04); c.set_source_rgba(*b, 1); c.fill()
    _pieza(c, lambda q: rrect(q, -0.25, -0.38, 0.5, 0.16, 0.06), b, (-0.25, -0.38, 0.25, -0.22), lw=0.025, brillo=False)
    if dispara > 0.01:
        d = max(0.0, min(1.0, dispara)); r = 0.25 + 0.35 * d
        for i in range(8): an = i * 0.785 + 0.3; c.move_to(1.0, -0.06); c.line_to(1.0 + r * 1.6 * math.cos(an) * (1.3 if i % 2 else 0.7), -0.06 + r * math.sin(an) * (1.3 if i % 2 else 0.7)); c.set_source_rgba(1, 0.95, 0.6, d); c.set_line_width(0.05); c.stroke()
        c.arc(1.05, -0.06, r * 0.6, 0, 6.3); c.set_source_rgba(1, 1, 0.9, d); c.fill()
    _ob_fin(c, a); F.c.restore()

for _n in "tele sillon pistola_juguete".split(): globals()[_n] = _con_pop(globals()[_n])

# 3) CIUDAD Y MIRADOR DE DÍA: escenario(F, t, "ciudad_dia") y "mirador_dia" (sol, nubes, ventanas que reflejan el cielo, avenidas claras)
def _sol_dia(c, g, t, rep, hor):
    for q, al in ((c, 0.5), (g, 0.35)): q.set_source(rgrad(830, 260, 10, 330, [(0, (1, 0.98, 0.85, al)), (1, (1, 0.98, 0.85, 0))])); q.arc(830, 260, 330, 0, 6.3); q.fill()
    c.arc(830, 260, 70, 0, 6.3); c.set_source_rgba(1, 0.99, 0.9, 1); c.fill()
    _nubes(c, rep, t, 330, 620, 0.05, (0.93, 0.96, 1), (1, 1, 1), 0.55, 1)
    _nubes(c, rep, t, min(hor - 220, 620), 760, 0.09, (0.86, 0.92, 1), (1, 1, 1), 0.42, 3)
    for n, q in rep(520, 0.25):                                                                # gaviotas lejanas
        if _ez(2, n) < 0.5: continue
        xx = q + 300 * _ez(3, n); yy = 420 + 260 * _ez(4, n); al = 10 * math.sin(t * 6 + n)
        c.move_to(xx - 16, yy - al * 0.4); c.curve_to(xx - 8, yy - 8, xx - 3, yy - 4, xx, yy); c.curve_to(xx + 3, yy - 4, xx + 8, yy - 8, xx + 16, yy - al * 0.4); c.set_source_rgba(0.25, 0.3, 0.45, 0.8); c.set_line_width(3); c.stroke()
_ESC_PAL.update(ciudad_dia=("2C7BE0", "BFE6FF", "FFFBE0", "8FB0D8", "6E8FC0", "4F6E9E", "5C6478", "E6ECF5"),
                mirador_dia=("2A78DE", "CBEAFF", "FFFBE0", "9CB6DA", "7E98C4", "52688E", "6A6E80", "DDE3EE"))
_es_ciudad_dia = lambda F, c, g, t, x, piso, rep, loma, p: _es_ciudad(F, c, g, t, x, piso, rep, loma, dict(p, dia=True))
_es_mirador_dia = lambda F, c, g, t, x, piso, rep, loma, p: _es_mirador(F, c, g, t, x, piso, rep, loma, dict(p, dia=True))

# ==================== 23 dic 2026 (director de arte) ====================
# 1) CABALLO real en animal():  animal(F, x, y_suelo, "caballo", tam=700, t=t, camina=1)   (tam = largo de la nariz a la cola)
#    Caballo café genérico visto de lado (mira a la izquierda; voltea=True a la derecha): cabeza grande con hocico claro y franja blanca,
#    orejas, crin y cola oscuras que se mueven con el viento, cascos. Con camina=1 GALOPA: las 4 patas con el paso del galope (rodillas que
#    se doblan), el cuerpo se inclina y la crin y la cola vuelan hacia atrás. Funciona en liso, pixel=N y RETRO (sprite).
#    Es el animal real (para cualquier "caballo" o montura), nunca el de un juego.
def _an_caballo(c, t, base, luz, osc, linea, panza, iris, cara, parp, mira, nada, fase):
    crin, casco = hx("3A2418")[:3], hx("2E2A30")[:3]; hoc = _mezcla(base, (1, 0.9, 0.78), 0.5); bo = (luz, osc, linea); lw = 0.03
    g = _PATAS[0]; ph = _PATAS[1] * 11.0 if g else 0.0; mov = math.sin(t * 2.4 + fase) * nada
    sop = 1.0 if _SPRITE[0] else 0.0
    c.save(); c.translate(0.1, 0.5); c.rotate(0.06 * g * math.sin(ph + 0.8)); c.translate(-0.1, -0.5)        # el cuerpo cabecea al galopar
    def pata(hx_, hy_, fa, delante, cerca):
        a1 = (0.5 * g * math.sin(ph + fa)) if g else 0.0
        do = (max(0.0, math.sin(ph + fa + 1.2)) * 1.1 * g) if g else 0.0                                   # rodilla doblada cuando la pata va arriba
        L1, L2 = 0.4, 0.36
        kx, ky = hx_ - L1 * math.sin(a1), hy_ + L1 * math.cos(a1)
        a2 = a1 + (do if delante else -do * 0.8)
        fx, fy = kx - L2 * math.sin(a2), ky + L2 * math.cos(a2)
        col = base if cerca else _mezcla(base, osc, 0.45)
        _cr_pincel(c, lambda q: (q.move_to(kx, ky), q.line_to(fx, fy)), 0.12, col, *bo, lw)
        _cr_pincel(c, lambda q: (q.move_to(hx_, hy_ - 0.1), q.line_to(kx, ky)), 0.21, col, *bo, lw)
        c.save(); c.translate(fx, fy); c.rotate(-a2)
        _an_rasgo(c, lambda q: rrect(q, -0.085, -0.02, 0.17, 0.1, 0.035), casco, (-0.085, -0.02, 0.085, 0.08), 0.022)
        c.restore()
    # patas de atrás del cuadro (más oscuras)
    pata(-0.36, 0.2, 0.0, True, False); pata(0.42, 0.2, 3.4, False, False)
    pata(-0.22, 0.22, 0.6, True, True); pata(0.54, 0.22, 4.0, False, True)        # las de enfrente también salen de debajo del cuerpo (sin costura)
    # cola (pelo largo que flota; con viento al galopar)
    sw = 0.05 * mov + 0.14 * g * math.sin(ph * 0.5 + 1.0)
    cola = lambda q: (q.move_to(0.6, -0.1), q.curve_to(0.86, -0.22, 0.98 + 0.12 * g, -0.02 + sw - 0.2 * g, 1.02 + 0.08 * g, 0.42 + sw - 0.3 * g),
                      q.curve_to(0.98, 0.58 - 0.3 * g, 0.86, 0.6 - 0.2 * g, 0.8, 0.44 - 0.1 * g), q.curve_to(0.8, 0.22, 0.72, 0.08, 0.58, 0.04), q.close_path())
    _pieza(c, cola, crin, (0.56, -0.22, 1.08, 0.62), lw=lw, brillo=False)
    if not sop:
        for i in range(3): c.move_to(0.64, -0.06 + i * 0.04); c.curve_to(0.84, -0.12 + i * 0.05, 0.92 + 0.1 * g, 0.12 + sw + i * 0.04 - 0.2 * g, 0.9 + 0.06 * g, 0.42 + sw - 0.3 * g); c.set_source_rgba(*_mezcla(crin, (1, 0.8, 0.6), 0.25), 0.7); c.set_line_width(0.016); c.stroke()
    # cuerpo y cuello (una sola silueta: primero el contorno de las dos partes, luego el relleno)
    cuerpo = lambda q: (q.move_to(-0.5, 0.06), q.curve_to(-0.52, -0.2, -0.2, -0.26, 0.1, -0.22), q.curve_to(0.42, -0.2, 0.7, -0.2, 0.7, 0.08),
                        q.curve_to(0.7, 0.34, 0.5, 0.42, 0.1, 0.42), q.curve_to(-0.28, 0.44, -0.48, 0.34, -0.5, 0.06), q.close_path())
    cuello = lambda q: (q.move_to(-0.48, 0.1), q.curve_to(-0.62, -0.12, -0.68, -0.34, -0.66, -0.54), q.line_to(-0.4, -0.64),
                        q.curve_to(-0.3, -0.42, -0.18, -0.26, 0.06, -0.18), q.close_path())
    for p_ in (cuerpo, cuello): c.new_path(); p_(c); c.set_source_rgba(*linea, 1); c.set_line_width(lw * 2); c.stroke()
    _pieza(c, cuerpo, base, (-0.5, -0.26, 0.7, 0.44), lw=lw, contorno=False, brillo=False)
    _pieza(c, cuello, base, (-0.66, -0.76, 0.06, 0.1), lw=lw, contorno=False, brillo=False)
    _an_panza(c, cuerpo, _mezcla(base, hoc, 0.5), (0.08, 0.46, 0.5, 0.16))
    c.save(); c.new_path(); cuerpo(c); c.clip(); c.arc(-0.3, 0.06, 0.2, 0, 6.3); c.set_source_rgba(*_mezcla(base, osc, 0.3), 0.35); c.fill(); c.restore()   # hombro
    # crin: mechones sobre el cuello que ondean (vuelan hacia atrás al galopar)
    for i in range(6):
        u = i / 5; bx, by = lerp(-0.5, -0.04, u), lerp(-0.68, -0.22, u)
        L = 0.2 + 0.05 * math.sin(i * 1.7); an = 0.9 + 0.35 * g + 0.12 * math.sin(t * 3 + i * 0.9 + ph * 0.5 * g)
        ex, ey = bx + L * math.cos(an - 0.5), by + L * math.sin(an - 0.5) * 0.6 - 0.02
        _an_rasgo(c, lambda q, bx=bx, by=by, ex=ex, ey=ey: (q.move_to(bx - 0.08, by - 0.02), q.curve_to(bx, by - 0.16, ex - 0.04, ey - 0.12, ex + 0.06, ey), q.curve_to(ex - 0.06, ey + 0.02, bx + 0.06, by + 0.08, bx + 0.08, by + 0.12), q.close_path()), crin, (bx - 0.08, by - 0.16, ex + 0.06, by + 0.12), 0.022)
    c.save(); c.translate(-0.02, 0.12)                                                         # cabeza (más abajo: cuello corto)
    # orejas (detrás de la cabeza)
    for dx, rot in ((-0.5, -0.25), (-0.42, 0.05)):
        c.save(); c.translate(dx, -0.92); c.rotate(rot + 0.08 * math.sin(t * 1.7 + dx * 9))
        _an_rasgo(c, lambda q: (q.move_to(-0.06, 0.06), q.curve_to(-0.08, -0.08, -0.02, -0.16, 0.02, -0.2), q.curve_to(0.08, -0.1, 0.08, 0.0, 0.06, 0.07), q.close_path()), base, (-0.08, -0.2, 0.08, 0.07), 0.024)
        _elipse(0.005, -0.04, 0.025, 0.08)(c); c.set_source_rgba(*_mezcla(base, osc, 0.55), 1); c.fill(); c.restore()
    # cabeza: cráneo + hocico largo (una silueta)
    cr_ = _elipse(-0.56, -0.78, 0.22, 0.19)
    ho_ = lambda q: (q.save(), q.translate(-0.8, -0.6), q.rotate(-0.55), _elipse(0, 0, 0.2, 0.15)(q), q.restore())
    for p_ in (cr_, ho_): c.new_path(); p_(c); c.set_source_rgba(*linea, 1); c.set_line_width(lw * 2); c.stroke()
    _pieza(c, cr_, base, (-0.78, -0.97, -0.34, -0.59), lw=lw, contorno=False, brillo=not sop)
    _pieza(c, ho_, hoc, (-1.0, -0.76, -0.62, -0.44), lw=lw, contorno=False, brillo=False)
    c.save(); c.new_path(); cr_(c); ho_(c); c.clip()                                              # franja blanca de la frente al hocico
    c.move_to(-0.6, -0.95); c.curve_to(-0.66, -0.82, -0.76, -0.7, -0.86, -0.62); c.set_source_rgba(1, 0.98, 0.94, 1); c.set_line_width(0.06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    _an_rasgo(c, lambda q: (q.move_to(-0.56, -0.98), q.curve_to(-0.7, -0.96, -0.78, -0.88, -0.76, -0.8), q.curve_to(-0.66, -0.86, -0.6, -0.86, -0.5, -0.9), q.close_path()), crin, (-0.78, -0.98, -0.5, -0.8), 0.02)   # copete
    _elipse(-0.93, -0.6, 0.035, 0.025)(c); c.set_source_rgba(*_mezcla(hoc, linea, 0.7), 1); c.fill()   # fosa nasal
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*linea, 1); c.set_line_width(0.026)
    if cara == "sorpresa": _elipse(-0.84, -0.5, 0.04, 0.035)(c); c.fill()
    elif cara in ("feliz", "contento"): c.move_to(-0.94, -0.5); c.curve_to(-0.88, -0.45, -0.8, -0.45, -0.74, -0.5); c.stroke()
    else: c.move_to(-0.92, -0.49); c.line_to(-0.76, -0.5); c.stroke()
    if cara in ("feliz", "contento") and not sop: _elipse(-0.66, -0.66, 0.05, 0.03)(c); c.set_source_rgba(1, 0.5, 0.5, 0.35); c.fill()
    c.save(); c.translate(-0.6, -0.8); _cr_ojo(c, 0, 0, 0.085, mira, parp, iris, cara if cara in ("contento", "concentrado", "mareado") else "neutral", -1); c.restore()
    c.restore(); c.restore()
_AN_NUEVOS.update(caballo=_an_caballo); ANIMAL_COLORES.update(caballo=hx("A0632E"))
_AN_PALETA.update(caballo=("3A2418", "2E2A30", "F6E7D2", "FFFAF0", "6B3D1C"))

# 2) MONTAR un animal:  monta(F, x, y_suelo, tam=700, montura="caballo", jinete="plomero", t=t, lt=lt, camina=1, k=..., gesto="maneja")
#    La persona va sentada en el lomo con silla de montar, una pierna colgando con el pie en el estribo y riendas en las manos.
#    Sube y baja con el paso del animal (con camina=1 el caballo galopa y el jinete rebota un poco después). Sirve con cualquier
#    animal visto de lado: "caballo", "lagartija", "cocodrilo", "iguana", "lobo", "pato"... (el lomo se busca solo).
#    jinete = oficio de persona() (o una función f(F, x, y_pie, tam) para otra cosa; entonces pasa pantalon="azul").
#    gesto = el de persona() ("quieto" lleva riendas; "festeja", "sorpresa", "apunta"...). jinete_kw = dict(...) se pasa a persona() (cara, col, pelo, piel...). silla=False para montar a pelo. voltea=True mira a la derecha.
_LOMO = {}
def _lomo(tipo, tam, voltea, col):
    """(dx, dy) del punto más alto del lomo respecto al pie del animal, medido dibujándolo aparte una vez"""
    clave = (tipo, round(tam), bool(voltea))
    if clave not in _LOMO:
        F0 = Fr(); a0 = _SPRITE[0]; r0 = RETRO["on"]; RETRO["on"] = False; s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
        try: animal(F0, W / 2, H - 100, tipo, tam, col=col, t=0.0, voltea=voltea, nada=0.0)
        finally: RETRO["on"] = r0; _SIN_SOMBRA[0] = s0
        F0.surf.flush(); d = np.ndarray((H, W, 4), np.uint8, F0.surf.get_data())[:, :, 3]
        dx = {"caballo": 0.06, "lagartija": 0.02, "iguana": 0.0, "cocodrilo": 0.02, "lobo": 0.0}.get(tipo, 0.0) * tam * (-1 if voltea else 1)
        col_ = d[:, int(W / 2 + dx)]; ys = np.nonzero(col_ > 140)[0]
        top = (ys[0] if len(ys) else H - 100 - tam * 0.5)
        _LOMO[clave] = (dx, top - (H - 100))
    return _LOMO[clave]

def monta(F, x, y, tam=700, montura="caballo", jinete="plomero", t=0.0, lt=None, k=1.0, a=1.0, camina=0.0, col=None, cara="feliz",
          voltea=False, gesto="quieto", jinete_tam=None, jinete_kw=None, silla=True, pantalon=None, riendas=True, cara_jinete=None):
    if k <= 0.01 or a <= 0.01: return
    if lt is None: lt = t
    d = -1 if voltea else 1                                                 # el animal mira a la izquierda (d=1) o a la derecha (d=-1)
    tp = (jinete_tam or tam * (0.62 if montura == "caballo" else 0.7)) * k
    dx, dy = _lomo(montura, tam, voltea, col)
    bob = 0.035 * tam * camina * abs(math.sin(t * 10)) * k
    bob2 = 0.035 * tam * camina * abs(math.sin((t - 0.05) * 10)) * k        # el jinete rebota un poquito después
    animal(F, x, y, montura, tam * k, col=col, cara=cara, t=t, voltea=voltea, camina=camina, a=a)
    sx, sy = x + dx * k, y + dy * k - bob + 0.02 * tp                       # asiento: en el lomo
    pie = sy + 0.21 * tp - (bob2 - bob)
    kw = dict(jinete_kw or {}); kw.setdefault("prop", False); o = OFICIOS.get(jinete if isinstance(jinete, str) else "civil", OFICIOS["civil"])
    pant = _ob_col(pantalon) if pantalon is not None else (_ob_col(kw["col"]) if "col" in kw and jinete == "civil" else o.get("ropa2", o["ropa"])[:3])
    cu = hx("6B3A1E")[:3]; cu2 = _mezcla(cu, (1, 0.8, 0.5), 0.3)
    c = F.c; lw = max(4.0, tp * 0.012)
    if silla:                                                               # manta y parte de atrás de la silla
        c.save(); c.translate(sx, sy); c.scale(d, 1)
        _pieza(c, lambda q: rrect(q, -0.24 * tp, -0.02 * tp, 0.48 * tp, 0.17 * tp, 0.04 * tp), hx("C0392B")[:3], (-0.24 * tp, 0, 0.24 * tp, 0.17 * tp), lw=lw, brillo=False)
        for i in range(2): c.move_to(-0.21 * tp, (0.03 + 0.1 * i) * tp); c.line_to(0.21 * tp, (0.03 + 0.1 * i) * tp); c.set_source_rgba(1, 0.85, 0.4, 0.8); c.set_line_width(lw * 0.6); c.set_dash([lw * 1.4, lw]); c.stroke(); c.set_dash([])
        _pieza(c, lambda q: (q.move_to(0.06 * tp, 0.0), q.curve_to(0.1 * tp, -0.12 * tp, 0.2 * tp, -0.14 * tp, 0.22 * tp, -0.06 * tp), q.line_to(0.2 * tp, 0.04 * tp), q.close_path()), cu, (0.06 * tp, -0.14 * tp, 0.22 * tp, 0.04 * tp), lw=lw, brillo=False)
        c.restore()
    F.save()
    for q in F.both(): q.rectangle(-2000, -2000, W + 4000, sy + 0.03 * tp + 2000); q.clip()      # del asiento para arriba (las piernas las tapa el lomo)
    if callable(jinete): jinete(F, sx, pie, tp)
    else: persona(F, jinete, sx, pie, tp, t=t, lt=lt, gesto=gesto, cara=cara_jinete or kw.pop("cara", "feliz"), **kw)
    F.restore()
    c.save(); c.translate(sx, sy); c.scale(d, 1)
    mov = 0.04 * camina * math.sin(t * 10 + 0.6)
    pierna = lambda q: (q.move_to(-0.02 * tp, 0.0), q.curve_to(-0.1 * tp, 0.1 * tp, -0.08 * tp, 0.2 * tp, (-0.1 + mov) * tp, 0.3 * tp))
    if silla:                                                               # correa y estribo
        c.move_to(0.0, 0.04 * tp); c.line_to((-0.08 + mov) * tp, 0.3 * tp); c.set_source_rgba(*_mezcla(cu, (0, 0, 0), 0.4), 1); c.set_line_width(lw * 1.2); c.stroke()
    _cr_pincel(c, pierna, 0.1 * tp, pant, *_ob_tonos(pant), lw)
    _an_rasgo(c, lambda q: rrect(q, (-0.19 + mov) * tp, 0.27 * tp, 0.17 * tp, 0.08 * tp, 0.035 * tp), hx("3A2A2A")[:3], ((-0.19 + mov) * tp, 0.27 * tp, (-0.02 + mov) * tp, 0.35 * tp), lw * 0.8)   # zapato
    if silla:
        c.arc((-0.08 + mov) * tp, 0.33 * tp, 0.05 * tp, 0.2, 2.9); c.set_source_rgba(0.75, 0.75, 0.8, 1); c.set_line_width(lw * 1.3); c.stroke()
        _pieza(c, lambda q: (q.move_to(-0.18 * tp, -0.01 * tp), q.curve_to(-0.2 * tp, -0.1 * tp, -0.14 * tp, -0.12 * tp, -0.12 * tp, -0.04 * tp), q.line_to(0.12 * tp, 0.0),
                             q.curve_to(0.14 * tp, 0.06 * tp, 0.1 * tp, 0.1 * tp, 0.0, 0.1 * tp), q.curve_to(-0.1 * tp, 0.1 * tp, -0.16 * tp, 0.06 * tp, -0.18 * tp, -0.01 * tp), q.close_path()), cu2, (-0.2 * tp, -0.12 * tp, 0.14 * tp, 0.1 * tp), lw=lw, brillo=False)
    c.restore()
    if riendas and montura == "caballo" and gesto in ("quieto", "maneja"):  # riendas de las manos a la boca del caballo
        bx = x - d * 0.46 * tam * k; by = y - 0.69 * tam * k - bob
        hx_, hy_ = sx - d * 0.1 * tp, sy - 0.1 * tp - (bob2 - bob)
        c.move_to(hx_, hy_); c.curve_to(lerp(hx_, bx, 0.4), max(hy_, by) + 0.06 * tp, lerp(hx_, bx, 0.7), by + 0.05 * tp, bx, by)
        c.set_source_rgba(*_mezcla(cu, (0, 0, 0), 0.3), a); c.set_line_width(lw * 0.9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
globals()["monta"] = _con_pop(monta)

# 3) HOJA DE CUADERNO con DIBUJO A LÁPIZ (para "iba a ser otra cosa", "nació en un cuaderno", bocetos y primeras ideas):
#    cuaderno(F, x, y_centro, tam=760, t=t, k=..., dibujo=lambda F: animal(F, 540, 1100, "caballo", 500, t=t), p=0→1, color=0→1)
#    · hoja de cuaderno de espiral, con renglones azules, margen rojo, esquina doblada, sombra y un poco girada (rot=-0.05)
#    · lo que dibuje `dibujo` (cualquier función del motor, en coordenadas de la pantalla) sale como BOCETO A LÁPIZ: contornos de grafito,
#      sombreado con rayitas y textura de papel. p = cuánto lleva dibujado (0→1: se va dibujando de arriba-izquierda a abajo-derecha con
#      un lápiz que se mueve en la punta); color = 0 → solo lápiz, 1 → el dibujo a color (para "el dibujo cobra vida").
#    · cinta=True: dos tiras de cinta como si estuviera pegada en la pared. lapiz=False quita el lápiz.
_GRANO = [None]
def _grano():
    if _GRANO[0] is None: _GRANO[0] = np.random.default_rng(23).random((H, W)).astype(np.float32)
    return _GRANO[0]
def _boceto_img(d, p, color, caja, col_lapiz=(58, 60, 78)):
    """d = BGRA premultiplicado del dibujo → BGRA premultiplicado del boceto (y la mezcla hacia el color)"""
    al = d[:, :, 3].astype(np.float32) / 255
    rgb = d[:, :, :3].astype(np.float32) + (1 - al[:, :, None]) * 255               # sobre papel blanco
    G = rgb[:, :, 0] * 0.11 + rgb[:, :, 1] * 0.59 + rgb[:, :, 2] * 0.30
    gx = np.abs(np.roll(G, 1, 1) - np.roll(G, -1, 1)); gy = np.abs(np.roll(G, 1, 0) - np.roll(G, -1, 0))
    borde = np.clip((gx + gy - 28) / 90, 0, 1)
    tono = np.clip((235 - G) / 200, 0, 1)
    yy, xx = np.mgrid[0:H, 0:W]
    r1 = ((xx + yy) % 9 < 2).astype(np.float32); r2 = ((xx - yy) % 9 < 2).astype(np.float32)   # rayitas de sombreado (una o dos direcciones)
    rayas = r1 * (tono > 0.3) + r2 * (tono > 0.62)
    D = np.maximum.reduce([borde * 0.95, np.clip(rayas, 0, 1) * tono * 0.75, tono * 0.12, (G < 75) * 0.9])
    D = D * (0.72 + 0.28 * _grano()) * (al > 0.02)
    x0, y0, x1, y1 = caja                                                             # avance del lápiz: en diagonal por la caja del dibujo
    v = ((xx - x0) / max(1, x1 - x0) * 0.45 + (yy - y0) / max(1, y1 - y0) * 0.55)
    vis = np.clip((p * 1.12 - v) / 0.12, 0, 1); D = D * vis
    out = np.zeros_like(d, dtype=np.float32)
    for i, cc in enumerate((col_lapiz[2], col_lapiz[1], col_lapiz[0])): out[:, :, i] = cc * D
    out[:, :, 3] = D * 255
    if color > 0.001:
        e = eio(color); out = out * (1 - e) + d.astype(np.float32) * e
    return np.clip(out, 0, 255).astype(np.uint8)

def lapiz(F, x, y, tam=260, ang=-0.7, t=0.0, a=1.0, col="oro"):
    """lápiz genérico (amarillo, goma rosa, punta de grafito); (x, y) = la punta"""
    c = F.c; s = tam; b = _ob_col(col)
    c.save(); c.translate(x, y); c.rotate(ang); c.push_group()
    _pieza(c, lambda q: (q.move_to(0, 0), q.line_to(0.16 * s, -0.045 * s), q.line_to(0.16 * s, 0.045 * s), q.close_path()), hx("F2D2A0")[:3], (0, -0.045 * s, 0.16 * s, 0.045 * s), lw=2.5, brillo=False)
    c.move_to(0, 0); c.line_to(0.05 * s, -0.014 * s); c.line_to(0.05 * s, 0.014 * s); c.close_path(); c.set_source_rgba(0.2, 0.2, 0.25, 1); c.fill()
    _pieza(c, lambda q: q.rectangle(0.16 * s, -0.05 * s, 0.68 * s, 0.1 * s), b, (0.16 * s, -0.05 * s, 0.84 * s, 0.05 * s), lw=2.5, brillo=False)
    c.rectangle(0.16 * s, -0.012 * s, 0.68 * s, 0.024 * s); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
    _pieza(c, lambda q: q.rectangle(0.84 * s, -0.052 * s, 0.06 * s, 0.104 * s), hx("C0C6D4")[:3], (0.84 * s, -0.052 * s, 0.9 * s, 0.052 * s), lw=2.5, brillo=False)
    _pieza(c, lambda q: rrect(q, 0.9 * s, -0.05 * s, 0.1 * s, 0.1 * s, 0.025 * s), hx("F59AB0")[:3], (0.9 * s, -0.05 * s, s, 0.05 * s), lw=2.5, brillo=False)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def cuaderno(F, x, y, tam=760, t=0.0, k=1.0, a=1.0, dibujo=None, p=1.0, color=0.0, rot=-0.05, lapiz_=True, cinta=False, renglones=True):
    if k <= 0.01 or a <= 0.01: return
    w, h = tam, tam * 1.25; c = F.c
    sx_, sy_, r_ = _entrada(k)
    c.save(); c.translate(x, y); c.rotate(rot + r_); c.scale(sx_, sy_)
    m_hoja = c.get_matrix()
    c.save(); c.translate(18, 26); rrect(c, -w / 2, -h / 2, w, h, 10); c.set_source_rgba(0.02, 0, 0.06, 0.35 * a); c.fill(); c.restore()   # sombra
    hoja = lambda q: (q.move_to(-w / 2 + 10, -h / 2), q.line_to(w / 2 - 10, -h / 2), q.arc(w / 2 - 10, -h / 2 + 10, 10, -math.pi / 2, 0), q.line_to(w / 2, h / 2 - 70),
                      q.line_to(w / 2 - 70, h / 2), q.line_to(-w / 2 + 10, h / 2), q.arc(-w / 2 + 10, h / 2 - 10, 10, math.pi / 2, math.pi), q.line_to(-w / 2, -h / 2 + 10),
                      q.arc(-w / 2 + 10, -h / 2 + 10, 10, math.pi, 1.5 * math.pi), q.close_path())
    c.new_path(); hoja(c); c.set_source(lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, (1, 0.995, 0.97, a)), (1, (0.93, 0.92, 0.88, a))])); c.fill_preserve()
    c.set_source_rgba(0.55, 0.52, 0.5, a); c.set_line_width(3); c.stroke()
    c.save(); c.new_path(); hoja(c); c.clip()
    if renglones:
        for i in range(1, int(h / (0.055 * tam))):
            yy = -h / 2 + 0.07 * tam + i * 0.055 * tam; c.move_to(-w / 2, yy); c.line_to(w / 2, yy); c.set_source_rgba(0.45, 0.65, 0.95, 0.55 * a); c.set_line_width(2.2); c.stroke()
        c.move_to(-w / 2 + 0.14 * tam, -h / 2); c.line_to(-w / 2 + 0.14 * tam, h / 2); c.set_source_rgba(0.95, 0.4, 0.45, 0.75 * a); c.set_line_width(3); c.stroke()
    c.restore()
    c.move_to(w / 2, h / 2 - 70); c.line_to(w / 2 - 62, h / 2 - 62); c.line_to(w / 2 - 70, h / 2); c.close_path(); c.set_source_rgba(0.86, 0.84, 0.8, a); c.fill_preserve(); c.set_source_rgba(0.55, 0.52, 0.5, a); c.set_line_width(2.5); c.stroke()   # esquina doblada
    n = int(w / 46)
    for i in range(n):                                                                    # espiral de alambre
        xx = -w / 2 + (i + 0.5) * w / n
        c.arc(xx, -h / 2 + 24, 9, 0, 6.3); c.set_source_rgba(0.25, 0.22, 0.3, a); c.fill()
        c.move_to(xx - 6, -h / 2 + 26); c.curve_to(xx - 10, -h / 2 - 12, xx + 10, -h / 2 - 22, xx + 7, -h / 2 + 18); c.set_source_rgba(0.55, 0.58, 0.66, a); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.move_to(xx - 5, -h / 2 + 20); c.curve_to(xx - 7, -h / 2 - 8, xx + 3, -h / 2 - 16, xx + 4, -h / 2 + 10); c.set_source_rgba(0.9, 0.92, 0.98, 0.7 * a); c.set_line_width(2); c.stroke()
    if cinta:
        for sd in (-1, 1):
            c.save(); c.translate(sd * w * 0.36, -h / 2 + 4); c.rotate(sd * 0.5); rrect(c, -70, -22, 140, 44, 3); c.set_source_rgba(1, 0.95, 0.75, 0.62 * a); c.fill(); c.restore()
    c.restore()
    if dibujo is not None and p > 0.001:
        F2 = Fr(); m = c.get_matrix()
        for q in F2.both(): q.set_matrix(c.get_matrix()); q.translate(x, y); q.rotate(rot); q.translate(-x, -y)
        s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
        try: dibujo(F2)
        finally: _SIN_SOMBRA[0] = s0
        F2.surf.flush(); d = np.ndarray((H, W, 4), np.uint8, F2.surf.get_data())
        ys, xs = np.nonzero(d[::8, ::8, 3] > 20)
        caja = (xs.min() * 8, ys.min() * 8, xs.max() * 8 + 8, ys.max() * 8 + 8) if len(xs) else (0, 0, W, H)
        out = _boceto_img(d, min(1.0, p), color, caja)
        sb = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(out)), cairo.FORMAT_ARGB32, W, H)
        c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_surface(sb, 0, 0); c.paint_with_alpha(a * min(1, k)); c.restore()
        if color > 0.3:                                                               # al cobrar color, el dibujo también brilla (resplandor neón)
            F.g.save(); F.g.identity_matrix(); F.g.set_source_surface(sb, 0, 0); F.g.paint_with_alpha(0.25 * (color - 0.3)); F.g.restore()
        if lapiz_ and p < 1.0 and color < 0.05:                                       # el lápiz en la punta de lo que se está dibujando
            x0, y0, x1, y1 = caja; u = min(1.0, p * 1.12)
            px = lerp(x0, x1, min(1, u * 1.1)) + 0.25 * (x1 - x0) * math.sin(t * 9); py = lerp(y0, y1, u) + 0.12 * (y1 - y0) * math.sin(t * 6.3 + 1)
            lapiz(F, px, py, 300, ang=-0.75 + 0.08 * math.sin(t * 9), t=t, a=a)
globals()["cuaderno"] = _con_pop(cuaderno)

# 4) HUMO y SOMBRA DE OTRA FORMA
#    humo(F, x, y, t, fuerza=1.0, col="gris", ancho=1.0, calor=0.0)   bocanadas de humo con volumen que suben, crecen y se deshacen
#       desde (x, y) (máquina que se calienta, consola que no aguanta, motor, chimenea). calor 0→1 = resplandor rojo y ondas de calor.
#    sombra_de(F, dibujo, x, y_suelo, a=0.7, largo=0.45, sesgo=-0.6)   la SOMBRA EN EL PISO de lo que dibuje `dibujo` (cualquier función):
#       úsala con otra figura para "la sombra tiene otra forma" (adivina quién es), o para asentar algo que flota.
#    Sonidos nuevos para sfx(): ("galope", t, vol) cascos de caballo (1.2 s) y ("vapor", t, vol) siseo de vapor (1 s).
def humo(F, x, y, t, fuerza=1.0, col="gris", ancho=1.0, calor=0.0, a=1.0, n=7):
    if fuerza <= 0.01 or a <= 0.01: return
    c = F.c; b = hx("D9DCE6")[:3] if col == "gris" else (hx("3A3644")[:3] if col == "negro" else _ob_col(col)); luz, osc, linea = _ob_tonos(b)
    if calor > 0.01:
        for q, al in ((c, 0.3), (F.g, 0.5)): q.set_source(rgrad(x, y, 5, 160 * ancho, [(0, (1, 0.35, 0.15, al * calor * a)), (1, (1, 0.3, 0.1, 0))])); q.arc(x, y, 160 * ancho, 0, 6.3); q.fill()
        for i in range(3):                                                                # ondas de calor
            yy = y - 40 - i * 46 - (t * 90) % 46; c.move_to(x - 60 * ancho, yy)
            for j in range(13): c.line_to(x - 60 * ancho + j * 10 * ancho, yy + 7 * math.sin(j * 1.3 + t * 9 + i))
            c.set_source_rgba(1, 0.6, 0.4, 0.45 * calor * a); c.set_line_width(4); c.stroke()
    per = 1.6
    for i in range(n):
        u = ((t / per) + i / n) % 1.0                                                       # vida de cada bocanada 0→1
        if u * per < 0.02: continue
        r = (34 + 120 * u) * ancho * (0.6 + 0.4 * fuerza); yy = y - (40 + 460 * u) * (0.5 + 0.5 * fuerza)
        xx = x + (40 * math.sin(i * 2.3 + t * 1.1) * u + 60 * u * u * math.sin(i * 1.7)) * ancho
        al = a * min(1, u * 6) * (1 - u) ** 1.3 * min(1, fuerza)
        c.save(); c.translate(xx, yy); c.push_group()
        bolas = [(0, 0, 1.0), (-0.55, 0.15, 0.62), (0.55, 0.12, 0.66), (0.1, -0.45, 0.6)]
        for bx, by, br in bolas: c.arc(bx * r, by * r, br * r + 4, 0, 6.3); c.set_source_rgba(*linea, 0.5); c.fill()
        for bx, by, br in bolas:
            c.arc(bx * r, by * r, br * r, 0, 6.3); c.set_source(rgrad(bx * r - br * r * 0.35, by * r - br * r * 0.4, br * r * 0.1, br * r * 1.1, [(0, (*_mezcla(luz, (1, 1, 1), 0.4), 1)), (0.6, (*b, 1)), (1, (*osc, 1))])); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()

def sombra_de(F, dibujo, x, y, a=0.7, largo=0.45, sesgo=-0.6, col=(0.03, 0.0, 0.08)):
    if a <= 0.01: return
    F2 = Fr()
    for q in F2.both(): q.set_matrix(F.c.get_matrix())
    s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
    try: dibujo(F2)
    finally: _SIN_SOMBRA[0] = s0
    F2.surf.flush(); d = np.ndarray((H, W, 4), np.uint8, F2.surf.get_data())
    m = np.zeros_like(d); al = (d[:, :, 3].astype(np.float32) * a)
    for i, v in enumerate((col[2], col[1], col[0])): m[:, :, i] = (v * al).astype(np.uint8)
    m[:, :, 3] = al.astype(np.uint8)
    sb = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(m)), cairo.FORMAT_ARGB32, W, H)
    c = F.c; c.save(); c.identity_matrix(); dx, dy = c.user_to_device(x, y) if False else F.c.get_matrix().transform_point(x, y)
    c.translate(dx, dy); c.transform(cairo.Matrix(1, 0, sesgo * largo, -largo, 0, 0)); c.translate(-dx, -dy)
    pat = cairo.SurfacePattern(sb); c.set_source(pat); c.paint(); c.restore()

def _galope():
    L = int(1.2 * SR); out = np.zeros(L); tt = np.arange(int(0.07 * SR)) / SR
    for j, st in enumerate((0.0, 0.09, 0.17, 0.4, 0.49, 0.57, 0.8, 0.89, 0.97)):
        f0 = (520, 430, 610)[j % 3]; k_ = np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * 60) + 0.5 * _rng.standard_normal(len(tt)) * np.exp(-tt * 90)
        i0 = int(st * SR); out[i0:i0 + len(tt)] += k_ * (0.9 if j % 3 == 0 else 0.7)
    return out * 0.8
def _vapor():
    L = int(1.0 * SR); tt = np.arange(L) / SR; n = _rng.standard_normal(L)
    hp = n - np.concatenate([[0], n[:-1]]) * 0.97                                             # ruido agudo (siseo)
    return hp * 0.35 * np.minimum(1, tt / 0.05) * np.exp(-np.maximum(0, tt - 0.6) * 8)
SFX.update(galope=_galope, vapor=_vapor)

# ---------- 24 dic 2026 (director de arte): 3 personas nuevas, cohete, excavadora y sonido de despegue ----------
# Para los temas que vienen (temas.md): Apolo 11 / chips → "astronauta" y cohete(); romanos → "romano"; Napoleón → "general";
# Atari enterró sus juegos en el desierto → excavadora(). Todo genérico: traje sin agencia ni bandera de ningún país, legionario
# de libro de historia, oficial de 1800 sin insignias reales, máquina sin marca.
#    persona(F, "astronauta" | "romano" | "general", x, y, tam, ...)  (mismos gestos de siempre; en RETRO salen como sprite)
#    cohete(F, x, y_suelo, tam=700, col="rojo", t=t, k=1, despega=0→1, fuego=None)   despega 0 = en la plataforma; 0→1 sube
#       acelerando, con fuego que parpadea, resplandor, humo en la base y temblor. fuego=0..1 para prender el motor sin subir.
#    excavadora(F, x, y_suelo, tam=700, col="FFB82E", t=t, k=1, vel=1, pala=0→1, quien=None, voltea=False)   oruga que
#       rueda, cabina con quien maneja (quien=lambda f, x, y, tam: persona(f, "civil", x, y, tam, gesto="maneja", t=t)), humo del
#       escape, pala que sube (pala=1) y tierra que salta enfrente al avanzar.
#    sfx: ("despegue", t, vol) rugido grave de motor de cohete (2.4 s); ("motor_diesel", t, vol) motor de máquina (1.5 s).
OFICIOS.update(astronauta=dict(ropa=hx("EEF1F7"), ropa2=hx("DCE1EB"), som="casco_espacial", prop="bandera", piel="media", pelo="negro"),
               romano=dict(ropa=hx("C3CAD6"), ropa2=hx("B8322E"), som="casco_romano", prop="escudo_romano", piel="morena", pelo="negro"),
               general=dict(ropa=hx("2E3F7A"), ropa2=hx("F2EEE4"), som="bicornio", prop="catalejo", piel="clara", pelo="cafe"))
_ROPA_NUEVA = {"policia", "ladron", "ladrona", "turista", "astronauta", "romano", "general"}
_ZAPATO = {"astronauta": hx("BFC6D4"), "romano": hx("8A5A3A"), "general": hx("1E1A24")}
_GUANTE = {"astronauta": hx("DCE1EB"), "general": hx("F6F6F2")}
_ropa_nueva0 = _ropa_nueva
def _ropa_nueva(c, oficio, ropa, ropa2):
    lu, os_, li = _ob_tonos(ropa)
    if oficio == "astronauta":                                 # traje con costuras, caja de control y mangueras
        for yy in (-40, -27): c.move_to(-22, yy); c.curve_to(-8, yy + 2.5, 8, yy + 2.5, 22, yy); c.set_source_rgba(*li, 0.35); c.set_line_width(1.1); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for sd, col in ((-1, "4F8BFF"), (1, "FF5D73")):
            c.move_to(sd * 6, -38); c.curve_to(sd * 14, -34, sd * 20, -42, sd * 19, -52); c.set_source_rgba(*_ob_tonos(hx(col)[:3])[2], 1); c.set_line_width(4.4); c.stroke()
            c.move_to(sd * 6, -38); c.curve_to(sd * 14, -34, sd * 20, -42, sd * 19, -52); c.set_source_rgba(*hx(col)[:3], 1); c.set_line_width(2.6); c.stroke()
        _pieza(c, _pe_traza_rr(-10, -46, 20, 13, 2.5), hx("8E97AE")[:3], (-10, -46, 10, -33), lw=1.0, brillo=False)
        for i, col in enumerate(("FF4D5E", "FFC23A", "3BE38A")): c.arc(-5.5 + i * 5.5, -39.5, 1.9, 0, 6.3); c.set_source_rgba(*hx(col)[:3], 1); c.fill()
        c.rectangle(-22, -22, 44, 4.5); c.set_source_rgba(*os_, 1); c.fill()
        c.arc(-14, -50, 3.6, 0, 6.3); c.set_source_rgba(*hx("3D5BC4")[:3], 1); c.fill(); _estrella_camino(c, -14, -50, 2.4); c.set_source_rgba(1, 1, 1, 1); c.fill()
    elif oficio == "romano":                                   # armadura de tiras, hombreras, cinturón y faldón de cuero
        for yy in (-49, -43, -37, -31):
            c.move_to(-23, yy); c.curve_to(-8, yy + 3, 8, yy + 3, 23, yy); c.set_source_rgba(*li, 0.9); c.set_line_width(1.6); c.stroke()
            c.move_to(-23, yy + 1.6); c.curve_to(-8, yy + 4.6, 8, yy + 4.6, 23, yy + 1.6); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(0.9); c.stroke()
        for sd in (-1, 1):
            c.move_to(sd * 23, -56); c.curve_to(sd * 14, -57, sd * 10, -53, sd * 9, -48); c.set_source_rgba(*li, 1); c.set_line_width(1.4); c.stroke()
        c.rectangle(-22, -27, 44, 5); c.set_source_rgba(0.42, 0.26, 0.16, 1); c.fill()
        for px in range(-17, 20, 7): c.arc(px, -24.5, 1.3, 0, 6.3); c.set_source_rgba(1, 0.78, 0.3, 1); c.fill()
        for i, px in enumerate(range(-21, 22, 6)):
            rrect(c, px, -22, 5, 9, 1.5); c.set_source_rgba(*((0.55, 0.34, 0.2) if i % 2 else (0.47, 0.28, 0.16)), 1); c.fill()
    elif oficio == "general":                                  # casaca de 1800: pechera blanca, botones dorados, faja y hombreras
        c.rectangle(-8, -55, 16, 30); c.set_source_rgba(*ropa2, 1); c.fill()
        for sd in (-1, 1):
            c.move_to(sd * 8, -55); c.line_to(sd * 8, -25); c.set_source_rgba(*hx("C8A43A")[:3], 1); c.set_line_width(1.4); c.stroke()
            for yy in (-48, -40, -32): c.arc(sd * 12, yy, 1.8, 0, 6.3); c.set_source_rgba(*hx("FFD45A")[:3], 1); c.fill(); c.arc(sd * 12 - 0.6, yy - 0.6, 0.6, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
            _pieza(c, _pe_elipse(sd * 16, -53, 8, 3.6), hx("FFC23A")[:3], (sd * 16 - 8, -57, sd * 16 + 8, -49), lw=0.9, brillo=False)
            for j in range(5): c.move_to(sd * (10 + j * 3), -50); c.line_to(sd * (10 + j * 3), -45); c.set_source_rgba(*hx("E0A02A")[:3], 1); c.set_line_width(1.2); c.stroke()
        c.rectangle(-22, -25, 44, 6); c.set_source_rgba(*hx("C8323E")[:3], 1); c.fill()
        c.move_to(-22, -22); c.line_to(22, -22); c.set_source_rgba(1, 0.6, 0.6, 0.5); c.set_line_width(1); c.stroke()
    else: _ropa_nueva0(c, oficio, ropa, ropa2)

_pe_sombrero1 = _pe_sombrero
def _pe_sombrero(c, som, lw, t, pelo):
    P = _pieza; hy = -74
    if som == "casco_espacial":                                # casco de burbuja con visera dorada levantada y aro del cuello
        P(c, _pe_traza_rr(-20, hy + 19, 40, 8, 4), hx("AEB6C8")[:3], (-20, hy + 19, 20, hy + 27), lw=lw, brillo=False)
        c.new_path(); c.arc(0, hy - 2, 31, 0, 6.3); c.set_source(rgrad(-10, hy - 14, 4, 34, [(0, (0.85, 0.95, 1, 0.10)), (0.8, (0.6, 0.8, 1, 0.16)), (1, (0.5, 0.7, 1, 0.42))])); c.fill()
        c.save(); c.new_path(); c.arc(0, hy - 2, 31, 0, 6.3); c.clip()
        c.rectangle(-34, hy - 40, 68, 22); c.set_source(lgrad(0, hy - 40, 0, hy - 18, [(0, (1, 0.86, 0.35, 0.95)), (0.6, (0.95, 0.65, 0.2, 0.92)), (1, (0.7, 0.4, 0.1, 0.92))])); c.fill()
        c.move_to(-34, hy - 18); c.line_to(34, hy - 18); c.set_source_rgba(0.45, 0.25, 0.05, 1); c.set_line_width(1.4); c.stroke()
        c.restore()
        c.new_path(); c.arc(0, hy - 2, 31, 0, 6.3); c.set_source_rgba(0.25, 0.3, 0.45, 1); c.set_line_width(3.6); c.stroke()
        c.new_path(); c.arc(0, hy - 2, 31, 0, 6.3); c.set_source_rgba(0.95, 0.97, 1, 1); c.set_line_width(2.0); c.stroke()
        c.new_path(); c.arc(0, hy - 2, 25, math.pi * 1.08, math.pi * 1.42); c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(3.2); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.new_path(); c.arc(-19, hy + 8, 2.2, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
        P(c, _pe_traza_rr(27, hy - 6, 7, 9, 2), hx("8E97AE")[:3], (27, hy - 6, 34, hy + 3), lw=lw * 0.7, brillo=False)
        c.arc(30.5, hy - 1.5, 2.2, 0, 6.3); c.set_source_rgba(1, 1, 0.8, 0.6 + 0.4 * (math.sin(t * 5) > 0)); c.fill()
    elif som == "casco_romano":                                # casco de hierro, guardanucas, carrilleras y cresta roja de cerdas
        sw = math.sin(t * 2.2) * 1.2
        def cr(q): q.move_to(-20, hy - 27); q.curve_to(-20 + sw, hy - 50, 20 + sw, hy - 50, 20, hy - 27); q.close_path()
        P(c, cr, hx("D9333F")[:3], (-20, hy - 50, 20, hy - 27), lw=lw, brillo=False)
        for i in range(9):
            u = -16 + i * 4; c.move_to(u * 0.9, hy - 28); c.line_to(u * 1.05 + sw, hy - 44 + abs(u) * 0.35); c.set_source_rgba(0.55, 0.08, 0.12, 0.8); c.set_line_width(1.1); c.stroke()
        P(c, _pe_traza_rr(-3, hy - 32, 6, 6, 1.5), hx("C8A43A")[:3], (-3, hy - 32, 3, hy - 26), lw=lw * 0.6, brillo=False)
        P(c, lambda q: (q.move_to(-24, hy - 4), q.curve_to(-24, hy - 36, 24, hy - 36, 24, hy - 4), q.close_path()), hx("BFC7D4")[:3], (-24, hy - 32, 24, hy - 4), lw=lw)
        P(c, _pe_traza_rr(-27, hy - 8, 54, 5, 2.4), hx("9AA3B5")[:3], (-27, hy - 8, 27, hy - 3), lw=lw * 0.8, brillo=False)
        for sd in (-1, 1):
            P(c, lambda q, sd=sd: (q.move_to(sd * 18, hy - 5), q.line_to(sd * 24, hy - 5), q.line_to(sd * 23, hy + 14), q.curve_to(sd * 21, hy + 18, sd * 17, hy + 17, sd * 16, hy + 12), q.close_path()), hx("AEB7C6")[:3], (min(sd * 16, sd * 24), hy - 5, max(sd * 16, sd * 24), hy + 18), lw=lw * 0.8, brillo=False)
            c.arc(sd * 20.5, hy + 2, 1.2, 0, 6.3); c.set_source_rgba(1, 0.8, 0.35, 1); c.fill()
    elif som == "bicornio":                                    # sombrero de dos picos, de lado, con orilla dorada y escarapela
        def bi(q): q.move_to(-40, hy - 10); q.curve_to(-24, hy - 22, -14, hy - 46, 0, hy - 46); q.curve_to(14, hy - 46, 24, hy - 22, 40, hy - 10); q.curve_to(22, hy - 14, -22, hy - 14, -40, hy - 10); q.close_path()
        P(c, bi, hx("23202E")[:3], (-40, hy - 46, 40, hy - 10), lw=lw)
        c.move_to(-38, hy - 11); c.curve_to(-24, hy - 22, -14, hy - 44, 0, hy - 44); c.curve_to(14, hy - 44, 24, hy - 22, 38, hy - 11); c.set_source_rgba(*hx("E8B93A")[:3], 1); c.set_line_width(2.2); c.stroke()
        for r_, col in ((6.5, "C8323E"), (4.2, "F4F2EC"), (2.0, "2E3F7A")): c.arc(-12, hy - 22, r_, 0, 6.3); c.set_source_rgba(*hx(col)[:3], 1); c.fill()
        c.move_to(-12, hy - 16); c.line_to(-12, hy - 34); c.set_source_rgba(*hx("E8B93A")[:3], 1); c.set_line_width(1.4); c.stroke()
    else: _pe_sombrero1(c, som, lw, t, pelo)

_pe_prop1 = _pe_prop
def _pe_prop(c, prop, x, y, lw, t, arriba=False):
    P = _pieza
    if prop == "bandera":                                      # asta con bandera genérica que ondea (sin país)
        c.save(); c.translate(x, y)
        P(c, _pe_traza_rr(-1.6, -62, 3.2, 68, 1.6), hx("C9CDD9")[:3], (-2, -62, 2, 6), lw=lw * 0.7, brillo=False)
        def fl(q):
            q.move_to(1.5, -60)
            for i in range(9): u = i / 8; q.line_to(1.5 + 30 * u, -60 + 2.4 * math.sin(u * 5 - t * 6) * u)
            for i in range(8, -1, -1): u = i / 8; q.line_to(1.5 + 30 * u, -40 + 2.4 * math.sin(u * 5 - t * 6 + 0.4) * u)
            q.close_path()
        P(c, fl, hx("12B5A6")[:3], (1, -62, 32, -38), lw=lw * 0.8, brillo=False)
        c.arc(16, -50, 4.5, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
        c.restore()
    elif prop == "escudo_romano":                              # escudo rectangular curvo con orilla dorada y centro de metal
        c.save(); c.translate(x - 4, y - 6)
        P(c, _pe_traza_rr(-15, -24, 30, 46, 5), hx("C22E34")[:3], (-15, -24, 15, 22), lw=lw)
        rrect(c, -12, -21, 24, 40, 3.5); c.set_source_rgba(1, 0.78, 0.3, 1); c.set_line_width(1.6); c.stroke()
        for yy in (-12, 10): c.move_to(-11, yy); c.line_to(11, yy); c.set_source_rgba(1, 0.78, 0.3, 0.9); c.set_line_width(1.2); c.stroke()
        P(c, _pe_elipse(0, -1, 6, 6), hx("D9DEE8")[:3], (-6, -7, 6, 5), lw=lw * 0.7, brillo=True)
        c.move_to(-13, -18); c.curve_to(-14, 0, -14, 10, -12, 18); c.set_source_rgba(1, 0.6, 0.6, 0.35); c.set_line_width(2); c.stroke()
        c.restore()
    elif prop == "catalejo":                                   # catalejo de latón
        c.save(); c.translate(x, y); c.rotate(-0.5 if not arriba else -1.2)
        for x0, x1, r_, col in ((-4, 12, 3.2, "B9802E"), (10, 24, 4.0, "D9A23A"), (22, 34, 5.0, "E8B94A")):
            P(c, _pe_traza_rr(x0, -r_, x1 - x0, 2 * r_, 1.5), hx(col)[:3], (x0, -r_, x1, r_), lw=lw * 0.7, brillo=False)
        c.arc(34, 0, 3.6, 0, 6.3); c.set_source_rgba(0.6, 0.85, 1, 1); c.fill(); c.restore()
    else: _pe_prop1(c, prop, x, y, lw, t, arriba)

def cohete(F, x, y, tam=700, col="rojo", t=0.0, k=1.0, a=1.0, despega=0.0, fuego=None, voltea=False):
    if k <= 0.01 or a <= 0.01: return
    u = max(0.0, min(1.0, despega)); fu = (min(1.0, 0.35 + u * 3) if u > 0 else 0.0) if fuego is None else max(0.0, min(1.0, fuego))
    s = tam / 200.0; c = F.c; b = _ob_col(col); luz, osc, li = _ob_tonos(b)
    sube = 1700 * u ** 2.2; tiembla = (3.5 * math.sin(t * 61) + 2 * math.sin(t * 37)) * fu * s * 0.6
    if fu > 0.01 and sube < 400:                               # humo de la base: nubes que se abren a los lados
        for i in range(10):
            q = ((t * 0.7) + i / 10) % 1; sd = -1 if i % 2 else 1; r_ = (18 + 42 * q) * s * (0.6 + 0.4 * fu)
            xx = x + sd * (20 + 120 * q) * s; yy = y - 8 * s - 25 * q * s
            c.arc(xx, yy, r_, 0, 6.3); c.set_source(rgrad(xx - r_ * 0.3, yy - r_ * 0.3, r_ * 0.1, r_, [(0, (1, 1, 1, 0.9 * fu * (1 - q) * a)), (1, (0.72, 0.74, 0.82, 0.75 * fu * (1 - q) * a))])); c.fill()
    _ob_sombra(c, x, y, 60 * s * k, 10 * s * k, a * max(0, 1 - sube / 500))
    sx, sy, ro = _entrada(k); F.save(); [(q.translate(x + tiembla, y - sube), q.rotate(ro), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.8, br=True: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br)
    if fu > 0.01:                                              # fuego: resplandor, llama exterior naranja y centro blanco
        lf = (55 + 60 * fu) * (1 + 0.12 * math.sin(t * 43) + 0.06 * math.sin(t * 71))
        F.g.set_source(rgrad(0, 40, 4, 64, [(0, (1, 0.7, 0.3, 0.42 * fu * a)), (1, (1, 0.4, 0.1, 0))])); F.g.arc(0, 40, 64, 0, 6.3); F.g.fill()
        for w_, l_, cols in ((24, 1.0, ((1, 0.45, 0.1), (1, 0.25, 0.1))), (15, 0.72, ((1, 0.85, 0.3), (1, 0.6, 0.15))), (7, 0.42, ((1, 1, 0.95), (1, 0.95, 0.6)))):
            c.move_to(-w_, 2); c.curve_to(-w_ * 1.1, 2 + lf * l_ * 0.4, -w_ * 0.3, 2 + lf * l_ * 0.8, 0, 2 + lf * l_)
            c.curve_to(w_ * 0.3, 2 + lf * l_ * 0.8, w_ * 1.1, 2 + lf * l_ * 0.4, w_, 2); c.close_path()
            c.set_source(lgrad(0, 2, 0, 2 + lf * l_, [(0, (*cols[0], a)), (1, (*cols[1], 0.0))])); c.fill()
    P(lambda q: (q.move_to(-16, -22), q.line_to(16, -22), q.line_to(22, 2), q.line_to(-22, 2), q.close_path()), "4A4E6A", (-22, -22, 22, 2), br=False)
    for sd in (-1, 1):                                         # aletas
        P(lambda q, sd=sd: (q.move_to(sd * 22, -80), q.curve_to(sd * 44, -60, sd * 50, -30, sd * 50, -4), q.line_to(sd * 22, -24), q.close_path()), b, (min(sd * 22, sd * 50), -80, max(sd * 22, sd * 50), -4))
    cu = lambda q: (q.move_to(-25, -24), q.line_to(-25, -150), q.curve_to(-25, -166, -16, -172, 0, -174), q.curve_to(16, -172, 25, -166, 25, -150), q.line_to(25, -24), q.close_path())
    P(cu, "F4F6FB", (-25, -174, 25, -24), 2.0)
    _recorte(c, cu, lambda q: (q.rectangle(-30, -66, 60, 12), q.set_source_rgba(*b, 1), q.fill(), q.rectangle(10, -174, 20, 150), q.set_source_rgba(*osc, 0.18), q.fill()))
    P(lambda q: (q.move_to(-24, -152), q.curve_to(-22, -178, -8, -196, 0, -206), q.curve_to(8, -196, 22, -178, 24, -152), q.curve_to(10, -148, -10, -148, -24, -152), q.close_path()), b, (-24, -206, 24, -148))
    c.arc(0, -116, 15, 0, 6.3); c.set_source_rgba(*li, 1); c.fill()
    c.arc(0, -116, 12.5, 0, 6.3); c.set_source_rgba(0.75, 0.78, 0.88, 1); c.fill()
    c.arc(0, -116, 9.5, 0, 6.3); c.set_source(rgrad(-3, -119, 1, 10, [(0, (0.75, 0.95, 1, 1)), (1, (0.15, 0.4, 0.8, 1))])); c.fill()
    c.arc(-3.5, -119.5, 2.8, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    for yy in (-90, -40): c.move_to(-25, yy); c.line_to(25, yy); c.set_source_rgba(*_ob_tonos(hx("F4F6FB")[:3])[2], 0.5); c.set_line_width(1.2); c.stroke()
    _recorte(c, cu, lambda q: _ob_brillo_pasa(q, (-25, -174, 25, -24), t))
    F.restore()
globals()["cohete"] = _con_pop(cohete)

def excavadora(F, x, y, tam=700, col="FFB82E", t=0.0, k=1.0, a=1.0, vel=1.0, pala=0.0, voltea=False, quien=None, humo_=True):
    if k <= 0.01 or a <= 0.01: return
    s = tam / 200.0; c = F.c; b = hx(col)[:3] if isinstance(col, str) and col not in OBJETO_COLORES else _ob_col(col); luz, osc, li = _ob_tonos(b); v = max(-1.0, min(1.0, vel))
    _ob_sombra(c, x, y, 95 * s * k, 11 * s * k, a)
    sx, sy, ro = _entrada(k); F.save(); [(q.translate(x, y), q.rotate(ro), q.scale(s * sx * (-1 if voltea else 1), s * sy)) for q in F.both()]
    P = lambda fn, cc, caja, lw=1.8, br=True: _pieza(c, fn, hx(cc)[:3] if isinstance(cc, str) else cc, caja, lw=lw, brillo=br)
    if abs(v) > 0.05:                                          # tierra que salta enfrente de la pala
        for i in range(12):
            q = ((t * 1.8) + i / 12) % 1; xx = 104 + 30 * q * (0.5 + _ez(3, i)); yy = -6 - 46 * math.sin(math.pi * q) * (0.4 + _ez(4, i))
            c.arc(xx, yy, 3 + 4 * _ez(5, i), 0, 6.3); c.set_source_rgba(0.55, 0.36, 0.2, 0.95 * (1 - q) * abs(v)); c.fill()
    vib = 0.9 * math.sin(t * 34) * (0.4 + 0.6 * abs(v))
    # oruga: banda, ruedas que giran y tacos que avanzan
    oru = _pe_traza_rr(-86, -34, 150, 34, 17)
    P(oru, "2E2A38", (-86, -34, 64, 0), br=False)
    def tacos(q):
        d = (t * v * 42) % 12
        for i in range(-1, 14): q.rectangle(-80 + i * 12 - d, -34, 6, 5); q.rectangle(-80 + i * 12 + d, -5, 6, 5)
        q.set_source_rgba(0.45, 0.43, 0.52, 1); q.fill()
    _recorte(c, oru, tacos)
    for i, px in enumerate((-66, -36, -6, 24, 48)):
        r_ = 12 if i in (0, 4) else 10; ang = t * v * 4.2
        P(_pe_elipse(px, -17, r_, r_), "8E97AE", (px - r_, -17 - r_, px + r_, -17 + r_), br=False)
        for j in range(3): an = ang + j * 2.094; c.move_to(px, -17); c.line_to(px + (r_ - 3) * math.cos(an), -17 + (r_ - 3) * math.sin(an)); c.set_source_rgba(0.3, 0.3, 0.4, 1); c.set_line_width(2); c.stroke()
        c.arc(px, -17, 3, 0, 6.3); c.set_source_rgba(0.3, 0.3, 0.4, 1); c.fill()
    F.save(); [q.translate(0, vib) for q in F.both()]
    # brazos y pala (detrás del cuerpo) que suben con pala=1
    py_ = -26 - 52 * max(0.0, min(1.0, pala))
    for dy, cc in ((0, "4A4E6A"), (-14, "5A5F80")):
        c.move_to(30, -48 + dy); c.line_to(92, py_ + dy * 0.6); c.set_source_rgba(*_ob_tonos(hx(cc)[:3])[2], 1); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.move_to(30, -48 + dy); c.line_to(92, py_ + dy * 0.6); c.set_source_rgba(*hx(cc)[:3], 1); c.set_line_width(7); c.stroke()
    c.move_to(36, -62); c.line_to(80, py_ - 18); c.set_source_rgba(0.85, 0.88, 0.95, 1); c.set_line_width(3.2); c.stroke()
    bl = lambda q: (q.move_to(84, py_ - 46), q.curve_to(104, py_ - 44, 118, py_ - 10, 116, py_ + 26), q.line_to(96, py_ + 26), q.curve_to(98, py_ - 2, 92, py_ - 24, 82, py_ - 30), q.close_path())
    P(bl, _mezcla(b, (0.4, 0.2, 0), 0.25), (82, py_ - 46, 118, py_ + 26))
    for j in range(3): c.move_to(90 + j * 3, py_ - 34 + j * 18); c.curve_to(100 + j * 3, py_ - 30 + j * 18, 104 + j * 2, py_ - 22 + j * 18, 106 + j * 2, py_ - 14 + j * 18); c.set_source_rgba(*osc, 0.5); c.set_line_width(1.4); c.stroke()
    c.move_to(96, py_ + 26); c.line_to(116, py_ + 26); c.set_source_rgba(0.85, 0.88, 0.95, 1); c.set_line_width(3); c.stroke()
    # cuerpo, motor y escape
    P(_pe_traza_rr(-80, -74, 124, 42, 6), b, (-80, -74, 44, -32))
    P(_pe_traza_rr(-2, -88, 50, 20, 5), b, (-2, -88, 48, -68))
    for i in range(4): c.rectangle(6 + i * 9, -84, 5, 12); c.set_source_rgba(*osc, 1); c.fill()
    _recorte(c, _pe_traza_rr(-80, -74, 124, 42, 6), lambda q: [(q.move_to(-80 + i * 22, -32), q.line_to(-70 + i * 22, -42), q.line_to(-60 + i * 22, -32), q.close_path()) for i in range(6)] and (q.set_source_rgba(0.12, 0.1, 0.16, 0.85), q.fill()))
    P(_pe_traza_rr(28, -118, 7, 32, 2), "3A3F5C", (28, -118, 35, -86), br=False)
    if humo_:
        for i in range(5):
            q = ((t * 1.1) + i / 5) % 1; r_ = 5 + 14 * q
            c.arc(31.5 - 18 * q, -122 - 60 * q, r_, 0, 6.3); c.set_source_rgba(0.35, 0.33, 0.4, 0.6 * (1 - q) * (0.5 + 0.5 * abs(v))); c.fill()
    # cabina con quien maneja y vidrio encima
    cab = lambda q: (q.move_to(-74, -74), q.line_to(-74, -138), q.curve_to(-74, -144, -70, -146, -64, -146), q.line_to(-20, -146), q.curve_to(-12, -146, -8, -142, -8, -136), q.line_to(-6, -74), q.close_path())
    P(cab, b, (-74, -146, -6, -74))
    vid = lambda q: (q.move_to(-66, -82), q.line_to(-66, -132), q.curve_to(-66, -136, -64, -138, -60, -138), q.line_to(-20, -138), q.curve_to(-16, -138, -15, -134, -15, -130), q.line_to(-14, -82), q.close_path())
    vid(c); c.set_source_rgba(0.12, 0.16, 0.28, 1); c.fill()
    if quien:
        rs = RETRO.get("sprite", True); RETRO["sprite"] = False; s0 = _SIN_SOMBRA[0]; _SIN_SOMBRA[0] = True
        try: c.save(); vid(c); c.clip(); quien(F, -40, -62, 78); c.restore()
        finally: RETRO["sprite"] = rs; _SIN_SOMBRA[0] = s0
    vid(c); c.set_source(lgrad(-66, -138, -14, -82, [(0, (0.8, 0.95, 1, 0.55)), (0.5, (0.55, 0.8, 1, 0.22)), (1, (0.4, 0.6, 0.95, 0.35))])); c.fill()
    c.move_to(-58, -130); c.line_to(-46, -90); c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(4); c.stroke()
    c.arc(-12, -150, 5, 0, 6.3); c.set_source_rgba(1, 0.55, 0.1, 0.6 + 0.4 * (math.sin(t * 8) > 0)); c.fill()
    F.g.arc(-12, -150, 14, 0, 6.3); F.g.set_source_rgba(1, 0.6, 0.1, 0.5 * (math.sin(t * 8) > 0)); F.g.fill()
    F.restore(); F.restore()
globals()["excavadora"] = _con_pop(excavadora)

def _despegue():
    L = int(2.4 * SR); tt = np.arange(L) / SR; n = _rng.standard_normal(L)
    lp = np.zeros(L); acc = 0.0
    for i in range(L): acc += 0.035 * (n[i] - acc); lp[i] = acc                           # ruido grave (rugido)
    env = np.minimum(1, tt / 0.6) * np.exp(-np.maximum(0, tt - 1.8) * 5)
    return lp * 9.0 * env * (1 + 0.25 * np.sin(2 * np.pi * 7 * tt))
def _motor_diesel():
    L = int(1.5 * SR); tt = np.arange(L) / SR
    f = 38 + 6 * np.sin(2 * np.pi * 0.7 * tt); ph = 2 * np.pi * np.cumsum(f) / SR
    golpe = (np.sin(ph) > 0.6).astype(float) * 0.6 + 0.4 * np.sin(ph * 2)
    return golpe * 0.32 * np.minimum(1, tt / 0.1) * np.exp(-np.maximum(0, tt - 1.2) * 8) + 0.04 * _rng.standard_normal(L)
SFX.update(despegue=_despegue, motor_diesel=_motor_diesel)

# ---------- 25 dic 2026 (director de arte): terror clásico sin sustos baratos, para "Resident Evil: ¿Qué pasa si abres una puerta?" ----------
# 1) puerta(F, x, y_suelo, tam=1100, abre=0→1, t, k, a, col="madera", luz="FFD27A", detras=None, manija=None, lado=1, polvo=True)
#      puerta de madera grande con marco, 4 tableros y manija; abre=0 cerrada (rendija de luz por debajo), abre=1 abierta del todo.
#      Se abre en perspectiva (la orilla libre crece al acercarse), la luz de atrás entra por la rendija y pinta un abanico en el piso
#      con polvo flotando. manija (0→1) gira la manija; si no se da, gira sola al empezar a abrir. lado=-1: bisagras a la derecha.
#      detras = lambda F, x0, y0, w, h, t: ...  dibuja lo que hay del otro lado (recortado al hueco), p. ej. una silueta que se asoma.
#      Devuelve (x0, y0, w, h) del hueco. tam = alto de la puerta (el ancho es 0.58 × tam).
# 2) oscuridad(F, luces=[(x, y, r), ("cono", x, y, ang, largo, abre), ...], fuerza=0.88, t, parpadeo=0.0, col="05040C")
#      oscurece TODA la escena dejando huecos de luz suaves (círculo o cono de linterna); se llama al final de la escena.
#      persona(..., prop="linterna"): linterna en la mano con su haz de luz.
# 3) escenario(F, t, "pasillo")  pasillo de mansión en perspectiva de un punto: puertas a los dos lados que pasan despacio
#      (la cámara avanza), candelabros que titilan, tapiz, alfombra roja y puerta al fondo. También en POLÍGONOS.
# 4) consola_disco(F, x, y, tam=620, t, k, a, abre=1.0, gira=1.0, col="gris", lee=True) consola genérica de disco (sin marca):
#      tapa que se abre, disco tornasol que gira, luz del lector. disco(F, x, y, r=200, t, gira=1.0) el disco solo.
# 5) silueta(F, fn, col="0A0812", borde="FFD27A", a=1.0)  dibuja lo que haga fn(F) como silueta negra con orilla de luz.
#    sfx: ("rechina", t, vol) puerta que rechina (1.6 s) · ("pasos", t, vol) 4 pasos en piso de madera · ("lee_disco", t, vol) zumbido del lector.

def _q_bil(p, u, v):
    """punto (u, v) dentro del cuadrilátero p = (arriba-izq, arriba-der, abajo-der, abajo-izq)"""
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = p
    tx, ty = ax + (bx - ax) * u, ay + (by - ay) * u; bx2, by2 = dx + (cx - dx) * u, dy + (cy - dy) * u
    return (tx + (bx2 - tx) * v, ty + (by2 - ty) * v)
def _q_sub(p, u0, v0, u1, v1): return [_q_bil(p, u0, v0), _q_bil(p, u1, v0), _q_bil(p, u1, v1), _q_bil(p, u0, v1)]
def _q_traza(pts): return lambda q: ([q.line_to(*pp) for pp in pts], q.close_path())
def _q_caja(pts): xs = [pp[0] for pp in pts]; ys = [pp[1] for pp in pts]; return (min(xs), min(ys), max(xs), max(ys))

def puerta(F, x, y, tam=1100, abre=0.0, t=0.0, k=1.0, a=1.0, col="madera", luz="FFD27A", detras=None, manija=None, lado=1, polvo=True, marco=True):
    if k <= 0.01 or a <= 0.01: return (x, y, 0, 0)
    c, g = F.c, F.g; ab = max(0.0, min(1.0, abre)); base = _ob_col(col, "madera"); lu = hx(luz)[:3] if isinstance(luz, str) else tuple(luz[:3])
    sx, sy, ro = _entrada(k)
    h = tam * sy; w = tam * 0.58 * sx; x0, y0 = x - w / 2, y - h; mt = tam * 0.07
    g.save(); g.set_operator(cairo.OPERATOR_CLEAR); g.rectangle(x0 - mt * 1.6, y0 - mt * 2, w + mt * 3.2, h + mt * 2); g.fill(); g.restore()   # la puerta tapa el resplandor de atrás
    c.push_group(); g.push_group()
    # luz del otro lado en el piso: abanico que crece con la rendija, con polvo flotando
    gap = ab ** 0.8; ew = w * math.cos(ab * 1.42)
    if gap > 0.01:
        fa, fb = (x0 + ew, x0 + w) if lado > 0 else (x0, x0 + w - ew)
        largo = tam * (0.55 + 0.6 * gap); abri = tam * (0.25 + 0.55 * gap)
        for q_, al in ((c, 0.30), (g, 0.55)):
            q_.move_to(fa, y); q_.line_to(fb, y); q_.line_to((fa + fb) / 2 + abri, y + largo); q_.line_to((fa + fb) / 2 - abri, y + largo); q_.close_path()
            q_.set_source(lgrad(0, y, 0, y + largo, [(0, (*lu, al * gap ** 0.5 * a)), (1, (*lu, 0))])); q_.fill()
        if polvo:
            for i in range(26):
                u = (_ez(i, 3) + t * (0.02 + 0.03 * _ez(i, 5))) % 1; v = (_ez(i, 7) - t * 0.04 * (0.5 + _ez(i, 9))) % 1
                px = fa + (fb - fa) * 0.5 + (u - 0.5) * (fb - fa + abri * 0.9 * v * 1.5); py = y - h * 0.9 * (1 - v) + largo * 0.2 * v
                if py < y and not (fa < px < fb): continue
                if py >= y and abs(px - (fa + fb) / 2) > (fb - fa) / 2 + abri * (py - y) / largo: continue
                al = 0.55 * gap * (0.4 + 0.6 * abs(math.sin(t * 1.3 + i * 1.7)))
                g.arc(px, py, 2.0 + 2.6 * _ez(i, 11), 0, 6.3); g.set_source_rgba(*lu, al * a); g.fill()
                c.arc(px, py, 1.4 + 1.8 * _ez(i, 11), 0, 6.3); c.set_source_rgba(1, 0.97, 0.88, al * 0.8 * a); c.fill()
    # marco de la puerta: molduras con volumen
    if marco:
        _pieza(c, lambda q: (q.move_to(x0 - mt, y), q.line_to(x0 - mt, y0 - mt * 1.3), q.line_to(x0 + w + mt, y0 - mt * 1.3), q.line_to(x0 + w + mt, y), q.line_to(x0 + w, y), q.line_to(x0 + w, y0), q.line_to(x0, y0), q.line_to(x0, y), q.close_path()),
               _mezcla(base, (0.16, 0.08, 0.04), 0.35), (x0 - mt, y0 - mt * 1.3, x0 + w + mt, y), lw=max(2.0, tam * 0.004), brillo=False)
        _pieza(c, _pe_traza_rr(x0 - mt * 1.5, y0 - mt * 1.9, w + mt * 3, mt * 0.75, mt * 0.2), _mezcla(base, (1, 0.9, 0.7), 0.1), (x0 - mt * 1.5, y0 - mt * 1.9, x0 + w + mt * 1.5, y0 - mt * 1.15), lw=max(2.0, tam * 0.004), brillo=False)
    # el hueco: cuarto de atrás con su luz
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    c.set_source(rgrad(x0 + w * 0.5, y0 + h * 0.55, w * 0.05, h * 0.75, [(0, (*_mezcla(lu, (1, 1, 1), 0.3), 1)), (0.35, (*lu, 1)), (1, (*_mezcla(lu, (0.15, 0.05, 0.02), 0.82), 1))])); c.paint()
    c.rectangle(x0, y - h * 0.16, w, h * 0.16); c.set_source_rgba(*_mezcla(lu, (0.2, 0.1, 0.05), 0.55), 1); c.fill()      # piso del otro cuarto
    for i in range(1, 5): c.move_to(x0, y - h * 0.16 + i * h * 0.04); c.line_to(x0 + w, y - h * 0.16 + i * h * 0.04); c.set_source_rgba(0.2, 0.1, 0.05, 0.35); c.set_line_width(2); c.stroke()
    if detras:
        try: detras(F, x0, y0, w, h, t)
        except TypeError: detras(F)
    c.restore()
    # la hoja de la puerta en perspectiva
    th = ab * 1.42; cw = math.cos(th); dh = h * 0.075 * math.sin(th); ex = w * cw
    hxp = x0 if lado > 0 else x0 + w
    fxp = hxp + lado * ex
    if lado > 0: p = ((hxp, y0), (fxp, y0 - dh), (fxp, y + dh), (hxp, y))
    else: p = ((fxp, y0 - dh), (hxp, y0), (hxp, y), (fxp, y + dh))
    if abs(ex) > 2:
        # sombra de la hoja sobre el piso del cuarto
        luz_cara = 0.55 + 0.45 * cw                                     # la cara se oscurece al girar
        cuerpo = _mezcla(base, (0.08, 0.03, 0.02), 0.5 * (1 - luz_cara))
        _pieza(c, _q_traza(p), cuerpo, _q_caja(p), lw=max(2.0, tam * 0.004), brillo=False)
        # vetas de la madera
        for i in range(11):
            u = (i + 0.5) / 11; a1 = _q_bil(p, u, 0.02); a2 = _q_bil(p, u + 0.02 * math.sin(i * 1.7), 0.98)
            c.move_to(*a1); c.curve_to(*_q_bil(p, u - 0.015, 0.35), *_q_bil(p, u + 0.015, 0.65), *a2)
            c.set_source_rgba(*_mezcla(cuerpo, (0, 0, 0), 0.4), 0.28); c.set_line_width(max(1.0, tam * 0.002 * cw)); c.stroke()
        # 4 tableros con bisel (luz arriba-izquierda)
        for (u0, v0, u1, v1) in ((0.14, 0.07, 0.86, 0.36), (0.14, 0.43, 0.86, 0.62), (0.14, 0.69, 0.47, 0.93), (0.53, 0.69, 0.86, 0.93)):
            out = _q_sub(p, u0, v0, u1, v1); inn = _q_sub(p, u0 + 0.05, v0 + 0.025, u1 - 0.05, v1 - 0.025)
            for j, col_ in enumerate((_mezcla(cuerpo, (1, 0.92, 0.8), 0.25), _mezcla(cuerpo, (0, 0, 0), 0.35), _mezcla(cuerpo, (0, 0, 0), 0.45), _mezcla(cuerpo, (1, 0.92, 0.8), 0.15))):
                c.new_path(); c.move_to(*out[j]); c.line_to(*out[(j + 1) % 4]); c.line_to(*inn[(j + 1) % 4]); c.line_to(*inn[j]); c.close_path(); c.set_source_rgba(*col_, 1); c.fill()
            c.new_path(); [c.line_to(*pp) for pp in inn]; c.close_path(); c.set_source_rgba(*_mezcla(cuerpo, (0.5, 0.3, 0.15), 0.12), 1); c.fill()
        # bisagras
        for v in (0.1, 0.5, 0.9):
            bx_, by_ = _q_bil(p, 0.0 if lado > 0 else 1.0, v); c.rectangle(bx_ - tam * 0.008, by_ - tam * 0.03, tam * 0.016, tam * 0.06); c.set_source_rgba(0.25, 0.22, 0.2, 1); c.fill()
        # manija que gira
        mg = (min(1.0, ab * 8) if manija is None else max(0.0, min(1.0, manija)))
        mx, my = _q_bil(p, 0.88 if lado > 0 else 0.12, 0.53); r_ = tam * 0.026 * (0.6 + 0.4 * cw)
        c.arc(mx, my, r_ * 1.5, 0, 6.3); c.set_source_rgba(0.55, 0.42, 0.18, 1); c.fill()
        c.arc(mx, my, r_ * 1.1, 0, 6.3); c.set_source(rgrad(mx - r_ * 0.4, my - r_ * 0.4, r_ * 0.1, r_ * 1.2, [(0, (1, 0.95, 0.7, 1)), (0.5, (0.9, 0.7, 0.3, 1)), (1, (0.45, 0.3, 0.1, 1))])); c.fill()
        an = -0.15 + 0.75 * mg; ll = tam * 0.075 * (0.55 + 0.45 * cw) * (-lado)
        c.move_to(mx, my); c.line_to(mx + ll * math.cos(an), my + abs(ll) * math.sin(an)); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(0.4, 0.28, 0.1, 1); c.set_line_width(r_ * 1.0); c.stroke()
        c.move_to(mx, my); c.line_to(mx + ll * math.cos(an), my + abs(ll) * math.sin(an)); c.set_source_rgba(1, 0.85, 0.45, 1); c.set_line_width(r_ * 0.45); c.stroke()
        c.arc(mx, my + r_ * 2.6, r_ * 0.35, 0, 6.3); c.set_source_rgba(0.08, 0.04, 0.02, 1); c.fill()       # cerradura
        # filo de luz en la orilla libre
        if ab > 0.01:
            ox = fxp
            for q_, al, lw_ in ((g, 0.8, tam * 0.02), (c, 0.9, tam * 0.004)):
                q_.move_to(ox, y0 - dh); q_.line_to(ox, y + dh); q_.set_source_rgba(*_mezcla(lu, (1, 1, 1), 0.4), al * min(1.0, ab * 5)); q_.set_line_width(lw_); q_.stroke()
    if ab <= 0.01:                                                       # cerrada: rendija de luz por debajo
        tt_ = 0.75 + 0.25 * math.sin(t * 2.1)
        for q_, al, hh in ((g, 0.9, tam * 0.03), (c, 0.85, tam * 0.006)):
            q_.rectangle(x0 + w * 0.04, y - hh / 2, w * 0.92, hh); q_.set_source_rgba(*lu, al * tt_); q_.fill()
        c.move_to(x0, y); c.line_to(x0 + w, y); c.line_to(x + tam * 0.4, y + tam * 0.18); c.line_to(x - tam * 0.4, y + tam * 0.18); c.close_path()
        c.set_source(lgrad(0, y, 0, y + tam * 0.18, [(0, (*lu, 0.22 * tt_)), (1, (*lu, 0))])); c.fill()
    _ob_sombra(c, x, y + 4, w * 0.6, tam * 0.02, 0.6)
    g.pop_group_to_source(); g.paint_with_alpha(a)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    return (x0, y0, w, h)
globals()["puerta"] = _con_pop(puerta)

def oscuridad(F, luces=(), fuerza=0.88, t=0.0, parpadeo=0.0, col="05040C", linternas=True):
    """oscurece toda la escena (también el resplandor) y deja huecos de luz suaves: (x, y, r) o ("cono", x, y, ang, largo, abre)"""
    c, g = F.c, F.g; base = hx(col)[:3]; luces = list(luces)
    if linternas:                                                        # las linternas de las personas de este cuadro alumbran solas
        for (tt_, lx, ly, ang, sc) in _LINTERNAS:
            if tt_ == _T[0]: luces.append(("cono", lx, ly, ang, max(300.0, min(1100.0, 230 * sc)), 0.62)); luces.append((lx, ly, max(90.0, 55 * sc)))
    _LINTERNAS.clear()
    fz = max(0.0, min(1.0, fuerza * (1 - parpadeo * (0.5 + 0.5 * math.sin(t * 23) * math.sin(t * 7.3)) * 0.35)))
    for q_, fu in ((c, fz), (g, fz * 0.85)):
        q_.save(); q_.identity_matrix(); q_.push_group()
        q_.set_source_rgba(*base, fu); q_.paint()
        q_.set_operator(cairo.OPERATOR_DEST_OUT)
        for L in luces:
            if L and L[0] == "cono":
                _, lx, ly, ang, largo, abre_ = (list(L) + [0.5])[:6]
                q_.save(); q_.translate(lx, ly); q_.rotate(ang)
                q_.move_to(0, -largo * 0.03); q_.line_to(largo, -largo * math.tan(abre_ / 2)); q_.curve_to(largo * 1.12, -largo * 0.2, largo * 1.12, largo * 0.2, largo, largo * math.tan(abre_ / 2)); q_.line_to(0, largo * 0.03); q_.close_path()
                q_.set_source(rgrad(0, 0, largo * 0.05, largo * 1.1, [(0, (0, 0, 0, 1)), (0.65, (0, 0, 0, 0.85)), (1, (0, 0, 0, 0))])); q_.fill()
                q_.restore()
            else:
                lx, ly, r_ = L[:3]
                q_.arc(lx, ly, r_, 0, 6.3); q_.set_source(rgrad(lx, ly, r_ * 0.15, r_, [(0, (0, 0, 0, 1)), (0.55, (0, 0, 0, 0.8)), (1, (0, 0, 0, 0))])); q_.fill()
        q_.pop_group_to_source(); q_.paint(); q_.restore()
    for L in luces:                                                      # un poco de luz cálida en el resplandor
        if L and L[0] == "cono":
            _, lx, ly, ang, largo = L[:5]; ex, ey = lx + math.cos(ang) * largo * 0.85, ly + math.sin(ang) * largo * 0.85
            g.save(); g.identity_matrix(); g.arc(ex, ey, largo * 0.28, 0, 6.3); g.set_source(rgrad(ex, ey, 2, largo * 0.28, [(0, (1, 0.95, 0.75, 0.35)), (1, (1, 0.9, 0.6, 0))])); g.fill(); g.restore()

_LINTERNAS = []
_pe_prop2 = _pe_prop
def _pe_prop(c, prop, x, y, lw, t, arriba=False):
    if prop == "linterna":                                     # linterna metálica con su haz (en coordenadas de la persona)
        c.save(); c.translate(x, y); c.rotate(0.35)
        try:
            lx_, ly_ = c.user_to_device(16.5 * 0.62, 0); bx_, by_ = c.user_to_device(100, 0)
            _LINTERNAS.append((_T[0], lx_, ly_, math.atan2(by_ - ly_, bx_ - lx_), math.hypot(*c.user_to_device_distance(100, 0)) / 100))
        except Exception: pass
        c.move_to(9, 0); c.line_to(190, -46); c.curve_to(204, -16, 204, 16, 190, 46); c.close_path()
        c.set_source(lgrad(9, 0, 200, 0, [(0, (1, 0.96, 0.75, 0.5)), (0.5, (1, 0.93, 0.65, 0.2)), (1, (1, 0.9, 0.6, 0.0))])); c.fill(); c.scale(0.62, 0.62)
        _pieza(c, _pe_traza_rr(-14, -4.5, 22, 9, 3), hx("3A3F5C")[:3], (-14, -4.5, 8, 4.5), lw=lw * 0.7, brillo=False)
        _pieza(c, lambda q: (q.move_to(6, -5), q.line_to(16, -8), q.line_to(16, 8), q.line_to(6, 5), q.close_path()), hx("B8C4E0")[:3], (6, -8, 16, 8), lw=lw * 0.7, brillo=False)
        c.new_path(); c.arc(16.5, 0, 7.5, 0, 6.3); c.set_source(rgrad(16.5, 0, 1, 9, [(0, (1, 1, 0.95, 1)), (1, (1, 0.9, 0.5, 0.0))])); c.fill()
        for i in range(3): c.rectangle(-10 + i * 5, -4.5, 2.2, 9); c.set_source_rgba(0.15, 0.15, 0.25, 0.8); c.fill()
        c.restore()
    else: _pe_prop2(c, prop, x, y, lw, t, arriba)
OFICIOS.update(superviviente=dict(ropa=hx("4F6A8A"), ropa2=hx("2F3A4E"), som=None, prop="linterna", piel="media", pelo="cafe"))

def _es_pasillo(F, c, g, t, x, piso, rep, loma, p):
    """pasillo de mansión en perspectiva de un punto; la cámara avanza con x"""
    vx, vy = 540, piso - 520; FY, CY, HW = 1280, -1250, 700          # piso, techo y medio ancho en el mundo
    pr = lambda xw, yw, z: (vx + xw / z, vy + yw / z)
    osc = lambda col, z: _mezcla(col, (0.02, 0.01, 0.03), min(0.88, (z - 0.9) * 0.16))
    ZF = 7.5; X0, X1 = -500, W + 500
    pa, pt, ma, al, al2, oro = p["me"], p["ce"], p["le"], p["su"], p["bo"], p["lz"]
    # paredes, techo, piso y pared del fondo
    for pts, col in (([pr(-HW, CY, 0.35), pr(-HW, CY, ZF), pr(-HW, FY, ZF), pr(-HW, FY, 0.35)], pa), ([pr(HW, CY, 0.35), pr(HW, CY, ZF), pr(HW, FY, ZF), pr(HW, FY, 0.35)], pa)):
        c.new_path(); [c.line_to(*q) for q in pts]; c.close_path(); c.set_source(lgrad(pts[0][0], 0, pts[1][0], 0, [(0, (*pa, 1)), (1, (*osc(pa, ZF), 1))])); c.fill()
    for yw, col in ((CY, p["ci"]), (FY, pt)):
        pts = [pr(-HW, yw, 0.35), pr(HW, yw, 0.35), pr(HW, yw, ZF), pr(-HW, yw, ZF)]
        c.new_path(); [c.line_to(*q) for q in pts]; c.close_path(); c.set_source(lgrad(0, pts[0][1], 0, pts[2][1], [(0, (*col, 1)), (1, (*osc(col, ZF), 1))])); c.fill()
    bw = [pr(-HW, CY, ZF), pr(HW, CY, ZF), pr(HW, FY, ZF), pr(-HW, FY, ZF)]
    c.new_path(); [c.line_to(*q) for q in bw]; c.close_path(); c.set_source_rgba(*osc(pa, ZF + 0.5), 1); c.fill()
    cam = x * 4.0
    # tapiz: rayas verticales en las paredes, lambrín de madera abajo y moldura
    for sd in (-1, 1):
        for n in range(0, 60):
            zw = n * 0.5 - (cam / 400.0) % 1.0
            z = 0.4 + zw
            if z < 0.4 or z > ZF: continue
            a1, b1 = pr(sd * HW, CY, z), pr(sd * HW, FY - 420, z)
            c.move_to(*a1); c.line_to(*b1); c.set_source_rgba(*_mezcla(pa, oro, 0.25), 0.22 * (1 if n % 2 else 0.5)); c.set_line_width(max(1.0, 26 / z)); c.stroke()
            if n % 2 == 0 and z < 4.5:                                     # rombos del tapiz
                for j in range(5):
                    dx_, dy_ = pr(sd * HW, CY + 420 + j * 300 + (150 if n % 4 else 0), z + 0.25); r_ = 30 / z
                    c.move_to(dx_, dy_ - r_ * 1.6); c.line_to(dx_ + r_ * 0.55, dy_); c.line_to(dx_, dy_ + r_ * 1.6); c.line_to(dx_ - r_ * 0.55, dy_); c.close_path()
                    c.set_source_rgba(*_mezcla(pa, oro, 0.45), 0.35 * max(0.0, 1 - (z - 0.4) / 4.1)); c.fill()
        q4 = [pr(sd * HW, FY - 420, 0.35), pr(sd * HW, FY - 420, ZF), pr(sd * HW, FY, ZF), pr(sd * HW, FY, 0.35)]
        c.new_path(); [c.line_to(*q) for q in q4]; c.close_path(); c.set_source(lgrad(q4[0][0], 0, q4[1][0], 0, [(0, (*ma, 1)), (1, (*osc(ma, ZF), 1))])); c.fill()
        for yw, cc, lw_ in ((FY - 420, oro, 16), (CY + 160, oro, 12)):
            c.move_to(*pr(sd * HW, yw, 0.35)); c.line_to(*pr(sd * HW, yw, ZF)); c.set_source_rgba(*cc, 0.55); c.set_line_width(lw_ / 1.0 * 0.6); c.stroke()
    # piso de duelas y alfombra roja con orilla dorada
    for i in range(-7, 8):
        c.move_to(*pr(i * 100, FY, 0.35)); c.line_to(*pr(i * 100, FY, ZF)); c.set_source_rgba(0, 0, 0, 0.22); c.set_line_width(3); c.stroke()
    car = [pr(-300, FY, 0.35), pr(300, FY, 0.35), pr(300, FY, ZF), pr(-300, FY, ZF)]
    c.new_path(); [c.line_to(*q) for q in car]; c.close_path(); c.set_source(lgrad(0, car[0][1], 0, car[2][1], [(0, (*al, 1)), (1, (*osc(al, ZF), 1))])); c.fill()
    for xw in (-250, 250): c.move_to(*pr(xw, FY, 0.35)); c.line_to(*pr(xw, FY, ZF)); c.set_source_rgba(*al2, 0.8); c.set_line_width(7); c.stroke()
    for n in range(40):
        z = 0.6 + n * 0.35 - (cam / 400.0 * 1.0) % 0.35
        if z > ZF: break
        a1, b1 = pr(-250, FY, z), pr(250, FY, z); c.move_to(*a1); c.line_to(*b1); c.set_source_rgba(*al2, 0.25 * max(0.0, 1 - z / ZF)); c.set_line_width(max(1, 5 / z)); c.stroke()
    # puerta del fondo con luz por debajo
    dw, dh_ = 230, 980; dq = [pr(-dw, FY - dh_, ZF), pr(dw, FY - dh_, ZF), pr(dw, FY, ZF), pr(-dw, FY, ZF)]
    c.new_path(); [c.line_to(*q) for q in dq]; c.close_path(); c.set_source_rgba(*osc(_mezcla(ma, (0.3, 0.15, 0.05), 0.3), ZF - 1.5), 1); c.fill()
    c.new_path(); [c.line_to(*q) for q in dq]; c.close_path(); c.set_source_rgba(*oro, 0.35); c.set_line_width(3); c.stroke()
    for q_, al_ in ((c, 0.9), (g, 1.0)): q_.rectangle(dq[3][0], dq[3][1] - 4, dq[2][0] - dq[3][0], 5); q_.set_source_rgba(*oro, al_ * (0.7 + 0.3 * math.sin(t * 3))); q_.fill()
    # puertas a los lados y candelabros, de lejos a cerca
    objs = []
    for n in range(-2, 14):
        zw = n * 1.35 - cam / 400.0
        z = 0.9 + zw
        if z < 0.42 or z > ZF - 0.4: continue
        objs.append((z, n))
    for z, n in sorted(objs, reverse=True):
        sd = -1 if n % 2 else 1; z2 = z + 0.42
        door = [pr(sd * HW, FY - 1000, z), pr(sd * HW, FY - 1000, z2), pr(sd * HW, FY, z2), pr(sd * HW, FY, z)]
        frm = [pr(sd * HW, FY - 1080, z - 0.06), pr(sd * HW, FY - 1080, z2 + 0.06), pr(sd * HW, FY, z2 + 0.06), pr(sd * HW, FY, z - 0.06)]
        c.new_path(); [c.line_to(*q) for q in frm]; c.close_path(); c.set_source_rgba(*osc(_mezcla(ma, (0.1, 0.05, 0.02), 0.45), z), 1); c.fill()
        c.new_path(); [c.line_to(*q) for q in door]; c.close_path(); c.set_source_rgba(*osc(_mezcla(ma, (1, 0.8, 0.6), 0.08), z), 1); c.fill()
        for (u0, v0, u1, v1) in ((0.15, 0.07, 0.85, 0.45), (0.15, 0.53, 0.85, 0.93)):
            pn = _q_sub(door, u0, v0, u1, v1); c.new_path(); [c.line_to(*q) for q in pn]; c.close_path(); c.set_source_rgba(*osc(_mezcla(ma, (0, 0, 0), 0.3), z), 1); c.set_line_width(max(1.0, 6 / z)); c.stroke()
        hx_, hy_ = _q_bil(door, 0.82, 0.55); c.arc(hx_, hy_, max(2.0, 16 / z), 0, 6.3); c.set_source_rgba(*osc(oro, z), 1); c.fill()
        # candelabro con vela que titila entre puerta y puerta
        zc = z2 + 0.45
        if zc < ZF - 0.3:
            cx_, cy_ = pr(sd * (HW - 5), FY - 1350, zc); s_ = 1.0 / zc; fl = 0.8 + 0.2 * math.sin(t * 11 + n * 2.3) * math.sin(t * 4.1 + n)
            c.move_to(cx_, cy_ + 60 * s_); c.line_to(cx_ - sd * 55 * s_, cy_ + 20 * s_); c.set_source_rgba(*osc(oro, zc), 1); c.set_line_width(max(1.5, 10 * s_)); c.stroke()
            rrect(c, cx_ - sd * 55 * s_ - 10 * s_, cy_ - 30 * s_, 20 * s_, 50 * s_, 4 * s_); c.set_source_rgba(*osc((0.95, 0.92, 0.85), zc * 0.7), 1); c.fill()
            fx_, fy_ = cx_ - sd * 55 * s_, cy_ - 44 * s_
            c.move_to(fx_, fy_ - 26 * s_ * fl); c.curve_to(fx_ + 11 * s_, fy_ - 6 * s_, fx_ + 8 * s_, fy_ + 10 * s_, fx_, fy_ + 12 * s_); c.curve_to(fx_ - 8 * s_, fy_ + 10 * s_, fx_ - 11 * s_, fy_ - 6 * s_, fx_, fy_ - 26 * s_ * fl); c.set_source_rgba(1, 0.85, 0.4, 1); c.fill()
            r_ = 420 * s_ * fl
            for q_, al_ in ((c, 0.20), (g, 0.55)): q_.arc(fx_, fy_, r_, 0, 6.3); q_.set_source(rgrad(fx_, fy_, 2, r_, [(0, (1, 0.8, 0.45, al_)), (1, (1, 0.7, 0.3, 0))])); q_.fill()
    # techo con vigas y niebla negra al fondo; viñeta
    for n in range(30):
        z = 0.5 + n * 0.6 - (cam / 400.0) % 0.6
        if z > ZF: break
        c.move_to(*pr(-HW, CY, z)); c.line_to(*pr(HW, CY, z)); c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(max(1, 40 / z)); c.stroke()
    c.set_source(rgrad(vx, vy + 120, 30, 520, [(0, (0.01, 0.0, 0.02, 0.75)), (1, (0.01, 0.0, 0.02, 0))])); c.arc(vx, vy + 120, 520, 0, 6.3); c.fill()
    c.save(); c.identity_matrix(); c.set_source(rgrad(W / 2, H * 0.45, W * 0.35, W * 1.15, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.42))])); c.paint(); c.restore()
_ESC_PAL.update(pasillo=("2E2236", "2A1E30", "FFC46A", "7A4A30", "5E4868", "5A3C2C", "9A2A36", "D9A441"))
_PLG_PROPIO.update({"pasillo", "sala"})                     # la sala de los 90 también: en polígonos salían montañas

def disco(F, x, y, r=200, t=0.0, gira=1.0, k=1.0, a=1.0, plano=1.0):
    """disco compacto genérico tornasol que gira (plano < 1: visto en perspectiva, aplastado)"""
    if k <= 0.01 or a <= 0.01: return
    c = F.c; sx, sy, ro = _entrada(k); ang = t * 9.0 * gira
    c.save(); c.translate(x, y); c.scale(sx, sy * plano); c.push_group()
    c.arc(0, 0, r, 0, 6.3); c.set_source(rgrad(-r * 0.3, -r * 0.3, r * 0.1, r, [(0, (0.96, 0.97, 1, 1)), (1, (0.72, 0.76, 0.86, 1))])); c.fill()
    tonos = ((1, 0.45, 0.6), (1, 0.85, 0.35), (0.45, 1, 0.65), (0.35, 0.75, 1), (0.75, 0.45, 1))
    for i in range(10):                                                    # tornasol: rebanadas de color que giran
        a0 = ang + i * 0.628; cc = tonos[i % 5]
        c.move_to(0, 0); c.arc(0, 0, r * 0.97, a0, a0 + 0.5); c.close_path(); c.set_source(rgrad(0, 0, r * 0.3, r, [(0, (*cc, 0.0)), (0.6, (*cc, 0.55)), (1, (*cc, 0.15))])); c.fill()
    for sgn in (0, math.pi):                                               # dos brillos blancos fijos (la luz no gira)
        c.move_to(0, 0); c.arc(0, 0, r * 0.97, -0.9 + sgn, -0.62 + sgn); c.close_path(); c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    for rr in (0.55, 0.75, 0.9): c.arc(0, 0, r * rr, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(max(1.0, r * 0.006)); c.stroke()
    c.arc(0, 0, r * 0.33, 0, 6.3); c.set_source_rgba(0.85, 0.88, 0.95, 1); c.fill()
    c.arc(0, 0, r * 0.33, 0, 6.3); c.set_source_rgba(0.5, 0.55, 0.65, 1); c.set_line_width(max(1.0, r * 0.012)); c.stroke()
    c.set_operator(cairo.OPERATOR_CLEAR); c.arc(0, 0, r * 0.11, 0, 6.3); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(0.35, 0.38, 0.5, 1); c.set_line_width(max(1.5, r * 0.02)); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
globals()["disco"] = _con_pop(disco)

def consola_disco(F, x, y, tam=620, t=0.0, k=1.0, a=1.0, abre=1.0, gira=1.0, col="gris", lee=True):
    """consola de disco genérica, sin marca: caja gris en 3/4, tapa redonda que se abre, disco que gira y luz del lector"""
    if k <= 0.01 or a <= 0.01: return
    c, g = F.c, F.g; b = _ob_col(col, "gris"); s = tam / 200.0; sx, sy, ro = _entrada(k); ab = max(0.0, min(1.0, abre))
    _ob_sombra(c, x, y, 105 * s * sx, 12 * s, a)
    c.save(); c.translate(x, y); c.rotate(ro); c.scale(s * sx, s * sy); c.push_group()
    P = lambda fn, cc, caja, lw=1.6, br=False: _pieza(c, fn, cc, caja, lw=lw, brillo=br)
    top = [(-100, -62), (70, -62), (100, -36), (-70, -36)]
    P(lambda q: (q.move_to(-70, -36), q.line_to(100, -36), q.line_to(100, 0), q.line_to(-70, 0), q.close_path()), _mezcla(b, (0, 0, 0), 0.12), (-70, -36, 100, 0))   # frente
    P(lambda q: (q.move_to(-100, -62), q.line_to(-70, -36), q.line_to(-70, 0), q.line_to(-100, -26), q.close_path()), _mezcla(b, (0, 0, 0), 0.3), (-100, -62, -70, 0))   # costado
    P(_q_traza(top), _mezcla(b, (1, 1, 1), 0.18), (-100, -62, 100, -36))
    c.move_to(-62, -10); c.line_to(92, -10); c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(1.2); c.stroke()
    for i, px in enumerate((-40, -10)):                                    # puertos de mando
        rrect(c, px, -26, 22, 9, 2); c.set_source_rgba(0.15, 0.16, 0.22, 1); c.fill()
    for px, cc in ((52, (0.55, 0.58, 0.68)), (76, (0.55, 0.58, 0.68))):    # botones redondos
        c.arc(px, -18, 6.5, 0, 6.3); c.set_source_rgba(*_mezcla(b, (0, 0, 0), 0.35), 1); c.fill(); c.arc(px - 1, -19, 5, 0, 6.3); c.set_source_rgba(*cc, 1); c.fill()
    on = 0.7 + 0.3 * math.sin(t * 3)
    c.arc(28, -18, 2.6, 0, 6.3); c.set_source_rgba(0.3, 1, 0.45, on); c.fill()
    # hueco del disco en la tapa (elipse por la perspectiva)
    cx_, cy_ = 4, -49; rx, ry = 52, 10.5
    c.save(); c.translate(cx_, cy_); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 6.3); c.restore(); c.set_source_rgba(0.12, 0.13, 0.18, 1); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    # el disco (con la escala real para que se vea nítido)
    dx, dy = x + cx_ * s * sx, y + cy_ * s * sy
    disco(F, dx, dy, r=46 * s * sx, t=t, gira=gira, plano=ry / rx, a=a)
    if lee and gira > 0.05:                                                # luz roja del lector que va y viene
        u = 0.5 + 0.45 * math.sin(t * 2.3); lx, ly = dx + (u - 0.5) * 70 * s * sx, dy + 3 * s * sy
        for q_, al, rr in ((g, 0.9, 16 * s), (c, 1.0, 2.6 * s)): q_.arc(lx, ly, rr, 0, 6.3); q_.set_source_rgba(1, 0.2, 0.2, al * a); q_.fill()
    # tapa redonda que se abre hacia atrás (de lado: elipse que se levanta)
    if ab < 0.999:
        h_ = 1 - ab
        c.save(); c.translate(dx, dy); c.scale(s * sx, s * sy)
        c.save(); c.scale(1, max(0.02, ry / rx * (1 - ab) + ab * 0.0)); c.arc(0, 0, rx + 2, 0, 6.3); c.restore()
        c.set_source_rgba(*_mezcla(b, (1, 1, 1), 0.25), a * h_ if ab > 0 else a); c.fill(); c.restore()
    else:
        c.save(); c.translate(dx, dy - (ry + 30) * s * sy); c.scale(s * sx, s * sy)
        _pieza(c, lambda q: (q.save(), q.scale(1, 0.58), q.arc(0, 0, rx + 3, 0, 6.3), q.restore()), _mezcla(b, (1, 1, 1), 0.22), (-rx, -32, rx, 32), lw=1.6, brillo=True)
        c.save(); c.scale(1, 0.58); c.arc(0, 0, rx - 8, 0, 6.3); c.restore(); c.set_source_rgba(*_mezcla(b, (0, 0, 0), 0.25), 0.6); c.set_line_width(2); c.stroke()
        c.restore()
globals()["consola_disco"] = _con_pop(consola_disco)

def silueta(F, fn, col="0A0812", borde="FFD27A", a=1.0, grosor=4.0):
    """dibuja fn(F) como silueta oscura con una orilla de luz arriba-izquierda (lo que se asoma en lo oscuro)"""
    c = F.c; cc = hx(col)[:3] if isinstance(col, str) else col; bb = hx(borde)[:3] if isinstance(borde, str) else borde
    g0 = F.g; F.g = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))     # sin resplandor propio
    try:
        c.push_group(); fn(F); pat = c.pop_group()
    finally: F.g = g0
    if bb is not None:
        c.save(); c.translate(-grosor, -grosor * 0.8); c.set_source_rgba(*bb, 0.9 * a); c.mask(pat); c.restore()
    c.set_source_rgba(*cc, a); c.mask(pat)

def _rechina():
    L = int(1.6 * SR); tt = np.arange(L) / SR
    f = 380 + 160 * np.sin(2 * np.pi * 0.55 * tt) + 60 * np.sin(2 * np.pi * 3.1 * tt) * np.sin(2 * np.pi * 0.9 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR; saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
    stick = 0.55 + 0.45 * (np.sin(2 * np.pi * 23 * tt + 2 * np.sin(2 * np.pi * 5 * tt)) > 0.2)          # roce que se traba
    env = np.minimum(1, tt / 0.12) * np.exp(-np.maximum(0, tt - 1.25) * 9)
    w = (saw * 0.6 + 0.4 * np.sin(ph * 2)) * stick * env
    return w / (np.abs(w).max() + 1e-9) * 0.7
def _pasos():
    L = int(2.2 * SR); tt = np.arange(L) / SR; w = np.zeros(L); r = np.random.default_rng(31)
    for i in range(4):
        t0 = 0.12 + i * 0.5; q = np.maximum(0, tt - t0); on = tt >= t0
        w += on * (np.sin(2 * np.pi * 95 * q) * np.exp(-q * 30) * 0.9 + r.standard_normal(L) * np.exp(-q * 60) * 0.35)
    return w / (np.abs(w).max() + 1e-9)
def _lee_disco():
    L = int(1.8 * SR); tt = np.arange(L) / SR
    f = 180 + 520 * np.minimum(1, tt / 0.9); ph = 2 * np.pi * np.cumsum(f) / SR
    clicks = sum((np.abs(tt - t0) < 0.004).astype(float) * 0.8 for t0 in (0.05, 0.42, 0.61, 1.2))
    w = 0.22 * np.sin(ph) + 0.08 * np.sin(ph * 3.01) + clicks + 0.03 * _rng.standard_normal(L)
    return w * np.minimum(1, tt / 0.05) * np.exp(-np.maximum(0, tt - 1.5) * 10)
SFX.update(rechina=_rechina, pasos=_pasos, lee_disco=_lee_disco)

# ============================================================================================================
# 26 dic 2026 (director de arte): para el Short de esta noche (Street Fighter II: "¿qué pasa si eligen al mismo?") y cualquier
# Short de maquinitas o juegos de pelea. Todo genérico: sin luchadores, logos, letras ni diseños de ningún juego.
#   seleccion(F, x=540, y=980, w=940, cols=4, filas=2, sel1=1, sel2=1, t=0.0, lt=None, x_roja=0.0, choque=None, k=1.0, a=1.0, caras=None)
#       pantalla inventada de "elige a tu luchador": cuadrícula de retratos (bustos de persona() con ropa, piel y pelo distintos)
#       en marcos de color, y dos cursores que parpadean (1P amarillo, 2P cian; en el mismo retrato el 2P va por dentro).
#       sel1/sel2 = índice del retrato (con fracción, el cursor se desliza); choque = segundos desde que el 2P chocó (rebota y se
#       pone rojo; repítelo cada intento); x_roja 0→1 = X roja enorme que late sobre el retrato de sel1.
#       caras = lista opcional de dict(col=, piel=, pelo=, cara=) para los retratos.
#   maquinita(F, x, y_suelo, tam=900, col="violeta", pantalla=None, encendida=1.0, t=0.0, k=1.0, a=1.0, voltea=False)
#       mueble de arcade genérico en 3/4: costado con franjas, marquesina con focos que corren, pantalla de tubo con lo que
#       dibuje pantalla(F, x0, y0, w, h) (recortado, con rayas y reflejo de vidrio), tablero con palanca y 6 botones, ranuras de
#       moneda que brillan. encendida 0→1 = se prende como tele vieja (línea blanca que se abre y destello).
#   persona(..., gesto="guardia"): puños arriba, uno adelante, rebote de pelea en las puntas; mira sola hacia el centro (sin golpear).
#   repinta(F, antes, despues, p, y0, y1, x0=None, x1=None, t=0.0, col="FFFFFF")
#       cambia un dibujo por otro con un barrido de arriba abajo (p 0→1) y una franja de luz que recorre SOLO la figura, con
#       chispas a los lados si das x0/x1: para "le cambiaron los colores". antes/despues = funciones f(F) que dibujan.
#   Sonidos nuevos (generados aquí): "cursor" (bip de selección), "rechazo" (bip doble grave), "prende_tele" (golpe y zumbido).

_SEL_CARAS = [dict(col="rojo", piel="clara", pelo="negro", cara="concentrado"), dict(col="cielo", piel="morena", pelo="negro", cara="feliz"),
              dict(col="lima", piel="media", pelo="rubio", cara="contento"), dict(col="oro", piel="oscura", pelo="negro", cara="concentrado"),
              dict(col="violeta", piel="clara", pelo="rojo", cara="feliz"), dict(col="coral", piel="media", pelo="cafe", cara="concentrado"),
              dict(col="turquesa", piel="morena", pelo="gris", cara="contento"), dict(col="rosa", piel="oscura", pelo="cafe", cara="feliz")]
_SEL_FONDOS = ["FF5F6E", "3FA7FF", "5CD66B", "F2B33D", "9B6BFF", "FF8A5C", "2FC6B8", "FF6FB0"]

def seleccion(F, x=540, y=980, w=940, cols=4, filas=2, sel1=1, sel2=1, t=0.0, lt=None, x_roja=0.0, choque=None, k=1.0, a=1.0, caras=None):
    """pantalla genérica de selección de luchador con dos cursores (ver el comentario de arriba)"""
    if k <= 0.01 or a <= 0.01: return
    if lt is None: lt = t
    c, g = F.c, F.g; sx, sy, ro = _entrada(k)
    pad, gap = 30, 20
    cw = (w - 2 * pad - gap * (cols - 1)) / cols; ch = cw * 1.2; h = filas * ch + gap * (filas - 1) + 2 * pad
    x0, y0 = -w / 2, -h / 2
    caras = caras or _SEL_CARAS
    def centro(i):
        i = max(0.0, min(cols * filas - 1.0, float(i))); i0 = int(math.floor(i)); f = i - i0; i1 = min(cols * filas - 1, i0 + 1)
        p0 = (x0 + pad + (i0 % cols) * (cw + gap) + cw / 2, y0 + pad + (i0 // cols) * (ch + gap) + ch / 2)
        p1 = (x0 + pad + (i1 % cols) * (cw + gap) + cw / 2, y0 + pad + (i1 // cols) * (ch + gap) + ch / 2)
        f = eio(f); return lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f)
    _AIRE["nivel"] += 1                                                       # el panel entero cuenta como una sola cosa
    try:
        for q_ in F.both(): q_.save(); q_.translate(x, y); q_.rotate(ro); q_.scale(sx, sy)
        c.push_group()
        # panel: vidrio oscuro con doble orilla de neón
        rrect(c, x0 - 14, y0 - 14, w + 28, h + 28, 34); c.set_source_rgba(0.02, 0.01, 0.06, 0.92); c.fill()
        rrect(c, x0, y0, w, h, 26); c.set_source(lgrad(0, y0, 0, y0 + h, [(0, (0.10, 0.06, 0.26, 1)), (1, (0.03, 0.02, 0.10, 1))])); c.fill()
        for yy in range(int(y0) + 8, int(y0 + h), 9): c.rectangle(x0 + 6, yy, w - 12, 2); c.set_source_rgba(1, 1, 1, 0.025); c.fill()
        for q_, (ww, col_, al) in ((c, (7, (1, 0.37, 0.78), 1)), (c, (3, (0.25, 0.9, 1), 1)), (g, (26, (1, 0.37, 0.78), 0.35))):
            rrect(q_, x0 - (6 if ww != 3 else -6), y0 - (6 if ww != 3 else -6), w + (12 if ww != 3 else -12), h + (12 if ww != 3 else -12), 30 if ww != 3 else 20)
            q_.set_source_rgba(*col_, al); q_.set_line_width(ww); q_.stroke()
        # retratos
        for i in range(cols * filas):
            cx, cy = centro(i); bx, by = cx - cw / 2, cy - ch / 2; cc = caras[i % len(caras)]; fo = hx(_SEL_FONDOS[i % len(_SEL_FONDOS)])[:3]
            rrect(c, bx, by, cw, ch, 16); c.set_source(lgrad(0, by, 0, by + ch, [(0, (*_mezcla(fo, (1, 1, 1), 0.25), 1)), (0.65, (*fo, 1)), (1, (*_mezcla(fo, (0, 0, 0), 0.45), 1))])); c.fill()
            c.save(); rrect(c, bx, by, cw, ch, 16); c.clip()
            for r_ in range(8):                                               # rayos detrás de la cara
                a0 = r_ * math.pi / 4 + t * 0.4 + i
                c.move_to(cx, cy - ch * 0.08); c.arc(cx, cy - ch * 0.08, ch, a0, a0 + 0.32); c.close_path(); c.set_source_rgba(1, 1, 1, 0.10); c.fill()
            sp = cw * 0.31 / 24.0; hcy = by + ch * 0.40
            persona(F, "civil", cx, hcy + 74 * sp, 100 * sp, col=cc.get("col"), piel=cc.get("piel"), pelo=cc.get("pelo"), cara=cc.get("cara", "feliz"),
                    t=t + i * 0.37, lt=lt, prop=False, mira=0.0, musculo=cc.get("musculo", 0.6))
            c.rectangle(bx, by + ch * 0.84, cw, ch * 0.16); c.set_source_rgba(0.02, 0.01, 0.08, 0.55); c.fill()   # franja de abajo con "nivel"
            for s_ in range(3): _estrella_camino(c, cx + (s_ - 1) * cw * 0.2, by + ch * 0.92, cw * 0.055); c.set_source_rgba(1, 0.88, 0.3, 0.95 if s_ <= i % 3 else 0.25); c.fill()
            c.restore()
            rrect(c, bx, by, cw, ch, 16); c.set_source_rgba(*_mezcla(fo, (0, 0, 0), 0.6), 1); c.set_line_width(5); c.stroke()
            rrect(c, bx + 5, by + 5, cw - 10, ch - 10, 12); c.set_source_rgba(1, 1, 1, 0.22); c.set_line_width(2); c.stroke()
        # cursores
        mismo = abs(float(sel1) - float(sel2)) < 0.5
        dx2, rojo = 0.0, 0.0
        if choque is not None and 0 <= choque < 0.9:
            dx2 = 44 * math.sin(choque * 26) * math.exp(-choque * 6); rojo = math.exp(-choque * 4.5)
        for quien, sel, col_, m, tab in (("1P", sel1, (1, 0.9, 0.23), 16, "arriba"), ("2P", sel2, _mezcla((0.25, 0.89, 1), (1, 0.23, 0.3), rojo), 3 if mismo else 16, "abajo")):
            cx, cy = centro(sel); cx += dx2 if quien == "2P" else 0
            on = 1.0 if (math.sin(t * 13 + (0 if quien == "1P" else 1.6)) > -0.35) else 0.45
            for q_, ww, al in ((g, 30, 0.45 * on), (c, 13, on), (c, 4, on)):
                rrect(q_, cx - cw / 2 - m, cy - ch / 2 - m, cw + 2 * m, ch + 2 * m, 18 + m * 0.4)
                q_.set_source_rgba(*((1, 1, 1) if ww == 4 else col_), al); q_.set_line_width(ww); q_.stroke()
            tw_, th_ = 92, 54
            tx = cx - cw / 2 - m - 4 if tab == "arriba" else cx + cw / 2 + m + 4 - tw_
            ty = cy - ch / 2 - m - th_ + 8 if tab == "arriba" else cy + ch / 2 + m - 8
            rrect(c, tx, ty, tw_, th_, 12); c.set_source_rgba(*col_, 1); c.fill()
            rrect(c, tx, ty, tw_, th_, 12); c.set_source_rgba(0.05, 0.02, 0.12, 1); c.set_line_width(4); c.stroke()
            texto(c, quien, tx + tw_ / 2, ty + th_ / 2, 36, (0.06, 0.03, 0.14, 1))
        # X roja que late
        xr = max(0.0, min(1.0, x_roja))
        if xr > 0.01:
            cx, cy = centro(sel1); e_ = back(min(1.0, xr * 1.15)) if xr < 1 else 1.0; L = cw * 0.62 * e_ * (1 + 0.07 * math.sin(t * 11))
            for q_, ww, col_ in ((g, cw * 0.36, (1, 0.15, 0.2, 0.5)), (c, cw * 0.24, (0.25, 0.0, 0.04, 1)), (c, cw * 0.17, (1, 0.2, 0.27, 1)), (c, cw * 0.05, (1, 0.62, 0.62, 0.9))):
                q_.set_line_cap(cairo.LINE_CAP_ROUND); q_.set_line_width(ww * e_); q_.set_source_rgba(*col_)
                for sg in (-1, 1): q_.move_to(cx - L / 2, cy - sg * L * 0.62); q_.line_to(cx + L / 2, cy + sg * L * 0.62)
                q_.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(a)
        for q_ in F.both(): q_.restore()
    finally:
        _AIRE["nivel"] -= 1

def maquinita(F, x, y, tam=900, col="violeta", pantalla=None, encendida=1.0, t=0.0, k=1.0, a=1.0, voltea=False):
    """mueble de arcade genérico en 3/4 (ver el comentario de arriba). (x, y) = centro de la base en el suelo; tam = alto en px"""
    if k <= 0.01 or a <= 0.01: return
    c, g = F.c, F.g; b = _ob_col(col, "violeta"); lu, os_, li = _ob_tonos(b); s = tam / 210.0; sx, sy, ro = _entrada(k)
    vx = -1 if voltea else 1
    _ob_sombra(c, x - vx * 8 * s, y, 62 * s * sx, 9 * s, a)
    def T(ux, uy): return x + vx * ux * s * sx, y + uy * s * sy                   # unidades del mueble → píxeles
    c.save(); c.translate(x, y); c.rotate(ro); c.scale(vx * s * sx, s * sy); c.push_group()
    P = lambda fn, cc, caja, lw=1.6, br=False: _pieza(c, fn, cc, caja, lw=lw, brillo=br)
    perfil = [(-42, 0), (-42, -80), (-48, -86), (-48, -92), (-40, -96), (-38, -152), (-44, -160), (-44, -202)]
    dz = (-22, -12)
    lado = perfil + [(px + dz[0], py + dz[1]) for px, py in reversed(perfil)]
    P(_q_traza(lado), _mezcla(b, (0, 0, 0), 0.38), (-70, -214, -40, 0))           # costado
    c.save(); _q_traza(lado)(c); c.clip()                                          # franjas de color en el costado
    for i, cc in enumerate(("FF5FC8", "FFE14A", "3FE3FF")):
        c.move_to(-80, -40 - i * 16); c.line_to(-30, -96 - i * 16); c.set_source_rgba(*hx(cc)[:3], 0.9); c.set_line_width(7); c.stroke()
    c.restore()
    P(_q_traza([(-44, -202), (44, -202), (22, -214), (-66, -214)]), _mezcla(b, (1, 1, 1), 0.2), (-66, -214, 44, -202))   # tapa
    P(_q_traza([(-42, 0), (42, 0), (42, -80), (-42, -80)]), _mezcla(b, (0, 0, 0), 0.08), (-42, -80, 42, 0))              # frente de abajo
    P(_q_traza([(-40, -96), (40, -96), (38, -152), (-38, -152)]), _mezcla(b, (0, 0, 0), 0.2), (-40, -152, 40, -96))       # marco de la pantalla
    P(_q_traza([(-44, -160), (44, -160), (44, -202), (-44, -202)]), b, (-44, -202, 44, -160))                            # caja de la marquesina
    # tablero inclinado y su orilla
    P(_q_traza([(-48, -86), (48, -86), (40, -96), (-40, -96)]), _mezcla(b, (1, 1, 1), 0.28), (-48, -96, 48, -86))
    P(_q_traza([(-48, -86), (48, -86), (48, -80), (-48, -80)]), _mezcla(b, (0, 0, 0), 0.3), (-48, -86, 48, -80), br=False)
    # puerta de monedas
    P(_q_traza([(-17, -60), (17, -60), (17, -22), (-17, -22)]), _mezcla(b, (0, 0, 0), 0.45), (-17, -60, 17, -22))
    for px in (-8, 8):
        rrect(c, px - 4.5, -54, 9, 13, 2); c.set_source_rgba(0.12, 0.1, 0.16, 1); c.fill()
        on = 0.65 + 0.35 * math.sin(t * 4 + px)
        rrect(c, px - 2.6, -51, 5.2, 7.5, 1.4); c.set_source_rgba(1, 0.28, 0.2, on); c.fill()
        rrect(c, px - 1, -50.5, 2, 6.5, 1); c.set_source_rgba(0.08, 0.04, 0.05, 1); c.fill()
    for px in (-8, 8): c.rectangle(px - 3, -36, 6, 2); c.set_source_rgba(0, 0, 0, 0.5); c.fill()
    # palanca y botones
    an = 0.35 * math.sin(t * 3.1) + 0.2 * math.sin(t * 7.3)
    c.save(); c.translate(-24, -91); c.scale(1, 0.45); c.arc(0, 0, 7, 0, 6.3); c.restore(); c.set_source_rgba(0.08, 0.06, 0.12, 1); c.fill()
    c.move_to(-24, -91); c.line_to(-24 + 9 * an, -104); c.set_source_rgba(0.75, 0.76, 0.82, 1); c.set_line_width(2.6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.arc(-24 + 9 * an, -106, 5.2, 0, 6.3); c.set_source(rgrad(-26 + 9 * an, -108, 0.5, 5.5, [(0, (1, 0.7, 0.7, 1)), (1, (0.9, 0.1, 0.18, 1))])); c.fill()
    botones = ((-4, -92.5, "FFE14A"), (6, -93.5, "5CF2B0"), (16, -94.5, "3FB8FF"), (-2, -88.5, "FF5F8A"), (8, -89.5, "FF9A3C"), (18, -90.5, "C77DFF"))
    for i, (px, py, cc) in enumerate(botones):
        pr = 1 if math.sin(t * 6 + i * 2.1) > 0.82 else 0
        c.save(); c.translate(px, py + 0.6 * pr); c.scale(1, 0.55)
        c.arc(0, 0.9, 3.6, 0, 6.3); c.set_source_rgba(*_mezcla(hx(cc)[:3], (0, 0, 0), 0.5), 1); c.fill()
        c.arc(0, 0, 3.4, 0, 6.3); c.set_source_rgba(*_mezcla(hx(cc)[:3], (1, 1, 1), 0.25 * pr), 1); c.fill()
        c.arc(-1, -1, 1.2, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.6); c.fill(); c.restore()
    # marquesina iluminada con focos que corren (sin letras)
    ma = _mezcla(b, (1, 0.9, 0.3), 0.55)
    rrect(c, -38, -197, 76, 31, 4); c.set_source(lgrad(0, -197, 0, -166, [(0, (*_mezcla(ma, (1, 1, 1), 0.65), 1)), (1, (*ma, 1))])); c.fill()
    for dx_, rr in ((-20, 6.5), (0, 9), (20, 6.5)): _estrella_camino(c, dx_, -181.5, rr, rot=0.2 * math.sin(t * 2 + dx_)); c.set_source_rgba(*li, 1); c.fill()
    for i in range(11):
        px = -35 + i * 7; on = 1.0 if (int(t * 8) - i) % 3 == 0 else 0.35
        for py in (-199.5, -163.5): c.arc(px, py, 1.7, 0, 6.3); c.set_source_rgba(1, 0.95, 0.6, on); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    for i, (dx_, dy_) in enumerate(((0, -181),)):                                 # resplandor de la marquesina
        px_, py_ = T(dx_, dy_); rrect(g, px_ - 40 * s, py_ - 18 * s, 80 * s, 36 * s, 6 * s); g.set_source_rgba(*ma, 0.16 * a); g.fill()
    # pantalla de tubo
    e = max(0.0, min(1.0, encendida))
    X0, Y0 = T(-32 if not voltea else 32, -147); X1, Y1 = T(32 if not voltea else -32, -101)
    sx0, sx1 = min(X0, X1), max(X0, X1); sw, sh = sx1 - sx0, Y1 - Y0
    c.save(); rrect(c, sx0, Y0, sw, sh, 8 * s); c.clip()
    c.set_source_rgba(0.02, 0.02, 0.05, a); c.paint()
    if e > 0.0:
        if e < 0.3: bh = max(2.0, sh * 0.012); bw = sw * ease(e / 0.3)
        else: bw = sw; bh = sh * ease((e - 0.3) / 0.5)
        c.save(); c.rectangle(sx0 + (sw - bw) / 2, Y0 + (sh - bh) / 2, bw, bh); c.clip()
        if pantalla is not None: pantalla(F, sx0, Y0, sw, sh)
        else:
            c.set_source(lgrad(0, Y0, 0, Y1, [(0, (0.04, 0.06, 0.25, 1)), (1, (0.12, 0.02, 0.22, 1))])); c.paint()
            for i in range(14):
                bq = sw * 0.06; xx = sx0 + ((_ez(1, i) * sw + t * (40 + 15 * (i % 3)) * (1 if i % 2 else -1)) % sw); yy = Y0 + sh * (0.08 + 0.8 * _ez(2, i))
                c.rectangle(int(xx / bq) * bq, int(yy / bq) * bq, bq, bq); c.set_source_rgba(*hx(("FFE14A", "FF5F8A", "5CF2B0", "7FD4FF")[i % 4])[:3], 1); c.fill()
        if e < 0.85:
            c.set_source_rgba(1, 1, 1, (1 - e / 0.85) ** 1.5); c.paint()
        c.restore()
    for yy in range(int(Y0), int(Y1), max(3, int(3.2 * s / 2))):                  # rayas de tele y reflejo de vidrio
        c.rectangle(sx0, yy, sw, max(1, int(s / 2.5))); c.set_source_rgba(0, 0, 0, 0.18 * a); c.fill()
    c.move_to(sx0, Y0); c.line_to(sx0 + sw * 0.55, Y0); c.line_to(sx0, Y0 + sh * 0.7); c.close_path(); c.set_source_rgba(1, 1, 1, 0.08 * a); c.fill()
    c.set_source(rgrad(sx0 + sw / 2, Y0 + sh / 2, sh * 0.3, sw * 0.75, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.5 * a))])); c.paint()
    c.restore()
    rrect(c, sx0, Y0, sw, sh, 8 * s); c.set_source_rgba(0.02, 0.01, 0.05, a); c.set_line_width(3 * s); c.stroke()
    if e > 0.3:
        rrect(g, sx0 - 10 * s, Y0 - 10 * s, sw + 20 * s, sh + 20 * s, 12 * s); g.set_source_rgba(0.45, 0.6, 1, 0.12 * a * min(1, (e - 0.3) / 0.4)); g.fill()
    if 0.3 < e < 0.8:
        g.set_source_rgba(1, 1, 1, 0.35 * a * (1 - abs(e - 0.45) / 0.35)); rrect(g, sx0, Y0, sw, sh, 8 * s); g.fill()

def repinta(F, antes, despues, p, y0, y1, x0=None, x1=None, t=0.0, col="FFFFFF"):
    """barrido de arriba abajo que cambia 'antes' por 'despues', con una franja de luz que recorre la figura (ver arriba)"""
    p = max(0.0, min(1.0, p))
    if p <= 0.0: antes(F); return
    if p >= 1.0: despues(F); return
    yl = lerp(y0, y1, p); cc = hx(col)[:3] if isinstance(col, str) else col; c = F.c
    for q_ in F.both(): q_.save(); q_.rectangle(-4000, yl, 12000, 12000); q_.clip()
    try: antes(F)
    finally:
        for q_ in F.both(): q_.restore()
    for q_ in F.both(): q_.save(); q_.rectangle(-4000, yl - 12000, 12000, 12000); q_.clip()
    try: despues(F)
    finally:
        for q_ in F.both(): q_.restore()
    g0 = F.g; F.g = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))   # silueta de la figura (sin resplandor)
    try:
        c.push_group(); despues(F); figura = c.pop_group()
    finally: F.g = g0
    banda = max(18.0, (y1 - y0) * 0.07)
    c.save(); c.set_source(lgrad(0, yl - banda, 0, yl + banda * 0.5, [(0, (*cc, 0)), (0.75, (*cc, 0.95)), (1, (*cc, 0))])); c.mask(figura); c.restore()
    if x0 is not None and x1 is not None:
        g = F.g
        g.save(); g.set_source(lgrad(0, yl - banda * 2, 0, yl + banda * 2, [(0, (*cc, 0)), (0.5, (*cc, 0.55)), (1, (*cc, 0))])); g.rectangle(x0, yl - banda * 2, x1 - x0, banda * 4); g.fill(); g.restore()
        for i in range(10):                                                    # chispas que saltan de la línea
            u = (t * 2.3 + _ez(3, i)) % 1.0; sd = -1 if i % 2 else 1
            px = (x0 if sd < 0 else x1) + sd * 60 * u + (x1 - x0) * 0.08 * (_ez(4, i) - 0.5); py = yl - 80 * u * (0.4 + _ez(5, i)) + 30 * u * u
            r = 9 * (1 - u) + 2
            for q_, rr, al in ((g, r * 2.6, 0.5), (c, r, 1.0)): q_.arc(px, py, rr, 0, 6.3); q_.set_source_rgba(*_mezcla(cc, (1, 0.9, 0.4), 0.3 * (i % 3 == 0)), al * (1 - u)); q_.fill()

def _cursor():
    L = int(0.16 * SR); tt = np.arange(L) / SR
    f = np.where(tt < 0.06, 1320.0, 1760.0); ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sign(np.sin(ph)) * 0.5 * np.exp(-np.maximum(0, tt - 0.06) * 30) * np.minimum(1, tt / 0.003)
    return w * 0.55
def _rechazo():
    L = int(0.42 * SR); tt = np.arange(L) / SR; w = np.zeros(L)
    for t0 in (0.0, 0.2):
        q = tt - t0; on = (q >= 0) & (q < 0.15); ph = 2 * np.pi * 196 * q
        w += on * (np.sign(np.sin(ph)) * 0.45 + 0.25 * np.sign(np.sin(ph * 1.5))) * np.exp(-np.maximum(0, q) * 7)
    return w / (np.abs(w).max() + 1e-9) * 0.6
def _prende_tele():
    L = int(1.1 * SR); tt = np.arange(L) / SR
    golpe = np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 14) * 0.9
    estatica = _rng.standard_normal(L) * np.exp(-tt * 6) * 0.25
    zumbido = np.sin(2 * np.pi * 7800 * tt) * 0.035 * np.minimum(1, tt / 0.05) * np.exp(-np.maximum(0, tt - 0.6) * 8)
    w = golpe + estatica + zumbido
    return w / (np.abs(w).max() + 1e-9) * 0.8
SFX.update(cursor=_cursor, rechazo=_rechazo, prende_tele=_prende_tele)
globals()["maquinita"] = _con_aire(_con_pop(maquinita))
globals()["seleccion"] = _con_pop(seleccion)

#   naipes(F, x, y, tam=520, n=5, abre=1.0, t=0.0, k=1.0, a=1.0, dorso=False)  (26 dic, paso 2d: "Nintendo empezó vendiendo cartas en 1889")
#       abanico de cartas de papel grueso, genéricas e inventadas: flor de 5 pétalos, luna sobre lomas, ave en vuelo, pino y
#       nubes, con orilla de color y textura de papel. abre 0→1 abre el abanico; dorso=True las muestra de espaldas (rojo liso).
def _naipe_dibujo(c, i, w, h, t):
    v = i % 5; R, N, Cr = (0.85, 0.16, 0.2), (0.1, 0.08, 0.12), (0.98, 0.93, 0.82)
    if v == 0:                                                                   # flor de 5 pétalos
        for p in range(5):
            an = p * 1.2566 + 0.15 * math.sin(t); c.save(); c.translate(0, -h * 0.08); c.rotate(an); c.scale(1, 1.6)
            c.arc(0, -w * 0.12, w * 0.1, 0, 6.3); c.restore(); c.set_source_rgba(*R, 1); c.fill()
        c.arc(0, -h * 0.08, w * 0.07, 0, 6.3); c.set_source_rgba(0.98, 0.8, 0.25, 1); c.fill()
        c.move_to(0, h * 0.04); c.curve_to(w * 0.05, h * 0.2, -w * 0.08, h * 0.3, 0, h * 0.42); c.set_source_rgba(0.2, 0.5, 0.25, 1); c.set_line_width(w * 0.035); c.stroke()
    elif v == 1:                                                                 # luna sobre lomas
        c.rectangle(-w / 2, -h / 2, w, h * 0.62); c.set_source_rgba(*R, 1); c.fill()
        c.arc(0, -h * 0.12, w * 0.24, 0, 6.3); c.set_source_rgba(*Cr, 1); c.fill()
        c.move_to(-w / 2, h * 0.2); c.curve_to(-w * 0.2, -h * 0.02, w * 0.1, h * 0.05, w / 2, h * 0.08); c.line_to(w / 2, h / 2); c.line_to(-w / 2, h / 2); c.close_path(); c.set_source_rgba(*N, 1); c.fill()
    elif v == 2:                                                                 # ave en vuelo
        al = 0.12 * math.sin(t * 3)
        c.move_to(-w * 0.36, -h * 0.05 - al * h); c.curve_to(-w * 0.15, -h * 0.2, -w * 0.05, -h * 0.02, 0, 0); c.curve_to(w * 0.05, -h * 0.02, w * 0.15, -h * 0.2, w * 0.36, -h * 0.05 - al * h)
        c.curve_to(w * 0.15, -h * 0.06, w * 0.06, h * 0.06, 0, h * 0.06); c.curve_to(-w * 0.06, h * 0.06, -w * 0.15, -h * 0.06, -w * 0.36, -h * 0.05 - al * h); c.set_source_rgba(*N, 1); c.fill()
        c.arc(w * 0.03, -h * 0.01, w * 0.03, 0, 6.3); c.set_source_rgba(*R, 1); c.fill()
        c.arc(w * 0.28, -h * 0.3, w * 0.12, 0, 6.3); c.set_source_rgba(*R, 1); c.fill()
    elif v == 3:                                                                 # pino
        for j in range(3):
            yy = -h * 0.3 + j * h * 0.18; ww = w * (0.18 + 0.1 * j)
            c.move_to(0, yy - h * 0.12); c.line_to(ww, yy + h * 0.08); c.line_to(-ww, yy + h * 0.08); c.close_path(); c.set_source_rgba(0.12, 0.42, 0.28, 1); c.fill()
        c.rectangle(-w * 0.04, h * 0.16, w * 0.08, h * 0.14); c.set_source_rgba(0.45, 0.25, 0.15, 1); c.fill()
        c.arc(-w * 0.25, -h * 0.34, w * 0.08, 0, 6.3); c.set_source_rgba(*R, 1); c.fill()
    else:                                                                        # nubes y sol
        c.arc(0, -h * 0.05, w * 0.2, 0, 6.3); c.set_source_rgba(*R, 1); c.fill()
        for dx, dy, rr in ((-0.2, 0.12, 0.13), (0.0, 0.1, 0.16), (0.2, 0.13, 0.12)):
            c.arc(dx * w, dy * h, rr * w, 0, 6.3); c.set_source_rgba(0.95, 0.95, 0.98, 1); c.fill_preserve(); c.set_source_rgba(*N, 0.6); c.set_line_width(2); c.stroke()

def naipes(F, x, y, tam=520, n=5, abre=1.0, t=0.0, k=1.0, a=1.0, dorso=False):
    """abanico de cartas genéricas (ver el comentario de arriba). (x, y) = punto donde se juntan las cartas abajo; tam = alto de carta"""
    if k <= 0.01 or a <= 0.01: return
    c = F.c; sx, sy, ro = _entrada(k); h = tam; w = tam * 0.62; ab = ease(max(0.0, min(1.0, abre)))
    _ob_sombra(c, x, y + 10, w * 0.9 * sx, w * 0.12, a * 0.7)
    c.save(); c.translate(x, y); c.rotate(ro); c.scale(sx, sy); c.push_group()
    for i in range(n):
        an = (i - (n - 1) / 2) * 0.24 * ab + 0.02 * math.sin(t * 1.5 + i)
        c.save(); c.rotate(an); c.translate(0, -h * 0.55)
        rrect(c, -w / 2 + 6, -h / 2 + 10, w, h, w * 0.08); c.set_source_rgba(0, 0, 0, 0.3); c.fill()       # sombra de cada carta
        if dorso:
            rrect(c, -w / 2, -h / 2, w, h, w * 0.08); c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, (0.92, 0.22, 0.26, 1)), (1, (0.62, 0.08, 0.14, 1))])); c.fill()
            rrect(c, -w / 2 + w * 0.08, -h / 2 + w * 0.08, w * 0.84, h - w * 0.16, w * 0.05); c.set_source_rgba(1, 0.85, 0.6, 0.7); c.set_line_width(w * 0.025); c.stroke()
        else:
            rrect(c, -w / 2, -h / 2, w, h, w * 0.08); c.set_source(lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, (1, 0.97, 0.9, 1)), (1, (0.9, 0.84, 0.72, 1))])); c.fill()
            c.save(); rrect(c, -w / 2 + w * 0.07, -h / 2 + w * 0.07, w * 0.86, h - w * 0.14, w * 0.05); c.clip()
            c.set_source_rgba(0.98, 0.93, 0.82, 1); c.paint(); _naipe_dibujo(c, i, w * 0.86, h - w * 0.14, t)
            for j in range(40): c.rectangle(-w / 2 + _ez(1, j + i) * w, -h / 2 + _ez(2, j + i * 3) * h, 2, 2); c.set_source_rgba(0.4, 0.3, 0.2, 0.18); c.fill()   # grano del papel
            c.restore()
            rrect(c, -w / 2 + w * 0.07, -h / 2 + w * 0.07, w * 0.86, h - w * 0.14, w * 0.05); c.set_source_rgba(0.25, 0.15, 0.1, 0.8); c.set_line_width(w * 0.018); c.stroke()
        rrect(c, -w / 2, -h / 2, w, h, w * 0.08); c.set_source_rgba(0.2, 0.12, 0.1, 1); c.set_line_width(w * 0.022); c.stroke()
        c.move_to(-w / 2 + w * 0.12, -h / 2 + 4); c.line_to(w / 2 - w * 0.12, -h / 2 + 4); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3); c.stroke()
        c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
globals()["naipes"] = _con_aire(_con_pop(naipes))

# ---------- 27 dic 2026 (director de arte): pantalla de nombre de 8 bits, tendero y futbolista, tarjeta de jugador, cancha, balón, sello ----------
# Paso 2d: el Short de esta noche (cola: "Zelda Link's Awakening: ¿Qué pasa si robas en la tienda?", Game Boy, RETRO) pide una pantalla
# de guardar de 8 bits donde el nombre se borra y se escribe letra por letra, un candado de 8 bits que se cierra y un tendero con mandil;
# el del 29 (Winning Eleven, PS2) pide una tarjeta de jugador grande con letras que cambian de lugar, cancha, balón, lista de alineación
# y un sello "SIN PERMISO" que cae. Todo inventado y genérico: ningún menú, letra, escudo, uniforme ni diseño de ningún juego.
#    pantalla_nombre(F, x=540, y=900, w=900, antes="TU", despues="THIEF", p=0→1, t=t, k=1, candado=0→1, titulo="ARCHIVO 1", letras=True)
#       recuadro de 8 bits con doble orilla, título, corazones, cuadrícula de letras con selector que salta a la letra que se escribe y cursor
#       que parpadea. p 0→0.35 borra "antes" (de atrás hacia adelante), 0.35→1 escribe "despues" letra por letra (cada letra hace "pop").
#       candado 0→0.5 baja el candado sobre el nombre; 0.5→1 se cierra con destello. Letra hecha de cuadros: en RETRO se ve como el juego.
#    candado(F, x, y, tam=200, cierra=1.0, t=t, k=1, a=1)          candado de píxeles suelto (arco que baja y se cierra).
#    persona(F, "tendero" | "futbolista", ...)   tendero: mandil con bolsa, paliacate y trapo al hombro. futbolista: playera con cuello en V,
#       franjas a los lados, número en el pecho (motor.DORSAL["n"] = "6"), short y tacos; prop="balon" para cualquier persona.
#    tarjeta_jugador(F, x, y, tam=640, nombre="R. LARCOS", brillan=(3, 6), cambia=0→1, numero="6", posicion="DEFENSA", col="cielo",
#       quien=None, t=t, k=1, a=1, gira=None, barras=(0.92, 0.8, 0.86))   tarjeta de menú de los 2000 inventada: marco plateado con bisel,
#       fondo azul con rayos, retrato (quien=lambda F, x, y, tam: persona(...); si no, un futbolista), 3 barras que se llenan, placa del nombre.
#       Las letras de 'brillan' (índices) brillan en amarillo y con cambia 0→1 intercambian su lugar por arriba y por abajo. Se mece sola.
#    escenario(F, t, "cancha")   estadio de noche: gradas con público que se mueve y flashes, 2 torres de luz que deslumbran, vallas de colores
#       sin letras y pasto cortado en franjas en perspectiva con líneas blancas y círculo central.
#    balon(F, x, y, tam=160, t=t, gira=1, k=1, a=1, estela=(dx, dy) o None, sombra_y=None)   balón de gajos que gira, con estela de velocidad.
#    sello(F, x, y, tam=560, texto="SIN PERMISO", p=0→1, col="rojo", t=t, a=1, rot=-0.16)   el sello baja grande, golpea (anillo, salpicadura,
#       temblor) y deja la tinta gastada; el mango se levanta después.
#    alineacion(F, x, y, w=900, nombres=None, p=0→1, t=t, k=1, a=1, resalta=None, titulo="ALINEACION")   lista de 11 filas que entran una por una
#       (sin nombres: 001…011), con número de posición de color y barrita.
#    sfx: ("letra8", t, vol) bip de 8 bits por letra · ("candado", t, vol) clic-clac · ("sello", t, vol) golpe sordo de sello ·
#         ("silbato", t, vol) silbatazo de árbitro · ("tribuna", t, vol) rugido de público (2.5 s).
DORSAL = {"n": "10"}

def _px_glifos(s):
    s = "".join(ch if ch == "Ñ" else unicodedata.normalize("NFD", ch)[0] for ch in str(s).upper())
    return [_MP_GL.get(ch, _MP_GL[" "]) for ch in s]

def _px_ancho(s, esc):
    L = _px_glifos(s); return max(0, (sum(len(g[0]) + 1 for g in L) - 1)) * esc

def _px_txt(c, s, x, y, esc, col, centro=True, sombra=(0.05, 0.04, 0.12, 1)):
    """texto de 'píxeles' hecho con cuadros (usa la letra de mundo_pixel); y = arriba de la letra; alto = 5 × esc"""
    if _NITIDO[0] is not None and c is _NITIDO[0][0] and esc < 2.2 * RETRO["pixel"]:   # letra chica en RETRO: nítida encima (si no, se deshace)
        o = _NITIDO[0][1]; o.set_matrix(c.get_matrix()); c = o
    L = _px_glifos(s); an = max(0, (sum(len(g[0]) + 1 for g in L) - 1)) * esc; x0 = x - an / 2 if centro else x
    for dx, cc in (((esc * 0.4, sombra),) if sombra else ()) + ((0, col),):
        q = x0
        for g in L:
            for j, f in enumerate(g):
                for i, v in enumerate(f):
                    if v == "1": c.rectangle(q + i * esc + dx, y + j * esc + dx, esc + 0.3, esc + 0.3)
            q += (len(g[0]) + 1) * esc
        c.set_source_rgba(*cc); c.fill()
    return an

def _marco8(c, x0, y0, w, h, u, fondo=(0.03, 0.03, 0.10)):
    """recuadro de 8 bits: esquinas recortadas, orilla blanca doble y fondo negro azulado"""
    def caja(m):
        c.move_to(x0 + m + u, y0 + m); c.line_to(x0 + w - m - u, y0 + m); c.line_to(x0 + w - m - u, y0 + m + u); c.line_to(x0 + w - m, y0 + m + u)
        c.line_to(x0 + w - m, y0 + h - m - u); c.line_to(x0 + w - m - u, y0 + h - m - u); c.line_to(x0 + w - m - u, y0 + h - m); c.line_to(x0 + m + u, y0 + h - m)
        c.line_to(x0 + m + u, y0 + h - m - u); c.line_to(x0 + m, y0 + h - m - u); c.line_to(x0 + m, y0 + m + u); c.line_to(x0 + m + u, y0 + m + u); c.close_path()
    caja(0); c.set_source_rgba(0.96, 0.96, 1, 1); c.fill()
    caja(u); c.set_source_rgba(0.35, 0.38, 0.62, 1); c.fill()
    caja(u * 1.6); c.set_source_rgba(0.96, 0.96, 1, 1); c.fill()
    caja(u * 2.2); c.set_source_rgba(*fondo, 1); c.fill()

def _candado_dibujo(c, x, y, s, cierra, t):
    """candado de píxeles centrado en (x, y) = centro del cuerpo; s = tamaño del cuadro de píxel"""
    sube = (1 - ease(max(0.0, min(1.0, cierra)))) * 5 * s
    oro, osc, luz = (1.0, 0.78, 0.22), (0.62, 0.38, 0.08), (1, 0.95, 0.6)
    for j in range(7):                                         # arco: dos postes y la parte de arriba (sube cuando está abierto)
        for i in (-4, -3, 3, 4):
            if i in (3, 4) and j > 4 and sube > s: continue
            c.rectangle(x + i * s - s / 2, y - (j + 4) * s - (sube if i < 0 or True else 0), s, s)
    for i in range(-3, 4): c.rectangle(x + i * s - s / 2, y - 11 * s - sube, s, s)
    c.set_source_rgba(0.75, 0.78, 0.88, 1); c.fill()
    for i in (-4, 3):
        for j in range(4, 11): c.rectangle(x + i * s - s / 2, y - j * s - sube, s * 0.4, s)
    c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    c.rectangle(x - 6 * s, y - 4 * s, 12 * s, 9 * s); c.set_source_rgba(*osc, 1); c.fill()          # cuerpo
    c.rectangle(x - 5.5 * s, y - 4 * s, 11 * s, 8 * s); c.set_source_rgba(*oro, 1); c.fill()
    c.rectangle(x - 5.5 * s, y - 4 * s, 11 * s, 1.2 * s); c.set_source_rgba(*luz, 1); c.fill()
    c.rectangle(x - 5.5 * s, y - 4 * s, 1.1 * s, 8 * s); c.fill()
    c.rectangle(x - 1 * s, y - 1.5 * s, 2 * s, 2 * s); c.rectangle(x - 0.5 * s, y + 0.5 * s, 1 * s, 2 * s); c.set_source_rgba(0.2, 0.12, 0.04, 1); c.fill()   # cerradura

def candado(F, x, y, tam=200, cierra=1.0, t=0.0, k=1.0, a=1.0):
    if k <= 0.01 or a <= 0.01: return
    c = F.c; sx, sy, ro = _entrada(k); c.save(); c.translate(x, y); c.rotate(ro); c.scale(sx, sy); c.push_group()
    _candado_dibujo(c, 0, 0, tam / 13.0, cierra, t); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def pantalla_nombre(F, x=540, y=900, w=900, antes="TU", despues="THIEF", p=0.0, t=0.0, lt=None, k=1.0, a=1.0, candado=0.0, titulo="ARCHIVO 1", letras=True, corazones=3):
    """pantalla de guardar/nombre de 8 bits inventada (ver el comentario de arriba). (x, y) = centro"""
    if k <= 0.01 or a <= 0.01: return
    c = F.c; u = w / 60.0; h = w * (1.12 if letras else 0.62); x0, y0 = -w / 2, -h / 2
    p = max(0.0, min(1.0, p)); antes, despues = str(antes).upper(), str(despues).upper()
    if p < 0.35: nom = antes[:max(0, len(antes) - int(math.floor(p / 0.35 * (len(antes) + 0.999))))]; nueva = -1
    else:
        q = (p - 0.35) / 0.65; nn = min(len(despues), int(math.floor(q * len(despues) + 0.999))); nom = despues[:nn]
        nueva = nn - 1; tl = q * len(despues) - (nn - 1)                    # 0→1 desde que entró la última letra
    sx, sy, ro = _entrada(k); cl = ease(max(0.0, min(1.0, (candado - 0.5) / 0.15))) if candado > 0.5 else 0.0
    tiembla = (math.sin(t * 70) * 6 * (1 - min(1, (candado - 0.5) / 0.25))) if 0.5 < candado < 0.75 else 0.0
    c.save(); c.translate(x + tiembla, y); c.rotate(ro); c.scale(sx, sy); c.push_group()
    c.rectangle(x0 + 3 * u, y0 + 4 * u, w, h); c.set_source_rgba(0, 0, 0, 0.45); c.fill()                     # sombra
    _marco8(c, x0, y0, w, h, u)
    _px_txt(c, titulo, 0, y0 + 4.2 * u, u * 0.9, (1, 0.85, 0.3, 1))
    for i in range(corazones):                                 # corazones de 8 bits
        hx0 = -w / 2 + 6 * u + i * 4.6 * u; hy0 = y0 + 11 * u
        for j, f in enumerate(("0110110", "1111111", "1111111", "0111110", "0011100", "0001000")):
            for ii, v in enumerate(f):
                if v == "1": c.rectangle(hx0 + ii * u * 0.55, hy0 + j * u * 0.55, u * 0.56, u * 0.56)
        c.set_source_rgba(1, 0.3, 0.35, 1); c.fill()
    # recuadro del nombre
    ny = y0 + 17 * u; nh = 15 * u
    c.rectangle(x0 + 5 * u, ny, w - 10 * u, nh); c.set_source_rgba(0.10, 0.12, 0.28, 1); c.fill()
    c.rectangle(x0 + 5 * u, ny + nh - 0.6 * u, w - 10 * u, 0.6 * u); c.set_source_rgba(0.35, 0.38, 0.62, 1); c.fill()
    e = u * 1.9; slot = 4 * e; n_ = max(len(antes), len(despues), 5); xs = -slot * (n_ - 1) / 2
    for i in range(n_):                                        # rayitas donde van las letras
        c.rectangle(xs + i * slot - 1.6 * e, ny + nh - 3.2 * u, 3.2 * e, 0.5 * u); c.set_source_rgba(0.55, 0.6, 0.9, 0.6); c.fill()
    for i, ch in enumerate(nom):
        es = e; col = (1, 1, 1, 1)
        if i == nueva and tl < 1.0: es = e * (1 + 0.45 * math.sin(math.pi * min(1, tl))); col = (1, 0.92, 0.35, 1)
        elif p >= 0.35 and nom == despues[:len(nom)] and len(nom) == len(despues): col = (1, 0.35, 0.38, 1) if int(t * 4) % 2 or p >= 1 else (1, 1, 1, 1)
        _px_txt(c, ch, xs + i * slot, ny + nh / 2 - 2.5 * es - 0.6 * u, es, col)
    if int(t * 3.2) % 2 == 0 and len(nom) < n_ and candado < 0.5:   # cursor que parpadea
        c.rectangle(xs + len(nom) * slot - 1.6 * e, ny + nh / 2 - 2.6 * e, 3.2 * e, 5 * e); c.set_source_rgba(1, 0.85, 0.3, 0.85); c.fill()
    if letras:                                                 # cuadrícula de letras con el selector
        ab = "ABCDEFGHIJKLMNOPQRSTUVWXYZ-."; cols = 7; gx = (w - 12 * u) / cols; gy = 6.2 * u; gy0 = ny + nh + 5 * u
        obj = nom[-1] if nom and p >= 0.35 else "A"; sel = ab.find(obj) if obj in ab else 0
        for i, ch in enumerate(ab):
            cx_ = x0 + 6 * u + gx * (i % cols + 0.5); cy_ = gy0 + gy * (i // cols)
            if i == sel:
                c.rectangle(cx_ - gx * 0.42, cy_ - 0.9 * u, gx * 0.84, 6.0 * u); c.set_source_rgba(1, 0.85, 0.3, 0.95 if int(t * 5) % 2 else 0.6); c.fill()
                _px_txt(c, ch, cx_, cy_, u * 0.85, (0.08, 0.05, 0.15, 1), sombra=None)
            else: _px_txt(c, ch, cx_, cy_, u * 0.85, (0.8, 0.84, 1, 1))
    c.save(); c.rectangle(x0, y0, w, h); c.clip()              # rayas de tele vieja
    for j in range(int(h / (u * 0.7))):
        if j % 2: c.rectangle(x0, y0 + j * u * 0.7, w, u * 0.35)
    c.set_source_rgba(0, 0, 0, 0.12); c.fill(); c.restore()
    if candado > 0.01:                                         # el candado baja y se cierra sobre el nombre
        cd = ease(min(1.0, candado / 0.5)); ly = ny + nh * 0.98 - (1 - cd) * (h * 0.7); s_ = u * 1.5
        _candado_dibujo(c, 0, ly, s_, cl, t)
        if 0.5 < candado < 0.7:
            fl = 1 - (candado - 0.5) / 0.2; c.rectangle(x0, y0, w, h); c.set_source_rgba(1, 1, 0.9, 0.55 * fl); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

# --- tendero y futbolista ---
OFICIOS.update(tendero=dict(ropa=hx("5FA8D9"), ropa2=hx("4A4060"), camisa=hx("F4EFE2"), som="paliacate", prop=None, piel="morena", pelo="negro"),
               futbolista=dict(ropa=hx("3F7BFF"), ropa2=hx("F4F6FB"), som=None, prop=None, piel="media", pelo="negro"))
_ROPA_NUEVA = set(_ROPA_NUEVA) | {"tendero", "futbolista"}
_ZAPATO.update(tendero=hx("5A3A2A"), futbolista=hx("1E1E2E"))
_ropa_nueva1 = _ropa_nueva
def _ropa_nueva(c, oficio, ropa, ropa2):
    lu, os_, li = _ob_tonos(ropa)
    if oficio == "tendero":                                    # mandil con bolsa y tirantes, trapo al hombro
        crema = (0.97, 0.94, 0.86)
        c.move_to(-13, -45); c.line_to(13, -45); c.line_to(16, -13); c.line_to(-16, -13); c.close_path(); c.set_source_rgba(*crema, 1); c.fill_preserve()
        c.set_source_rgba(0.7, 0.62, 0.5, 1); c.set_line_width(1.0); c.stroke()
        for sd in (-1, 1): c.move_to(sd * 11, -45); c.line_to(sd * 15, -56); c.set_source_rgba(*crema, 1); c.set_line_width(3); c.stroke()
        rrect(c, -8, -32, 16, 9, 2); c.set_source_rgba(0.86, 0.8, 0.68, 1); c.fill(); c.move_to(-8, -32); c.line_to(8, -32); c.set_source_rgba(0.6, 0.5, 0.38, 1); c.set_line_width(0.9); c.stroke()
        c.rectangle(-22, -27.5, 44, 3); c.set_source_rgba(0.86, 0.8, 0.68, 1); c.fill()
        for yy in (-41, -37): c.move_to(-12, yy); c.line_to(12, yy); c.set_source_rgba(0.85, 0.3, 0.3, 0.5); c.set_line_width(0.8); c.stroke()
        c.move_to(13, -56); c.line_to(22, -54); c.line_to(22, -38); c.line_to(17, -40); c.close_path(); c.set_source_rgba(1, 0.42, 0.42, 1); c.fill()   # trapo
        for yy in (-52, -47, -42): c.move_to(14, yy); c.line_to(22, yy + 1); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(1); c.stroke()
    elif oficio == "futbolista":                               # playera lisa: cuello en V, franjas a los lados y número (sin escudo ni marca)
        bl = (0.97, 0.98, 1)
        for sd in (-1, 1): c.rectangle(sd * 18.5 - 2, -56, 4, 44); c.set_source_rgba(*bl, 1); c.fill()
        c.move_to(-8, -56); c.line_to(0, -46); c.line_to(8, -56); c.set_source_rgba(*bl, 1); c.set_line_width(2.6); c.stroke()
        c.move_to(-22, -17); c.line_to(22, -17); c.set_source_rgba(*os_, 1); c.set_line_width(2); c.stroke()
        _px_txt(c, DORSAL.get("n", "10"), 0, -41, 2.3, (*bl, 1), sombra=(*os_, 1))
        c.move_to(-20, -50); c.curve_to(-16, -40, -16, -30, -19, -20); c.set_source_rgba(*lu, 0.5); c.set_line_width(1.5); c.stroke()
    else: _ropa_nueva1(c, oficio, ropa, ropa2)

_pe_sombrero2 = _pe_sombrero
def _pe_sombrero(c, som, lw, t, pelo):
    if som == "paliacate":                                     # paliacate rojo con puntos y nudo atrás
        hy = -74; P = _pieza
        P(c, lambda q: (q.move_to(-23, hy - 6), q.curve_to(-25, hy - 30, 25, hy - 30, 23, hy - 6), q.curve_to(10, hy - 11, -10, hy - 11, -23, hy - 6), q.close_path()), hx("E0414E")[:3], (-25, hy - 28, 25, hy - 6), lw=lw)
        for i, (dx, dy) in enumerate(((-12, -16), (-3, -20), (7, -17), (15, -12), (-17, -10), (2, -12))): c.arc(dx, hy + dy, 1.4, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
        sw = math.sin(t * 2.5) * 1.5
        for sd in (0, 1): P(c, lambda q, sd=sd: (q.move_to(21, hy - 10), q.line_to(31 + sd * 3, hy - 4 + sd * 7 + sw), q.line_to(28 + sd * 2, hy + 1 + sd * 7 + sw), q.close_path()), hx("C93440")[:3], (21, hy - 10, 34, hy + 9), lw=lw * 0.7, brillo=False)
    else: _pe_sombrero2(c, som, lw, t, pelo)

def _balon_dibujo(c, x, y, r, rot, a=1.0):
    c.save(); c.translate(x, y)
    c.arc(0, 0, r, 0, 6.3); c.set_source(rgrad(-r * 0.35, -r * 0.4, r * 0.1, r * 1.05, [(0, (1, 1, 1, a)), (0.7, (0.9, 0.92, 0.97, a)), (1, (0.62, 0.66, 0.78, a))])); c.fill()
    c.save(); c.arc(0, 0, r * 0.98, 0, 6.3); c.clip(); c.rotate(rot)
    def penta(cx, cy, rr, an0):
        for i in range(5):
            an = an0 + i * 2 * math.pi / 5; (c.move_to if i == 0 else c.line_to)(cx + rr * math.cos(an), cy + rr * math.sin(an))
        c.close_path()
    penta(0, 0, r * 0.3, -math.pi / 2); c.set_source_rgba(0.1, 0.1, 0.16, a); c.fill()
    for i in range(5):
        an = -math.pi / 2 + i * 2 * math.pi / 5; vx, vy = r * 0.3 * math.cos(an), r * 0.3 * math.sin(an)
        ox, oy = r * 0.86 * math.cos(an + math.pi / 5), r * 0.86 * math.sin(an + math.pi / 5)
        penta(ox, oy, r * 0.27, an + math.pi / 5 + math.pi); c.set_source_rgba(0.1, 0.1, 0.16, a); c.fill()
        c.move_to(vx, vy); c.line_to(vx * 2.0, vy * 2.0); c.set_source_rgba(0.35, 0.38, 0.5, a); c.set_line_width(r * 0.035); c.stroke()
    c.restore()
    c.arc(0, 0, r, 0, 6.3); c.set_source(rgrad(r * 0.3, r * 0.35, r * 0.2, r * 1.05, [(0, (0.1, 0.12, 0.3, 0)), (1, (0.1, 0.12, 0.3, 0.38 * a))])); c.fill()
    c.save(); c.translate(-r * 0.38, -r * 0.42); c.scale(r * 0.28, r * 0.17); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.75 * a); c.fill()
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(0.15, 0.16, 0.28, a); c.set_line_width(max(1.0, r * 0.05)); c.stroke()
    c.restore()

def balon(F, x, y, tam=160, t=0.0, gira=1.0, k=1.0, a=1.0, estela=None, sombra_y=None):
    if k <= 0.01 or a <= 0.01: return
    c = F.c; r = tam / 2 * _entrada(k)[0]
    if sombra_y is not None:
        d = max(0.0, sombra_y - y); _ob_sombra(c, x, sombra_y, r * (1.0 - min(0.6, d / 900)), r * 0.22, a * (1 - min(0.7, d / 900)))
    if estela:                                                 # líneas de velocidad detrás
        dx, dy = estela; L_ = math.hypot(dx, dy) + 1e-6; ux, uy = dx / L_, dy / L_
        for i, off in enumerate((-0.6, -0.2, 0.25, 0.65)):
            px, py = -uy * r * off, ux * r * off; ln = r * (1.6 + 0.6 * (i % 2)) * min(1.0, L_ / 300)
            c.move_to(x + px - ux * r * 0.9, y + py - uy * r * 0.9); c.line_to(x + px - ux * (r * 0.9 + ln), y + py - uy * (r * 0.9 + ln))
            c.set_source_rgba(1, 1, 1, 0.55 * a); c.set_line_width(r * 0.09); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _balon_dibujo(c, x, y, r, t * gira * 7.0, a)

_pe_prop_27 = _pe_prop
def _pe_prop(c, prop, x, y, lw, t, arriba=False):
    if prop == "balon": _balon_dibujo(c, x + 4, y - 6, 10, t * 0.8)
    else: _pe_prop_27(c, prop, x, y, lw, t, arriba)

# --- tarjeta de jugador ---
def tarjeta_jugador(F, x, y, tam=640, nombre="R. LARCOS", brillan=(3, 6), cambia=0.0, numero="6", posicion="DEFENSA", col="cielo",
                    quien=None, t=0.0, lt=None, k=1.0, a=1.0, gira=None, barras=(0.92, 0.8, 0.86)):
    """tarjeta de jugador inventada (ver el comentario de arriba). (x, y) = centro; tam = ancho"""
    if k <= 0.01 or a <= 0.01: return
    if lt is None: lt = t
    c = F.c; w = tam; h = tam * 1.38; b = _ob_col(col); lu, os_, li = _ob_tonos(b)
    an = (0.16 * math.sin(t * 1.3)) if gira is None else gira; sx, sy, ro = _entrada(k)
    _ob_sombra(c, x, y + h * 0.56, w * 0.5 * sx, w * 0.07, a * 0.8)
    c.save(); c.translate(x, y + 6 * math.sin(t * 1.7)); c.rotate(ro); c.scale(sx * math.cos(an), sy); c.transform(cairo.Matrix(1, 0.10 * math.sin(an), 0, 1, 0, 0)); c.push_group()
    R = w * 0.06
    rrect(c, -w / 2, -h / 2, w, h, R); c.set_source(lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, (0.97, 0.98, 1, 1)), (0.3, (0.62, 0.66, 0.76, 1)), (0.55, (0.95, 0.96, 1, 1)), (1, (0.45, 0.48, 0.6, 1))])); c.fill()
    m = w * 0.045; rrect(c, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, R * 0.7)
    c.set_source(lgrad(0, -h / 2, 0, h / 2, [(0, (*_mezcla(b, (0.02, 0.03, 0.15), 0.55), 1)), (1, (0.03, 0.04, 0.14, 1))])); c.fill()
    c.save(); rrect(c, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, R * 0.7); c.clip()
    for i in range(9):                                         # rayos de luz que giran despacio detrás del retrato
        a0 = i * 2 * math.pi / 9 + t * 0.25; c.move_to(0, -h * 0.12); c.arc(0, -h * 0.12, h, a0, a0 + 0.16); c.close_path(); c.set_source_rgba(*lu, 0.10); c.fill()
    for j in range(14):                                        # tramado diagonal
        c.move_to(-w + j * w * 0.16, h / 2); c.line_to(-w + j * w * 0.16 + h, -h / 2); c.set_source_rgba(1, 1, 1, 0.035); c.set_line_width(w * 0.03); c.stroke()
    c.arc(0, -h * 0.12, w * 0.34, 0, 6.3); c.set_source(rgrad(0, -h * 0.12, 0, w * 0.34, [(0, (*lu, 0.55)), (1, (*lu, 0))])); c.fill()
    # retrato
    py = -h * 0.02
    if quien: quien(F, w * 0.1, py, w * 0.58)
    else: persona(F, "futbolista", w * 0.1, py, w * 0.58, col=col, t=t, lt=lt, cara="contento", gesto="quieto", musculo=0.6)
    c.restore()
    c.save(); rrect(c, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, R * 0.7); c.clip()  # placa del nombre y barras
    ny = h * 0.08; c.rectangle(-w / 2, ny, w, h * 0.17); c.set_source(lgrad(0, ny, 0, ny + h * 0.17, [(0, (0.08, 0.1, 0.26, 0.96)), (1, (0.02, 0.03, 0.1, 0.96))])); c.fill()
    c.rectangle(-w / 2, ny, w, w * 0.012); c.set_source_rgba(*lu, 1); c.fill()
    for i, v in enumerate(barras[:3]):
        by = ny + h * 0.215 + i * h * 0.062; c.rectangle(-w * 0.36, by, w * 0.72, h * 0.03); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
        f_ = v * ease(max(0.0, min(1.0, (lt - 0.2 - i * 0.12) / 0.6))) if k >= 1 else 0.0
        c.rectangle(-w * 0.36, by, w * 0.72 * f_, h * 0.03); c.set_source(lgrad(-w * 0.36, 0, w * 0.36, 0, [(0, hx("3BE38A")), (1, hx("FFE53B"))])); c.fill()
        c.arc(-w * 0.42, by + h * 0.015, h * 0.014, 0, 6.3); c.set_source_rgba(*(hx(("FF5F6E", "3FA7FF", "FFC23A")[i])[:3]), 1); c.fill()
    c.restore()
    rrect(c, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, R * 0.7); c.set_source_rgba(0.2, 0.22, 0.35, 1); c.set_line_width(w * 0.012); c.stroke()
    q = (t * 0.35) % 1.6 - 0.3                                 # brillo que cruza el marco
    c.save(); rrect(c, -w / 2, -h / 2, w, h, R); c.clip(); c.move_to(-w + q * 2 * w, -h / 2); c.line_to(-w + q * 2 * w + w * 0.2, -h / 2); c.line_to(-w + q * 2 * w - w * 0.3, h / 2); c.line_to(-w + q * 2 * w - w * 0.5, h / 2); c.close_path()
    c.set_source_rgba(1, 1, 1, 0.22); c.fill(); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    # texto (encima, nítido): número, posición y nombre con letras que brillan y cambian de lugar
    tc = (1, 1, 1, a)
    texto(c, str(numero), -w * 0.30, -h * 0.36, w * 0.17, (*hx("FFE53B")[:3], a))
    texto(c, posicion, -w * 0.405, -h * 0.25, w * 0.052, (0.85, 0.9, 1, a), ancla="l")
    for i in range(4): _estrella_camino(c, -w * 0.38 + i * w * 0.062, -h * 0.20, w * 0.022); c.set_source_rgba(1, 0.85, 0.3, a * (1 if i < 3 else 0.35)); c.fill()
    s_ = min(w * 0.12, w * 0.86 / max(1, len(nombre)) / 0.68); slot = s_ * 0.68; x0 = -slot * (len(nombre) - 1) / 2; yb = ny + h * 0.085
    cm = ease(max(0.0, min(1.0, cambia))); i1, i2 = (list(brillan) + [None, None])[:2]
    for i, ch in enumerate(nombre):
        px, pyy = x0 + i * slot, yb; brilla = i in brillan
        if i1 is not None and i2 is not None and i in (i1, i2) and cm > 0:
            otro = i2 if i == i1 else i1; px = lerp(x0 + i * slot, x0 + otro * slot, cm); pyy = yb + (-1 if i == i1 else 1) * math.sin(math.pi * cm) * s_ * 1.3
        if brilla:
            g_ = 0.6 + 0.4 * math.sin(t * 6 + i)
            c.arc(px, pyy, s_ * 0.62, 0, 6.3); c.set_source(rgrad(px, pyy, 0, s_ * 0.62, [(0, (1, 0.9, 0.3, 0.55 * g_ * a)), (1, (1, 0.9, 0.3, 0))])); c.fill()
            texto(c, ch, px, pyy, s_, (*hx("FFE53B")[:3], a))
        else: texto(c, ch, px, pyy, s_, tc)
    c.restore()

# --- cancha de fútbol ---
_ESC_PAL.update(cancha=("060A24", "1C2C6A", "EAF4FF", "2A2F5E", "1E2350", "141838", "2E9E4C", "EFFFF0"))
def _es_cancha(F, c, g, t, x, piso, rep, loma, p):
    X0 = -500; top = piso - 820
    c.set_source(lgrad(0, top - 400, 0, top + 120, [(0, hx("060A24")), (1, hx("1C2C6A"))])); c.rectangle(X0, -900, W + 1000, piso + 900); c.fill()
    # gradas en 3 pisos con público
    for f, (y0, y1, vel) in enumerate(((top + 40, top + 300, 0.25), (top + 300, top + 560, 0.35), (top + 560, piso - 150, 0.45))):
        c.rectangle(X0, y0, W + 1000, y1 - y0); c.set_source(lgrad(0, y0, 0, y1, [(0, (*_mezcla(hx("2A2F6E")[:3], (0, 0, 0), 0.2 * (2 - f)), 1)), (1, (*hx("161A44")[:3], 1))])); c.fill()
        c.rectangle(X0, y1 - 14, W + 1000, 14); c.set_source_rgba(*hx("4A5296")[:3], 1); c.fill()
        r_ = 9 + 4 * f; filas = int((y1 - y0 - 20) / (r_ * 2.6))
        for j in range(filas):
            yy = y0 + 14 + r_ + j * r_ * 2.6
            for n, q in rep(r_ * 2.7, vel):
                v = _ez(f * 7 + j, n); col = hx(("FF5F6E", "FFD23F", "3FA7FF", "F4F6FB", "6BF178", "FF9A3D", "B07CFF")[int(v * 7) % 7])[:3]
                ola = max(0.0, math.sin(t * 2.2 - (q + x * vel) * 0.004 + j * 0.3)) * r_ * 0.9 * (v > 0.25)
                c.rectangle(q - r_ * 0.8, yy - ola + r_ * 0.4, r_ * 1.6, r_ * 1.4); c.set_source_rgba(*_mezcla(col, (0.05, 0.05, 0.2), 0.45), 1); c.fill()
                c.arc(q, yy - ola, r_ * 0.62, 0, 6.3); c.set_source_rgba(*_mezcla(PIEL[("clara", "media", "morena", "oscura")[int(v * 41) % 4]][:3], (0.1, 0.1, 0.3), 0.35), 1); c.fill()
                if _ez(f + 3, n * 3 + j) > 0.985 and (t * 3 + n * 0.37 + j) % 1.0 < 0.12:     # flash de cámara
                    g.arc(q, yy - ola, r_ * 3, 0, 6.3); g.set_source_rgba(1, 1, 1, 0.9); g.fill(); c.arc(q, yy - ola, r_ * 0.7, 0, 6.3); c.set_source_rgba(1, 1, 1, 1); c.fill()
    # torres de luz
    for sd in (-1, 1):
        tx = 540 + sd * 430 - x * 0.12; ty = top - 40
        c.rectangle(tx - 9, ty, 18, 300); c.set_source_rgba(*hx("2A2F5E")[:3], 1); c.fill()
        rrect(c, tx - 110, ty - 90, 220, 110, 10); c.set_source_rgba(*hx("3A4070")[:3], 1); c.fill()
        for i in range(4):
            for j in range(2):
                lx, ly = tx - 80 + i * 53, ty - 62 + j * 48; c.arc(lx, ly, 19, 0, 6.3); c.set_source_rgba(1, 1, 0.93, 1); c.fill(); g.arc(lx, ly, 55, 0, 6.3); g.set_source_rgba(1, 1, 0.85, 0.75); g.fill()
        c.move_to(tx - 100, ty + 10); c.line_to(tx + 100, ty + 10); c.line_to(540 + sd * 120, piso + 400); c.line_to(540 - sd * 520, piso + 400); c.close_path()
        c.set_source(lgrad(0, ty, 0, piso + 400, [(0, (1, 1, 0.9, 0.16)), (1, (1, 1, 0.9, 0))])); c.fill()
    # vallas de colores sin letras que corren
    vy = piso - 150
    for n, q in rep(280, 0.8):
        cc = hx(("FF5F6E", "3FA7FF", "FFD23F", "6BF178", "B07CFF")[n % 5])[:3]
        c.rectangle(q, vy, 272, 110); c.set_source(lgrad(q, 0, q + 272, 0, [(0, (*cc, 1)), (1, (*_mezcla(cc, (0, 0, 0.2), 0.4), 1))])); c.fill()
        u_ = (t * 0.6 + n * 0.2) % 1.0; c.rectangle(q + 272 * u_ - 30, vy, 40, 110); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
        for i in range(3): rrect(c, q + 30 + i * 80, vy + 35, 60, 40, 8); c.set_source_rgba(1, 1, 1, 0.85 if i == n % 3 else 0.35); c.fill()
    c.rectangle(X0, vy + 110, W + 1000, 40); c.set_source_rgba(*hx("12163A")[:3], 1); c.fill()
    # pasto cortado en franjas en perspectiva
    ys = [piso]; hh = 34
    while ys[-1] < H + 200: ys.append(ys[-1] + hh); hh *= 1.22
    for j in range(len(ys) - 1):
        c.rectangle(X0, ys[j], W + 1000, ys[j + 1] - ys[j]); c.set_source_rgba(*(hx("2FA650")[:3] if j % 2 else hx("27903F")[:3]), 1); c.fill()
    c.set_source(lgrad(0, piso, 0, H, [(0, (0.02, 0.05, 0.15, 0.35)), (0.4, (0, 0, 0, 0)), (1, (0, 0, 0.1, 0.25))])); c.rectangle(X0, piso, W + 1000, H + 900 - piso); c.fill()
    def P_(xx, yy):                                            # cancha en perspectiva: (x en metros-ish, profundidad 0..1) → pantalla
        z = 1 + 3.2 * yy; return 540 + (xx - x * 0.8) * z, piso + 30 + (H + 200 - piso) * (yy ** 1.25)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.96, 1, 0.96, 0.92)
    c.set_line_width(7); c.move_to(*P_(-1600, 0)); c.line_to(*P_(1600, 0)); c.stroke()
    c.set_line_width(9); c.move_to(*P_(0, 0)); c.line_to(*P_(0, 1)); c.stroke()
    for i in range(41):                                        # círculo central
        an = i / 40 * 2 * math.pi; xx, yy = P_(150 * math.cos(an), 0.38 + 0.2 * math.sin(an)); (c.move_to if i == 0 else c.line_to)(xx, yy)
    c.set_line_width(8); c.stroke()
    xx, yy = P_(0, 0.38); c.save(); c.translate(xx, yy); c.scale(1, 0.4); c.arc(0, 0, 16, 0, 6.3); c.restore(); c.fill()

# --- balón, sello y alineación ---
def sello(F, x, y, tam=560, texto="SIN PERMISO", p=1.0, col="rojo", t=0.0, a=1.0, rot=-0.16):
    if a <= 0.01 or p <= 0.0: return
    c = F.c; b = _ob_col(col, "rojo"); P0 = 0.35; w = tam; h = tam * 0.36
    if p < P0:                                                 # baja grande, con sombra que se acerca
        u = ease(p / P0); esc = 2.4 - 1.4 * u; al = 0.25 + 0.75 * u
        _ob_sombra(c, x, y + h * 0.3, w * 0.5 * (0.6 + 0.4 * u), h * 0.3, a * u * 0.8)
        c.save(); c.translate(x, y - (1 - u) * 260); c.rotate(rot * (1 + (1 - u))); c.scale(esc, esc)
        rrect(c, -w * 0.32, -h * 2.3, w * 0.64, h * 1.5, 22); c.set_source(lgrad(-w * 0.3, 0, w * 0.3, 0, [(0, hx("B97A45")), (1, hx("6E3F22"))])); c.fill()
        rrect(c, -w * 0.52, -h * 0.85, w * 1.04, h * 0.85, 12); c.set_source_rgba(0.2, 0.15, 0.2, al * a); c.fill()
        rrect(c, -w / 2, -h * 0.12, w, h * 0.24, 8); c.set_source_rgba(*b, al * a); c.fill()
        c.restore(); return
    q = (p - P0) / (1 - P0)
    c.save(); tb = max(0.0, 1 - q / 0.15) * 9; c.translate(x + tb * math.sin(t * 80), y + tb * math.cos(t * 67)); c.rotate(rot); c.push_group()
    rrect(c, -w / 2, -h / 2, w, h, h * 0.16); c.set_source_rgba(*b, 0.92); c.set_line_width(h * 0.09); c.stroke()
    rrect(c, -w / 2 + h * 0.13, -h / 2 + h * 0.13, w - h * 0.26, h - h * 0.26, h * 0.1); c.set_source_rgba(*b, 0.92); c.set_line_width(h * 0.035); c.stroke()
    font(c, h * 0.42); e = c.text_extents(texto); fs = h * 0.42 * min(1.0, (w - h * 0.5) / max(1, e.x_advance))
    globals()["texto"](c, texto, 0, 0, fs, (*b, 0.95))
    c.set_operator(cairo.OPERATOR_DEST_OUT)                    # tinta gastada: huecos al azar
    for i in range(70): c.arc(-w / 2 + _ez(11, i) * w, -h / 2 + _ez(12, i) * h, 2 + 7 * _ez(13, i), 0, 6.3); c.set_source_rgba(0, 0, 0, 0.55 + 0.45 * _ez(14, i)); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(a)
    if q < 0.3:                                                # anillo de golpe y salpicadura
        r_ = w * (0.55 + 0.6 * q / 0.3); c.save(); c.scale(1, 0.45); c.arc(0, 0, r_, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.6 * (1 - q / 0.3) * a); c.set_line_width(10); c.stroke()
        for i in range(12):
            an = i * 0.52 + 0.3; d = w * (0.5 + 0.25 * q / 0.3) * (0.8 + 0.4 * _ez(15, i)); c.arc(math.cos(an) * d, math.sin(an) * d * 0.5, 5 + 6 * _ez(16, i), 0, 6.3); c.set_source_rgba(*b, (1 - q / 0.3) * a); c.fill()
    if q < 0.55:                                               # el mango se levanta
        u = ease(q / 0.55); c.save(); c.translate(0, -u * 420); c.rotate(0.15 * u)
        rrect(c, -w * 0.32, -h * 2.3, w * 0.64, h * 1.5, 22); c.set_source(lgrad(-w * 0.3, 0, w * 0.3, 0, [(0, (0.73, 0.48, 0.27, 1 - u)), (1, (0.43, 0.25, 0.13, 1 - u))])); c.fill()
        rrect(c, -w * 0.52, -h * 0.85, w * 1.04, h * 0.85, 12); c.set_source_rgba(0.2, 0.15, 0.2, (1 - u) * a); c.fill()
        c.restore()
    c.restore()

def alineacion(F, x, y, w=900, nombres=None, p=1.0, t=0.0, k=1.0, a=1.0, resalta=None, titulo="ALINEACION", col="cielo"):
    """lista de alineación inventada; (x, y) = centro de arriba"""
    if k <= 0.01 or a <= 0.01: return
    nombres = nombres or [f"{i + 1:03d}" for i in range(11)]; n = len(nombres); fh = w * 0.105; b = _ob_col(col)
    c = F.c; sx, sy, ro = _entrada(k); c.save(); c.translate(x, y); c.rotate(ro); c.scale(sx, sy)
    rrect(c, -w / 2 + 10, 14, w, fh * (n + 1.3), 22); c.set_source_rgba(0, 0, 0, 0.4 * a); c.fill()
    rrect(c, -w / 2, 0, w, fh * (n + 1.3), 22); c.set_source(lgrad(0, 0, 0, fh * n, [(0, (0.07, 0.1, 0.3, 0.97 * a)), (1, (0.03, 0.04, 0.14, 0.97 * a))])); c.fill()
    rrect(c, -w / 2, 0, w, fh * 1.1, 22); c.set_source(lgrad(-w / 2, 0, w / 2, 0, [(0, (*b, a)), (1, (*_mezcla(b, (0.1, 0, 0.3), 0.5), a))])); c.fill()
    texto(c, titulo, 0, fh * 0.55, fh * 0.5, (1, 1, 1, a))
    pos_col = ["FFC23A"] + ["3FA7FF"] * 4 + ["3BE38A"] * 4 + ["FF5F6E"] * 2
    for i, nm in enumerate(nombres):
        e = max(0.0, min(1.0, p * n - i)); 
        if e <= 0: continue
        yy = fh * (1.2 + i); dx = (1 - ease(e)) * w * 0.4
        if i % 2: c.rectangle(-w / 2 + 8 + dx, yy, w - 16, fh); c.set_source_rgba(1, 1, 1, 0.05 * e * a); c.fill()
        if resalta is not None and i == resalta: rrect(c, -w / 2 + 8, yy + 2, w - 16, fh - 4, 10); c.set_source_rgba(1, 0.85, 0.3, (0.25 + 0.15 * math.sin(t * 6)) * a); c.fill()
        rrect(c, -w / 2 + 24 + dx, yy + fh * 0.16, fh * 0.95, fh * 0.68, 8); c.set_source_rgba(*hx(pos_col[i % len(pos_col)])[:3], e * a); c.fill()
        texto(c, str(i + 1), -w / 2 + 24 + fh * 0.475 + dx, yy + fh * 0.5, fh * 0.42, (0.05, 0.05, 0.15, e * a))
        texto(c, nm, -w / 2 + 60 + fh + dx, yy + fh * 0.5, fh * 0.52, (1, 1, 1, e * a), ancla="l")
        bw = w * 0.22 * (0.6 + 0.4 * _ez(21, i)); c.rectangle(w / 2 - 40 - w * 0.22 + dx, yy + fh * 0.42, w * 0.22, fh * 0.16); c.set_source_rgba(1, 1, 1, 0.12 * e * a); c.fill()
        c.rectangle(w / 2 - 40 - w * 0.22 + dx, yy + fh * 0.42, bw * e, fh * 0.16); c.set_source_rgba(*hx("3BE38A")[:3], e * a); c.fill()
    c.restore()

# --- sonidos ---
def _letra8():
    L = int(0.07 * SR); tt = np.arange(L) / SR; ph = 2 * np.pi * np.cumsum(np.where(tt < 0.03, 990.0, 1480.0)) / SR
    return np.sign(np.sin(ph)) * 0.42 * np.exp(-tt * 28)
def _candado_sfx():
    L = int(0.4 * SR); w = np.zeros(L)
    for t0, f0 in ((0.0, 2600), (0.12, 1800)):
        i0 = int(t0 * SR); tt = np.arange(L - i0) / SR; w[i0:] += (np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * 70) + 0.7 * _rng.standard_normal(L - i0) * np.exp(-tt * 140))
    return w / (np.abs(w).max() + 1e-9) * 0.7
def _sello_sfx():
    L = int(0.5 * SR); tt = np.arange(L) / SR
    w = np.sin(2 * np.pi * (70 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 12) + 0.6 * _rng.standard_normal(L) * np.exp(-tt * 45)
    return w / (np.abs(w).max() + 1e-9) * 0.85
def _silbato():
    L = int(0.75 * SR); tt = np.arange(L) / SR; f = 2900 + 120 * np.sign(np.sin(2 * np.pi * 28 * tt))
    env = np.minimum(1, tt / 0.02) * np.exp(-np.maximum(0, tt - 0.55) * 20)
    w = np.sin(2 * np.pi * np.cumsum(f) / SR) * env * 0.5 + 0.08 * _rng.standard_normal(L) * env
    return w * 0.6
def _tribuna():
    L = int(2.5 * SR); tt = np.arange(L) / SR; n = _rng.standard_normal(L)
    lp = np.convolve(n, np.ones(40) / 40, mode="same"); env = np.minimum(1, tt / 0.5) * np.exp(-np.maximum(0, tt - 1.6) * 3)
    w = lp * env * (1 + 0.3 * np.sin(2 * np.pi * 1.3 * tt)); return w / (np.abs(w).max() + 1e-9) * 0.5
SFX.update(letra8=_letra8, candado=_candado_sfx, sello=_sello_sfx, silbato=_silbato, tribuna=_tribuna)
for _fn in ("pantalla_nombre", "tarjeta_jugador", "alineacion", "candado"):
    globals()[_fn] = _con_aire(_con_pop(globals()[_fn]))
globals()["balon"] = _con_pop(balon)

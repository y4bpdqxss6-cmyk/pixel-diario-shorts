import math, cairo
W,H=1800,1000
INK=(0.07,0.07,0.14)
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def fillgrad(c,a,b,x0,y0,x1,y1):
    g=cairo.LinearGradient(x0,y0,x1,y1); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g)
def contorno(c,w=10): c.set_source_rgb(*INK); c.set_line_width(w); c.stroke_preserve()
def sombra(c,x,y,r):
    c.save(); c.translate(x,y); c.scale(1,0.2); g=cairo.RadialGradient(0,0,0,0,0,r); g.add_color_stop_rgba(0,0,0,0,0.55); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.arc(0,0,r,0,7); c.fill(); c.restore()
def ojo(c,x,y,r,mira=(3,0),col=(1,1,1)):
    c.arc(x,y,r,0,7); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(x+mira[0],y+mira[1],r*0.5,0,7); c.set_source_rgb(*INK); c.fill(); c.arc(x+mira[0]+r*0.2,y+mira[1]-r*0.25,r*0.17,0,7); c.set_source_rgb(1,1,1); c.fill()
def brazo(c,x0,y0,x1,y1,col):
    c.move_to(x0,y0); c.curve_to(x0,y0+30,x1-20,y1,x1,y1); c.set_source_rgb(*INK); c.set_line_width(16); c.set_line_cap(1); c.stroke()
    c.move_to(x0,y0); c.curve_to(x0,y0+30,x1-20,y1,x1,y1); c.set_source_rgb(*col); c.set_line_width(9); c.stroke()
    c.arc(x1,y1,15,0,7); c.set_source_rgb(*col); c.fill_preserve(); contorno(c,6); c.new_path()

# 1. GLITCH: bichito hecho de cubos, un ojo grande y uno chico, piezas que se desprenden
def glitch(c,cx,cy):
    sombra(c,cx,cy+170,130)
    c.save(); c.translate(cx,cy)
    cubos=[(-90,-60,180,170)]
    rr(c,-95,-70,190,180,34); fillgrad(c,(1,0.35,0.75),(0.55,0.15,0.85),-95,-70,95,110); c.fill_preserve(); contorno(c)
    # esquina "rota" en píxeles
    for (x,y,s) in ((70,-95,26),(102,-70,18),(118,-110,14),(-120,40,16),(-140,10,11)):
        rr(c,x,y,s,s,4); c.set_source_rgb(0.3,1,0.95) if s<20 else c.set_source_rgb(1,0.35,0.75); c.fill_preserve(); contorno(c,4); c.new_path()
    # franja glitch
    c.rectangle(-95,15,190,10); c.set_source_rgba(0.3,1,0.95,0.8); c.fill()
    ojo(c,-38,-12,36,(6,2)); ojo(c,42,-4,20,(3,1))
    c.move_to(-20,55); c.line_to(-5,45); c.line_to(10,58); c.line_to(25,46); c.line_to(40,56); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # antenas tipo cable
    c.move_to(-40,-70); c.curve_to(-50,-120,-90,-120,-95,-150); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.arc(-95,-152,12,0,7); c.set_source_rgb(0.3,1,0.95); c.fill_preserve(); contorno(c,5); c.new_path()
    for x in (-45,45):
        rr(c,x-22,105,44,48,12); c.set_source_rgb(0.45,0.12,0.7); c.fill_preserve(); contorno(c,7); c.new_path()
    brazo(c,92,20,150,-30,(1,0.35,0.75))
    c.restore()
# 2. PROFE CARTUCHO: cartucho veterano con lentes, cejas pobladas, bigote NO; curita y etiqueta rayada
def profe(c,cx,cy):
    sombra(c,cx,cy+180,130)
    c.save(); c.translate(cx,cy)
    c.move_to(-110,-150); c.line_to(80,-150); c.line_to(110,-120); c.line_to(110,150); c.line_to(-110,150); c.close_path()
    fillgrad(c,(0.62,0.66,0.74),(0.36,0.39,0.48),-110,-150,110,150); c.fill_preserve(); contorno(c)
    for y in (-140,-128,-116): c.move_to(-80,y); c.line_to(40,y); c.set_source_rgba(*INK,0.5); c.set_line_width(4); c.stroke()
    rr(c,-85,-95,170,150,14); fillgrad(c,(1,0.86,0.45),(1,0.62,0.25),-85,-95,85,55); c.fill_preserve(); contorno(c,7); c.new_path()
    # lentes
    for x in (-38,38):
        c.arc(x,-30,30,0,7); c.set_source_rgba(0.8,0.95,1,0.6); c.fill_preserve(); contorno(c,7); c.new_path()
        ojo(c,x,-28,14,(2,3))
    c.move_to(-8,-30); c.line_to(8,-30); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # cejas pobladas, una arriba (duda)
    c.move_to(-66,-72); c.curve_to(-50,-80,-25,-78,-12,-70); c.set_line_width(12); c.stroke()
    c.move_to(12,-84); c.curve_to(30,-96,55,-92,68,-82); c.stroke()
    c.move_to(-22,24); c.curve_to(-5,16,8,30,26,20); c.set_line_width(7); c.stroke()
    # curita
    c.save(); c.translate(70,80); c.rotate(-0.5); rr(c,-28,-10,56,20,8); c.set_source_rgb(1,0.82,0.7); c.fill_preserve(); contorno(c,4); c.restore(); c.new_path()
    for x in (-60,-30,0,30,60): c.rectangle(x-8,150,16,22); c.set_source_rgb(0.95,0.8,0.3); c.fill_preserve(); contorno(c,4); c.new_path()
    brazo(c,-110,10,-170,-50,(0.62,0.66,0.74))
    c.restore()
# 3. FLOPI: disquete con lentes de sol, sarcástico, chicle
def flopi(c,cx,cy):
    sombra(c,cx,cy+175,130)
    c.save(); c.translate(cx,cy); c.rotate(0.06)
    c.move_to(-120,-140); c.line_to(95,-140); c.line_to(120,-115); c.line_to(120,140); c.line_to(-120,140); c.close_path()
    fillgrad(c,(0.25,0.55,1),(0.12,0.25,0.75),-120,-140,120,140); c.fill_preserve(); contorno(c)
    rr(c,-60,-140,110,70,6); fillgrad(c,(0.85,0.88,0.95),(0.6,0.65,0.75),-60,-140,50,-70); c.fill_preserve(); contorno(c,7); c.new_path()
    rr(c,10,-128,28,48,4); c.set_source_rgb(0.2,0.25,0.4); c.fill()
    rr(c,-90,-30,180,150,10); c.set_source_rgb(0.97,0.97,1); c.fill_preserve(); contorno(c,7); c.new_path()
    for y in (90,105): c.move_to(-70,y); c.line_to(70,y); c.set_source_rgba(0.9,0.3,0.4,0.7); c.set_line_width(3); c.stroke()
    # lentes de sol
    rr(c,-82,-12,74,44,14); c.set_source_rgb(*INK); c.fill(); rr(c,8,-12,74,44,14); c.fill()
    c.rectangle(-10,0,20,8); c.fill()
    c.move_to(-70,-2); c.line_to(-45,-8); c.set_source_rgba(1,1,1,0.7); c.set_line_width(5); c.stroke()
    c.move_to(20,-2); c.line_to(45,-8); c.stroke()
    # sonrisa de lado + globo de chicle
    c.move_to(-25,60); c.curve_to(0,72,25,62,40,48); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.arc(52,62,22,0,7); c.set_source_rgb(1,0.55,0.8); c.fill_preserve(); contorno(c,5); c.new_path()
    for x in (-50,50):
        rr(c,x-20,138,40,40,12); c.set_source_rgb(0.12,0.2,0.55); c.fill_preserve(); contorno(c,7); c.new_path()
    brazo(c,120,10,175,-40,(0.25,0.55,1))
    c.restore()

def texto(c,t,x,y,size,col,bold=True):
    c.select_font_face("Inter",0,1 if bold else 0); c.set_font_size(size); e=c.text_extents(t); c.move_to(x-e.x_advance/2,y); c.set_source_rgb(*col); c.show_text(t)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
fillgrad(c,(0.05,0.04,0.13),(0.11,0.05,0.22),0,0,0,H); c.paint()
for i in range(1,16):
    z=i/15; y=690+(H-690)*z**2; c.set_source_rgba(0.3,0.55,1,0.15+0.4*z); c.set_line_width(1+2*z); c.move_to(0,y); c.line_to(W,y); c.stroke()
c.select_font_face("Inter",0,1); c.set_font_size(52); c.set_source_rgb(1,1,1); c.move_to(60,90); c.show_text("Compañero: 3 propuestas con más personalidad")
X=(330,900,1470)
glitch(c,X[0],470); profe(c,X[1],460); flopi(c,X[2],470)
info=[("GLITCH","Un error del juego que cobró vida.","Travieso, se rompe en píxeles","cuando algo lo sorprende.",(1,0.45,0.8)),
      ("PROFE CARTUCHO","Un cartucho veterano y sabelotodo.","Duda de todo con su ceja","levantada: \"¿Seguro?\".",(1,0.78,0.35)),
      ("FLOPI","Un disquete sarcástico y relajado.","Lentes de sol y chicle:","\"Eso ya lo sabía... creo\".",(0.45,0.7,1))]
for x,(n,a,b,d,col) in zip(X,info):
    texto(c,n,x,800,46,col); texto(c,a,x,848,26,(0.9,0.92,1),False); texto(c,b,x,884,26,(0.75,0.8,0.95),False); texto(c,d,x,918,26,(0.75,0.8,0.95),False)
s.write_to_png("comp2.png")
from PIL import Image; Image.open("comp2.png").convert("RGB").save("compañero-3-propuestas.jpg",quality=92)

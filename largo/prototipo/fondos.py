import cairo, math, random
W,H=1920,1080
def base(c, hue=(0.25,0.55,1.0), acc=(0.85,0.35,1.0), zoom=1.0):
    lg=cairo.LinearGradient(0,0,0,H); lg.add_color_stop_rgb(0,0.04,0.035,0.11); lg.add_color_stop_rgb(1,0.09,0.04,0.2); c.set_source(lg); c.paint()
    hor=560; cx=W/2
    rg=cairo.RadialGradient(cx,hor,0,cx,hor,900); rg.add_color_stop_rgba(0,*acc,0.30); rg.add_color_stop_rgba(1,0,0,0,0); c.set_source(rg); c.paint()
    for i in range(1,22):
        z=i/21; y=hor+(H-hor)*(z**2.2)
        c.set_source_rgba(*hue,0.2+0.5*z); c.set_line_width(1+2.5*z); c.move_to(0,y); c.line_to(W,y); c.stroke()
    for k in range(-26,27):
        c.set_source_rgba(*acc,0.3); c.set_line_width(1.5); c.move_to(cx+k*16,hor); c.line_to(cx+k*200,H); c.stroke()
    random.seed(7)
    for _ in range(140):
        x,y=random.uniform(0,W),random.uniform(0,hor-30); r=random.choice([2,3,5])
        c.set_source_rgba(0.6,0.85,1,random.uniform(0.2,0.7)); c.rectangle(x,y,r,r); c.fill()
def font(c,size,bold=True):
    c.select_font_face("Inter",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def text(c,t,x,y,size,col,anchor="l",glow=None,bold=True):
    font(c,size,bold); e=c.text_extents(t)
    xx = x if anchor=="l" else x-e.x_advance/2 if anchor=="c" else x-e.x_advance
    if glow:
        for w,a in ((16,0.12),(9,0.22),(4,0.4)):
            c.move_to(xx,y); c.text_path(t); c.set_source_rgba(*glow,a); c.set_line_width(w); c.stroke()
    c.move_to(xx,y); c.set_source_rgba(*col); c.show_text(t)
def wrap(c,t,size,maxw):
    font(c,size); out=[]; cur=""
    for w in t.split():
        p=(cur+" "+w).strip()
        if c.text_extents(p).x_advance>maxw and cur: out.append(cur); cur=w
        else: cur=p
    out.append(cur); return out
def rrect(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def progreso(c,i,n,names):
    pw=220; gap=24; tot=n*pw+(n-1)*gap; x0=(W-tot)/2
    for k in range(n):
        x=x0+k*(pw+gap); act=(k==i)
        rrect(c,x,1010,pw,44,22); c.set_source_rgba(*( (1,0.8,0.3,0.95) if act else (1,1,1,0.12) )); c.fill()
        text(c,names[k],x+pw/2,1040,20,(0.08,0.06,0.15,1) if act else (1,1,1,0.7),"c")
NOMBRES=["SUPER MARIO BROS. 3","PAC-MAN","POKÉMON"]
TIT=["Todo el juego es una obra de teatro","Tiene un nivel que nadie puede pasar","Su ballena pesa como cinco personas"]
COL=[((1,0.45,0.45),(1,0.75,0.3)),((1,0.85,0.2),(0.3,0.6,1)),((0.3,0.9,1),(1,0.45,0.6))]
VX,VY,VW,VH=679,40,562,1000
def segmento(i):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); base(c)
    a,b=COL[i]
    # marco con brillo para el video
    for w,al in ((40,0.10),(22,0.18),(10,0.35)):
        rrect(c,VX-6,VY-6,VW+12,VH+12,26); c.set_source_rgba(*a,al); c.set_line_width(w); c.stroke()
    rrect(c,VX-4,VY-4,VW+8,VH+8,24); c.set_source_rgba(*a,1); c.set_line_width(4); c.stroke()
    # panel izquierdo
    text(c,"CURIOSIDAD",120,330,40,(1,1,1,0.75))
    text(c,f"{i+1:02d}",112,520,200,(1,1,1,1),glow=a)
    for k,l in enumerate(wrap(c,NOMBRES[i],52,500)): text(c,l,120,620+k*62,52,(*b,1))
    # panel derecho
    text(c,"EL SECRETO",1330,330,34,(1,1,1,0.7))
    for k,l in enumerate(wrap(c,TIT[i],58,500)): text(c,l,1330,410+k*72,58,(1,1,1,1))
    text(c,"TU PIXEL DIARIO",1330,900,30,(0.6,0.85,1,0.9))
    s.write_to_png(f"seg{i}.png")
def puente(i):  # tarjeta antes de la curiosidad i
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); base(c)
    a,b=COL[i]
    text(c,f"CURIOSIDAD {i+1:02d}",W/2,380,56,(1,1,1,0.8),"c")
    text(c,NOMBRES[i],W/2,540,130,(1,1,1,1),"c",glow=a)
    text(c,TIT[i],W/2,650,52,(*b,1),"c")
    progreso(c,i,3,NOMBRES); s.write_to_png(f"puente{i}.png")
def final():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); base(c)
    text(c,"¿CUÁL TE SORPRENDIÓ MÁS?",W/2,470,96,(1,1,1,1),"c",glow=(0.3,0.8,1))
    for k,n in enumerate(NOMBRES): text(c,f"{k+1}. {n}",W/2,600+k*70,48,(1,0.8,0.35,1),"c")
    s.write_to_png("final.png")
for i in range(3): segmento(i); puente(i)
final()

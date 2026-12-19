import bpy, math, random, sys, os, time, numpy as np
from mathutils import Vector
A=sys.argv[1:]; ANCHO,MUES,SAL,TS=int(A[0]),int(A[1]),A[2],A[3:]; U=.1; FPS=24; DUR=6.0
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
RAIZ=bpy.data.objects.new('r',None); RAIZ.rotation_euler=(math.pi/2,0,0); RAIZ.scale=(U,)*3; col.objects.link(RAIZ)
def hexa(h): return tuple((((v/255)+.055)/1.055)**2.4 if v/255>.04045 else v/255/12.92 for v in ((h>>16)&255,(h>>8)&255,h&255))
MEZ=[]; MAT={}
def mat(c,rug=.38,met=0.0,emi=0.0,sub=0.0):                 # cada color: plano (8 bits) ↔ plástico de verdad
    k=(c,rug,met,emi,sub)
    if k in MAT: return MAT[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*hexa(c),1); b.inputs['Roughness'].default_value=rug; b.inputs['Metallic'].default_value=met; b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.15
    if emi: b.inputs['Emission Color'].default_value=(*hexa(c),1); b.inputs['Emission Strength'].default_value=emi
    if sub: b.inputs['Subsurface Weight'].default_value=sub; b.inputs['Subsurface Radius'].default_value=(.5,.5,.5); b.inputs['Subsurface Scale'].default_value=.4
    e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*hexa(c),1); x=N.new('ShaderNodeMixShader'); L.new(e.outputs[0],x.inputs[1]); L.new(b.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); MEZ.append(x); MAT[k]=m; return m
# cubito con cantos: 24 vértices
h,q=.5,.43; VC=[]
for ax in range(3):
    for s in (-1,1):
        for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)): v=[0,0,0]; v[ax]=s*h; v[(ax+1)%3]=a*q; v[(ax+2)%3]=b*q; VC.append(v)
VC=np.array(VC); FC=[tuple(range(i*4,i*4+4)) if i%2 else tuple(range(i*4+3,i*4-1,-1)) for i in range(6)]
for i in range(24):
    for j in range(i+1,24): pass
def _aristas():
    F=[]
    for a in range(3):
        for sa in(-1,1):
            for b in range(a+1,3):
                for sb in(-1,1):
                    c=3-a-b; A_=[i for i in range(24) if VC[i][a]==sa*h and np.sign(VC[i][b])==sb]; B_=[i for i in range(24) if VC[i][b]==sb*h and np.sign(VC[i][a])==sa]
                    A_.sort(key=lambda i:VC[i][c]); B_.sort(key=lambda i:VC[i][c]); F.append((A_[0],A_[1],B_[1],B_[0]))
    for sx in(-1,1):
        for sy in(-1,1):
            for sz in(-1,1): F.append(tuple(i for i in range(24) if tuple(np.sign(VC[i]))==(sx,sy,sz)))
    out=[]
    for f in F:
        p=VC[list(f)]; n=np.cross(p[1]-p[0],p[2]-p[0]); out.append(f if n@p.mean(0)>0 else f[::-1])
    return out
FC=[f if np.cross(VC[f[1]]-VC[f[0]],VC[f[2]]-VC[f[0]])@VC[list(f)].mean(0)>0 else f[::-1] for f in FC]+_aristas()
def vox(D,p=None,pos=(0,0,0),pr={}):
    """D = {(x,y,z): color}; solo los cubitos que se ven"""
    g=bpy.data.objects.new('g',None); col.objects.link(g); g.parent=p or RAIZ; g.location=pos; g.rotation_mode='ZYX'; C={}
    for (x,y,z),c in D.items():
        if any((x+a,y+b,z+d) not in D for a,b,d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))): C.setdefault(c,[]).append((x,y,z))
    for c,L_ in C.items():
        P=np.array(L_,float); V=(P[:,None,:]+VC[None]).reshape(-1,3); n=len(P); me=bpy.data.meshes.new('v'); F=[]; li=np.concatenate([np.array(f) for f in FC]); tot=np.array([len(f) for f in FC]); 
        loops=(li[None]+np.arange(n)[:,None]*24).ravel(); lt=np.tile(tot,n); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(loops)); me.loops.foreach_set('vertex_index',loops.astype(np.int32)); me.polygons.add(len(lt)); me.polygons.foreach_set('loop_start',np.concatenate([[0],np.cumsum(lt)[:-1]]).astype(np.int32)); me.update(calc_edges=True); me.materials.append(mat(c,**pr.get(c,{}))); o=bpy.data.objects.new('o',me); col.objects.link(o); o.parent=g
    return g
def sprite(filas,pal,fondo=lambda c:(-1,2),ox=None,tapa=None):
    n=len(filas); w=max(map(len,filas)); ox=w//2 if ox is None else ox; D={}
    for j,f in enumerate(filas):
        for i,ch in enumerate(f):
            if ch=='.': continue
            z0,z1=fondo(ch)
            for z in range(z0,z1): D[(i-ox,n-1-j,z)]=pal[ch] if (z==z1-1 or not tapa or ch not in tapa) else pal[tapa[ch]]
    return D
rd=random.Random(4)
# protagonista: la mascota del canal, en cubitos
PAL=dict(L=0xB9A4F5,D=0x10142E,C=0x3FE8FF,P=0x6A3FD0,O=0xFFD23F,M=0xFF6FC8,B=0x4F8BFF,N=0xFFA53F)
CAB=[".......O......",".......L......",".LLLLLLLLLLLL.","LLLLLLLLLLLLLL","LLDDDDDDDDDDLL","LLDDCCDDCCDDLL","LLDDCCDDCCDDLL","LLDDDDDDDDDDLL","LLDCDDDDDDCDLL","LLDDCCCCCCDDLL","LLDDDDDDDDDDLL","LLLLLLLLLLLLLL",".LLLLLLLLLLLL."]
CUE=["PPPPPPPP","PBPNPMPP","PPPPPPPP","PPPPPPPP","PPPPPPPP"]
em={0x3FE8FF:dict(emi=2.2),0xFFD23F:dict(emi=.5)}
def g0(p=None,pos=(0,0,0)): o=bpy.data.objects.new('g',None); col.objects.link(o); o.parent=p or RAIZ; o.location=pos; o.rotation_mode='ZYX'; return o
HE=g0(); cab=vox(sprite(CAB,PAL,lambda c:(-1,1) if c=='O' else (-5,6) if c in 'DC' else (-5,6),tapa={'D':'L','C':'L'}),HE,(0,7,0),em); vox(sprite(CUE,PAL,lambda c:(-3,3)),HE,(0,2,0))
pie=[vox({(x,y,z):(PAL['M'] if y==0 else PAL['L']) for x in range(3) for y in range(3) for z in range(-2,3 if y==0 else 1)},HE,(dx,0,0)) for dx in(-4,1)]
bra=[vox({(0,-y,z):(PAL['L'] if y<3 else PAL['M']) for y in range(5) for z in(-1,0)}|{(s*1,-y,z):PAL['M'] for y in(3,4) for z in(-1,0)},HE,(dx,6,0)) for s,dx in((-1,-6),(1,5))]
# enemigo: gelatina inventada
ge=vox(sprite(["....GGGG....","..GGGGGGGG..",".GGWWGGWWGG.",".GGWKGGWKGG.","GGGGGGGGGGGG","GGGGKKKKGGGG","GGGGGGGGGGGG","GGGGGGGGGGGG"],dict(G=0xFF7A3D,W=0xFFFFFF,K=0x2A1030),lambda c:(-5,5),tapa={'W':'G','K':'G'}),None,(-24,0,0),{0xFF7A3D:dict(rug=.12,sub=.5)})
# monedas
MO=["..YYYY..",".YYYYYY.","YYYHHYYY","YYHYYHYY","YYHYYHYY","YYYHHYYY",".YYYYYY.","..YYYY.."]
def moneda(x,y): return vox({(a,b-4,z):c for (a,b,z),c in sprite(MO,dict(Y=0xFFC21F,H=0xFFF2A0),lambda c:(-1,1)).items()},None,(x,y,0),{0xFFC21F:dict(met=.9,rug=.22),0xFFF2A0:dict(met=.6,rug=.2,emi=.3)})
# suelo
PAS,PAS2,TI,TI2,TI3=0x4FE08A,0x35B870,0x7A4BB8,0x663CA2,0x8F5ED0; D={}
X0,X1=-92,104
for x in range(X0,X1):
    hb=26+int(5*math.sin(x*.16)+3*math.sin(x*.41))
    for z in range(-46,13):
        for y in range(-hb,0):
            if z not in(-46,12) and y!=-1 and x not in(X0,X1-1): 
                if y>-3: D[(x,y,z)]=TI
                continue
            bor=y>=-3-((x*7)%5==0)-((x*3+z)%7==0); lad=(y//4+(0 if (y%4) else 0)); junta=(y%5==0) or ((x+(y//5%2)*5)%10==0 and z==12)
            D[(x,y,z)]=(PAS if (x//3+z//3)%2 else PAS2) if y==-1 else PAS if bor else (TI2 if junta else TI3 if rd.random()<.06 else TI)
vox(D)
def plat(x0,x1,top,esp=7,z0=-8,z1=9):
    D={}
    for x in range(x0,x1):
        for z in range(z0,z1):
            for y in range(top-esp,top):
                e=min(x-x0,x1-1-x); 
                if y<top-esp+max(0,3-e): continue
                D[(x,y,z)]=(0x5FD8FF if (x//3+z//3)%2 else 0x46BCEB) if y==top-1 else 0x5FD8FF if y==top-2 else (0x3B5FC4 if ((x-x0)%7==0 or (y-top)%5==0) else 0x4F7BE6)
    vox(D)
plat(12,44,24); plat(48,74,40)
# fondo: cerros escalonados, pinos, nubes, luna y estrellas
for cx,al,an_,z,c1,c2 in((-60,44,34,-34,0x3F4FB0,0x5A6BD0),(-14,58,44,-40,0x3A3F9C,0x525AC0),(40,48,38,-36,0x3F4FB0,0x5A6BD0),(86,64,42,-41,0x3A3F9C,0x525AC0)):
    D={}
    for y in range(al):
        w=int(an_*(1-(y/al)**1.6)); w-=w%3
        for x in range(-w,w+1):
            for zz in range(-3,4): D[(x,y,zz)]=0xEAF2FF if y>al-9-(x%3) else c2 if (x//4+y//4)%4==0 else c1
    vox(D,None,(cx,0,z))
for x,z,e in((-70,-18,1),(-40,-22,1.2),(2,-20,1),(34,-24,1.3),(66,-19,1),(90,-22,1.2),(-12,-25,1.1)):
    D={}; H_=int(26*e)
    for y in range(H_):
        r=1 if y<5 else max(0,int((H_-y)*.36)-(1 if (y%6)>3 else 0))
        for a in range(-r,r+1):
            for b in range(-r,r+1):
                if abs(a)+abs(b)<=r*1.45: D[(a,y,b)]=0x8A5A44 if y<5 else (0x1FA37A if y%6 else 0x2FC890)
    vox(D,None,(x,0,z))
nub=[]
for x,y,z in((-58,70,-24),(-22,86,-30),(20,78,-22),(58,92,-28),(92,74,-24)):
    D={}
    for cx,cy,r in((-8,0,5),(0,3,7),(8,1,5),(14,-1,3),(-14,-1,3)):
        for a in range(-r,r+1):
            for b in range(-2,r+1):
                for zz in range(-r,r+1):
                    if a*a+b*b+zz*zz<=r*r+1: D[(cx+a,cy+b,zz)]=0xFFFFFF if b>0 else 0xC9C4FF
    nub.append((vox(D,None,(x,y,z)),x))
LUN=g0(); vox({(a,b,z):(0xE9C86A if (a-4)**2+(b-3)**2<7 or (a+4)**2+(b+4)**2<5 else 0xFFE9A0) for a in range(-11,12) for b in range(-11,12) for z in range(-2,2) if a*a+b*b<125},LUN,(0,0,0),{0xFFE9A0:dict(emi=.9),0xE9C86A:dict(emi=.7)})
EST=g0(); vox({(rd.randint(-95,95),rd.randint(34,125),-rd.randint(0,10)):rd.choice((0xFFFFFF,0xBFE8FF,0xFFD0F0)) for _ in range(150)},EST,(0,0,-62),{c:dict(emi=3) for c in(0xFFFFFF,0xBFE8FF,0xFFD0F0)})
# trofeo: gema
gm={}
for y in range(-6,7):
    r=6-abs(y)
    for a in range(-r,r+1):
        for b in range(-r,r+1):
            if abs(a)+abs(b)<=r: gm[(a,y,b)]=0xFF5FB8 if a+y>0 else 0xD93A9A
GE=vox(gm,None,(66,52,0),{0xFF5FB8:dict(rug=.08,emi=.35),0xD93A9A:dict(rug=.08,emi=.25)})
# marcador con letra de píxeles
FU={'0':'757','1':0}; GL={'0':["111","101","101","101","111"],'1':["010","110","010","010","111"],'2':["111","001","111","100","111"],'3':["111","001","111","001","111"],'4':["101","101","111","001","001"],'5':["111","100","111","001","111"],'6':["111","100","111","101","111"],'7':["111","001","001","010","010"],'P':["111","101","111","100","100"],'U':["101","101","101","101","111"],'N':["110","101","101","101","101"],'T':["111","010","010","010","010"],'O':["111","101","101","101","111"],'S':["111","100","111","001","111"],' ':["000"]*5}
def letrero(s,c,p,x,y):
    D={}
    for k,ch in enumerate(s):
        for j,f in enumerate(GL[ch]):
            for i,v in enumerate(f):
                if v=='1': [D.__setitem__((k*4+i,4-j,z),c) for z in(0,1)]
    for (a,b,z) in [k for k in D if k[2]==0]: D.setdefault((a+1,b-1,-1),0x120A3A)
    return vox(D,p,(x,y,0),{c:dict(emi=1.0)})
HUD=g0(); letrero("PUNTOS",0xFFFFFF,HUD,0,0); NUM=[letrero(f"0{n}00",0xFFE14A,HUD,0,-8) for n in range(0,8)]
# movimiento: tiempo del juego (cámara lenta a medio salto)
SEG=[(0,.8,-52,0,-35,0,0),(.8,1.5,-35,0,-13,0,21),(1.5,1.9,-13,0,-5,0,0),(1.9,2.9,-5,0,23,24,25),(2.9,3.2,23,24,31,24,0),(3.2,3.9,31,24,55,40,17)]
def juego(t): return t if t<2.2 else 2.2+(t-2.2)*.26 if t<3.4 else 2.512+(t-3.4)
def donde(g):
    for a,b,x0,y0,x1,y1,h_ in SEG:
        if g<b: u=(g-a)/(b-a); return x0+(x1-x0)*u,y0+(y1-y0)*u+4*h_*u*(1-u),h_>0,u
    k=(g-3.9); return 55,40+9*abs(math.sin(k*6.2)),True,.5
CO=[]
for g in(1.15,2.15,2.4,2.65,3.05,3.4,3.7): x,y,_,_=donde(g); CO.append((moneda(x+3,y+13),g,x+3,y+13))
CH=[]                                                     # chispas y confeti
for k,(o,g,x,y) in enumerate(CO): CH+=[(vox({(0,0,0):0xFFF2A0},None,(0,0,0),{0xFFF2A0:dict(emi=2)}),g,x,y,i*math.pi/4,15,.32,0) for i in range(8)]
for i in range(60): c=rd.choice((0xFF5FB8,0x3FE8FF,0xFFD23F,0x4FE08A,0xB9A4F5)); CH.append((vox({(0,0,0):c}),4.15+.25*rd.random(),60,52,math.pi*(.15+.7*rd.random()),34+30*rd.random(),1.7,rd.uniform(-22,22)))
# mundo, luces y cámara
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; BG=w.node_tree.nodes['Background']
def luz(tipo,en,c,tam=1.0):
    d=bpy.data.lights.new('l',tipo); d.energy=en; d.color=hexa(c)
    if tipo=='AREA': d.size=tam
    if tipo=='SUN': d.angle=.04
    o=bpy.data.objects.new('l',d); col.objects.link(o); return o
def a_bl(v): return Vector((v[0]*U,-v[2]*U,v[1]*U))
def mira(o,p,q): p,q=a_bl(p),a_bl(q); o.location=p; o.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler(); return (q-p).length
SO=luz('SUN',6.5,0xFFE2B8); mira(SO,(-60,110,90),(0,0,0)); CA=luz('AREA',2600,0xC0B0FF,6); RE=luz('SUN',2.6,0xFF6FB0); mira(RE,(80,40,-70),(0,0,0))
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); col.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.clip_end=500; cd.dof.use_dof=True
cl=lambda x:max(0.,min(1.,x)); ea=lambda x:cl(x)**3*(cl(x)*(cl(x)*6-15)+10); mix=lambda a,b,u:a+(b-a)*u
def factor(t): return ea((t-2.15)/1.15)
def pon(t):
    m=factor(t); tq=math.floor(t*12+1e-6)/12 if m<.02 else t; g=juego(tq); x,y,aire,u=donde(g); red=(lambda v:round(v)) if m<.02 else (lambda v:v)
    for n in MEZ: n.inputs[0].default_value=m
    HE.location=(red(x),red(y),0); paso=int(g*10)%2; fin=g>3.9; br=math.sin(g*20)
    HE.rotation_euler=(0,mix(0,.30,m) if not fin else mix(0,.30,m)+.0,0); sq=1
    if m>.5 and not aire: sq=1+.04*math.sin(g*22)
    HE.scale=(1/sq,sq,1/sq)
    for i,p in enumerate(pie): p.location=((-4,1)[i]+(0 if aire else (2 if (paso+i)%2 else -1)),(0 if not aire else (1 if i else 0))+(1 if (not aire and (paso+i)%2) else 0),0)
    for i,b in enumerate(bra): s=1 if i else -1; b.rotation_euler=(0,0,s*(2.5 if fin or (aire and i) else .25)) if m>.02 else (0,0,math.pi if (aire and i) or fin else 0)
    q=int(tq*4)%2; ge.scale=(1.12,.82,1.12) if q else (1,1,1); ge.location=(-24+(int(tq*3)%3),0,0)
    n=0
    for o,gc,cx,cy in CO:
        ida=g>=gc; n+=ida; o.scale=(1e-4,)*3 if ida else (1,1,1); gi=tq*(5 if m>.02 else 0)
        o.rotation_euler=(0,gi,0)
        if m<.02: o.scale=(1e-4,)*3 if ida else ((1,.6,.25,.6)[int(tq*8)%4],1,1)
    for k,o in enumerate(NUM): o.scale=(1,1,1) if k==min(n,7) else (1e-4,)*3
    for o,gc,cx,cy,an,v,du,z in CH:
        k=(g-gc)
        if 0<=k<du: o.location=(cx+v*math.cos(an)*k*1.6,cy+v*math.sin(an)*k*1.6-(38*k*k if du>1 else 0),z*k+(3 if du<1 else 0)); o.rotation_euler=(k*5+an,k*7,an) if du>1 else (0,0,0); o.scale=(1.6*(1-.8*k/du),)*3
        else: o.scale=(1e-4,)*3
    for o,bx in nub: o.location.x=bx+red(t*3)
    GE.rotation_euler=(0,tq*1.8 if m>.02 else 0,0); GE.location.y=52+red(1.5*math.sin(t*4)); GE.scale=(1e-4,)*3 if g>4.1 else (1,1,1)
    # cámara: de frente y lejísimos (plana) → en esquina, de cerca
    fx=mix(x+4,x+2,m); fy=mix(mix(26,y*.75+18,cl(t-1.9)),y+14,m); az=mix(0,.62,m)-.16*cl((t-3.6)/2.4); el=mix(0,.33,m); d=math.exp(mix(math.log(1400),math.log(190),m)); alto=mix(128,118,m)
    P=(fx+d*math.sin(az)*math.cos(el),fy+d*math.sin(el),d*math.cos(az)*math.cos(el)); D_=mira(cam,P,(fx,fy,0)); cd.angle_y=2*math.atan(alto/2/d); cd.dof.focus_distance=D_; cd.dof.aperture_fstop=mix(60,.16,ea((m-.6)/.4)) if m>.6 else 200
    CA.location=a_bl((fx+60,fy+50,80)); CA.rotation_euler=(a_bl((fx,fy,0))-CA.location).to_track_quat('-Z','Y').to_euler()
    se,ce,sa,ca=math.sin(el),math.cos(el),math.sin(az),math.cos(az); hx_,hy_,hz_=mix(-31,-25.5,m),mix(40,38,m),14; HUD.rotation_mode='ZXY'; HUD.rotation_euler=(-el,az,0); HUD.location=(fx+ca*hx_-sa*se*hy_+sa*ce*hz_,fy+ce*hy_+se*hz_,-sa*hx_-ca*se*hy_+ca*ce*hz_); LUN.location=(fx+mix(20,-34,m),fy+mix(34,40,m),mix(-50,-58,m)); EST.location.x=fx*.6
    cA,cB=hexa(0x241A6E),hexa(0x3A1F8A); BG.inputs[0].default_value=(*[mix(a,b,m) for a,b in zip(cA,cB)],1); BG.inputs[1].default_value=mix(1,.75,m)
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=MUES; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.sample_clamp_indirect=4; cy.adaptive_threshold=.05; cy.caustics_reflective=cy.caustics_refractive=False
sc.render.use_persistent_data=True; sc.render.resolution_x=ANCHO; sc.render.resolution_y=ANCHO*16//9; sc.render.image_settings.file_format='PNG'; sc.view_settings.view_transform='Standard'
os.makedirs(SAL,exist_ok=True); N_=int(DUR*FPS); L_=[(i,i/FPS) for i in range(N_)] if TS==['todo'] else [(i,float(t)) for i,t in enumerate(TS)]
for i,t in L_:
    f=f'{SAL}/{i:04d}.png'
    if os.path.exists(f): continue
    pon(t); cy.samples=4 if factor(t)<.001 else MUES; sc.render.filepath=os.path.abspath(f); z=time.time(); bpy.ops.render.render(write_still=True); print('cuadro',i,round(time.time()-z,1),flush=True)

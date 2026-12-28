# -*- coding: utf-8 -*-
"""Fusion 360 natív, szerkeszthető Galaxy Tab 3 / CN1509 burkolat.
Nem importál STEP/STL fájlt. Az API saját vázlatai, kihúzásai,
kivágásai, loftjai és lekerekítései alkotják a modellt.
Minden tervezési méret milliméterben értendő.
"""
import math
import os
import tempfile
from datetime import datetime
import traceback

adsk = None
_APP = None
LOG_PATH = os.path.join(tempfile.gettempdir(), "Galaxy_Tab3_GT_P5220_V25_Fusion.log")

def _log(message):
    line = datetime.now().isoformat(timespec="seconds") + " | " + str(message)
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass
    try:
        if _APP is not None:
            _APP.log(line)
    except Exception:
        pass

_log("V2.5: Python modul betoltve")


# =====================================================================
# ITT MÓDOSÍTSD A MÉRETEKET – majd futtasd újra a szkriptet.
# =====================================================================
TABLET_X = 243.1
TABLET_Y = 176.1
TABLET_Z = 8.0
TABLET_R = 8.0                 # becsült tablet-sarok
DISPLAY_X = 217.55            # névleges aktív kijelző
DISPLAY_Y = 135.97
DISPLAY_CENTER_X = 0.0
DISPLAY_CENTER_Y = 0.0
WINDOW_X = 224.0
WINDOW_Y = 144.0
WINDOW_R = 2.5
BODY_X_MARGIN = 3.25          # tablet széle és külső burkolat között
BODY_TOP_MARGIN = 3.35
BODY_BOTTOM_MARGIN = 53.0    # USB port alatt, a külső burkolatig
BODY_Z = 40.0
SIDE_WALL = 2.0
FRONT_WALL = 2.8
BACK_THICKNESS = 3.0
SEAM_GAP = 0.2
REAR_RING = 12.0
TABLET_FRONT_CLEAR = 0.2
TABLET_SUPPORT_CLEAR = 0.2
TABLET_SIDE_CLEAR = 0.45
R_TOP = 9.0
R_BOTTOM = 71.0
R_FRONT_EDGE = 1.7
R_REAR_EDGE = 0.9
R_BACK_EDGE = 0.7
R_WINDOW_EDGE = 0.8
R_VENT_EDGE = 0.35
R_SCREW_EDGE = 0.25
USB_STRAIGHT = 40.0
VENT_DIAMETER = 4.0
VENT_COUNT = 13               # egy sorban, fent és lent
VENT_PITCH = 8.0
VENT_Z = 12.0
SIDE_SCREW_Z = 8.0
SIDE_SCREW_Y = 55.0
MODULE_X = 60.0
MODULE_Y = 20.0
MODULE_Z = 15.0               # becsült magasság, mérd meg!
MODULE_CENTER_Y = -49.0
MODULE_CENTER_X = 0.0
MODULE_BASE_Z = 5.0
MODULE_SHELF_MARGIN = 8.0
# GT-P5220 / P5200 / P5210 közös előlap, a fotóról becsült koordináták.
# X: középtől jobbra pozitív; Y: középtől felfelé pozitív.
# Vonalzós digitizerfotó: https://www.ciceksepeti.com/samsung-gt-p5200wktl-r06-dokunmatik-tablet-dokunmatigi-beyaz-ekran-ust-cami-kcm10142391
# Home kb. 16.5 x 5.7 mm; középpont (0,-80.5); érintőgombok +/-30 mm.
# Kamera/fényérzékelő becsült X: -29 és -21 mm, Y: +77..79 mm.
# Két szimmetrikus, a kijelzőnyílással EGYBEÉPÍTETT kiszélesedés.
# A szélesség a két függőleges átmenet tengelye közötti távolság.
CONTROL_OPENING_WIDTH = 94.0
CONTROL_OPENING_DEPTH = 14.0   # a kijelzőnyílás felső/alsó szélétől kifelé
CONTROL_TRANSITION_R = 6.5    # két ellenkező ív, érintőlegesen, 1 mm egyenessel
# A felső él gombjainak pontos osztása nem gyári méretrajzból származik.
# Bő, hátul nyitott hozzáférés, elöl a keret megmarad.
TOP_KEY_ACCESS = True
TOP_KEYS_X_MIN = -112.0
TOP_KEYS_X_MAX = -36.0
TOP_KEYS_R = 2.0
SHOW_REFERENCES = True
SHOW_CABLE_REFERENCE = False
# =====================================================================

NEW='new'; JOIN='join'; CUT='cut'
_STAGE='Indítás'

def _stage(name):
    global _STAGE
    _STAGE = name
    _log(name)



class Dimensions:
    """Számított méretek. A megadott konfigurációból épül fel minden test."""
    def __init__(self):
        self.tx=TABLET_X/2; self.ty=TABLET_Y/2
        self.a=self.tx+BODY_X_MARGIN
        self.y0=-self.ty-BODY_BOTTOM_MARGIN
        self.y1=self.ty+BODY_TOP_MARGIN
        self.zlo=BACK_THICKNESS+SEAM_GAP
        self.face=BODY_Z-FRONT_WALL
        self.tablet_top=self.face-TABLET_FRONT_CLEAR
        self.tablet_bottom=self.tablet_top-TABLET_Z
        self.support=self.tablet_bottom-TABLET_SUPPORT_CLEAR
        self.stop_top=self.tablet_top-1.2
        self.side_inner=self.tx+TABLET_SIDE_CLEAR
        self.side_outer=self.a-SIDE_WALL-.15
        self.shelf_half=MODULE_Y/2+MODULE_SHELF_MARGIN
        self.shelf_min=MODULE_CENTER_Y-self.shelf_half
        self.shelf_max=MODULE_CENTER_Y+self.shelf_half
        self.bottom_rail_min=-self.ty-7.95
        self.bottom_rail_max=-self.ty+3.05
        self.top_pad_min=self.ty-8.05
        self.top_pad_max=self.ty+.95
        self.rail_x=self.a-2.5
        self.chin_min=self.y0+14.5
        self.chin_max=self.bottom_rail_min
        self.lower_stop_y=-self.ty-TABLET_SIDE_CLEAR
        self.screw_y=SIDE_SCREW_Y
        self.validate()
        self.validate_controls()
    def validate(self):
        def req(ok,msg):
            if not ok: raise ValueError(msg)
        req(min(TABLET_X,TABLET_Y,TABLET_Z,WINDOW_X,WINDOW_Y,BODY_Z)>0,'A méretek legyenek pozitívak.')
        req(2*self.a<=256 and self.y1-self.y0<=256,'A burkolat nagyobb a P1S 256 mm-es asztalánál.')
        req(BODY_Z<=256,'A doboz mélysége túl nagy.')
        req(self.side_outer>self.side_inner,'Az oldalfal/tablet ráhagyás túl kicsi.')
        req(self.face>self.zlo and self.support>MODULE_BASE_Z+MODULE_Z+2,'Nincs elég hely a tápegység felett; növeld BODY_Z-t.')
        req(MODULE_BASE_Z>BACK_THICKNESS,'A modul alátámasztása túl alacsony.')
        req(abs(MODULE_CENTER_X)+MODULE_X/2+38<self.rail_x,'Nincs hely a modul két végén a kábeleknek.')
        req(self.bottom_rail_max<self.shelf_min and self.shelf_max<self.top_pad_min,'A modulpolc ütközik a tablet tartóival.')
        req(BODY_BOTTOM_MARGIN-SIDE_WALL>=USB_STRAIGHT+10,'Nincs elegendő egyenes kábelhely és fordulási ráhagyás.')
        req(R_BOTTOM>REAR_RING and R_TOP>SIDE_WALL and R_BOTTOM+R_TOP<self.y1-self.y0 and R_BOTTOM<self.a,'A sarokrádiuszok nem férnek el.')
        req(0<R_FRONT_EDGE<min(FRONT_WALL,SIDE_WALL) and 0<R_REAR_EDGE<SIDE_WALL,'A külső éllekerekítés túl nagy.')
        req(0<R_WINDOW_EDGE<FRONT_WALL and 0<R_BACK_EDGE<BACK_THICKNESS/2,'Élrádiusz túl nagy.')
        req(DISPLAY_X<=WINDOW_X and DISPLAY_Y<=WINDOW_Y and abs(DISPLAY_CENTER_X)+WINDOW_X/2+R_WINDOW_EDGE<self.tx and abs(DISPLAY_CENTER_Y)+WINDOW_Y/2+R_WINDOW_EDGE<self.ty,'A kijelzőnyílás nem fér el.')
        req(isinstance(VENT_COUNT,int) and VENT_COUNT>0 and VENT_PITCH>VENT_DIAMETER+2*R_VENT_EDGE,'Hibás szellőzőfurat-kiosztás.')
        req((VENT_COUNT-1)*VENT_PITCH/2+VENT_DIAMETER/2+R_VENT_EDGE<self.a-R_BOTTOM,'Az alsó szellőzők elérnék a sarkot.')
        req(VENT_Z>self.zlo+VENT_DIAMETER and VENT_Z+VENT_DIAMETER<self.face,'Szellőzőfurat túl közel van az élhez.')
        req(SIDE_SCREW_Z>self.zlo+3.2 and SIDE_SCREW_Z+3.2<self.support,'Az oldalsó rögzítőcsavar nem fér el.')
    def validate_controls(self):
        # Az összefüggő kivágás és a burkolat külső széle között maradjon anyag.
        w=CONTROL_OPENING_WIDTH
        h=CONTROL_OPENING_DEPTH
        r=CONTROL_TRANSITION_R
        cx=DISPLAY_CENTER_X
        cy=DISPLAY_CENTER_Y
        if not (0 < r and h > 2*r+.1 and w > 2*r+.1):
            raise ValueError("A két érintőleges ívnek és a köztes egyenesnek hely kell.")
        if abs(cx)+w/2+r+WINDOW_R+2 > abs(cx)+WINDOW_X/2:
            raise ValueError("A kiszélesedés túl közel van a kijelző sarkához.")
        if cy+WINDOW_Y/2+h+R_WINDOW_EDGE+R_FRONT_EDGE+2 > self.y1:
            raise ValueError("A felső kivágás túl közel kerül a külső peremhez.")
        if cy-WINDOW_Y/2-h < self.y0+3:
            raise ValueError("Az alsó kivágás túl közel kerül a külső peremhez.")
        if TOP_KEY_ACCESS:
            if not (-self.a+R_TOP < TOP_KEYS_X_MIN < TOP_KEYS_X_MAX < self.a-R_TOP):
                raise ValueError("A felső gombnyílás érinti a külső sarkot.")
            if TOP_KEYS_X_MAX-TOP_KEYS_X_MIN <= 2*TOP_KEYS_R:
                raise ValueError("A felső gombnyílás túl keskeny.")
            if min(self.face, self.tablet_top+.3)-self.tablet_bottom < TABLET_Z-.1:
                raise ValueError("A felső gombok helye nem fér el.")

    def p1s_centered_clearance(self):
        # Nominal 18 x 28 mm exclusion rectangle, centered part on 256 mm bed.
        # Check the corner of the excluded rectangle closest to the part center.
        left=(256-2*self.a)/2
        bottom=(256-(self.y1-self.y0))/2
        x=18-left; y=28-bottom
        if x<=0 or y<=0: return True
        if x>=R_BOTTOM or y>=R_BOTTOM: return False
        return math.hypot(R_BOTTOM-x,R_BOTTOM-y)-R_BOTTOM >= 7.0
    def outline(self,t):
        a=self.a-t; y0=self.y0+t; y1=self.y1-t
        return [(-a,y0),(a,y0),(a,y1),(-a,y1)],[R_BOTTOM-t,R_BOTTOM-t,max(1,R_TOP-t),max(1,R_TOP-t)]


def rect(x0,x1,y0,y1):
    return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]


def unit(p):
    d=math.hypot(*p); return (p[0]/d,p[1]/d)


def arc_points(pts,radii):
    """Sarkok egzakt érintőpontjai és közbenső ívpontja (konvex és konkáv)."""
    out=[]
    for i,p in enumerate(pts):
        last,nxt=pts[i-1],pts[(i+1)%len(pts)]
        u=unit((last[0]-p[0],last[1]-p[1]))
        v=unit((nxt[0]-p[0],nxt[1]-p[1]))
        theta=math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1])))
        r=radii[i]; d=r/math.tan(theta/2)
        bis=unit((u[0]+v[0],u[1]+v[1])); cr=r/math.sin(theta/2)
        c=(p[0]+bis[0]*cr,p[1]+bis[1]*cr)
        out.append(((p[0]+u[0]*d,p[1]+u[1]*d),
                    (c[0]-bis[0]*r,c[1]-bis[1]*r),
                    (p[0]+v[0]*d,p[1]+v[1]*d)))
    return out


# ---------------------------------------------------------------------
# CAD műveletsor: a Fusion API-tól független, pontos geometriai recept.
# ---------------------------------------------------------------------
def out(b,name,d,t,z0,z1,op):
    p,r=d.outline(t); b.polygon(name,p,r,z0,z1,op)


def box(b,name,x0,x1,y0,y1,z0,z1,op):
    b.polygon(name,rect(x0,x1,y0,y1),None,z0,z1,op)


def rounded(b,name,x0,x1,y0,y1,r,z0,z1,op):
    b.polygon(name,rect(x0,x1,y0,y1),[r]*4,z0,z1,op)


def near(v,w,tol=.03): return abs(v-w)<tol


def z_edges(z):
    return lambda v: near(v[2],z) and near(v[5],z)


def display_outline():
    """Egyetlen zárt profil: alsó és felső, azonos, érintőleges S-átmenetek."""
    x,y=DISPLAY_CENTER_X,DISPLAY_CENTER_Y
    l,r=x-WINDOW_X/2,x+WINDOW_X/2
    b,t=y-WINDOW_Y/2,y+WINDOW_Y/2
    a,c=x-CONTROL_OPENING_WIDTH/2,x+CONTROL_OPENING_WIDTH/2
    h=CONTROL_OPENING_DEPTH
    pts=[(l,b),(a,b),(a,b-h),(c,b-h),(c,b),(r,b),
         (r,t),(c,t),(c,t+h),(a,t+h),(a,t),(l,t)]
    k=CONTROL_TRANSITION_R
    radii=[WINDOW_R,k,k,k,k,WINDOW_R,WINDOW_R,k,k,k,k,WINDOW_R]
    return pts,radii


def add_top_key_opening(b,d):
    if TOP_KEY_ACCESS:
        # A hátulsó peremtől induló felső nyílás. Nem vágja át az előlapot.
        z0=d.zlo-3.0
        z1=d.face
        pts=rect(TOP_KEYS_X_MIN,TOP_KEYS_X_MAX,z0,z1)
        b.polygon_axis("Felső bekapcsoló és hangerő gombok hozzáférése","Y",
                       d.y1+1.0,d.ty-1.0,pts,[TOP_KEYS_R]*4,CUT)
    return b


def build_cover(b,d):
    out(b,'Előlap – külső forma',d,0,d.zlo,BODY_Z,NEW)
    b.fillet('Külső előlapi él',R_FRONT_EDGE,z_edges(BODY_Z))
    b.fillet('Hátsó perem él',R_REAR_EDGE,z_edges(d.zlo))
    out(b,'Belső üreg',d,SIDE_WALL,d.zlo-.3,d.face,CUT)
    x=DISPLAY_CENTER_X; y=DISPLAY_CENTER_Y
    pts,radii=display_outline()
    b.polygon('Kijelzőnyílás – ívelt gomb- és kamerakivágással',pts,radii,d.face-.4,BODY_Z+1,CUT)
    extent=WINDOW_Y/2+CONTROL_OPENING_DEPTH
    b.fillet('Összefüggő kijelzőnyílás külső éle',R_WINDOW_EDGE,
             lambda v: z_edges(BODY_Z)(v) and v[0]>=x-WINDOW_X/2-1 and v[3]<=x+WINDOW_X/2+1
             and v[1]>=y-extent-1 and v[4]<=y+extent+1)
    for x in (-65,-35,35,65):
        box(b,'Alsó merevítő '+str(x),x-1,x+1,d.chin_min,d.chin_max,d.face-3.4,d.face+.2,JOIN)
    for s,side in ((-1,'bal'),(1,'jobb')):
        b.circles('M3 átmenő furatok '+side,'X',s*(d.a+1.5),s*(d.a-5.5),[(y,SIDE_SCREW_Z,1.7) for y in (-d.screw_y,d.screw_y)])
        for y in (-d.screw_y,d.screw_y):
            b.cone('M3 csavarsüllyesztés '+side+' '+str(y),'X',s*(d.a+.1),s*(d.a-1.5),y,SIDE_SCREW_Z,3.3,1.7)
    vent=[((i-(VENT_COUNT-1)/2)*VENT_PITCH,VENT_Z,VENT_DIAMETER/2) for i in range(VENT_COUNT)]
    for y,s,side in ((d.y0,-1,'alsó'),(d.y1,1,'felső')):
        b.circles('Szellőzés '+side,'Y',y+s,y-s*(SIDE_WALL+3.3),vent)
    b.fillet('Szellőzők külső pereme',R_VENT_EDGE,lambda v: near(v[1],v[4]) and (near(v[1],d.y0) or near(v[1],d.y1)) and v[2]>VENT_Z-VENT_DIAMETER/2-1 and v[5]<VENT_Z+VENT_DIAMETER/2+1)
    b.fillet('Csavarfuratok külső pereme',R_SCREW_EDGE,lambda v: near(v[0],v[3]) and near(abs(v[0]),d.a) and v[2]>SIDE_SCREW_Z-4 and v[5]<SIDE_SCREW_Z+4)
    add_top_key_opening(b,d)
    return b


def build_back(b,d):
    out(b,'Hátlap külső forma',d,0,0,BACK_THICKNESS,NEW)
    b.fillet('Fal felőli külső él',R_BACK_EDGE,z_edges(0))
    b.fillet('Előlap felőli külső él',R_BACK_EDGE,z_edges(BACK_THICKNESS))
    out(b,'Anyagtakarékos nyitott közép',d,REAR_RING,-1,BACK_THICKNESS+1,CUT)
    for s,side in ((-1,'bal'),(1,'jobb')):
        a,c=(36,d.rail_x) if s==1 else (-d.rail_x,-36)
        box(b,'Alsó kereszttartó '+side,a,c,d.bottom_rail_min,d.bottom_rail_max,0,BACK_THICKNESS,JOIN)
    box(b,'CN1509 szerelőhíd',-d.rail_x,d.rail_x,d.shelf_min,d.shelf_max,0,BACK_THICKNESS,JOIN)
    # A nyílások a modul széleitől legalább 15 mm-re kezdődnek.
    for s in (-1,1):
        a,c=(MODULE_CENTER_X+MODULE_X/2+15,d.rail_x-18) if s==1 else (-d.rail_x+18,MODULE_CENTER_X-MODULE_X/2-15)
        if c-a>8:
            rounded(b,'Szerelőhíd könnyítés '+str(s),a,c,MODULE_CENTER_Y-11,MODULE_CENTER_Y+11,4,-1,BACK_THICKNESS+1,CUT)
    for s,side in ((-1,'bal'),(1,'jobb')):
        for y in (-d.screw_y,d.screw_y):
            a,c=(d.a-14.5,d.a-SIDE_WALL-.25) if s==1 else (-d.a+SIDE_WALL+.25,-d.a+14.5)
            box(b,'Oldalsó csavarbak '+side+' '+str(y),a,c,y-7,y+7,BACK_THICKNESS-.2,d.support,JOIN)
            a,c=(d.side_inner,d.side_outer) if s==1 else (-d.side_outer,-d.side_inner)
            box(b,'Oldalsó tabletütköző '+side+' '+str(y),a,c,y-5,y+5,d.support-.3,d.stop_top,JOIN)
        b.circles('M3 előfuratok '+side,'X',s*(d.a-2.5),s*(d.a-11),[(y,SIDE_SCREW_Z,1.35) for y in (-d.screw_y,d.screw_y)])
    for x in (-84,84):
        box(b,'Alsó teherhordó bak '+str(x),x-11,x+11,d.bottom_rail_min,d.bottom_rail_max,BACK_THICKNESS-.1,d.support,JOIN)
        box(b,'Alsó tabletütköző '+str(x),x-11,x+11,-d.ty-4.95,d.lower_stop_y,d.support-.3,d.stop_top,JOIN)
    for x in (-80,80):
        box(b,'Felső támasz '+str(x),x-9,x+9,d.top_pad_min,d.top_pad_max,BACK_THICKNESS-.1,d.support,JOIN)
    for y in (MODULE_CENTER_Y-MODULE_Y/2+1,MODULE_CENTER_Y+MODULE_Y/2-1):
        box(b,'CN1509 panel éltámasz '+str(y),MODULE_CENTER_X-MODULE_X/2+3,MODULE_CENTER_X+MODULE_X/2-3,y-1,y+1,BACK_THICKNESS-.1,MODULE_BASE_Z,JOIN)
    for x in (MODULE_CENTER_X-(MODULE_X/2-11),MODULE_CENTER_X+(MODULE_X/2-11)):
        for y in (d.shelf_min+4,d.shelf_max-4):
            rounded(b,'Kötegelő nyílás',x-3,x+3,y-1.5,y+1.5,.9,-1,BACK_THICKNESS+1,CUT)
        box(b,'Kötegelő hátoldali süllyesztés',x-3.5,x+3.5,d.shelf_min+2.5,d.shelf_max-2.5,-1,1.1,CUT)
    screws=[(x,y,2.2) for x in (-45,45) for y in (d.y0+6.5,d.y1-6)]
    b.circles('Fali rögzítőfuratok','Z',-1,BACK_THICKNESS+1,screws)
    for i,(x,y,r) in enumerate(screws,1):
        b.cone('Fali süllyesztés '+str(i),'Z',BACK_THICKNESS-2.1,BACK_THICKNESS+.1,x,y,2.1,4.3)
    return b


def build_tablet(b,d):
    rounded(b,'Tablet befoglaló test – becsült',-d.tx,d.tx,-d.ty,d.ty,TABLET_R,d.tablet_bottom,d.tablet_top,NEW)
    return b


def build_screen(b,d):
    x=DISPLAY_CENTER_X; y=DISPLAY_CENTER_Y
    rounded(b,'Kijelző aktív felület – becsült',x-DISPLAY_X/2,x+DISPLAY_X/2,y-DISPLAY_Y/2,y+DISPLAY_Y/2,1,d.tablet_top,d.tablet_top+.1,NEW)
    return b


def build_module(b,d):
    box(b,'CN1509 befoglaló – magasság becsült',MODULE_CENTER_X-MODULE_X/2,MODULE_CENTER_X+MODULE_X/2,MODULE_CENTER_Y-MODULE_Y/2,MODULE_CENTER_Y+MODULE_Y/2,MODULE_BASE_Z,MODULE_BASE_Z+MODULE_Z,NEW)
    return b


def build_cable(b,d):
    box(b,'USB kábel szabad tér – referencia',-10,10,d.y0+3.5,-d.ty,d.tablet_bottom-7,d.face-.4,NEW)
    return b


# ---------------------------------------------------------------------
# Natív Fusion API adapter. Csak a Fusion beépített adsk csomagja kell.
# ---------------------------------------------------------------------
def mm(value):
    return adsk.core.ValueInput.createByString('{:.9g} mm'.format(value))


def point(x,y,z):
    return adsk.core.Point3D.create(x/10,y/10,z/10)


def axis_vec(axis):
    return adsk.core.Vector3D.create(*{'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[axis])


def model_point(axis,p,a,b):
    return point(*{'X':(p,a,b),'Y':(a,p,b),'Z':(a,b,p)}[axis])


class FusionBuilder:
    def __init__(self,comp):
        self.comp=comp
        self.planes={}
        fo=adsk.fusion.FeatureOperations
        self.ops={NEW:fo.NewBodyFeatureOperation,JOIN:fo.JoinFeatureOperation,CUT:fo.CutFeatureOperation}

    def body(self):
        if self.comp.bRepBodies.count!=1:
            raise RuntimeError('Egyetlen test helyett {} test jött létre.'.format(self.comp.bRepBodies.count))
        b=self.comp.bRepBodies.item(0)
        if not b.isValid or not b.isSolid:
            raise RuntimeError('A test nem érvényes szilárdtest.')
        return b

    def plane(self,axis,p):
        base={'X':self.comp.yZConstructionPlane,'Y':self.comp.xZConstructionPlane,'Z':self.comp.xYConstructionPlane}[axis]
        if abs(p)<1e-10: return base
        key=(axis,round(p,7))
        if key in self.planes: return self.planes[key]
        dot=base.geometry.normal.dotProduct(axis_vec(axis))
        if abs(dot)<.99: raise RuntimeError('Váratlan síkirány.')
        inp=self.comp.constructionPlanes.createInput()
        if not inp.setByOffset(base,mm(p/dot)): raise RuntimeError('Síkeltolás sikertelen.')
        pl=self.comp.constructionPlanes.add(inp)
        if not pl: raise RuntimeError('Nem jött létre a segédsík.')
        pl.name='{} = {:.3f} mm'.format(axis,p)
        pl.isLightBulbOn=False
        self.planes[key]=pl
        return pl

    def skpoint(self,sk,axis,p,a,b):
        q=sk.modelToSketchSpace(model_point(axis,p,a,b))
        if abs(q.z)>1e-5: raise RuntimeError('Pont nincs a vázlatsíkban.')
        return adsk.core.Point3D.create(q.x,q.y,0)

    def sketch(self,label,axis,p,pts=None,radii=None,circles=()):
        sk=self.comp.sketches.add(self.plane(axis,p))
        if not sk: raise RuntimeError('Vázlat létrehozása sikertelen.')
        sk.name=label+' – vázlat'
        sk.isComputeDeferred=True
        try:
            def sp(q): return self.skpoint(sk,axis,p,*q)
            lines=sk.sketchCurves.sketchLines
            if pts and not radii:
                first=lines.addByTwoPoints(sp(pts[0]),sp(pts[1]))
                prev=first
                for q in pts[2:]: prev=lines.addByTwoPoints(prev.endSketchPoint,sp(q))
                lines.addByTwoPoints(prev.endSketchPoint,first.startSketchPoint)
            elif pts:
                arcs=[]
                for a,m,b in arc_points(pts,radii):
                    pa,pm,pb=sp(a),sp(m),sp(b)
                    ar=sk.sketchCurves.sketchArcs.addByThreePoints(pa,pm,pb)
                    if not ar: raise RuntimeError('Nem jött létre a sarokív.')
                    st,en=ar.startSketchPoint,ar.endSketchPoint
                    if st.geometry.distanceTo(pa)>en.geometry.distanceTo(pa): st,en=en,st
                    arcs.append((st,en))
                for i,(_,en) in enumerate(arcs): lines.addByTwoPoints(en,arcs[(i+1)%len(arcs)][0])
            for a,b,r in circles:
                sk.sketchCurves.sketchCircles.addByCenterRadius(sp((a,b)),r/10)
        finally: sk.isComputeDeferred=False
        return sk

    @staticmethod
    def profiles(sk,expected):
        n=sk.profiles.count
        if n!=expected: raise RuntimeError('{}: {} profil, várt {}'.format(sk.name,n,expected))
        if n==1: return sk.profiles.item(0)
        coll=adsk.core.ObjectCollection.create()
        for i in range(n): coll.add(sk.profiles.item(i))
        return coll

    def extrude(self,label,sk,axis,p0,p1,op,expected):
        ex=self.comp.features.extrudeFeatures
        inp=ex.createInput(self.profiles(sk,expected),self.ops[op])
        sign=(p1-p0)*sk.xDirection.crossProduct(sk.yDirection).dotProduct(axis_vec(axis))
        if abs(sign)<1e-8: raise RuntimeError('Hibás kihúzási irány.')
        direction=adsk.fusion.ExtentDirections.PositiveExtentDirection if sign>0 else adsk.fusion.ExtentDirections.NegativeExtentDirection
        ext=adsk.fusion.DistanceExtentDefinition.create(mm(abs(p1-p0)))
        if not inp.setOneSideExtent(ext,direction): raise RuntimeError('Kihúzás beállítása sikertelen.')
        if op==CUT: inp.participantBodies=[self.body()]
        f=ex.add(inp)
        if not f: raise RuntimeError('Kihúzás/kivágás sikertelen.')
        f.name=label; sk.isLightBulbOn=False
        self.body()

    def polygon(self,label,pts,radii,z0,z1,op):
        _stage(self.comp.name+' / '+label)
        sk=self.sketch(label,'Z',z0,pts,radii)
        self.extrude(label,sk,'Z',z0,z1,op,1)

    def polygon_axis(self,label,axis,p0,p1,pts,radii,op):
        _stage(self.comp.name+' / '+label)
        sk=self.sketch(label,axis,p0,pts,radii)
        self.extrude(label,sk,axis,p0,p1,op,1)

    def circles(self,label,axis,p0,p1,circles):
        _stage(self.comp.name+' / '+label)
        sk=self.sketch(label,axis,p0,circles=circles)
        self.extrude(label,sk,axis,p0,p1,CUT,len(circles))

    def cone(self,label,axis,p0,p1,a,b,r0,r1):
        _stage(self.comp.name+' / '+label)
        s0=self.sketch(label+' kezdő',axis,p0,circles=[(a,b,r0)])
        s1=self.sketch(label+' vég',axis,p1,circles=[(a,b,r1)])
        feats=self.comp.features.loftFeatures
        inp=feats.createInput(self.ops[CUT]); inp.isSolid=True
        inp.loftSections.add(self.profiles(s0,1)); inp.loftSections.add(self.profiles(s1,1))
        f=feats.add(inp)
        if not f: raise RuntimeError('Süllyesztés sikertelen.')
        f.name=label; s0.isLightBulbOn=False; s1.isLightBulbOn=False
        self.body()

    def fillet(self,label,r,predicate):
        _stage(self.comp.name+' / '+label)
        if r<=0: return
        edges=adsk.core.ObjectCollection.create()
        body=self.body()
        for i in range(body.edges.count):
            e=body.edges.item(i); bb=e.boundingBox
            v=tuple(10*x for x in (bb.minPoint.x,bb.minPoint.y,bb.minPoint.z,bb.maxPoint.x,bb.maxPoint.y,bb.maxPoint.z))
            if predicate(v): edges.add(e)
        if not edges.count: raise RuntimeError('Nem található a lekerekítendő él.')
        fs=self.comp.features.filletFeatures; inp=fs.createInput()
        es=inp.edgeSetInputs.addConstantRadiusEdgeSet(edges,mm(r),False)
        if not es: raise RuntimeError('Lekerekítés beállítása sikertelen.')
        f=fs.add(inp)
        if not f: raise RuntimeError('Lekerekítés sikertelen (ellenőrizd a sugárértéket).')
        f.name=label
        self.body()


def add_component(root,name,recipe,d,visible=True):
    _stage(name)
    occ=root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    if not occ: raise RuntimeError('Nem sikerült a komponens létrehozása.')
    occ.component.name=name
    b=FusionBuilder(occ.component)
    recipe(b,d)
    body=b.body(); body.name=name+' – test'
    occ.isLightBulbOn=visible
    return occ,body


def validate_print_body(body,d,height,label):
    bb=body.boundingBox
    a=[10*(bb.maxPoint.x-bb.minPoint.x),10*(bb.maxPoint.y-bb.minPoint.y),10*(bb.maxPoint.z-bb.minPoint.z)]
    want=[2*d.a,d.y1-d.y0,height]
    if any(abs(x-y)>.1 for x,y in zip(a,want)):
        raise RuntimeError('{} mérete eltér: {} / {}'.format(label,a,want))
    return '{}: {:.1f} × {:.1f} × {:.1f} mm'.format(label,*a)


def run(context):
    global adsk, _APP
    ui = None
    _stage("V2.5: run(context) elindult")
    try:
        _stage("Fusion API betöltése")
        import adsk.core
        import adsk.fusion
        _APP = adsk.core.Application.get()
        if not _APP:
            raise RuntimeError("A Fusion Application objektum nem elérhető.")
        ui = _APP.userInterface
        _stage("Felhasználói felület elérhető")
        ui.messageBox("Galaxy Tab 3 GT-P5220 V2.5 elindult!\n\nAz OK után új dokumentumban elkészül a modell.\nNapló: " + LOG_PATH)
        _stage("Paraméterek ellenőrzése")
        d = Dimensions()
        _stage("Új Fusion dokumentum")
        doc = _APP.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType"))
        if not design:
            design = adsk.fusion.Design.cast(_APP.activeProduct)
        if not design:
            raise RuntimeError("Nincs Fusion Design objektum.")
        _stage("Parametrikus modellezés")
        if design.designType != adsk.fusion.DesignTypes.ParametricDesignType:
            design.designType = adsk.fusion.DesignTypes.ParametricDesignType
        root = design.rootComponent
        _, rear = add_component(root, "02 – Fali hátlap V2.5", build_back, d)
        _stage("Hátlap méretének ellenőrzése")
        msg1 = validate_print_body(rear, d, d.stop_top, "Hátlap")
        _, front = add_component(root, "01 – Lekerekített előlap V2.5", build_cover, d)
        _stage("Előlap méretének ellenőrzése")
        msg2 = validate_print_body(front, d, BODY_Z-d.zlo, "Előlap")
        add_component(root, "03 – Tablet referencia (becsült)", build_tablet, d, SHOW_REFERENCES)
        add_component(root, "04 – Kijelző referencia (becsült)", build_screen, d, SHOW_REFERENCES)
        add_component(root, "05 – CN1509 referencia (magasság becsült)", build_module, d, SHOW_REFERENCES)
        add_component(root, "06 – USB szabad tér (csak referencia)", build_cable, d, SHOW_CABLE_REFERENCE)
        _stage("Megjelenítés")
        if _APP.activeViewport:
            _APP.activeViewport.fit()
        bedmsg = ("\nP1S: a középre helyezett modell nagy lekerekítései az elülső oldal felé nézzenek; a névleges tiltott saroktól legalább 7 mm távolság marad; a modellt a tálca hátulja felé 4 mm-rel eltolva tovább növelhető. A szeletelőben ellenőrizd a brim és a tájolás hatását."
                  if d.p1s_centered_clearance() else
                  "\nFIGYELEM: az új méretek a P1S tiltott sarkát érinthetik; ellenőrizd a szeletelőben.")
        _stage("SIKER: " + msg1 + " | " + msg2)
        ui.messageBox("V2.5 natív Fusion modell elkészült.\n\n" + msg1 + "\n" + msg2 +
            "\n\nA két nyomtatható alkatrészt külön exportáld. A referencia-komponensek nem nyomtatandók.\n"
            "Mentsd az új dokumentumot (Ctrl+S)." + bedmsg)
    except Exception:
        error = "A generálás megszakadt itt: " + _STAGE + "\n\n" + traceback.format_exc()
        _log(error)
        if ui is not None:
            try:
                ui.messageBox(error + "\nNapló: " + LOG_PATH)
                return
            except Exception:
                _log(traceback.format_exc())
        print(error)
        raise


def stop(context):
    _log("stop(context)")

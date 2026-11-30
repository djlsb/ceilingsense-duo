import math
from pathlib import Path
import FreeCAD as A
import Part
import MeshPart
import Mesh

import os
# Set DUO_VARIANT before starting FreeCAD Python. See the public variant index.
VARIANT=os.environ.get('DUO_VARIANT','ld2450')
CONFIG={
    'ld2450':('2450',True,False), 'ld2460':('2460',True,False),
    'closet-pir':(None,False,True), 'closet-pir-2410c':(None,True,True),
    'closet-pir-2450':('2450',False,True), 'closet-pir-2460':('2460',False,True),
    'closet-pir-2450-2410c':('2450',True,True), 'closet-pir-2460-2410c':('2460',True,True)}
TRACKER,STILL,PIR=CONFIG[VARIANT]
LARGE_RADAR=TRACKER=='2460'
EXTRA=18.0 if LARGE_RADAR else (12.0 if PIR else 0.0)
HOLE=52.0+2*EXTRA
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent/'models'/VARIANT
ROOT.mkdir(parents=True,exist_ok=True)
V=A.Vector
CEILING = 3.1
CLAMP_ANGLE = 0.0 if EXTRA else -55.0  # original +Y clamp normal now points 35 degrees from +X
WALL_MIN, WALL_MAX = 12.0, 32.0
FACE_SKIN = 1.1
RF_Z = 5.55
OPT = (-23.4, 18.0) if LARGE_RADAR else (-13.7,8.0)
PIPE_R = 1.35  # Die target in the separate board-fit gauge
PIPE_FLAT = 1.30  # Half the across-flat dimension, millimetres
PIPE_CLEARANCE = .20
PIPE_LENGTH = 19.60
EAR_SEAT = 17.40
EAR_TOP = 18.80
KEEPER_Z = 19.00
LUX_Z = 20.9
LUX_W, LUX_L, DIE_OFFSET = 13.5, 18.0, 2.3
LUX_HOLE_HALF, LUX_HOLE_Y = 4.35, 6.2
AIR_CX, AIR_W, AIR_L = 2.35, 15.0, 15.0
LAND_Z = 56.0
USB_ROOF = LAND_Z + 5.0
XIAO_W, XIAO_L, XIAO_T = 17.78, 20.955, 1.6
SHELL_W, SHELL_H, SHELL_L, NOSE = 8.9, 3.2, 7.3, 1.543
PCB_NOSE = USB_ROOF - 0.55
HEEL = PCB_NOSE - XIAO_L
PLUG_W, PLUG_H, PLUG_L, CORD_D = 13.0, 8.0, 23.0, 4.5

def box(x,y,z,w,d,h):
    return Part.makeBox(w,d,h,V(x,y,z))
def cyl(x,y,z,r,h):
    return Part.makeCylinder(r,h,V(x,y,z))
def translate(s,x=0,y=0,z=0):
    return s.translated(V(x,y,z))
def rotate(s,ang,axis=V(0,0,1)):
    return s.rotated(V(),axis,ang)
def slab(z,h):
    return box(-60,-60,z,120,120,h)
def profile(r,flat,z,h):
    return cyl(0,0,z,r,h).common(box(-r-1,-flat,z-1,2*r+2,2*flat,h+2))
def hull_strip(x1,y1,x2,y2,r,z,h):
    length=math.hypot(x2-x1,y2-y1)
    mid=box(0,-r,0,length,2*r,h)
    mid=translate(rotate(mid,math.degrees(math.atan2(y2-y1,x2-x1))),x1,y1,z)
    return cyl(x1,y1,z,r,h).fuse(mid).fuse(cyl(x2,y2,z,r,h))
def seed(name):
    shape=Part.Shape()
    shape.read(str(HERE/'seeds'/(name+'.brep')))
    return shape
def combine(items):
    return items[0].multiFuse(items[1:]).removeSplitter() if len(items)>1 else items[0]
def cut(s,tools):
    return s.cut(Part.makeCompound(tools)).removeSplitter()
def side_bore(x,y,z,r,length,axis):
    return Part.makeCylinder(r,length,V(x,y,z),V(*axis))
def clamp_coords(s):
    return rotate(s,CLAMP_ANGLE)

# Preserve the original fit to the ceiling. The upper
# D-flats are re-clocked to reserve a full-height air well beside the RF boards.
if EXTRA:
    flange=cyl(0,0,1.1,30.25+EXTRA,2.0)
    neck=cyl(0,0,3.04,25.55+EXTRA,8.96)
    nose=flange.fuse(neck).cut(cyl(0,0,1.0,24.45+EXTRA,11.2))
else:
    nose=seed('nose')
wall_ring=cyl(0,0,7.04,25.55+EXTRA,3.14).cut(cyl(0,0,7.0,24.45+EXTRA,3.30))
for side in (-1,1):
    x=22.0+EXTRA if side>0 else -26.0-EXTRA
    patch=wall_ring.common(box(x,-2.75,7.04,4,5.5,3.14))
    nose=nose.fuse(patch).cut(box(x,-3.05,8.50,4,6.10,3.02))
# Move the clamp seats deeper to clear the raised LD2450 plug and headers.
CLAMP_RISE = .72
nose=nose.fuse(cyl(0,0,11.94,25.55+EXTRA,CLAMP_RISE+.03).cut(
    cyl(0,0,11.90,24.45+EXTRA,CLAMP_RISE+.13))).removeSplitter()
outer=cyl(0,0,11.9,25.55+EXTRA,2.35)
inner=profile(24.45+EXTRA,17.45+EXTRA,12.1,2.3)
step=outer.cut(cyl(0,0,11.8,24.45+EXTRA,.3)).cut(inner)
for s in (-1,1):
    for x in (-4.3,4.3):
        y=s*(22.15+EXTRA)
        step=step.cut(cyl(x,y,12,1.7,3)).cut(Part.makeCone(3.2,1.7,1.5,V(x,y,12.099)))
step=translate(step,z=CLAMP_RISE)
tube=profile(25.1+EXTRA,18.65+EXTRA,14.2+CLAMP_RISE,USB_ROOF-14.2-CLAMP_RISE).cut(profile(23.9+EXTRA,17.45+EXTRA,14.1+CLAMP_RISE,USB_ROOF))
# Two inward screw lands at the open back. The lid enters from the room and
# seats against their undersides; bosses overlap the wall in the bore flats.
if EXTRA:
    # Same cassette opening and fasteners across all builds.
    adapter=profile(25.1+EXTRA,18.65+EXTRA,LAND_Z,5).cut(profile(23.9,17.45,LAND_Z-.1,5.2))
    tube=tube.fuse(adapter)
land_y=14.5
for s in (-1,1):
    land=cyl(0,s*land_y,LAND_Z,3.4,5).fuse(box(-3.4,14.95 if s>0 else -18.4,LAND_Z,6.8,3.45,5))
    tube=tube.fuse(land).cut(cyl(0,s*land_y,LAND_Z-.1,1.1,5.3))
sleeve=combine([nose,clamp_coords(step.fuse(tube))])
sleeve=cut(sleeve,[box(x,-2.9,1.09,3.0,5.8,1.0) for x in (27.9+EXTRA,-30.9-EXTRA)])
# Opposing small pry entries on the skirt, directly beneath the snap beams.
nose_skin=Part.makeCone(30.7+EXTRA,31.4+EXTRA,FACE_SKIN)
skirt=cyl(0,0,FACE_SKIN-.05,31.4+EXTRA,CEILING-FACE_SKIN+.05).cut(cyl(0,0,FACE_SKIN-.1,30.55+EXTRA,3))
face_parts=[nose_skin,skirt]
# Wider window-matched service beams with a flared foot on the inward side.
PCB_T = 1.6
HOOK_BITE = .40
HOOK_GAP = .22
HOOK_THICK = 1.72
HOOK_WIDTH = 4.80
SHORT_WIDTH = 6.20
SPRING_BASE = 1.34
radar_clips = []
lux_clips = []
env = {}
def keep(name,shape):
    env[name]=shape

def prism_xz(points,width):
    pts=[V(x,-width/2,z) for x,z in points]
    return Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(V(0,width,0))

def edge_clip(root,seat,width=HOOK_WIDTH):
    throat=seat+PCB_T+.24
    back=HOOK_GAP+HOOK_THICK
    # Rounded transition spreads bending into a wider footprint; the overhang
    # on the retaining shoulder is limited to 0.62 mm.
    return prism_xz([(HOOK_GAP,root),(back+.53,root),(back+.39,root+.28),
                     (back+.13,root+.67),(back+.03,root+.94),(back,root+1.2),
                     (back,throat+1.35),(HOOK_GAP,throat+1.35),
                     (-HOOK_BITE,throat+.43),(-HOOK_BITE,throat),(HOOK_GAP,throat)],width)

def place_edge(shape,x,y,angle):
    return translate(rotate(shape,angle),x,y)

trim_beams=[]
for sign in (-1,1):
    # A deeper window allows a longer flexure with a 1.70 mm thick web.
    beam=prism_xz([(21.88,1.02),(24.25,1.02),(24.25,8.81),(24.80,9.52),
                   (24.25,10.79),(24.25,11.35),(22.55,11.35),(22.55,2.72),
                   (22.49,2.32),(22.34,1.84),(22.14,1.48)],5.20)
    beam=rotate(translate(beam,x=EXTRA),0 if sign>0 else 180)
    trim_beams.append((sign,beam))
    face_parts.append(beam)

def cradle_station(width,pad_sign):
    # One wide foot joins the stationary board ledge and spring below the
    # flexing span. The relief separates them for the entire working stroke.
    pad_start=width/2+.60
    pad_width=2.80
    ledge=box(-.70,pad_start,1.04,1.88,pad_width,RF_Z-1.04)
    foot=box(-.70,-width/2,1.02,3.36,width+.60+pad_width,SPRING_BASE-1.02)
    if pad_sign<0:
        ledge=translate(ledge,y=-2*pad_start-pad_width)
        foot=translate(foot,y=-.60-pad_width)
    spring=edge_clip(SPRING_BASE-.13,RF_Z,width)
    return combine([foot,ledge]),spring

tracker=('2460',49.5,32.0,0.,-5.5) if LARGE_RADAR else ('2450',44.,15.,0.,-2.89)
still_y=20.7 if LARGE_RADAR else 13.55
RADARS=[tracker,('2410C',22.,16.,0.,still_y)]
tracker_mounts=[]
for name,w,d,cx,cy in RADARS:
    keep('PCB_'+name,box(cx-w/2,cy-d/2,RF_Z,w,d,PCB_T))
    keep('Room_aperture_'+name,box(cx-w/2+.8,cy-d/2+.8,FACE_SKIN,w-1.6,d-1.6,RF_Z-FACE_SKIN))
    for side in (-1,1):
        stations=((-18.60 if side>0 else -17.9),14.4) if name!='2410C' else (still_y+1.50,)
        width=HOOK_WIDTH if name!='2410C' else SHORT_WIDTH
        for station in stations:
            x,y,angle=(station,cy+side*d/2,90*side) if name!='2410C' else (side*w/2,station,0 if side==1 else 180)
            t=math.radians(angle)
            toward=(cx-x)*(-math.sin(t))+(cy-y)*math.cos(t)
            pad_sign=1 if toward>0 else -1
            if name=="2450" and side>0 and x>0: pad_sign=-pad_sign
            foot,beam=cradle_station(width,pad_sign)
            shape=place_edge(beam,x,y,angle)
            radar_clips.append((name,shape,x,y,angle))
            station_parts=[place_edge(foot,x,y,angle),shape]
            face_parts.extend(station_parts)
            if name=="2460":tracker_mounts.extend(station_parts)
        if name!='2410C':
            stop=prism_xz([(-.67,1.02),(1.88,1.02),(1.88,3.3),(1.64,RF_Z+.9),
                           (.22,RF_Z+.9),(.22,RF_Z),(-.67,RF_Z)],3.5)
            end_wall=place_edge(stop,side*w/2,cy-1.65,0 if side>0 else 180).common(cyl(0,0,1.0,24.22+EXTRA,RF_Z+.1))
            face_parts.append(end_wall)
            if name=="2460":tracker_mounts.append(end_wall)
        else:
            # A broad common shelf supports both adjacent PCB edges. Only its
            # 0.9 mm tall locating lip has to fit the 0.94 mm inter-board gap.
            if side<0:
                shelf=box(-4,cy-d/2-1.63,1.02,8,2.33,RF_Z-1.02)
                lip=box(-4,cy-d/2-.80,RF_Z-.12,8,.66,1.02)
                face_parts.append(shelf.fuse(lip))
            else:
                stop=prism_xz([(-.66,1.02),(2.10,1.02),(1.75,4),(1.6,RF_Z+.9),
                               (.20,RF_Z+.9),(.20,RF_Z),(-.66,RF_Z)],5.0)
                face_parts.append(place_edge(stop,2.0,cy+d/2,90))
# Active harness on +X end, returns inboard; opposite connector left bare.
if not LARGE_RADAR:
    keep('LD2450_mated_end',box(15.8,-7.34,RF_Z+1.6,5.7,8.6,5.4))
    keep('LD2450_inward_leads',box(9.0,-6.64,RF_Z+7.0,12.3,4.5,3.5))
    keep('LD2450_other_header',box(-21.6,-7.34,RF_Z+1.6,4.8,8.8,5.0))
else:
    # Hi-Link Fig. 1 / 3, with the eight-pin end at -X. Vertical plug sizes
    # and the lead return are service envelopes for first-article checking.
    keep('LD2460_eight_pin',box(-25.1,-11.6,RF_Z+PCB_T,9.6,12.2,11.5))
    keep('LD2460_two_pin',box(18.2,-9.6,RF_Z+PCB_T,7.4,8.2,9.0))
    keep('LD2460_eight_pin_leads',box(-25.1,-11.6,RF_Z+PCB_T+11.5,18.2,12.2,5.0))
keep('LD2410C_rear_header',box(-6.5,still_y-7.6,RF_Z+1.6,13,3.1,8.5))

# Vertical slip-in air pod, sensing end first. Two internal edge grooves
# locate the PCB; the lid traps it axially and closes the ceiling-side air path.
AIR_SHIFT=-11.8 if LARGE_RADAR else 0.0
air_y=-16.1+AIR_SHIFT
air_x0=AIR_CX-AIR_W/2-1.65
air_x1=AIR_CX+AIR_W/2+1.65
ay0,ay1=-20.35+AIR_SHIFT,-12.25+AIR_SHIFT
az=21.6
outer_air=box(air_x0,ay0,1.04,air_x1-air_x0,ay1-ay0,az-1.04)
pocket=box(air_x0+1.05,ay0+1.05,1.7,air_x1-air_x0-2.10,ay1-ay0-2.1,az)
air=outer_air.cut(pocket)
for s in (-1,1):
    x=air_x0+.99 if s==-1 else air_x1-3.15
    for y,depth in [(ay0+.99,air_y-.23-(ay0+.99)),(air_y+1.88,ay1-.99-(air_y+1.88))]:
        air=air.fuse(box(x,y,1.58,2.16,depth,az-2.9))
air_lead=box(AIR_CX-3,ay1-1.4,az-2.8,6,2,3)
face_parts.append(air.cut(air_lead))
keep('AHT20_BMP280',box(AIR_CX-AIR_W/2,air_y,2.0,AIR_W,1.6,AIR_L))
keep('AHT_sensor_packages',box(AIR_CX-4.5,air_y-2,3.0,9,2,4.5))
keep('AHT_low_profile_leads',box(AIR_CX-4.7,air_y+1.6,13.0,9.4,1.1,5.5))
cover=box(air_x0,ay0,az,air_x1-air_x0,ay1-ay0,1.35)
rim=box(air_x0+1.30,ay0+1.30,az-1.25,air_x1-air_x0-2.60,ay1-ay0-2.6,1.29)
rim=rim.cut(box(air_x0+2.3,ay0+2.3,az-1.4,air_x1-air_x0-4.6,ay1-ay0-4.6,1.55))
cover=cover.fuse(rim.cut(air_lead))
for side in (-1,1):
    x=AIR_CX+side*(AIR_W/2-2.)
    cover=cover.fuse(box(x-.7,air_y-.05,2.0+AIR_L+.35,1.4,1.75,az-(2.0+AIR_L+.35)+.05))
cover=cover.removeSplitter()
# Each pod-lid finger hooks under an external shoulder, leaving the air seal intact.
air_tabs=[]
for side in (-1,1):
    edge=air_x1 if side>0 else air_x0
    angle=0 if side>0 else 180
    place=lambda sh: place_edge(sh,edge,AIR_SHIFT+(-14.00 if side<0 else -16.2),angle)
    catch=prism_xz([(-.28,13.55),(.72,13.55),(.72,13.90),(.05,15.00),(-.23,15.00)],5.10)
    finger=prism_xz([(.82,14.35),(.82,21.28),(.52,21.58),(-1.55,21.68),(-1.55,22.95),
                     (2.77,22.95),(2.77,21.55),(2.57,21.02),(2.48,20.5),(2.48,11.95),(.84,11.95),(.20,12.84),
                     (.20,13.32),(.82,13.32)],4.75)
    face_parts.append(place(catch))
    air_tabs.append(place(finger))
cover=combine([cover,*air_tabs])
# Vents serve both sides of the sensor chamber.
vents=[hull_strip(AIR_CX+i-1.7,y,AIR_CX+i+1.7,y,.62,-.2,2.3)
       for i in (-3.4,3.4) for y in (-18.25+AIR_SHIFT,-13.96+AIR_SHIFT)]

# GY-302 is turned 60 degrees to clear the clamp flats. The two pilot holes follow the photographed breakout; check against the coupon.
def lux(s):
    return translate(rotate(translate(s,y=-DIE_OFFSET),60),*OPT)
def lux_xy(x,y):
    a=math.radians(60)
    return (OPT[0]+x*math.cos(a)-(y-DIE_OFFSET)*math.sin(a),
            OPT[1]+x*math.sin(a)+(y-DIE_OFFSET)*math.cos(a))
# The keyed light-board saddle lifts off so both radar boards have an open
# insertion path. Remove the saddle to withdraw the independent clear optic.
mx,my=OPT
tube=cyl(mx,my,1.04,2.42,LUX_Z-2.04)
tube=tube.fuse(box(mx-3.35,my-.62,9.25,1.65,1.24,8.75))
tube=tube.fuse(box(mx-4.0,my-1.5,8.8,2.3,3,1.2))
tube=tube.cut(box(mx+1.97,my-2.20,17.70,1.1,4.40,1.28))
def optic_octagon(flat,z,height):
    k=flat*(math.sqrt(2)-1)
    points=[(flat,k),(k,flat),(-k,flat),(-flat,k),(-flat,-k),(-k,-flat),(k,-flat),(flat,-k)]
    vertices=[V(mx+x,my+y,z) for x,y in points]
    return Part.Face(Part.makePolygon(vertices+[vertices[0]])).extrude(V(0,0,height))

# The lateral ear stops on this shoulder. The slip bore is open from the
# rear so either print orientation can be tried in the identical socket.
bore=optic_octagon(PIPE_FLAT+PIPE_CLEARANCE,-.15,22)
ear_slot=box(mx-1.55,my-3.4,EAR_SEAT,3.10,3.4,3.5)
optical_cuts=[bore,ear_slot]
face_parts.append(tube)
shaft=optic_octagon(PIPE_FLAT,0,PIPE_LENGTH)
ear=box(mx-PIPE_FLAT,my-2.38,EAR_SEAT,2*PIPE_FLAT,1.62,EAR_TOP-EAR_SEAT)
pipe=shaft.fuse(ear).removeSplitter()
saddle_parts=[cyl(mx,my,10,3.85,2.75)]

# Inclined struts grow upward/outward from the optical collar, leaving the antenna deck clear.
def saddle_arm(x,y,end_z,end_radius):
    # Each strut starts inside a different quadrant of the optical collar.
    # Full-area loft sections avoid knife-edge joins between adjacent struts.
    dx,dy=x-mx,y-my
    scale=2.08/math.hypot(dx,dy)
    return Part.makeLoft([Part.Wire([Part.makeCircle(r,V(bx,by,z))])
        for bx,by,z,r in [(mx+dx*scale,my+dy*scale,10.12,1.52),
                           (x,y,end_z,end_radius)]],True)

for s in (-1,1):
    x,y=lux_xy(s*LUX_HOLE_HALF,LUX_HOLE_Y)
    boss=saddle_arm(x,y,LUX_Z-2.0,2.48).fuse(cyl(x,y,LUX_Z-2.0,2.48,2.0))
    saddle_parts.append(boss.fuse(cyl(x,y,LUX_Z-.12,.8,1.22)))
    lx,ly=lux_xy(s*(LUX_W/2+.70),3.6)
    saddle_parts.append(saddle_arm(lx,ly,14.45,2.47))
    ex,ey=lux_xy(s*LUX_W/2,3.6)
    angle=60 if s>0 else 240
    shape=place_edge(edge_clip(14.31,LUX_Z,4.28),ex,ey,angle)
    saddle_parts.append(shape)
    lux_clips.append(('GY302',shape,ex,ey,angle))
saddle=combine(saddle_parts)
saddle=cut(saddle,[cyl(mx,my,8.8,2.67,17),box(mx-3.62,my-.88,8.8,1.4,1.76,17)])
# Flat bottom sits on the fixed key stop. A single release tab on the
# opposite side clicks into the blind notch in the opaque chimney.
saddle=saddle.common(slab(10,19))
saddle=saddle.cut(box(mx+1.75,my-2.36,11.65,4.1,4.72,12))
saddle_tab=translate(prism_xz([(2.68,10.04),(3.66,10.04),(4.74,11.48),(4.63,12.15),(4.46,12.65),(4.35,13.1),(4.35,19.47),
    (2.68,19.47),(2.68,18.73),(2.09,18.73),(2.09,18.38),(2.68,17.74)],3.90),mx,my)
saddle=saddle.fuse(saddle_tab).removeSplitter()
# This opaque skirt grows from the existing collar. The inner ledge covers
# the clear ear only, leaving the full exit face open to the lux sensor.
skirt_wall=cyl(mx,my,10.06,3.85,9.95).cut(cyl(mx,my,10,2.98,10.1))
skirt_wall=skirt_wall.common(box(mx-2.25,my-4.0,10,4.50,2.74,10.1))
keeper=box(mx-1.22,my-3.66,KEEPER_Z,2.44,2.08,1.00)
saddle=saddle.cut(box(mx-1.55,my-2.66,9.9,3.10,1.20,11.0))
saddle=combine([saddle,skirt_wall,keeper])
# A full-height, reusable opaque socket for comparing two printed inserts.
optic_fixture=cut(combine([box(mx-5.5,my-5.0,0,11,10,FACE_SKIN),tube]),optical_cuts)
lux_pcb=lux(box(-LUX_W/2,-LUX_L/2,LUX_Z,LUX_W,LUX_L,PCB_T))
keep('GY302_PCB',cut(lux_pcb,[cyl(*lux_xy(s*LUX_HOLE_HALF,LUX_HOLE_Y),LUX_Z-.1,1.10,2.0) for s in (-1,1)]))
keep('GY302_die',lux(box(-1.55,DIE_OFFSET-1,LUX_Z-.85,3.1,2,.85)))
keep('GY302_header',lux(box(-6,-LUX_L/2+.25,LUX_Z+1.6,12,2.75,6.5)))
# Skirt scallops only at the ceiling edge; the visible disk stays continuous.
pry=[box(x,-2.8,2.0,2.25,5.6,1.3) for x in (30.0+EXTRA,-32.25-EXTRA)]
face=cut(combine(face_parts),vents+pry+optical_cuts)
# Adafruit 4871 HC-SR312 / AM312. Keep the OEM Fresnel lens and holder.
# Drawing lists 10 x 8 PCB; Adafruit lists 13.8 diameter. Crown profile,
# rear keeper shoulder and header are provisional until the coupon is fitted.
if PIR:
    px,py=(24.0,22.2) if LARGE_RADAR else (22.3,16.4)
    lens_r,aperture_r=6.90,6.55
    equator=math.sqrt(lens_r**2-aperture_r**2)
    lens_back=4.10
    yoke_z=4.35
    # Rear pocket flares outward faster than the dome section grows.
    lens_cut=Part.makeCone(aperture_r,7.18,1.05,V(px,py,0))
    lens_cut=lens_cut.fuse(cyl(px,py,1.04,7.18,4.1)).fuse(cyl(px,py,-.25,aperture_r,.25))
    angle=math.atan2(py,px)+math.pi/2
    boss_positions=[(px+k*math.cos(angle),py+k*math.sin(angle)) for k in (-9.4,9.4)]
    ax,ay= boss_positions[0]
    bx,by= boss_positions[1]
    seat=cyl(px,py,1.02,8.22,yoke_z-1.02).cut(cyl(px,py,.8,7.18,4.6))
    pilots=[]
    for x,y in boss_positions:
        seat=seat.fuse(cyl(x,y,1.02,2.70,yoke_z-1.02))
        pilots.append(cyl(x,y,.72,.83,yoke_z))
    seat=cut(seat,pilots)
    face=cut(face.fuse(seat),[lens_cut]+pilots)
    # The keeper can be placed axially over the bare pins/PCB. Its oval
    # passage also clears the measured 10 x 8 vertical blade envelope.
    yoke=hull_strip(ax,ay,bx,by,2.70,yoke_z,2)
    yoke=yoke.fuse(cyl(px,py,yoke_z,8.22,2))
    yoke=yoke.cut(cyl(px,py,yoke_z-.2,5.85,2.4))
    for x,y in boss_positions:yoke=yoke.cut(cyl(x,y,yoke_z-.2,1.16,2.4))
    yoke=yoke.removeSplitter()
    cap_lens=Part.makeSphere(lens_r,V(px,py,equator)).common(slab(-10,10+equator))
    keep('Factory_Fresnel',cap_lens)
    keep('PIR_lens_rim',cyl(px,py,equator,lens_r,lens_back-equator))
    keep('PIR_neck',cyl(px,py,lens_back,5.40,2.30))
    keep('PIR_PCB',box(px-4.,py-.8,lens_back+2.3,8.,1.6,10.))
    keep('PIR_header_and_plug',box(px-4.4,py-2.0,lens_back+12.3,8.8,4.0,15.0))
    keep('PIR_lead_return',box(px-4.4,py-2.0,lens_back+27.3,8.8,6.5,4.0))
    coupon_plate=hull_strip(ax,ay,bx,by,3.5,0,FACE_SKIN)
    coupon_plate=coupon_plate.fuse(cyl(px,py,0,9.4,FACE_SKIN))
    pir_coupon=cut(coupon_plate.fuse(seat),[lens_cut]+pilots)
    keep('Ground_splice_space',box(-12,-6,30.1,24,12,6))
# Bulkhead: use the same clipped profile, undersize so it retracts through
# both clamp seats. The XIAO nose rests in a shallow blind PCB shoulder;
# only the metal receptacle projects through the panel to the exterior.
top=USB_ROOF
def notch(s,r,z,h):
    return cyl(0,s*land_y,z,r,h).fuse(box(-r,land_y if s>0 else -30,z,2*r,15,h))
# The two fixing ears are recessed; the centre panel is flush with the sleeve end.
base=profile(23.48,17.0,top-2.6,2.6)
for sign in (-1,1):
    base=base.cut(notch(sign,3.85,top-2.8,3.1))
    tab=profile(23.48,17.0,LAND_Z-2.6,2.6).common(notch(sign,5.2,LAND_Z-2.7,2.8))
    web=profile(23.48,17.0,LAND_Z-.05,5.05).common(notch(sign,5.2,LAND_Z-.1,5.2))
    web=web.cut(notch(sign,3.85,LAND_Z-.1,5.2))
    base=base.fuse(tab).fuse(web).cut(cyl(0,sign*land_y,LAND_Z-3,1.4,4))
cap=base.removeSplitter()
usb_hole=box(-SHELL_W/2-.45,XIAO_T-.22,top-3.2,SHELL_W+.9,SHELL_H+.67,4.0)
nose_pocket=box(-XIAO_W/2-.28,-.25,top-3,XIAO_W+.56,XIAO_T+.50,PCB_NOSE+.14-(top-3))
cap=cut(cap,[usb_hole,nose_pocket])
forkx=11.9
for x in (-forkx,forkx):
    cap=cap.cut(box(x-2.85,-4.55,top-3,5.70,3.20,4))
# The heel fork slides on from the non-USB end. Only the PCB's ends are
# captured; the two castellated rows remain open to the wiring harness.
pieces=[box(-forkx-2.35,-1.0,HEEL-2.35,2*forkx+4.7,4.3,2.18),
        box(-6,-1.02,HEEL-2.3,12,.84,3.65),box(-6,XIAO_T+.22,HEEL-2.3,12,1.0,3.65)]
for s in (-1,1):
    x=s*forkx
    pieces.append(box(x-2.35,-1.0,HEEL-2.35,4.7,4.3,top-2.6-(HEEL-2.35)))
fork=combine(pieces)
fork_hooks=[]
for x in (-forkx,forkx):
    # Tabs extend through the panel. Push them toward the socket for removal.
    root=box(x-2.52,-4.22,top-16.20,5.04,4.55,2.05)
    profile_pts=[(2.10,top-15.55),(4.22,top-15.55),(4.22,top+.24),
                 (5.08,top+.24),(5.08,top+.70),(4.18,top+2.24),(2.50,top+2.24),(2.50,top-12.70),(2.40,top-13.27),(2.18,top-13.85)]
    tab=place_edge(prism_xz(profile_pts,5.04),x,0,-90)
    fork_hooks.append(clamp_coords(tab))
    fork=combine([fork,root,tab])

keep('XIAO_PCB',box(-XIAO_W/2,0,HEEL,XIAO_W,XIAO_T,XIAO_L))
keep('XIAO_USB_C_shell',box(-SHELL_W/2,XIAO_T,PCB_NOSE+NOSE-SHELL_L,SHELL_W,SHELL_H,SHELL_L))
keep('XIAO_radio_and_parts',box(-7.1,1.6,HEEL+1.7,14.2,3.65,12.1))
for s in (-1,1):
    keep('XIAO_wire_row_'+('L' if s<0 else 'R'),box(s*7.62-1.28,-7.1,HEEL+2,2.56,7.1,16.9))
plug_y=XIAO_T+SHELL_H/2
keep('External_plug_overmold',box(-PLUG_W/2,plug_y-PLUG_H/2,PCB_NOSE+NOSE,PLUG_W,PLUG_H,PLUG_L))
keep('External_USB_jacket',cyl(0,plug_y,PCB_NOSE+NOSE+PLUG_L,CORD_D/2,16))
cap,fork=map(clamp_coords,(cap,fork))
for name in list(env):
    if name.startswith(('XIAO_','External_')):
        env[name]=clamp_coords(env[name])
backer=translate(seed('backer'),y=EXTRA)
# Combined first-print gauge: insertion diameter, port shoulder, lux alignment
# and air-board thickness. Gauges share a thin crossbar to stay one piece.
gauge=cyl(0,0,0,29.3+EXTRA,1.0).fuse(cyl(0,0,.98,25.55+EXTRA,3.22)).cut(cyl(0,0,-.1,23.9+EXTRA,5.1))
web=box(-24.6-EXTRA,-4,0,49.2+2*EXTRA,11.2,2.6)
web=cut(web,[translate(usb_hole,z=2.6-top),translate(nose_pocket,z=2.6-top)])
gauge=gauge.fuse(web)
# Three targets on the coupon match the two GY-302 holes and die projection.
target=box(-7,-15.5,0,14,12.2,1.2)
for x in (-LUX_HOLE_HALF,LUX_HOLE_HALF):
    target=target.cut(cyl(x,-9.0,-.1,1.05,1.5))
target=target.cut(cyl(0,-9.0-(LUX_HOLE_Y-DIE_OFFSET),-.1,PIPE_R,1.5))
gauge=gauge.fuse(target)
# Air-board thickness slot (open on top), same 2.11 mm gap as the pod.
for y in (8.6,11.71):
    gauge=gauge.fuse(box(-8,y,0,16,1,3.6))
gauge=gauge.fuse(box(-.8,6.6,0,1.6,6.1,.8)).removeSplitter()

# Both spring families on a small two-ended gauge. These are the same
# station solids and skin thickness used on the carrier, in its print orientation.
coupon_bits=[box(-14.5,-6.2,0,29,11.9,FACE_SKIN),
             box(-10.6,10.65,0,21.2,9.70,FACE_SKIN),
             box(-2.4,5.5,0,4.8,5.4,FACE_SKIN)]
for spacing,station_y,width in [(22,.62,SHORT_WIDTH),(15,14.20,HOOK_WIDTH)]:
    for side in (-1,1):
        angle=0 if side>0 else 180
        pad_sign=-side if spacing==22 else side
        foot,beam=cradle_station(width,pad_sign)
        coupon_bits.extend(place_edge(s,side*spacing/2,station_y,angle) for s in (foot,beam))
if LARGE_RADAR:
    # An open frame uses the actual four side springs and both end stops.
    # It accepts the whole LD2460 with rear connectors and retains both axes.
    _,w,d,cx,cy=tracker
    frame=box(cx-w/2-2.9,cy-d/2-2.9,0,w+5.8,d+5.8,FACE_SKIN)
    frame=frame.cut(box(cx-w/2+1.2,cy-d/2+1.2,-.1,w-2.4,d-2.4,2))
    tracker_fit=combine([frame,*tracker_mounts])
    coupon_bits=[coupon_bits[0],*coupon_bits[3:7]]
clip_coupon=combine(coupon_bits)

parts={'Carrier':face,'Light_pipe':pipe,'Upright_control':pipe,'Optic_fixture':optic_fixture,'Lux_saddle':saddle,'Sleeve':sleeve,'Drywall_backer_x2':backer,
       'Air_pod_lid':cover,'USB_bulkhead':cap,'XIAO_heel_fork':fork,'Fit_coupon':gauge,'Clip_coupon':clip_coupon}

if PIR:parts.update(PIR_keeper=yoke,PIR_coupon=pir_coupon)
if LARGE_RADAR:parts["Tracker_fit"]=tracker_fit

def populated(name):
    if name in ('Room_aperture_2450','Room_aperture_2460') or name.startswith(('LD2450','LD2460','PCB_2450','PCB_2460')):
        return TRACKER is not None
    if '2410C' in name:return STILL
    return True

def validate():
    def clear(a,b,label,tol=.002):
        if not a.BoundBox.intersect(b.BoundBox): return
        shared=a.common(b).Volume
        assert abs(shared)<tol,(label,round(shared,4),a.common(b).BoundBox)
    fixed={'Sleeve':sleeve,'Carrier':face,'Pipe':pipe,'Lux saddle':saddle,'Pod lid':cover,'Bulkhead':cap,'Fork':fork}
    if PIR:fixed["Closet PIR keeper"]=yoke
    for name,p in parts.items():
        assert p.isValid() and len(p.Solids)==1,(name,len(p.Solids),p.isValid())
    all_shapes={**fixed,**env}
    for i,(name,a) in enumerate(all_shapes.items()):
        for other,b in list(all_shapes.items())[i+1:]:
            clear(a,b,name+' / '+other)
    # Opening a latch is modeled as lateral shear about its root. This checks
    # geometric access and positive capture; printed spring force needs a coupon.
    def bent(shape,start,angle,slope):
        m=A.Matrix()
        m.A13=math.cos(math.radians(angle))*slope
        m.A23=math.sin(math.radians(angle))*slope
        m.A14=-start*m.A13
        m.A24=-start*m.A23
        return shape.transformGeometry(m)
    def swept_up(shape,height):
        # Flat bottom face with its holes preserved.
        bottom=[f for f in shape.Faces if f.BoundBox.ZLength<.00001 and
                abs(f.BoundBox.ZMin-shape.BoundBox.ZMin)<.00001]
        assert len(bottom)==1
        return bottom[0].extrude(V(0,0,height))
    def catches(moving,stationary,dz,label):
        assert translate(moving,z=dz).common(stationary).Volume>.02,label
    radar_rigid=face.cut(Part.makeCompound([c[1] for c in radar_clips]))
    lux_rigid=saddle.cut(Part.makeCompound([c[1] for c in lux_clips]))
    for name,hook,x,y,angle in radar_clips+lux_clips:
        is_lux=name=='GY302'
        pcb=env['GY302_PCB' if is_lux else 'PCB_'+name]
        base=14.45 if is_lux else SPRING_BASE
        plane=LUX_Z if is_lux else RF_Z
        path=swept_up(pcb,32)
        rest=lux_rigid if is_lux else radar_rigid
        clear(path,rest,name+' PCB insertion, saddle off carrier')
        opened=bent(hook,base,angle,(HOOK_BITE+.18)/(plane+PCB_T+.24-base))
        clear(path,opened,name+' edge clears released hook')
        clear(opened.common(slab(base+.28,25)),rest,name+' hook release clearance')
        catches(pcb,hook,.62,name+' shoulder capture')
    if PIR:
        catches(env['Factory_Fresnel'],face,-.25,'Fresnel rim held from room side')
        catches(env['PIR_lens_rim'],yoke,.40,'Keeper traps factory rear shoulder')
        # The stock lens slides in from +Z. The cylindrical sweep of the
        # rim matches its OD; the narrower front enters the tapered seat.
        clear(cyl(px,py,equator,lens_r,35),face,'PIR lens inserted from rear')
        for name in ('PIR_neck','PIR_PCB','PIR_header_and_plug'):
            clear(swept_up(env[name],31) if name!='PIR_neck' else cyl(px,py,lens_back,5.40,32),yoke,'Keeper over bare board: '+name)
        for x,y in boss_positions:
            head=cyl(x,y,yoke_z+2,2.1,1.7)
            screw=cyl(x,y,yoke_z-3,1.,5.)
            # Threads bite the pilot by design, head must clear all service envelopes.
            for key,item in all_shapes.items():
                clear(head,item,'PIR screw head / '+key)
                if key!='Carrier':clear(screw,item,'PIR screw / '+key)
            driver=cyl(x,y,yoke_z+2,1.85,30)
            for key,item in all_shapes.items():
                if key not in ('Carrier','Sleeve','Closet PIR keeper','Ground_splice_space'):
                    clear(driver,item,'PIR driver on lowered carrier / '+key)
            assert yoke_z-3>.72
    for ch in (('LD2460_eight_pin','LD2460_two_pin') if LARGE_RADAR else ('LD2450_mated_end','LD2450_other_header'))+('LD2410C_rear_header',):
        clear(swept_up(env[ch],32),face,ch+' insertion')
    # The saddle is loaded from above. With its tab flexed outward the fixed
    # key, pipe and the populated radar deck must permit the entire stroke.
    static_saddle=saddle.cut(saddle_tab)
    opened_saddle=bent(saddle_tab,11.65,0,.52/(18.38-11.65))
    static_face=face.fuse(pipe)
    for dz in [i*.45 for i in range(0,23)]:
        clear(translate(static_saddle,z=dz),static_face,'Keyed saddle travel')
        clear(translate(opened_saddle,z=dz),static_face,'Saddle release travel')
    catches(saddle,face,.82,'Saddle latched to chimney')
    # A swept octagonal shaft plus the swept rectangular ear covers every
    # intermediate point of rear insertion. The ear cannot pass its seat.
    swept_pipe=optic_octagon(PIPE_FLAT,0,PIPE_LENGTH+28).fuse(
        box(mx-PIPE_FLAT,my-2.38,EAR_SEAT,2*PIPE_FLAT,1.62,EAR_TOP-EAR_SEAT+28))
    for name,host in [('carrier',face),('bench socket',optic_fixture)]:
        clear(swept_pipe,host,'Rear optic travel / '+name)
        catches(pipe,host,-.25,'Optic cannot fall through '+name)
    catches(pipe,saddle,.30,'Saddle keeper catches optic ear')
    clear(translate(pipe,z=KEEPER_Z-EAR_TOP),env['GY302_die'],'Optic endplay to die')
    clear(swept_pipe,env['PCB_'+tracker[0]],'Optic inserted with LD2450 fitted')
    clear(swept_pipe,env['PCB_2410C'],'Optic inserted with LD2410C fitted')
    assert abs(pipe.BoundBox.ZMin)<1e-6
    assert env['GY302_die'].BoundBox.ZMin-pipe.BoundBox.ZMax-(KEEPER_Z-EAR_TOP)>.24
    clear(swept_up(env['AHT20_BMP280'],30),face,'Air board in edge grooves')
    catches(cover,face,.8,'Pod lid catches')
    catches(env['AHT20_BMP280'],cover,.85,'Pod lid retains PCB')
    for tab,side in zip(air_tabs,(-1,1)):
        released=bent(tab,az,0,-side*.66/(az-13.32))
        for dz in (0,.5,1.4,2.8,5.0):
            clear(translate(released,z=dz),face,'Lid tab releases')
    fork_rigid=fork.cut(Part.makeCompound(fork_hooks))
    catches(fork,cap,-.7,'Heel fork locked to panel')
    catches(env['XIAO_PCB'],fork,-.55,'XIAO captured at heel')
    for tab in fork_hooks:
        opened=bent(tab,top-14.15,90+CLAMP_ANGLE,.83/(14.15+.24))
        for dz in (0,-.45,-1.1,-2.2,-3.4,-4.5,-6):
            clear(translate(opened,z=dz),cap,'Fork tab through slot')
        clear(opened.common(slab(top-13.9,18)),fork_rigid,'Fork tab release space')
    # A pull toward -Z enters successively wider sections until the lip is
    # reached. Check the geometric envelope against each swept aperture.
    nose_ob=slab(1.101,110).cut(cyl(0,0,1.05,24.45+EXTRA,111))
    rear_ob=slab(14.25+CLAMP_RISE,96).cut(clamp_coords(profile(23.9+EXTRA,17.45+EXTRA,14,98)))
    shelf_ob=slab(12.1+CLAMP_RISE,99).cut(clamp_coords(profile(24.45+EXTRA,17.45+EXTRA,12,100)))
    pull={k:v for k,v in all_shapes.items() if k not in ('Sleeve','Carrier')}
    pull['Carrier above hooks']=face.common(slab(11.55,100))
    pull['Carrier except moving hooks']=face.cut(Part.makeCompound([b for _,b in trim_beams])).common(slab(1.101,100)).common(cyl(0,0,1.10,29.8+EXTRA,100))
    for name,v in pull.items():
        for obstacle in (nose_ob,rear_ob,shelf_ob):
            clear(obstacle,v,'Withdrawal / '+name)
    clear(sleeve.common(slab(CEILING+.001,105)),slab(CEILING,106).cut(cyl(0,0,CEILING-.1,HOLE/2,108)),'Hole passage')
    # A single loose backer goes through flat, centred, before screws/sleeve.
    clear(translate(backer,y=-26.7-EXTRA),slab(-.1,6).cut(cyl(0,0,-.2,HOLE/2,7)),'Loose backer insertion')
    bearings=[]
    for t in (WALL_MIN,14,19,25,WALL_MAX):
        for sign in (1,-1):
            b=clamp_coords(rotate(translate(backer,z=CEILING+t),0 if sign==1 else 180))
            clear(b,sleeve,'Backer travel '+str(t))
        bearings.append(backer.common(slab(.05,.1).cut(cyl(0,0,0,HOLE/2,1))).Volume/.1)
        assert CEILING+t>=14.25+CLAMP_RISE and CEILING+t+5.2 <= 12.1+CLAMP_RISE+30-1, 'Nut engagement'
    # Clamp tangent planes and screw axes are constant through the full interval.
    for sign in (-1,1):
        for x in (-4.3,4.3):
            screw=cyl(x,sign*(22.15+EXTRA),13.6,1.5,28.5).fuse(Part.makeCone(3,1.5,1.5,V(x,sign*(22.15+EXTRA),12.1)))
            screw=clamp_coords(translate(screw,z=CLAMP_RISE))
            for name,a in all_shapes.items():
                clear(screw,a,'M3 / '+name)
    # Flatten each snap just enough to pass the entry bore. The shear is a
    # kinematic deflected envelope, not a polymer stress or fatigue simulation.
    for sign,shape in trim_beams:
        beam=shape.common(slab(1.101,12))
        assert .33 < max(abs(beam.BoundBox.XMax),abs(beam.BoundBox.XMin))-(24.45+EXTRA) < .40
        deflection=A.Matrix()
        deflection.A13=-sign*.065
        deflection.A14=sign*.065*1.1
        flexed=beam.transformGeometry(deflection)
        clear(flexed,nose_ob,'Deflected hook passing sleeve')
        for name,board in env.items():
            clear(flexed,board,'Deflected hook / '+name)
    for sign in (-1,1):
        head_z=LAND_Z-2.6
        head=clamp_coords(cyl(0,sign*land_y,head_z-2.1,2.55,2.1))
        shank=clamp_coords(cyl(0,sign*land_y,head_z,1.25,8))
        for name,a in all_shapes.items():
            clear(head,a,'Rear screw head / '+name)
            if name!='Sleeve':clear(shank,a,'Rear screw shank / '+name)
    # Test driver access with the face off and then the front cartridge removed.
    for sign in (-1,1):
        driver=clamp_coords(cyl(0,sign*land_y,-1,2.15,LAND_Z-1.6))
        for p in (sleeve,fork):clear(driver,p,'Rear screw driver')
    for s in (-1,1):
        # Swept rear bosses during withdrawal of the external plug and jacket.
        land=clamp_coords(cyl(0,s*land_y,LAND_Z,3.4,70).fuse(box(-3.4,14.95 if s>0 else -18.4,LAND_Z,6.8,3.45,70)))
        for body in (env['External_plug_overmold'],env['External_USB_jacket']):
            clear(body,land,'Mated USB through rear lands')
    # A mounted XIAO and plug must push into the cap from inside/outside.
    for name in ('XIAO_PCB','XIAO_USB_C_shell'):
        for dz in (-8,-4,-1.5,0):
            clear(translate(env[name],z=dz),cap,'USB installation '+name)
    for dz in (0,4,15,30):
        for fixed_part in (cap, fork, sleeve):
            clear(translate(env['External_plug_overmold'],z=dz),fixed_part,'External mating stroke')
    print('PASS: pairwise solids, withdrawal bores, screws, clamp range, USB access; bearing mm2:',round(bearings[0],1),flush=True)

VISIBLE_HARDWARE = {'PCB_2450', 'PCB_2460', 'PCB_2410C', 'Factory_Fresnel',
                    'PIR_lens_rim', 'PIR_neck', 'PIR_PCB', 'GY302_PCB', 'GY302_die',
                    'AHT20_BMP280', 'AHT_sensor_packages', 'XIAO_PCB', 'XIAO_USB_C_shell'}

def export():
    doc=A.newDocument('CeilingSenseDuo')
    doc.Label='DJLsb CeilingSense Duo - '+VARIANT
    printed=doc.addObject('App::DocumentObjectGroup','Printed')
    refs=doc.addObject('App::DocumentObjectGroup','Hardware_envelopes')
    def add(name,s,group,visible=True):
        a=doc.addObject('Part::Feature',name);a.Shape=s;group.addObject(a);a.Visibility=visible
    stl=ROOT/'STL'
    shell_owner=(not PIR) or (TRACKER is not None and STILL)
    if shell_owner:stl.mkdir(exist_ok=True)
    for name,s in parts.items():
        sh=s.removeSplitter()
        view=clamp_coords(translate(sh,z=CEILING+14)) if name=='Drywall_backer_x2' else sh
        if name not in ('Fit_coupon','Clip_coupon','Upright_control','Optic_fixture','PIR_coupon','Tracker_fit'):add(name,view,printed)
        if name=='Drywall_backer_x2':add('Opposite_backer',rotate(view,180),printed)
        if name=='Light_pipe':sh=rotate(sh,90,V(0,1,0))
        if not shell_owner:continue
        if name in ('USB_bulkhead','Air_pod_lid'):sh=rotate(sh,180,V(1,0,0))
        if name=='XIAO_heel_fork':sh=rotate(rotate(sh,-CLAMP_ANGLE),-90,V(1,0,0))
        sh=translate(sh,z=-sh.BoundBox.ZMin)
        if name!='Carrier':
            sh=translate(sh,x=-sh.BoundBox.Center.x,y=-sh.BoundBox.Center.y)
        linear,angular=(.025,.10) if name=="Lux_saddle" else (.035,.12)
        mesh=MeshPart.meshFromShape(Shape=sh,LinearDeflection=linear,AngularDeflection=angular,Relative=False)
        path=stl/(name+'.stl')
        mesh.write(str(path))
        m=Mesh.Mesh(str(path))
        assert m.isSolid() and m.countComponents()==1 and m.Volume>0 and not m.hasSelfIntersections(),(name,m.isSolid(),m.countComponents(),m.Volume,m.hasSelfIntersections())
        print(name,m.CountFacets,'facets',round(m.Volume,1),'mm3',flush=True)
    for name,s in env.items():
        if populated(name):add(name,s,refs,name in VISIBLE_HARDWARE)
    A.ParamGet('User parameter:BaseApp/Preferences/Document').SetInt('CountBackupFiles',0)
    doc.recompute()
    doc.saveAs(str(ROOT/(VARIANT+'.FCStd')))
    A.closeDocument(doc.Name)
if __name__=='__main__':
    validate()
    export()

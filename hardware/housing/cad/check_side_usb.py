"""Check the assembled clearances and the contact surfaces that constrain clamp motion."""
from side_usb import *
from math import sin,cos,radians

def clear(a,b,label):
    v=a.common(b).Volume if a.BoundBox.intersect(b.BoundBox) else 0
    assert v<.002,(label,round(v,4))

def blocks(a,b,label):
    assert a.common(b).Volume>.006,label

hole=cyl(0,0,0,HOLE/2,80)
hole_wall=box(-70,-70,CEILING+.001,140,140,76).cut(hole)
clear(body,hole_wall,'barrel and track through cutout')
for side in (0,180):
    parked=at(0,PARK_Z,side)
    clear(parked,hole_wall,'parked wing through cutout')
    # Use the local track region to accelerate intersections with the convex wing.
    obstacle=body.common(rotate(box(DOG_X-11,DOG_Y-10,14,26,26,36),side))
    for a in range(0,69,2):
        z=PARK_Z-DROP*a/TURN
        clear(at(a,z,side),obstacle,('cam',side,a))
    for dz in range(41):
        clear(at(TURN,CEILING+12+dz*.5,side),obstacle,('track',side,dz))
    clear(at(TURN,RUN_Z,side),obstacle,'transition')
    blocks(at(0,PARK_Z-2.2,side),obstacle,'cannot descend folded')
    blocks(at(-20,PARK_Z,side),obstacle,'park end stop')
    for z in (CEILING+12,CEILING+20,CEILING+32):
        for da in (-9,9):
            blocks(at(TURN+da,z,side),obstacle,'capture in vertical guide')
    # Load into the rail radially with the shaft removed; then start the screw.
    for dist in range(0,17):
        a=radians(TURN+side)
        clear(at(TURN,30.,side).translated(V(dist*cos(a),dist*sin(a),0)),obstacle,'wing entry')
    clear(rotate(around(cyl(0,0,BEARING_Z+2.9,3.2,4),0),side),body,'tip nut')
    clear(rotate(around(cyl(0,0,HEAD_Z+1.6,1.5,38.4),0),side),body,'M3 shank')
    clear(rotate(around(cyl(0,0,0,2.1,HEAD_Z),0),side),body,'driver access')
# Board insertion: tipped nose first with the edge hooks deflected.
rigid=combine([shell,*mountbits[len(hooks):]])
pivot=V(nose_x-.45,0,back_z)
chips=Part.makeCompound([s for k,s in board.items() if k.startswith('XIAO')])
flexed=Part.makeCompound([h.translated(v) for h,v in zip(hooks,hook_travel)])
for a in range(-entry_tilt,1):
    tipped=chips.rotated(pivot,V(0,1,0),a)
    clear(tipped,rigid,('nose first',a))
    clear(tipped,flexed,'tip entry with hooks deflected')
for dx in (-entry_offset,-.5,-.25,0):
    pose=translate(chips.rotated(pivot,V(0,1,0),-entry_tilt),x=dx)
    clear(pose,rigid,'USB edge slides under lips')
    clear(pose,flexed,'slide with hooks deflected')
# Approach from the room side with no cable attached. The 71 courtyard boxes
# are checked separately. Check the physical laminate here with clips open.
pcbin=translate(board['XIAO_PCB'].rotated(pivot,V(0,1,0),-entry_tilt),x=-entry_offset)
for i in range(141):
    approach=translate(pcbin,z=-.10*i)
    clear(approach,rigid,'approach to USB lips')
    clear(approach,flexed,'PCB approach with hooks deflected')
for k,s in board.items():clear(s,body,k)
# Each retaining shoulder must independently overlap the rounded PCB edge.
for i,h in enumerate(hooks):
    blocks(translate(board['XIAO_PCB'],z=-.55),h,('hook catches laminate',i))
for x,y,z in ((.8,0,0),(-.8,0,0),(0,.8,0),(0,-.8,0),(0,0,.6),(0,0,-.6)):
    blocks(translate(board['XIAO_PCB'],x,y,z),body,'PCB travel stop')
# Include all fitted devices in this configuration and both ends of the track.
for k,s in [('climate lid',cover),('component disk',face),('lux saddle',saddle),*env.items()]:
    if k in env and (not populated(k) or k.startswith(('External','XIAO'))):continue
    s=rotate(s,-CLAMP_ANGLE)
    clear(s,body,k)
    for z in (15.1,17.1,19.1,21.1,23.1,27.1,35.1,PARK_Z):
        for side in (0,180):clear(s,at(TURN if z<PARK_Z else 0,z,side),('moving wing',k,z,side))
clear(box(-2.75,-8.,1.76,5.5,10.75,1.8),wing,'thin square nut slides in')
overlap=at(TURN,19).common(hole_wall).Volume/DOG_H
assert overlap>30 and RUN_Z>CEILING+32+.55
check={'variant':VARIANT,'turn_deg':TURN,'cam_drop_mm':DROP,'nominal_deployment_screw_turns':round(DROP/.5+TURN/360,2),'run_endpoint_above_32mm_drywall_mm':round(RUN_Z-CEILING-32,2),'average_wing_area_beyond_cutout_mm2':round(overlap,2),'stepped_cam_check_interval_deg':2,'straight_travel_check_interval_mm':.5,'drywall_range_mm':[12,32],'board_fit':'nominal component, individual solder leads and USB overmold clearance; tipped insertion and six direction PCB retention checked','physical_test':'pending'}
OUTPUT.mkdir(parents=True,exist_ok=True)
(OUTPUT/'checks.json').write_text(json.dumps(check,indent=2)+'\n')
print(check,flush=True)

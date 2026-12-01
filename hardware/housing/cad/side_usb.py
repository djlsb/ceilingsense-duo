"""Side-entry XIAO and screw-driven wing upgrade. Uses the matching carrier geometry from housing.py."""
from housing import *
import json

OUTPUT = HERE.parent/'models'/'side-usb'/VARIANT
TURN = 68.0
DROP = 3.80
RUN_Z = PARK_Z-DROP
FOLLOWER_BOTTOM = 1.35
FOLLOWER_H = 2.0
# The -X heel runs in a two-sided cam until the final angle, then a straight slot.
def around(s,a,z=0):
    return translate(rotate(s,a),DOG_X,DOG_Y,z)

def at(angle,z,side=0):
    return rotate(around(wing,angle,z),side)

def sweep_sector(amin,amax,inner,outer,zlo,zhi,descent):
    sections=[]
    steps=math.ceil((amax-amin)/3)
    for i in range(steps+1):
        angle=amin+(amax-amin)*i/steps
        z=-descent*angle/TURN
        section=[V(-inner,0,zlo+z),V(-outer,0,zlo+z),V(-outer,0,zhi+z),V(-inner,0,zhi+z)]
        sections.append(around(Part.makePolygon(section+[section[0]]),angle))
    return Part.makeLoft(sections,True,True)

wing_base=dog.cut(box(-5.1,-1,-.1,1.84,2.0,1.8))
follower=box(-6.75,-1.0,FOLLOWER_BOTTOM,3.70,2.0,FOLLOWER_H)
# Spread the heel load into both skins around the thin square nut.
root_pad=box(-4.55,-2.35,.18,1.55,4.7,DOG_H-.36).common(cyl(0,0,0,4.58,DOG_H))
wing=combine([wing_base,follower,root_pad])
# Relieve the far corner for a rough cutout and a few degrees of parking play.
# Use the smallest shell so all kits take the identical replaceable wing.
park_axis=V(-2.7,21.95,0)
limit=rotate(translate(cyl(0,0,-1,25.58,8),-park_axis.x,-park_axis.y),-8)
toe=box(3.8,-4,-.1,12,8,6)
wing=wing.cut(toe.cut(limit)).removeSplitter()
# The cam has a closed parking end, a continuous rear spine, and thick lips.
blank=sweep_sector(-26,TURN+19,4.85,9.05,PARK_Z-5.05,PARK_Z+6.20,0)
leg=around(box(-9.05,-3.0,CEILING+WALL_MIN,4.2,6.0,PARK_Z-CEILING-WALL_MIN),TURN)
# Long external vertical rails connect to the D-flat for the full clamping travel.
rail=combine([blank,leg])
# Finite-width follower sweeps past each radial plane over this angular half-width.
# The extra axial allowance accounts for that variation in cam height.
spread=math.degrees(math.atan2(1.0,4.70))
allow=.24+DROP*spread/TURN
groove=sweep_sector(-spread-2,TURN+spread+2,4.55,7.72,
                    PARK_Z+FOLLOWER_BOTTOM-allow,PARK_Z+FOLLOWER_BOTTOM+FOLLOWER_H+allow,DROP)
straight=around(box(-7.72,-1.33,CEILING+WALL_MIN-.50,4.72,2.66,
                    RUN_Z+FOLLOWER_BOTTOM+FOLLOWER_H+allow+.50-(CEILING+WALL_MIN-.50)),TURN)
# Clear the older short open heel guide and remove wall intrusion under the hub.
central=cyl(DOG_X,DOG_Y,CEILING+WALL_MIN,4.75,PARK_Z+DOG_H-CEILING-WALL_MIN+.12)
local_shell=rotate(shell_before_controller,-CLAMP_ANGLE)
rail=rail.common(cyl(0,0,10,HOLE/2-.46,70))
shell=combine([local_shell,rail,rotate(rail,180)])
for side in (0,180):
    for tool in (central,groove,straight):
        shell=shell.cut(rotate(tool,side))
# Board axes: PCB length along X, width along Y, component side toward +Z.
# The shell is printed roof-down. Short-edge hooks flex away from its heel.
R=25.1+EXTRA
nose_x=R-NOSE-1.50
heel_x=nose_x-XIAO_L
back_z=50.60
board_top=back_z+XIAO_T
roof_inner=USB_ROOF-2.2
roof_new=profile(R,18.65+EXTRA,roof_inner,2.2)
# Proper cyclic permutation (x,y,z) -> (z,x,y).
def mapped(shape):
    return translate(shape.rotated(V(),V(1,1,1),120),nose_x-PCB_NOSE,0,back_z-board_y)
board={k:mapped(rotate(s,-CLAMP_ANGLE)) for k,s in env.items() if k.startswith(('XIAO_','External_'))}
shell=shell.fuse(roof_new)
# Allow board nose corners and the switch bodies to reach the circular wall.
shell=shell.cut(box(nose_x-2.0,-9.24,back_z-.35,2.30,18.48,3.8))
shell=shell.cut(box(nose_x-1.0,-6.85,board_top+SHELL_H/2-4.35,8.0,13.70,8.7))
seat=roof_inner-back_z-XIAO_T
hook_w=HOOK_WIDTH
hook_local=edge_clip(-.14,seat,hook_w)
# Turn the carrier hook upside down at the roof. Its hook toe faces the board.
hook=translate(rotate(hook_local,180,V(0,1,0)),heel_x,0,roof_inner)
hooks=[translate(hook,y=y) for y in (-3.45,3.45)]
mountbits=list(hooks)
for sign in (-1,1):
    y=sign*(XIAO_W/2+.25)
    # Side fences flank the laminate. Ledges touch only the component-free edge.
    start=y if sign>0 else y-1.65
    mountbits.append(box(heel_x+4.0,start,back_z+.16,10.0,1.65,roof_inner-back_z+.10))
    pad_y=XIAO_W/2-.72 if sign>0 else -XIAO_W/2-1.25
    for x in (heel_x+3.5,nose_x-7.8):
        mountbits.append(box(x,pad_y,board_top+.10,2.5,1.97,roof_inner-board_top+.15))
    # A rigid bridge traps the unpopulated underside strip at each nose corner.
    yy=sign*7.30-.55
    mountbits.append(box(nose_x-.65,yy,back_z-1.65,2.25,1.16,1.43))
    mountbits.append(box(nose_x+.42,yy,back_z-1.65,1.32,1.16,roof_inner-back_z+1.8))
    mountbits.append(box(nose_x+.16,yy,back_z-1.65,.42,1.16,2.95))
# Reserve the complete straight withdrawal path of the climate chamber lid.
# Register its clearance to the original carrier axes so corner relief stays local.
lid_box=cover.BoundBox
lid_clear=rotate(box(lid_box.XMin-.30,lid_box.YMin-.30,5.0,
                     lid_box.XLength+.60,lid_box.YLength+.60,lid_box.ZMax-4.7),-CLAMP_ANGLE)
# Preserve the original collar and seats underneath the new rail.
base_kept=local_shell.common(lid_clear)
shell=combine([shell.cut(lid_clear),base_kept]) if base_kept.Volume>.001 else shell.cut(lid_clear)
body=combine([shell,*mountbits])
xiao_test=body.common(box(heel_x-3.2,-12,back_z-1.85,XIAO_L+6.2,24,USB_ROOF-back_z+2.0)).removeSplitter()
clamp_test=body.common(box(DOG_X-10.1,DOG_Y-10.1,HEAD_Z-1.20,23.6,13.65,USB_ROOF-HEAD_Z+1.22)).removeSplitter()

def mesh_at_bed(name,shape):
    angle=-90 if name=='Cam_wing' else 180
    sh=rotate(shape,angle,V(1,0,0))
    sh=translate(sh,-sh.BoundBox.Center.x,-sh.BoundBox.Center.y,-sh.BoundBox.ZMin)
    path=OUTPUT/'STL'/(name+'.stl')
    MeshPart.meshFromShape(Shape=sh,LinearDeflection=.035,AngularDeflection=.12,Relative=False).write(str(path))
    mesh=Mesh.Mesh(str(path))
    assert mesh.isSolid() and mesh.Volume>0 and mesh.countComponents()==1 and not mesh.hasSelfIntersections(),name

def export_upgrade():
    (OUTPUT/'STL').mkdir(parents=True,exist_ok=True)
    for name,shape in [('Side_USB_barrel',body),('Cam_wing',wing),('Cam_test',clamp_test),('USB_test',xiao_test)]:
        assert shape.isValid() and len(shape.Solids)==1,name
        mesh_at_bed(name,shape)
    doc=A.newDocument('CeilingSenseSideUSB')
    def feature(name,s,visible=True):
        obj=doc.addObject('Part::Feature',name);obj.Shape=clamp_coords(s);obj.Visibility=visible
    feature('Side_USB_barrel',body)
    for side in (0,180):
        suffix='A' if side==0 else 'B'
        feature('Cam_wing_'+suffix,at(TURN,CEILING+16,side))
        shaft=cyl(0,0,HEAD_Z+1.5,1.5,38.5).fuse(Part.makeCone(3,1.5,1.5,V(0,0,HEAD_Z)))
        feature('M3_screw_'+suffix,rotate(around(shaft,0),side))
        nut=box(-2.75,-2.75,1.76,5.5,5.5,1.8).cut(cyl(0,0,1.65,1.5,2.2))
        feature('Square_nut_'+suffix,rotate(around(nut,TURN,CEILING+16),side))
        points=[V(3.1754*math.cos(i*math.pi/3),3.1754*math.sin(i*math.pi/3),0) for i in range(6)]
        lock=Part.Face(Part.makePolygon(points+[points[0]])).extrude(V(0,0,4)).cut(cyl(0,0,-.1,1.5,4.2))
        feature('Distal_locknut_'+suffix,rotate(around(lock,0,BEARING_Z+2.90),side))
    for k,s in board.items():feature(k,s,not k.startswith(('External_','XIAO_wire_row')))
    feature('Component_disk',rotate(face,-CLAMP_ANGLE),False)
    for k,s in [('Cam_coupon',clamp_test),('USB_coupon',xiao_test)]:feature(k,s,False)
    doc.recompute();doc.saveAs(str(OUTPUT/'Side-USB-assembly.FCStd'));A.closeDocument(doc.Name)

if __name__=='__main__':
    export_upgrade()

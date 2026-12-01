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
nose_x=R-NOSE-2.05
heel_x=nose_x-XIAO_L
back_z=50.60
board_top=back_z+XIAO_T
roof_inner=USB_ROOF-2.2
roof_new=profile(R,18.65+EXTRA,roof_inner,2.2)
# Proper cyclic permutation (x,y,z) -> (z,x,y).
def mapped(shape):
    return translate(shape.rotated(V(),V(1,1,1),120),nose_x-PCB_NOSE,0,back_z-board_y)
board={k:mapped(rotate(s,-CLAMP_ANGLE)) for k,s in env.items() if k.startswith(('XIAO_','External_')) and not k.startswith('XIAO_wire_row_')}
# With USB along +X and the components on +Z, KiCad board Y runs toward -Y.
for name in ('XIAO_Ceramic_antenna','XIAO_UFL','XIAO_Boot','XIAO_Reset'):
    board[name]=board[name].mirror(V(),V(0,1,0))
# U2 of Seeed's v1.0 PCB has two rows of through pads and edge castellations.
# Keep the maximum build's joints clear on every shell, even with optional boards omitted.
pad_columns=(('D0','D1','D2','D3','D4','D5','D6'),('5V','GND','3V3','D10','D9','D8','D7'))
reserve_names={'D8','D9','D10'}
terminal_z_min=back_z-9.0
terminal_z_max=board_top+1.50
terminals={}
pad_centers={}
for side_index,names in enumerate(pad_columns):
    row_sign=1 if side_index==0 else -1
    for index,name in enumerate(names):
        x=heel_x+(108.3977-97.9837)+(3-index)*2.54
        pad_centers[name]=(x,row_sign*7.62)
        if name in reserve_names:continue
        y=6.34 if row_sign==1 else -10.39
        terminals[name]=box(x-1.2,y,terminal_z_min,2.4,4.05,terminal_z_max-terminal_z_min)
board.update({'XIAO_joint_'+n:shape for n,shape in terminals.items()})
shell=shell.fuse(roof_new)
# Allow board nose corners and the switch bodies to reach the circular wall.
shell=shell.cut(box(nose_x-2.0,-9.24,back_z-.35,2.30,18.48,3.8))
shell=shell.cut(box(nose_x-1.0,-6.85,board_top+SHELL_H/2-4.35,8.0,13.70,8.7))
seat=roof_inner-back_z-XIAO_T
hook_w=HOOK_WIDTH
hook_local=edge_clip(-.14,seat,hook_w,edge_gap=.58)
# Turn the carrier hook upside down at the roof. Its hook toe faces the board.
hook=translate(rotate(hook_local,180,V(0,1,0)),heel_x,0,roof_inner)
# Grip both rounded heel corners outboard of the RF parts. A third full-width
# snap bears on the D9 edge, centered in the three unused terminals.
heel_centres=(-8.85,8.85)
hooks=[translate(hook,y=y) for y in heel_centres]
mid_x=pad_centers['D9'][0]
side_hook=translate(rotate(translate(hook,x=-heel_x),90),mid_x,-XIAO_W/2,0)
hooks.append(side_hook)
hook_travel=[V(-1.25,0,0),V(-1.25,0,0),V(0,-.80,0)]
entry_offset=.75
entry_tilt=6
mountbits=list(hooks)
for sign in (-1,1):
    # Heel supports lie beyond the last solder pads, alongside the antenna and u.FL.
    y=6.50 if sign>0 else -8.10
    mountbits.append(box(heel_x-.45,y,board_top+.12,1.42,1.60,roof_inner-board_top+.12))
    # Widely rooted nose ledges support the bare strip outboard of the switches.
    y=8.36 if sign>0 else -10.20
    mountbits.append(box(nose_x-1.20,y,board_top+.12,.96,1.84,roof_inner-board_top+.12))
    # Short corner fences take the sideways load beyond the first terminal pair.
    y=8.98 if sign>0 else -10.63
    mountbits.append(box(nose_x-1.17,y,back_z+.16,.94,1.65,roof_inner-back_z+.10))
    # A rigid bridge traps the unpopulated underside strip at each nose corner.
    yy=sign*7.30-.55
    mountbits.append(box(nose_x-.65,yy,back_z-1.65,2.25,1.16,1.43))
    mountbits.append(box(nose_x+.68,yy,back_z-1.65,1.06,1.16,roof_inner-back_z+1.8))
    mountbits.append(box(nose_x+.16,yy,back_z-1.65,.68,1.16,2.95))
# Reserve the complete straight withdrawal path of the climate chamber lid.
# Register its clearance to the original carrier axes so corner relief stays local.
lid_box=cover.BoundBox
lid_clear=rotate(box(lid_box.XMin-.30,lid_box.YMin-.30,5.0,
                     lid_box.XLength+.60,lid_box.YLength+.60,lid_box.ZMax-4.7),-CLAMP_ANGLE)
# Preserve the original collar and seats underneath the new rail.
base_kept=local_shell.common(lid_clear)
shell=combine([shell.cut(lid_clear),base_kept]) if base_kept.Volume>.001 else shell.cut(lid_clear)
body=combine([shell,*mountbits])
xiao_test=body.common(box(heel_x-3.4,-12.6,back_z-1.85,XIAO_L+7.2,25.2,USB_ROOF-back_z+2.0)).removeSplitter()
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
    for k,s in board.items():feature(k,s,not k.startswith(('External_','XIAO_wire_row','XIAO_joint_')))
    feature('Component_disk',rotate(face,-CLAMP_ANGLE),False)
    for k,s in [('Cam_coupon',clamp_test),('USB_coupon',xiao_test)]:feature(k,s,False)
    doc.recompute();doc.saveAs(str(OUTPUT/'Side-USB-assembly.FCStd'));A.closeDocument(doc.Name)

if __name__=='__main__':
    export_upgrade()

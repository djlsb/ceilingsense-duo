"""Rebuild the five-plate Bambu Studio project from the exported meshes."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import zipfile
import xml.etree.ElementTree as ET
import argparse
parser=argparse.ArgumentParser(description="Build a five-plate portable Bambu Studio project from one mechanical kit.")
parser.add_argument("kit",choices=['ld2450','ld2460','closet-pir-2450-2410c','closet-pir-2460-2410c'])
parser.add_argument('--connector-coupon', action='store_true',
                    help='Export just the 52 mm LD2450 plug-fit test plate.')
parser.add_argument('--mount-test', action='store_true', help='Bench-test the XIAO wall mount and, for the 52 mm kit, a working clamp section.')
parser.add_argument('--face-pair', action='store_true', help='52 mm replacement carrier and sleeve only.')
parser.add_argument('--barrel', action='store_true', help='52 mm reinforced replacement barrel only.')
parser.add_argument('--xiao-fit',action='store_true',help='Actual 52 mm USB wall and removable heel keeper.')
parser.add_argument('--wings', action='store_true', help='Matched pair of common swing wings, nut mouths up.')
parser.add_argument('--side-usb',action='store_true',help='Print the side USB mount and cam-driven wings, with a separate bench-test plate.')
parser.add_argument('--full',action='store_true',help='Include the component disk, optics and remaining parts with --side-usb.')
parser.add_argument('--terminal-fit',action='store_true',help='Print only the soldered XIAO fit coupon for the selected side USB barrel.')
args=parser.parse_args()
if args.terminal_fit and (not args.side_usb or args.full):
    parser.error('Use --terminal-fit with --side-usb for a single coupon.')
if args.full and not args.side_usb:parser.error('Use --full with --side-usb.')
if args.side_usb and any((args.wings,args.xiao_fit,args.barrel,args.face_pair,args.mount_test,args.connector_coupon)):parser.error('Choose only --side-usb.')
if args.wings and (args.kit!='ld2450' or args.barrel or args.face_pair or args.mount_test or args.connector_coupon or args.xiao_fit):
    parser.error('Use ld2450 --wings for the common pair.')
if args.xiao_fit and (args.kit!='ld2450' or args.barrel or args.face_pair or args.mount_test or args.connector_coupon):
    parser.error('Select just --xiao-fit with the 52 mm kit.')
if args.barrel and (args.kit!='ld2450' or args.face_pair or args.mount_test or args.connector_coupon):
    parser.error('Select just --barrel with the 52 mm ld2450 kit.')
if args.face_pair and (args.mount_test or args.connector_coupon or args.kit!='ld2450'):
    parser.error('Select the 52 mm kit and only the face-pair option.')
if args.mount_test and args.connector_coupon:parser.error('Choose one test plate.')
kit=args.kit
if args.connector_coupon and kit!='ld2450':
    parser.error('The plug-fit test plate belongs to the 52 mm LD2450 kit.')
root=Path(__file__).resolve().parent.parent/'models'/kit
project_name=kit+('-wings.3mf' if args.wings else '-xiao-fit.3mf' if args.xiao_fit else '-barrel.3mf' if args.barrel else '-connector-fit.3mf' if args.connector_coupon else '-mount-test.3mf' if args.mount_test else '-face-pair.3mf' if args.face_pair else '.3mf') 
original_root=root
if args.side_usb:
    root=root.parent/'side-usb'/kit
    project_name='Full-kit.3mf' if args.full else 'Side-USB-and-cams.3mf'
scratch=TemporaryDirectory(prefix='hallway-project-')
temp=Path(scratch.name)
app=Path('/Applications/BambuStudio.app/Contents')
vend=app/'Resources/profiles/BBL'
def profile(kind,name):
    def load(name):
        v=json.loads((vend/kind/(name+'.json')).read_text())
        base=load(v.pop('inherits')) if 'inherits' in v else {}
        for included in v.pop('include',[]):
            fragment=load(included)
            base.update({k:value for k,value in fragment.items()
                         if k not in ('name','type','instantiation','from','setting_id')})
        base.update(v)
        return base
    data=load(name)
    ext={'machine':'printer_settings_id','process':'print_settings_id','filament':'filament_settings_id'}[kind]
    data[ext]=[name] if kind=='filament' else name
    return data
def dump(path,obj):
    path.write_text(json.dumps(obj))
    return str(path)
machine=dump(temp/'machine.json',profile('machine','Bambu Lab H3C 0.4 nozzle'))
pr=profile('process','0.20mm Standard @BBL H3C')
pr.update(wall_loops='4',brim_type='no_brim',curr_bed_type='Textured PEI Plate',
          outer_wall_speed=['50']*3,inner_wall_speed=['80']*3,
          outer_wall_acceleration=['1600']*3,inner_wall_acceleration=['2300']*3,
          small_perimeter_speed=['35']*3,small_perimeter_threshold=['10']*3,
          reduce_crossing_wall='1',support_filament='1',support_interface_filament='3',
          support_interface_top_layers='2',support_interface_bottom_layers='2',
          support_top_z_distance='0',support_bottom_z_distance='0',
          support_interface_spacing='0',support_bottom_interface_spacing='0')
if kit=='ld2450' or args.side_usb:
    pr.update(flush_into_support='0', support_object_xy_distance='0.48',
              tree_support_tip_diameter='0.8',tree_support_wall_count='1',
              tree_support_branch_distance='6',independent_support_layer_height='0')
process=dump(temp/'process.json',pr)
materials=[('Generic PLA @BBL H3C','#ECEBE6'),('Generic PETG @BBL H3C','#C6E6E9'),
           ('Bambu Support For PLA @BBL H3C','#B4C3A4')]
fils=[dump(temp/('fil'+str(i)+'.json'),dict(profile('filament',name),filament_colour=[color]))
      for i,(name,color) in enumerate(materials)]
if args.full:
    with zipfile.ZipFile(original_root/(kit+'-stl.zip')) as meshes:
        for member in meshes.namelist():
            if Path(member).name!=member or not member.endswith('.stl'):raise ValueError(member)
            meshes.extract(member,temp/'original')
def obj(name,slot=1,support=False):
    path=root/'STL'/(name+'.stl')
    if args.full and not path.exists():path=temp/'original'/(name+'.stl')
    d=dict(path=str(path),count=1,filaments=[slot])
    if support:
        d['print_params']={'enable_support':'1','support_type':'normal(auto)',
                           'support_on_build_plate_only':'1' if name=='Lux_saddle' else '0'}
        if kit=='ld2450' or args.side_usb:
            d['print_params'].update(support_type='tree(auto)',support_style='tree_slim')
            if name in ('Sleeve','Side_USB_barrel','Cam_test','USB_test'):
                d['print_params'].update(wall_loops='5')
    if name in ('Swing_clamp_x2','Cam_wing'):
        # The tapered free end has a shallow external underside. Bed-only trees
        # can reach it from below while the blind nut pocket opens at the top.
        d['print_params']={'enable_support':'1','support_type':'tree(auto)',
                           'support_style':'tree_slim','support_on_build_plate_only':'1',
                           'support_threshold_angle':'28','support_object_xy_distance':'0.48',
                           'tree_support_wall_count':'1','brim_type':'outer_only','brim_width':'3',
                           'brim_object_gap':'0.10'}
    if slot==2:
        d['print_params']={'sparse_infill_density':'100%','wall_loops':'8',
                           'top_surface_pattern':'concentric','bottom_surface_pattern':'concentric'}
        if name=='Upright_control':
            d['print_params'].update(brim_type='outer_only',brim_width='3',brim_object_gap='0.15')
    return d
def plate(name,objs):return dict(plate_name=name,need_arrange=True,objects=objs)
hardware=[obj('Sleeve',support=True),obj('Swing_clamp_x2'),obj('Air_pod_lid')]
hardware[1]['count']=2
if kit=='ld2450':hardware.append(obj('XIAO_heel_keeper'))
plates=[plate('01 - PLA optical test socket and saddle',[obj('Optic_fixture'),obj('Lux_saddle',support=True)]),
        plate('02 - Clear PETG light pipe and upright control',[obj('Light_pipe',2),obj('Upright_control',2)]),
        plate('03 - PLA room-side carrier',[obj('Carrier')]),
        plate('04 - PLA sleeve and service hardware',hardware),
        plate('05 - PLA gauges and optional keeper',[obj('Clip_coupon'),obj('Fit_coupon'),obj('XIAO_wall_coupon',support=True)]+([obj('Tracker_fit')] if '2460' in kit else [])+([obj('PIR_keeper'),obj('PIR_coupon')] if kit.startswith('closet') else []))]
if kit=='ld2450':
    connector_test=[obj('Connector_carrier_coupon'),obj('Connector_sleeve_coupon',support=True)]
    if args.connector_coupon:
        plates=[plate('52 mm LD2450 side-entry fit test',connector_test)]
    else:
        plates[-1]['objects'].extend(connector_test+[obj('Swing_wall_coupon',support=True)])
if args.mount_test:
    samples=[obj('XIAO_wall_coupon',support=True)]
    if kit=='ld2450':samples.extend([obj('Swing_wall_coupon',support=True),obj('Swing_clamp_x2'),obj('XIAO_heel_keeper')])
    plates=[plate('Bench test - wall clips and captive clamp',samples)]
if args.face_pair:
    plates=[plate('52 mm three-tab carrier',[obj('Carrier')]),
            plate('Matching barrel and roof',[obj('Sleeve',support=True),obj('XIAO_heel_keeper')])]
if args.barrel:
    plates=[plate('52 mm reinforced barrel - roof on plate',[obj('Sleeve',support=True),obj('XIAO_heel_keeper')])]
if args.xiao_fit:
    plates=[plate('XIAO - test the board and USB cable',[obj('XIAO_wall_coupon',support=True),obj('XIAO_heel_keeper')])]
if args.wings:
    pair=obj('Swing_clamp_x2')
    pair['count']=2
    plates=[plate('Two drywall wings - nut mouths up',[pair])]
if args.side_usb:
    pair=obj('Cam_wing')
    pair['count']=2
    if args.full:
        plates[3]=plate('04 - Side USB barrel and cam hardware',[obj('Side_USB_barrel',support=True),pair,obj('Air_pod_lid')])
        plates[4]['objects']=[o for o in plates[4]['objects'] if Path(o['path']).stem not in ('XIAO_wall_coupon','Swing_wall_coupon','XIAO_heel_keeper')]
        plates[4]['objects']+=[obj('Cam_test',support=True),obj('USB_test',support=True),obj('Cam_wing')]
    else:plates=[plate('1 - Bench test with one M3 screw and XIAO',[obj('Cam_test',support=True),obj('Cam_wing'),obj('USB_test',support=True)]),
            plate('2 - Side USB barrel and two driven wings',[obj('Side_USB_barrel',support=True),pair])]
if args.terminal_fit:
    project_name='XIAO-terminal-fit.3mf'
    plates=[plate('Side USB - soldered XIAO fit',[obj('USB_test',support=True)])]
job=dump(temp/'assembly.json',dict(plates=plates))
args=[str(app/'MacOS/BambuStudio'),'--debug','2','--load-settings',';'.join((machine,process)),'--load-filaments',';'.join(fils),'--load-assemble-list',job,'--outputdir',str(temp),'--export-3mf',project_name]
subprocess.run(args,check=True)
# Studio's command-line assembler omits the project-level nozzle slot inventory.
# Define two standard 0.4 mm slots and preserve material IDs across all plates.
with zipfile.ZipFile(temp/project_name) as src, zipfile.ZipFile(root/project_name,'w',zipfile.ZIP_DEFLATED) as dst:
    for item in src.infolist():
        data=src.read(item)
        if item.filename=='Metadata/project_settings.config':
            settings=json.loads(data)
            settings.update(extruder_nozzle_slot=['0','1'],extruder_nozzle_count=['2'],
                            extruder_nozzle_diameter=['0.4','0.4'],extruder_nozzle_volume_type=['Standard']*2,
                            filament_map=['1','1','1'],filament_map_2=['1','1','1'],filament_volume_map=['0','0','0'],
                            filament_nozzle_map=['1','2','2'])
            data=json.dumps(settings,indent=2).encode()
        if item.filename=='Metadata/model_settings.config':
            layout=ET.fromstring(data)
            for plate_node in layout.findall('plate'):
                for key,value in [('filament_maps','1 1 1'),('filament_volume_maps','0 0 0'),('filament_nozzle_maps','1 2 2')]:
                    ET.SubElement(plate_node,'metadata',key=key,value=value)
            data=ET.tostring(layout,encoding='utf-8',xml_declaration=True)
        dst.writestr(item,data)

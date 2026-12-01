"""Check XIAO solder, component and carrier clearances against the fitted end supports."""
from side_usb import *


def check_terminals():
    pcb_data=json.loads((HERE/'xiao-footprints.json').read_text())
    physical={}
    for item in pcb_data['courtyards']:
        ref=item['ref']
        x1,y1,x2,y2=item['xy']
        # Keep a conservative height allowance. Pads, antenna and USB use the
        # registered mechanical envelopes in addition to this XY placement check.
        assert item['layer']=='F.Cu',ref
        height={'USB1':3.2,'K1':1.6,'K2':1.6,'ANT1':2.2,'ANT2':3.4}.get(ref,3.4)
        physical[ref]=box(heel_x+x1,y1,board_top,x2-x1,y2-y1,height)
    sets={'solder':Part.makeCompound(list(terminals.values())),
          'components':Part.makeCompound(list(physical.values()))}
    fixed=combine([shell,*mountbits[len(hooks):]])
    clip_region=Part.makeCompound(mountbits)
    pivot=V(nose_x-.45,0,back_z)
    # At each pose check both ends of the modeled hook travel. Check the full
    # region swept by its rigid profile moving outward during the snap.
    sweeps=[]
    for h,v in zip(hooks,hook_travel):
        backs=[f for f in h.Faces if f.normalAt(*f.Surface.parameter(f.CenterOfMass)).dot(v)>.001]
        sweeps.append(combine([h,h.translated(v),*[f.extrude(v) for f in backs]]))
    swept_hooks=Part.makeCompound(sweeps)
    fixed_region=fixed.common(box(heel_x-8,-13,22,XIAO_L+14,26,40))
    nearest={}
    def record(k,d):
        nearest[k]=min(nearest.get(k,float('inf')),d)
    for name,s in sets.items():
        # Lower the tilted assembly 14 mm from its entry pose to start inside
        # the open barrel. Use 0.10 mm spacing, then slide and rock into place.
        poses=([('approach',-entry_offset,-entry_tilt,-i*.10) for i in range(140,-1,-1)]
               +[('slide',-entry_offset*i/11,-entry_tilt,0) for i in range(11,-1,-1)]
               +[('seat',0.,-i*.25,0) for i in range(4*entry_tilt,-1,-1)])
        for phase,dx,a,dz in poses:
            moving=s.rotated(pivot,V(0,1,0),a).translated(V(dx,0,dz))
            for tag,target in [('fixed',fixed),('hooks',swept_hooks)]:
                # Distances to the full barrel are relatively expensive; restrict
                # the solids to a strictly enclosing board-workspace box.
                if tag=='fixed':target=fixed_region
                d=moving.distToShape(target)[0]
                record(name+'_'+phase+'_'+tag,d)
        record(name+'_seated_to_mount',s.distToShape(clip_region)[0])
    return nearest

if __name__=='__main__':
    distances=check_terminals()
    print(distances,flush=True)
    assert min(distances.values())>=.14,distances
    report={'variant':VARIANT,'board':'Seeed Studio XIAO ESP32C6 PCB v1.0',
            'occupied_pads_checked':sorted(terminals),'available_pads':sorted(reserve_names),
            'component_courtyards_checked':len(json.loads((HERE/'xiao-footprints.json').read_text())['courtyards']),
            'rock_angle_deg':entry_tilt,'nose_entry_travel_mm':entry_offset,
            'minimum_sampled_distances_mm':{k:round(v,3) for k,v in distances.items()},
            'approach_travel_mm':14,'approach_sample_step_mm':0.10,'angle_sample_step_deg':0.25,
            'assumed_hook_displacement_mm':[v.Length for v in hook_travel],
            'physical_fit':'pending soldered board and cable trial'}
    (OUTPUT/'terminal-checks.json').write_text(json.dumps(report,indent=2)+'\n')

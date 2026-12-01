# Side USB-C barrel and driven drywall wings

The XIAO ESP32C6 lies flat against the inside of the closed end. Its USB-C socket faces the side of the barrel. Two 4.8 mm wide PLA hooks use the component disk’s clip profile and grip the short edge opposite USB. Two fixed lips catch the USB end. Small pads support the PCB edges and leave room under the components.

![XIAO and side USB opening on the 52 mm bench section](side-usb.png)

## Choose the matching barrel

| Housing | Cutout | Replacement barrel and bench tests | Complete print kit |
|---|---|---|---|
| Standard LD2450 + LD2410C | 52 mm | [Bambu project](ld2450/Side-USB-and-cams.3mf) | [Full kit](ld2450/Full-kit.3mf) |
| Standard LD2460 + LD2410C | 88 mm | [Bambu project](ld2460/Side-USB-and-cams.3mf) | [Full kit](ld2460/Full-kit.3mf) |
| Closet PIR, with LD2450 or without a tracking radar | 76 mm | [Bambu project](closet-pir-2450-2410c/Side-USB-and-cams.3mf) | [Full kit](closet-pir-2450-2410c/Full-kit.3mf) |
| Closet PIR with LD2460 | 88 mm | [Bambu project](closet-pir-2460-2410c/Side-USB-and-cams.3mf) | [Full kit](closet-pir-2460-2410c/Full-kit.3mf) |

Use the existing matching component disk, climate lid and optical parts. Install the revised barrel with two matching cam wings. The track prints as part of the one-piece barrel. Each wing prints separately with the square-nut opening up, so the guide can be cleaned and the wing can be replaced. The roof is 57.9 mm behind the finished ceiling. Allow space beside the housing for the USB plug and cable bend. The modeled straight plug projects about 21.5 mm beyond the barrel before its cable jacket.

## Try the hardware before printing the barrel

Open the **replacement project** in Bambu Studio. Plate 1 has the XIAO mount, a full-height section of one clamp track and one wing. Plate 2 has the complete replacement barrel and two wings. The H3C projects use a 0.4 mm nozzle, 0.20 mm layers, structural PLA in slot 1 and Bambu Support For PLA on the support interfaces in slot 3. After the parts cool, peel the trees from the side port, nose lips, screw bearing and track. Check that the screw spins freely in each plain bearing and that the wing follower can enter the straight track from outside.

**XIAO.** With the board unpowered and the USB socket facing the roof, slip the USB end under both fixed lips. Press the opposite short edge toward the roof until both hooks catch the laminate. The solder side faces the open barrel. Check that both hooks overlap the board, then plug and unplug the actual cable five times while holding the coupon. The board should stay seated with the cable removed. To release it, ease both heel hooks away from the PCB and tip the heel toward the opening. The nominal port opening is 13.7 × 8.7 mm. Actual plug mouldings and solder height vary. [Seeed board photos and dimensions](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/)

**One clamp.** Insert a thin square nut flat into the wing. With the screw removed, hold the wing in its extended orientation, halfway up the straight track. Slide its short heel into the groove from outside, lining the nut up with the screw bearings. Start the screw from the countersunk room-side seat, through the nut and rear bearing. Fit the nylon-insert locknut on the screw tip. Leave approximately 0.3 mm of axial play at the rear bearing so the screw turns freely. The locknut must engage its nylon insert. Assemble both production wings this way on the bench.

![Folded, deployed and drawn down positions of the orange wing](cam-motion.png)

Viewed from the screw head, turn counterclockwise to raise and fold the wing. Clockwise rotation pulls its heel down the curved groove, swinging the pad out 68° over a 3.8 mm drop. Nominal full deployment takes about eight turns of the M3 screw. The straight guide then holds the pad extended while the nut travels 0.5 mm per turn. Reverse to raise and fold it for removal. Stop when parked. A full bench cycle should work with fingers off the wing. If the wing stalls, check the locknut end play and look for remaining support in the curved groove before turning further.

**Drywall trial.** Use a scrap with the actual ceiling thickness and cutout. Start with both wings fully folded, insert the complete barrel, turn both screws from below until the pads bear on the back, then reverse and withdraw it. Check the USB cable in the same trial. A straight plug projects outside the cutout diameter. Connect from the cavity side if accessible, or first prove the preconnected insertion and removal path with the actual cable on scrap. Leave slack for withdrawal. The modeled drywall range is 12–32 mm. Physical clamp force, repeated clip life, actual nut fit and closed-ceiling cable routing await this trial.

## Hardware for one housing

| Qty | Hardware |
|---:|---|
| 2 | M3 × 40 mm fully threaded, 0.5 mm pitch, 90° countersunk screws |
| 2 | M3 DIN 562 thin square nuts, 5.5 × 5.5 × 1.8 mm |
| 2 | M3 DIN 985 nylon-insert locknuts |
| 2 for Closet PIR | M2 × 5 mm pan-head screws for the lens keeper |

The XIAO clips and one-piece roof use zero fasteners. Each kit folder includes the assembled FreeCAD file, print-oriented meshes, CAD clearance checks and slicer results. The board solids show nominal PCB, connector and component clearance envelopes. The CAD source is [side_usb.py](../../cad/side_usb.py), with the fit and motion checks in [check_side_usb.py](../../cad/check_side_usb.py).

Bambu Studio selected its hybrid tree fallback for some H3C toolpaths. The material check confirmed slot 3 for every support interface on all 28 plates. Its preview processor logged the stock H3C end-of-print AMS unload command (T65535). The downloads are editable projects. Slice them after mapping your filaments. Use the USB coupon for port fit and the large ring gauge for cutout fit.

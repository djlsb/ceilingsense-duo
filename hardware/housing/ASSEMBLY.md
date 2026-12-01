# Assembly and fit test

For the side-facing USB-C mount and screw-driven drywall wings, open the [side USB assembly guide](models/side-usb/README.md). It includes the current complete kits, replacement barrels and bench tests. The 52 mm hallway kit uses the existing component disk and M3 hardware.

## Roof-USB assembly instructions


Choose the populated build in [the index](README.md) before making a hole. The 52 mm R7-derived carrier fits the standard LD2450/LD2410C pair. The LD2460 measures 49.50 × 32.00 mm in Hi-Link’s drawing, giving a 58.94 mm board diagonal before clips, plugs or a second sensor. It uses the 88 mm chassis. Closet PIR configurations without an LD2460 share the 76 mm chassis. The larger layouts require the corresponding cutout. All dimensions are millimetres.

## Print and bench-fit

Open the selected five-plate 3MF as a project in Bambu Studio. It targets an H3C with 0.4 mm nozzles and 0.20 mm layers. For another printer, import the millimetre STLs or select that printer and reslice. Keep the supplied orientations. The 52 mm keeper prints flat on its broad face. Use five walls for the reinforced 52 mm barrel and four for the other structural parts. Use structural PLA for support bases and **Bambu Support For PLA** for every support interface. The project assigns these to filament slots 1 and 3, respectively. Slot 2 is the clear PETG optic. Check these assignments when remapping to your AMS. The supported parts use two dense interface layers and a zero contact gap. The PETG optics print without supports. Inspect the snap reliefs, countersinks and USB opening in preview. Print the components at 100% scale.

| Plate | Material and parts | First-article check |
|---|---|---|
| 1 | Opaque PLA optical socket and serviceable BH1750 saddle | An opaque dark spool is useful for these concealed parts. The saddle transfers to the carrier. |
| 2 | Clear PETG side-printed light pipe and identical upright control | Use the same dry, clear spool for both. Compare the mean exposed-minus-covered BH1750 reading at a fixed lamp distance. Retain the better guide. |
| 3 | Plain opaque PLA room-side carrier | The PCB springs, climate chamber and face snaps print as one part. |
| 4 | PLA integral barrel and roof, two swing wings, AHT lid and 52 mm XIAO keeper | Print the roof on the bed. Remove support from the inner screw seats, upper bearings and XIAO mount through the open front. Confirm both wings swing freely. |
| 5 | PLA fit gauges, XIAO wall mount and (52 mm only) clamp section. Closet PIR adds a stock-lens socket coupon and keeper | Test cutout and board fit here first. On LD2460 kits, **Tracker_fit** reproduces all four springs and both end stops around the full-size module. Use the yellow/gold antenna side toward the gauge floor. The smaller paired gauge tests the still sensor. |

On LD2450 kits the two-ended clip coupon takes 15 or 22 mm wide, 1.6 mm thick scrap PCB strips. Release ten times. Check for stress whitening, cracks, permanent spread and loss of capture when inverted. The large ring gauge checks insertion and flange seating. Its crossbar models the USB shoulder, two mounting holes and die target on the GY-302, and the 2.11 mm climate-board thickness slot.

**Closet PIR coupon.** Use the actual Adafruit #4871 with its attached Fresnel lens. Push the dome in from behind with the pins pointing into the cavity. Seat the lens rim on the tapered opening, slide the keeper over the unplugged board and install two M2 × 5 pan-head screws snugly against the printed bosses. The keeper bears on the rear rim. Avoid loading the optical dome or PCB. Check for rattle, rotation, whitening and lens separation. Unplug the 3-pin lead before removing the keeper. The coupon uses the same lens opening, seat, keeper and pilot spacing as the carrier.

The checked 0.4 mm nozzle resolves the 1.72 mm radar spring stems with four nominal 0.4 mm lines. Their widths are 4.8 mm on the tracking radar and 6.2 mm on the still radar. A 0.2 mm nozzle can resolve more detail but increases print time. With a 0.8 mm nozzle, inspect the 0.40 mm hook shoulder, narrow release gaps and room vents in preview before using the coupon. Nozzle size alone does not predict retention. Use 0.20 mm layers for the checked project. Any nozzle or layer-height change needs a fresh clip coupon.

## Check the light pipe at the hallway switching point

Seat the BH1750 with its sensing die over the pipe. Keep the ceiling-facing side shaded as it will be when installed. Under steady light, record several readings with the sensor bare, then installed behind the pipe, at the same position and angle. With the assembly still lit, cover just the room-side inlet with an opaque patch and record the range again. A substantial reading with the inlet covered points to light entering by another path. Repeat just below and above the intended lighting threshold. If both bands separate reliably, use an installed-sensor threshold or calibrate against the bare readings. If the dim and covered readings overlap, first try higher sensor sensitivity or improve the optical path. Multiplying the readings scales their noise and step size too. For low-light comparisons use raw counts when available because the current Matter firmware reports readings below 1 lux as zero. [BH1750FVI technical note, optical window adjustment and high-resolution mode 2](https://cdn.velleman.eu/downloads/29/infosheets/bh1750fvi-e_datasheet.pdf)

## Assemble the carrier

1. Fit only the boards in the selected build guide. Fit the tracking radar and still radar antenna-side down where specified. Seat bare PCB edges on the ledges until each clip returns over the back of the board. Route leads rearward or inward in the corresponding keepouts. Release the edge clips with the carrier lowered and the light saddle removed.
2. Slide the clear insert long end first into the chimney from the rear. Align its ear with the slot. The stop holds the room end flush and the removable saddle traps the ear. Clip the GY-302 onto its pins with the die facing the guide. The modeled die clearance is 0.25 mm at maximum upward play.
3. Insert the AHT20 + BMP280 board sensing end first, packages toward the outer room vents. Route leads through the lid notch and engage both lid fingers. Seal only the wire notch with removable putty. Leave the face vents clear.
4. For Closet PIR, transfer the fitted #4871 and keeper from the coupon to the face. The factory lens protrudes through the trim. Leave unused radar seats empty. Keep insulated ground joints behind the board deck. The Closet PIR model allows a **24 × 12 × 6 mm** splice volume. Match the size of the completed insulated joint, including solder. A full-size protoboard needs its own fit check.
5. **52 mm revision 4.3:** Slide the XIAO USB-first along the guides, then slide the printed keeper across the heel until it latches. [Close-up and removal](models/ld2450/build.md#xiao-keeper-and-usb-fit-test). **76 and 88 mm housings:** Fit the XIAO with the USB end first. Tip the PCB slightly away from the wall, locate the USB shell in the roof opening, then press the heel toward the barrel wall. Two short cantilever tabs snap over the heel edge. These use the same hook section as the bottom-disk PCB clips. Bare-edge ledges hold the board clear of the wall. For removal, unplug the cable, push the two hook tips toward the open front, and tip the heel away from the wall.

[Retainer close-ups](illustrations/retainers.png) show the carrier assemblies. Each variant also has a populated CAD view.

![Side printing, rear insertion and capture of the removable light pipe](illustrations/light-pipe.png)

## Clamp, install and service

The clamp sequence below also shows the earlier XIAO mount. The 52 mm revision uses the [removable heel keeper](models/ld2450/xiao-keeper.png).

![Folded and deployed clamps, earlier XIAO wall clips and rear USB opening](illustrations/wall-mount.png)

**Try the [52 mm bench-test plate](models/ld2450/ld2450-mount-test.3mf) first.** It contains a section of the actual screw seat and rear bearing, one wing, and the populated-board wall-mount coupon. Use one M3 × 40 screw, one M3 DIN 562 square nut and one locknut from the installation hardware. Test the guide, nut capture and full travel. Then fit the actual soldered XIAO with its sliding keeper and cycle its USB plug. The receptacle should fully mate, the overmold should clear the roof, and the PCB should stay captured when the cable is unplugged. The CAD allows 0.29 mm of metal shell beyond the roof. If the plug bottoms against the print before seating, check the nose projection with that board and cable.

Print both wings with the rectangular nut openings up. After cooling, peel away the outer brim and the supports under the exterior overhang. The nut slot and screw bore print clear. [Two-wing print plate](models/ld2450/ld2450-wings.3mf) · [Nut installation](models/ld2450/build.md#where-the-square-nuts-go)

[See the nut entry slot and a cutaway of the seated nut](models/ld2450/clamp-nut.png).

1. **Preassemble on the bench.** Use two fully threaded M3 × 40 mm, 90° countersunk screws with approximately 6 mm heads, two M3 DIN 562 thin square nuts (5.5 × 5.5 × 1.8 mm), two M3 DIN 985 locknuts and the two printed wings. Slide a square nut into each wing through the side slot until its thread aligns with the clearance hole. The upper and lower pocket walls capture the nut axially. The screw engages the steel nut. [Manufacturer's square-nut drawing](https://www.ettinger.de/en/product-datasheet/16e91da729cb7bd9251411ae2f9ca43a/create)
2. **Capture and check travel.** Pass each screw from the room end through its countersunk seat, through the wing's square nut, and through the rear bearing lug. Fit the external locknut with about 0.2–0.5 mm of axial play while the screw head is seated. The locknut must engage its nylon completely. The screw turns at a fixed height. Its 0.5 mm pitch moves the square nut and wing 0.5 mm per revolution once the wing's tongue enters the vertical slot. The slot prevents folding during ascent or descent. The curved top pocket allows folding only at the raised parking position. Run the complete mechanism on the test section before installing it.

3. **Park, then insert.** Looking from the room end, turn both screws counterclockwise until each wing rises along its guide to the rear bearing and then folds tangentially along the sleeve flat. Stop at contact. Confirm folded visually. Connect the low-voltage USB cable to the XIAO outside the integral roof while the whole assembly is below the opening. Leave a service loop and feed the cable and parked barrel through the cutout until the flange seats. The front carrier stays off during this step.
4. **Clamp from below.** Turn each screw clockwise by hand from the room side. The wing turns out in the top pocket. Its tongue then enters the vertical guide slot, and further screw rotation lowers it onto the drywall. Alternate screws until the flange sits evenly. Stop as soon as it holds. Check the hole is sound, both pads have clear space to deploy, and neither wing spins or strips. Test the complete mechanism in scrap drywall before ceiling installation. The small working section lets you watch the motion first.
5. **Fit and service the face.** Connect the front harness and engage each face snap (three on the 52 mm hallway carrier, two on the other carriers). To service the sensors, release the snaps in turn through their trim scallops with a plastic pick, holding each released edge slightly lowered. To reach the external USB plug or remove the whole barrel, support the flange and turn both clamp screws counterclockwise until both wings have risen completely into their parking pockets and folded. Lower the assembly on the cable slack. The AC-to-USB supply stays in its original enclosure outside the printed housing.

The revised clamp motion is shown below.

![Square nut moves with the wing along a fixed-height screw](illustrations/clamp-travel.png)

**Modeled installation envelope.** All four kits accept 12–32 mm drywall in CAD, including the measured 14 mm hallway location. Measure upstairs at both clamp positions. The underside of a parked wing is 36.52 mm above the ceiling plane. Reserve at least 11 mm of clear lateral space beyond the hole around each wing sweep. Allow 57.9 mm behind the finished ceiling for the integral roof and 81.2 mm to the end of the modeled straight plug, plus the actual cable bend and service slack. On the 52 mm version the parked wings stay within a 51.79 mm diameter and check this tight nominal passage on the ring gauge with both wings fitted. Each deployed wing bears on about 51 mm² outside the hole. The trim projects 3.1 mm into the room. Closet PIR adds a modeled 4.73 mm of dome beyond the trim. Load capacity, long-term creep, actual deployment friction and lens projection need first-article checks.

## Dimensions, sources and limitations

| Part | Design input | Bench confirmation |
|---|---|---|
| HLK-LD2450 | 44 × 15 board. On the 52 mm kit the revised side-entry allowance is 8.8 mm across, 4.5 mm high, with 2.55 mm beyond the board end. See the [two-part 52 mm cable test](models/ld2450/build.md#ld2450-cable-fit). Closet kits use the earlier 5.7 × 8.6 × 5.4 allowance and require a separate harness fit check. [Hi-Link manual §4.1](https://catalog.tinytronics.nl/product_files/006000_HLK-LD2450-Instruction-Manual.pdf) | Confirm connector and wire bend on the delivered module. |
| HLK-LD2460 | 49.50 × 32.00 outline, 2.00 mm pin pitch on drawing. Eight-pin end at −X in CAD; service volume 9.6 × 12.2 × 11.5 above the PCB, plus a 5 mm high lead return. Two-pin end at +X has 7.4 × 8.2 × 9.0. [Hi-Link user manual V1.1, Fig. 1, Fig. 3 and Table 1](https://storage.googleapis.com/mauser-public-images/prod_description_document%2F2025%2F260%2F6cd542c6b5413b0b7fa67e9f994332fc_hlk-ld2460_2t4r_multi_target_trajectory_tracking_module_manual_v1.1.pdf) | Try the full board coupon. Measure actual PCB thickness and the tallest **fully mated connector with its lead turned for installation**, from the PCB back. Plug and bend volumes are provisional. |
| HLK-LD2410C | 22 × 16 board; 13 × 3.1 × 8.5 rear header allowance. Radar seats assume 1.6 mm PCB, 0.24 mm vertical play and 0.40 mm shoulder overlap. [Hi-Link manual §5](https://fibel.no/wp-content/uploads/2025/01/HLK-LD2410C_datasheet.pdf) | Confirm solder and header fit; keep all metal and wiring clear of the antenna field. |
| Adafruit #4871 | Adafruit specifies a 13.8 mm factory lens and nominal 100° field. Its HC-SR312 / AM312 sheet gives a 10 × 8 mm PCB. The model uses a 13.10 mm room aperture, 14.36 mm rear pocket and 11.70 mm keeper bore. The dome profile, shoulder and neck are provisional. [Adafruit product](https://www.adafruit.com/product/4871) · [supplied datasheet](https://cdn-shop.adafruit.com/product-files/4871/4871_C15784.pdf) · [DigiKey exact SKU](https://www.digikey.com/en/products/detail/adafruit-industries-llc/4871/13922055) | First try the unpowered lens coupon. For a correction, measure the neck diameter where the keeper passes and the distance from dome tip to the load-bearing rear rim. These determine keeper bore and seat depth. The nominal optical field and sensing distance need an installed walk test. |
| Seeed XIAO ESP32C6 | Seeed PCB layout gives 17.78 × 20.955 × 1.60 mm with rounded corners. The model reserves separate front component, antenna, switch, back-component and two solder/header envelopes, with 9 mm available at each rear header row. The roof port is 9.8 × 3.76 mm. The modeled cable has a 13 × 8 × 23 mm straight overmold and a 4.5 mm jacket. [Seeed drawings and pinout](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/) | Check the actual cable, soldered pins and bend room. |
| BH1750 and climate breakouts | GY-302 13.5 × 18, 8.70 mm mounting pitch; die center 3.90 mm toward header from hole line. Air board nominal 15 × 15. | Revisions differ. Check the sensor-side package, hole spacing and die alignment on the coupons. |

The room-facing radar aperture in CAD excludes 0.8 mm around each PCB edge for seating. The active area looks through a uniform 1.1 mm unfilled PLA face with 4.45 mm nominal air gap. CAD checks cover normal-axis aperture, populated board envelopes, plugs, clip travel, positive retention, fasteners, carrier withdrawal, captured-wing passage and rotation and the clamp interval. CAD does not measure angular RF response, radar coexistence, PIR coverage, optical throughput, PLA fatigue, warm-load creep or ambient-temperature accuracy. Compare radar tracking face-on and face-off, PIR response at the edge of the intended closet, covered/exposed light readings, and steady-state temperature against a room reference. Test on scrap drywall at the measured thickness before committing to the ceiling.

## Editable files

Each configuration has a FreeCAD document with printable solids and a group of fitted hardware envelopes. The boards and factory dome are visible. Toggle individual parts or service volumes in the tree to inspect any angle. The dome represents the factory lens envelope. Its optical facets are schematic. To change dimensions, edit **cad/housing.py** and rebuild with FreeCAD Python. The compact front sleeve lip uses the original project-owned nose geometry. Dimensions in the source control the swing wings, integrated roof and wall mount.

Each kit also includes an **aligned two-material 3MF** of the installed plastics at 14 mm drywall thickness, with opaque PLA parts and the clear pipe registered to the same coordinates. Use it for inspection. The separate five-plate 3MF places each part in its print orientation.

On macOS, from the top of this package:

```sh
export PYTHONPATH=/Applications/FreeCAD.app/Contents/Resources/lib
DUO_VARIANT=closet-pir-2460-2410c /Applications/FreeCAD.app/Contents/Resources/bin/python cad/housing.py
python3 cad/print_project.py closet-pir-2460-2410c
/Applications/FreeCAD.app/Contents/Resources/bin/python cad/aligned_project.py closet-pir-2460-2410c
```

Use configuration IDs from variants.json. The four print-kit owner IDs generate meshes and can be passed to print_project.py. The other IDs generate their corresponding populated CAD assemblies and use the shared print kit in the index. Bambu Studio and its H3C profiles are required to regenerate projects. Use the STL ZIP and the included orientations for other slicers.

For the 52 mm barrel, follow the [tree removal and collar inspection steps](models/ld2450/build.md#reinforced-replacement-barrel).

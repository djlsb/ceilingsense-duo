# Assembly and fit test

Choose the populated build in [the index](README.md) before making a hole. The 52 mm R7-derived carrier fits the standard LD2450/LD2410C pair. The LD2460 measures 49.50 × 32.00 mm in Hi-Link’s drawing, giving a 58.94 mm board diagonal before clips, plugs or a second sensor. It uses the 88 mm chassis. Closet PIR configurations without an LD2460 share the 76 mm chassis. The larger layouts require the corresponding cutout. All dimensions are millimetres.

## Print and bench-fit

Open the selected five-plate 3MF as a project in Bambu Studio. It targets an H3C with 0.4 mm nozzles and 0.20 mm layers. For another printer, import the millimetre STLs or select that printer and reslice. Keep the provided orientations, four structural walls and support for the sleeve, bulkhead, fork and light-board saddle. Inspect the snap reliefs, countersinks and USB opening in preview. Print the components at 100% scale.

| Plate | Material and parts | First-article check |
|---|---|---|
| 1 | Opaque PLA optical socket and serviceable BH1750 saddle | An opaque dark spool is useful for these concealed parts. The saddle transfers to the carrier. |
| 2 | Clear PETG side-printed light pipe and identical upright control | Use the same dry, clear spool for both. Compare the mean exposed-minus-covered BH1750 reading at a fixed lamp distance. Retain the better guide. |
| 3 | Plain opaque PLA room-side carrier | The PCB springs, climate chamber and face snaps print as one part. |
| 4 | PLA sleeve, two backers, AHT lid, USB bulkhead and heel fork | Count both backers. Clear support from the screw lands, fork slots and release tabs. |
| 5 | PLA fit gauges; Closet PIR adds a stock-lens socket coupon and keeper | Test cutout and board fit here first. On LD2460 kits, **Tracker_fit** reproduces all four springs and both end stops around the full-size module. Use the yellow/gold antenna side toward the gauge floor. The smaller paired gauge tests the still sensor. |

On LD2450 kits the two-ended clip coupon takes 15 or 22 mm wide, 1.6 mm thick scrap PCB strips. Release ten times. Check for stress whitening, cracks, permanent spread and loss of capture when inverted. The large ring gauge checks insertion and flange seating. Its crossbar models the USB shoulder, two mounting holes and die target on the GY-302, and the 2.11 mm climate-board thickness slot.

**Closet PIR coupon.** Use the actual Adafruit #4871 with its attached Fresnel lens. Push the dome in from behind with the pins pointing into the cavity. Seat the lens rim on the tapered opening, slide the keeper over the unplugged board and install two M2 × 5 pan-head screws snugly against the printed bosses. The keeper bears on the rear rim. Avoid loading the optical dome or PCB. Check for rattle, rotation, whitening and lens separation. Unplug the 3-pin lead before removing the keeper. The coupon uses the same lens opening, seat, keeper and pilot spacing as the carrier.

The checked 0.4 mm nozzle resolves the 1.72 mm radar spring stems with four nominal 0.4 mm lines. Their widths are 4.8 mm on the tracking radar and 6.2 mm on the still radar. A 0.2 mm nozzle can resolve more detail but increases print time. With a 0.8 mm nozzle, inspect the 0.40 mm hook shoulder, narrow release gaps and room vents in preview before using the coupon. Nozzle size alone does not predict retention. Use 0.20 mm layers for the checked project. Any nozzle or layer-height change needs a fresh clip coupon.

## Assemble the carrier

1. Fit only the boards in the selected build guide. Fit the tracking radar and still radar antenna-side down where specified. Seat bare PCB edges on the ledges until each clip returns over the back of the board. Route leads rearward or inward in the corresponding keepouts. Release the edge clips with the carrier lowered and the light saddle removed.
2. Slide the clear insert long end first into the chimney from the rear. Align its ear with the slot. The stop holds the room end flush and the removable saddle traps the ear. Clip the GY-302 onto its pins with the die facing the guide. The modeled die clearance is 0.25 mm at maximum upward play.
3. Insert the AHT20 + BMP280 board sensing end first, packages toward the outer room vents. Route leads through the lid notch and engage both lid fingers. Seal only the wire notch with removable putty. Leave the face vents clear.
4. For Closet PIR, transfer the fitted #4871 and keeper from the coupon to the face. The factory lens protrudes through the trim. Leave unused radar seats empty. Keep insulated ground joints behind the board deck. The Closet PIR model allows a **24 × 12 × 6 mm** splice volume. Match the size of the completed insulated joint, including solder. A full-size protoboard needs its own fit check.
5. Fit the XIAO heel in the printed fork, place its nose in the USB bulkhead pocket and click both fork tabs through the panel. The USB-C receptacle projects 0.99 mm beyond the cavity-side roof in CAD. Verify full cable mating.

The close-ups show the serviceable assemblies inherited from the 52 mm carrier. For the placement and population on your face, see its individual assembly image.

![Radar, light, climate, USB and trim retention close-ups](illustrations/retainers.png)

![Side printing, rear insertion and capture of the removable light pipe](illustrations/light-pipe.png)

## Clamp, install and service

1. Measure drywall at both bearing pads. The modeled range is **12–32 mm** with four M3 × 30 mm, 90° flat-head screws. At 32 mm the screws extend about 2.5 mm beyond the backers. Allow 11 mm of free space beyond the cutout at each pad. Pad bearing areas outside the hole are approximately 176, 171 and 170 mm² per pad on the 52, 76 and 88 mm kits respectively.
2. Fit two 5.5 mm-across-flats M3 nuts in each backer. Hold them in their pockets during installation. Use one removable long M3 guide stud per pad. Feed the backers through the opening individually with nut pockets up. Slide the sleeve along the guides, start one screw per pad, then replace the studs with the remaining screws. Snug evenly against sound drywall.
3. From the finished room-side ceiling plane, allow **57.9 mm to the roof**, **60.14 mm to the rear fork tips**, and **81.9 mm to the end of the modeled straight plug**, plus space for the actual cable bend. The trim projects 3.1 mm into the room. The Closet PIR concept adds about 4.73 mm of dome beyond the trim, about 7.83 mm total. Confirm dome projection on the real part.
4. Plug the low-voltage USB lead into the cassette. Leave about 120 mm of service slack. Lift the cassette through the sleeve and secure it from below with two M2.5 × 8 mm screws. Connect the front harness and engage the paired face snaps. The AC-to-USB supply stays outside the printed low-voltage assembly in its original enclosure.
5. Release the trim through the opposing pick scallops. Lower the face, disconnect the harness and, if needed, release the rear cassette screws. Check withdrawal with the actual plugs and wiring fitted before permanent installation.

## Dimensions, sources and limitations

| Part | Design input | Bench confirmation |
|---|---|---|
| HLK-LD2450 | 44 × 15 board. Mated connector allowance 5.7 × 8.6 × 5.4 with inward lead return. [Hi-Link manual §4.1](https://catalog.tinytronics.nl/product_files/006000_HLK-LD2450-Instruction-Manual.pdf) | Confirm connector and wire bend on the delivered module. |
| HLK-LD2460 | 49.50 × 32.00 outline, 2.00 mm pin pitch on drawing. Eight-pin end at −X in CAD; service volume 9.6 × 12.2 × 11.5 above the PCB, plus a 5 mm high lead return. Two-pin end at +X has 7.4 × 8.2 × 9.0. [Hi-Link user manual V1.1, Fig. 1, Fig. 3 and Table 1](https://storage.googleapis.com/mauser-public-images/prod_description_document%2F2025%2F260%2F6cd542c6b5413b0b7fa67e9f994332fc_hlk-ld2460_2t4r_multi_target_trajectory_tracking_module_manual_v1.1.pdf) | Try the full board coupon. Measure actual PCB thickness and the tallest **fully mated connector with its lead turned for installation**, from the PCB back. Plug and bend volumes are provisional. |
| HLK-LD2410C | 22 × 16 board; 13 × 3.1 × 8.5 rear header allowance. Radar seats assume 1.6 mm PCB, 0.24 mm vertical play and 0.40 mm shoulder overlap. [Hi-Link manual §5](https://fibel.no/wp-content/uploads/2025/01/HLK-LD2410C_datasheet.pdf) | Confirm solder and header fit; keep all metal and wiring clear of the antenna field. |
| Adafruit #4871 | Adafruit specifies a 13.8 mm factory lens and nominal 100° field. Its HC-SR312 / AM312 sheet gives a 10 × 8 mm PCB. The model uses a 13.10 mm room aperture, 14.36 mm rear pocket and 11.70 mm keeper bore. The dome profile, shoulder and neck are provisional. [Adafruit product](https://www.adafruit.com/product/4871) · [supplied datasheet](https://cdn-shop.adafruit.com/product-files/4871/4871_C15784.pdf) · [DigiKey exact SKU](https://www.digikey.com/en/products/detail/adafruit-industries-llc/4871/13922055) | First try the unpowered lens coupon. For a correction, measure the neck diameter where the keeper passes and the distance from dome tip to the load-bearing rear rim. These determine keeper bore and seat depth. The nominal optical field and sensing distance need an installed walk test. |
| Seeed XIAO ESP32C6 | 17.78 × 20.955 board; 13 × 8 × 23 straight overmold and 4.5 mm jacket allowed. [Seeed drawings and pinout](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/) | Check the actual cable, soldered pins and bend room. |
| BH1750 and climate breakouts | GY-302 13.5 × 18, 8.70 mm mounting pitch; die center 3.90 mm toward header from hole line. Air board nominal 15 × 15. | Revisions differ. Check the sensor-side package, hole spacing and die alignment on the coupons. |

The room-facing radar aperture in CAD excludes 0.8 mm around each PCB edge for seating. The active area looks through a uniform 1.1 mm unfilled PLA face with 4.45 mm nominal air gap. CAD checks cover normal-axis aperture, populated board envelopes, plugs, clip travel, positive retention, fasteners, carrier withdrawal, single-backer insertion and the clamp interval. CAD does not measure angular RF response, radar coexistence, PIR coverage, optical throughput, PLA fatigue, warm-load creep or ambient-temperature accuracy. Compare radar tracking face-on and face-off, PIR response at the edge of the intended closet, covered/exposed light readings, and steady-state temperature against a room reference. Test on scrap drywall at the measured thickness before committing to the ceiling.

## Editable files

Each configuration has a FreeCAD document with printable solids and a group of fitted hardware envelopes. The boards and factory dome are visible. Toggle individual parts or service volumes in the tree to inspect any angle. The dome represents the factory lens envelope. Its optical facets are schematic. To change dimensions, edit **cad/housing.py** and regenerate with FreeCAD Python. The two included BREP seeds are the original compact nose and drywall backer derived from the project-owned earlier designs.

Each kit also includes an **aligned two-material 3MF** of the installed plastics at 14 mm drywall thickness, with opaque PLA parts and the clear pipe registered to the same coordinates. Use it for inspection. The separate five-plate 3MF places each part in its print orientation.

On macOS, from the top of this package:

```sh
export PYTHONPATH=/Applications/FreeCAD.app/Contents/Resources/lib
DUO_VARIANT=closet-pir-2460-2410c /Applications/FreeCAD.app/Contents/Resources/bin/python cad/housing.py
python3 cad/print_project.py closet-pir-2460-2410c
/Applications/FreeCAD.app/Contents/Resources/bin/python cad/aligned_project.py closet-pir-2460-2410c
```

Use configuration IDs from variants.json. The four print-kit owner IDs generate meshes and can be passed to print_project.py. The other IDs generate their corresponding populated CAD assemblies and use the shared print kit in the index. Bambu Studio and its H3C profiles are required to regenerate projects. Use the STL ZIP and the included orientations for other slicers.

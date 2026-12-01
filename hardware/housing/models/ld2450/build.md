# Standard + LD2450 + LD2410C

**Side USB-C and cam wings.** The roof is 57.9 mm behind the finished ceiling. Allow room beside the barrel for the cable. [Current print kit](../side-usb/ld2450/Full-kit.3mf) · [Replacement barrel and bench test](../side-usb/ld2450/Side-USB-and-cams.3mf) · [STL set](../side-usb/ld2450/Full-kit-STLs.zip) · [Mounting guide](../side-usb/README.md)

## Earlier roof-USB housing


![CAD assembly views](assembly.png)

**52 mm round cutout.** Trim Ø62.8 mm. Sleeve Ø51.1 mm. Modeled 12–32 mm drywall clamp range. Reserve 57.9 mm from the finished ceiling to the integral roof, or 81.2 mm to the back of the modeled USB plug, plus cable bend space. The trim is 3.1 mm proud. The room side has climate vents and a flush light inlet.

[Five-plate print project](../ld2450/ld2450.3mf) · [STL set and coupons](../ld2450/ld2450-stl.zip) · [Aligned two-material assembly](../ld2450/ld2450-aligned.3mf) · [Editable assembly](ld2450.FCStd) · [Assembly sequence and fit checks](../../ASSEMBLY.md) · [Hardware configuration](https://djlsbusa.com/smart-home/ceilingsense-duo/install/?radar=ld2450&pir=0&still=1)

## XIAO keeper and USB fit test

Print the [mount coupon and keeper](ld2450-xiao-fit.3mf) first. It reproduces the 52 mm barrel wall, roof opening and keeper tracks at full scale. The earlier integral clip broke on a printed unit and failed to capture its XIAO. Revision 4.3 uses rigid guides and a separately printed heel keeper. The USB insertion load goes through the keeper into two fixed shelves. Only the keeper’s release tongue flexes. It prints flat and can be replaced on its own. [Keeper STL](XIAO_heel_keeper.stl)

![XIAO entering the rigid mount and the removable keeper closing behind it](xiao-keeper.png)

1. Use the supplied orientation, 100% size and 0.4 mm nozzle. Map structural PLA to slot 1 and Bambu Support For PLA to interface slot 3. Remove the interface from both keeper tracks and the USB opening. Try the keeper in the empty coupon. It should slide home, latch with its tooth behind the side post and release when you squeeze the free tip inward.
2. Remove the keeper. With power disconnected, slide your populated XIAO along the guides, USB end first, with the metal socket facing the flat barrel wall. The connector enters the roof opening. Keep soldered wires and headers on the open side of the board. Push the keeper **toward the flat wall**, through the two tracks and across the short PCB edge opposite the USB connector. Its raised lip faces the board. Route loose wires around the exposed front edge of the keeper.
3. On the bench, hold only the coupon and plug and unplug your actual USB cable five times. Check that the plug seats fully, the board stays captured with the cable removed, and neither solder nor a component is pinched. Release the keeper and remove the board once more. If the plate will not close, measure where the installed board or solder overhangs the short edge. If the port will not seat, measure how far the shell sits below the outside roof. Print the [matching barrel and keeper](ld2450-barrel.3mf) once the coupon passes.

The new keeper requires its matching barrel. The three-tab face, swing wings and metal fixings carry over. Physical retention, solder clearance and cable fit still need this test on the real assembly.

## Where the square nuts go

Print the wings with the rectangular nut slot facing up and the round screw bore horizontal. The H3C pair takes an estimated 18 min 44 s with a 0.4 mm nozzle and 0.20 mm layers. A 3 mm outer brim steadies each wing. Slim trees support the exterior overhang with structural PLA in slot 1 and Bambu Support For PLA at the interface in slot 3. After cooling, peel the brim and exterior support away. Both the nut pocket and screw bore are clear of support in the slice. [Two-wing print project](ld2450-wings.3mf)

For assembly, stand the wing with its round screw hole vertical. Turn the long sides toward you in turn. On one side, directly below that hole, a rectangular slot leads into the wing. Slide one **M3 DIN 562 thin square nut, 5.5 × 5.5 × 1.8 mm**, flat into the slot, align the threads and engage the M3 screw by hand. Assemble both wings on the bench. The pocket holds the flats against rotation, and the screw keeps the nut in the wing. Assembly is glue-free.

![Nut entering the side of the wing and cutaway with the nut seated](clamp-nut.png)

The modeled opening is 5.72 mm wide and 2.02 mm high. If both long sides of your print are solid beneath the screw hole, use this [individual wing STL](Swing_clamp_x2.stl). Print two copies for a complete housing. The separate hex locknut goes on the screw tip above the barrel bearing.

## Reinforced replacement barrel

For the standard 52 mm housing with a three-tab carrier, print [the barrel and its heel keeper](ld2450-barrel.3mf). Reuse the carrier, roof-mounted XIAO board position, clamp wings and fasteners. The integral barrel has a tapered collar and four ribs across the change from the round neck to the flat-sided shell. Immediately above the shelf, the solid cross-section increased from 177 to 310 mm². The assembly cleared the modeled carrier withdrawal path, screw seats and full wing travel. Break force and support release still need a print test.

![CAD cross-sections showing new PLA around the neck and where the four gussets meet the barrel](collar-sections.png)

1. Open the 3MF as a **project** in Bambu Studio. Use the supplied roof-down orientation, 0.4 mm nozzle, 0.20 mm layers and five barrel walls. Assign structural PLA to slot 1 and **Bambu Support For PLA** to slot 3. Check the AMS mapping before printing. The slim trees use one perimeter and 0.48 mm side clearance. Two dense interface layers use the specialty filament.
2. Let the print cool and lift it off the plate. Hold the solid barrel wall close to the branch. Snip the exposed trunks into short sections, working around the outside before reaching through the open front. Peel the remaining interface sideways in small pieces. Keep twisting force off the flange, XIAO guides and screw bearings.
3. Check the collar all the way around for a split or whitening. Dry-fit the three-tab face, both M3 screws and the clamp wings on the bench. Pass the parked assembly through a 52 mm test hole, run the wings down onto scrap drywall and release them again. Use an intact barrel for ceiling installation.

On the revision 4.2 standalone barrel slice, the tree bases used 69% less extruded filament length than the previous barrel-only plate. This comparison excludes interfaces, transition layers and purge. Actual removal force depends on the print.

## Three-tab face retention

The tab beside the climate chamber seats in the third window of the matching 52 mm sleeve. Use the [two-plate replacement project](ld2450-face-pair.3mf) or print **Carrier.stl**, **Sleeve.stl** and **XIAO_heel_keeper.stl** together to upgrade the face retention. The screw and nut quantities are the same. Seat the carrier evenly and check engagement at all three points. For removal, support the disk, release one notch at a time with a thin plastic pick and hold that edge slightly lowered while moving to the next. Check all three on the bench with the wiring installed.

![Added tab and its barrel window](third-tab.png)

## LD2450 cable fit

The black header takes a **1×4 female socket on 2.00 mm pitch** for 0.50 mm square posts. The white side-entry socket takes the **1.50 mm ZH-style four-pin cable**. Either interface supplies the same four signals. Use one and follow the board markings for 5V, GND, TX and RX. The existing face can be used with the exposed pins if the female body and inward-routed leads clear the sleeve and light-board saddle. At the assumed header centre, an 8.2 × 3.2 mm body 5.5 mm tall above the PCB cleared the sleeve in CAD. At 6.0 mm it hit the clamp shelf. Check the assembled height, including the wire exit, on the actual plug. [Hi-Link manual §4](https://catalog.tinytronics.nl/product_files/006000_HLK-LD2450-Instruction-Manual.pdf)

**For the purchased Cermant Celent_CL619 pigtail**, the revised carrier moves the face latch 26° and puts the board stop beside the cable opening. A matching sleeve pocket clears the plug as the face seats or lowers. The two revised parts are a pair. The latch is part of the face retention system. Use the new carrier and sleeve together when upgrading. [Purchased cable, ASIN B0FQ5PVKQH](https://www.amazon.com/dp/B0FQ5PVKQH)

[Print just the two mating coupons](ld2450-connector-fit.3mf) · [Close-up](connector-fit.png)

1. Print the two-piece PLA coupon at 100% with the supplied orientation. Remove support from the sleeve window. With power disconnected, clip the socket end of the LD2450 into the carrier coupon. Support the other end of the board.
2. With the sleeve coupon off, grip the pigtail housing and insert it horizontally. Turn the leads toward the cavity in a relaxed bend. Slide the sleeve coupon over the assembly, engage the offset latch, then release and withdraw it. Check for pinched insulation, a tilted plug or a board lifted off its ledges.
3. The model reserves 8.8 mm across the connector, 4.5 mm in height and 2.55 mm beyond the PCB end, including the outward wire turn. The lowered carrier gives 12 mm of straight mating travel. The mated envelope has 0.30 mm minimum clearance to the sleeve. JST’s reference ZHR-4 housing is 7.5 mm wide. The Cermant listing confirms contact pitch and wire length. Its seated overhang and cable bend need the real coupon. If it binds, measure from the PCB end to the outermost point of the seated plug or relaxed wires. [JST ZH dimensional drawing](https://www.jst.com/wp-content/uploads/2021/01/eZH-new.pdf)

## Fitted electronics and connections

| Fitted board | Connections |
|---|---|
| XIAO ESP32C6 | Connect the external low-voltage USB-C plug. Use the 3V3 rail for both I²C boards and a shared ground. |
| GY-302 BH1750 | VCC to 3V3, GND to GND, SDA to D4/GPIO22, SCL to D5/GPIO23. |
| AHT20 + BMP280 | VCC to 3V3, GND to GND, SDA to D4/GPIO22, SCL to D5/GPIO23. |
| HLK-LD2450 | 5V to 5V, GND to GND, module TX to D7/GPIO17 (RX), module RX to D6/GPIO16 (TX). Use the mated end facing away from the optic. |
| HLK-LD2410C | VCC to 5V, GND to GND, module TX to D0/GPIO0 (RX), module RX to D2/GPIO2 (TX). OUT goes to D1/GPIO1 when used. |

Use a common ground and insulated low-profile joints. Budget 5 ground connections including the XIAO.

## Fixings

- 2 × M3 × 40 mm fully threaded 90° countersunk screws, nominal 6 mm head
- 2 × M3 DIN 985 nylon-insert locknuts
- 2 × M3 DIN 562 thin square nuts, 5.5 × 5.5 × 1.8 mm

[Complete hardware and consumables list](../../HARDWARE.md)

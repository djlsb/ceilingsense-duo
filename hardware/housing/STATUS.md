# Mechanical release status

The [soldered XIAO mount](models/side-usb/README.md) uses two heel-corner hooks and a third hook on the unused D9 edge. The four current side-USB kits include this mount. Each has a standalone fit coupon for checking the populated board and cable before printing the barrel. Physical fit and clip life await a bench trial.

The earlier wings failed to deploy in a bench print. The [side USB barrel and driven cam wings](models/side-usb/README.md) are ready for the revised physical test. Four replacement and four complete projects sliced across 28 plates. Clip cycling, loaded clamp force, retraction and the actual cable through drywall await a trial.

## Earlier releases


The 2026-11-30 mechanical package is ready for first-article printing. [Variant index](variants.json) · [Assembly and coupon guide](ASSEMBLY.md) · [Validation results](validation.json)

- Eight FreeCAD assemblies were reopened and checked against the fitted hardware selections. The two standard radar pairs use a closed face. The six Closet PIR builds use the exact Adafruit #4871 and its attached Fresnel dome.
- Four shared print kits cover the eight configurations. The original 53 exported STL meshes passed single-component, watertight, positive-volume and self-intersection checks. All 20 kit plates and both separate test plates sliced in Bambu Studio 2.9.2.62. Every support interface selected slot 3, Bambu Support For PLA. All support bases selected structural PLA in slot 1. Each of the four separate aligned two-material 3MF assemblies was checked against its installed CAD coordinates.
- Two preassembled swing clamps pass through the cutout parked. The digital checks cover the 0–90° sweep in 3° steps, parked-pocket stops and vertical tongue guides, screw and driver access, and pad positions at 12, 14, 19, 25 and 32 mm. The first article must confirm square-nut capture, deployment, blind release, holding force and drywall bearing.
- On the 76 and 88 mm models, the integrated roof and PCB snap tabs are one solid with the barrel. Digital checks cover insertion and release of the populated XIAO through the front, capture by the two short wall tabs, and the external USB plug. Check the real headers, spring return and cable seating using the [wall mount and working clamp sample](models/ld2450/ld2450-mount-test.3mf).
- The adjustable clamp spans 12–32 mm in CAD. The standard LD2450 pair uses a 52 mm round cutout. Closet PIR kits with the LD2450 cradle use 76 mm. All LD2460 kits use 88 mm.
- Printed fit and in-room performance await a first article. Start with the supplied coupons. For the PIR, confirm neck diameter and dome-tip-to-rear-shoulder distance. For the LD2460, confirm PCB thickness and height of the fully mated connector with its lead bent for installation. Check the actual ceiling thickness at both clamp positions.

The 52 mm LD2450 carrier and sleeve now include a side-entry pigtail pocket. The matched two-piece [connector coupon](models/ld2450/ld2450-connector-fit.3mf) also sliced as its own PLA plate. The ordered Cermant cable still needs a bench fit. [Two connector options and dimensions](models/ld2450/build.md#ld2450-cable-fit)

The 52 mm LD2450 hallway carrier and matching sleeve use three face snaps in revision 4.1. CAD checks the added hook in its seated and flexed positions. Confirm three-point retention and sequential release with the printed pair. [Placement and removal](models/ld2450/build.md#three-tab-face-retention)

Revision 4.2 supplies the [reinforced 52 mm barrel](models/ld2450/ld2450-barrel.3mf) with slim tree supports. The bench guide covers support removal and inspection after cooling. The 4.1 print separated during support removal. Release and strength on the 4.2 print await a first article. [Bench guide](models/ld2450/build.md#reinforced-replacement-barrel)

Revision 4.3 applies to the 52 mm standard housing. An integral XIAO clip broke and the earlier mount failed to retain the actual board. The [wall coupon and removable keeper](models/ld2450/ld2450-xiao-fit.3mf) are ready for a physical cable-cycle test. The [wing detail](models/ld2450/clamp-nut.png) shows square-nut entry.

All four print kits, the mount test and the dedicated two-wing plate orient the nut openings up. A toolpath check found zero support inside the nut slots and screw bores of all 11 wing instances. Exterior contact layers use Bambu Support For PLA. Physical nut fit and support release await a bench print. [Two-wing project](models/ld2450/ld2450-wings.3mf)

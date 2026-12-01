# DJLsb CeilingSense Duo housing

For the side-facing USB-C mount and screw-driven drywall wings, open the [side USB assembly guide](models/side-usb/README.md). It includes the current complete kits, replacement barrels and bench tests. For the 52 mm hallway kit, try the [soldered XIAO fit coupon](models/side-usb/ld2450/XIAO-terminal-fit.3mf) with your board and USB cable before printing the barrel. The matching component disk and M3 hardware fit this revision.

## Earlier roof-USB housing


The integral-roof barrel uses two captive swing clamps and a wall-mounted XIAO. Start with the [52 mm clamp and XIAO test plate](models/ld2450/ld2450-mount-test.3mf) and the [illustrated installation sequence](ASSEMBLY.md#clamp-install-and-service).

For a replacement 52 mm barrel, use the [reinforced barrel and keeper project](models/ld2450/ld2450-barrel.3mf).

Test the 52 mm [XIAO mount coupon with its removable keeper](models/ld2450/ld2450-xiao-fit.3mf) before printing the barrel.

Select the fitted sensors before selecting a cutout. Standard hallway, kitchen and dining builds have a closed radar face. Closet PIR builds expose the Adafruit #4871 factory lens. Eight hardware configurations use four print kits. Each configuration has its own editable populated assembly, illustration and fitted-only wiring list.

| Configuration | Cutout | Trim | Files and fit guide |
|---|---:|---:|---|
| Standard + LD2450 + LD2410C | 52 mm | 62.8 mm | [Open](models/ld2450/build.md) |
| Standard + LD2460 + LD2410C | 88 mm | 98.8 mm | [Open](models/ld2460/build.md) |
| Closet PIR | 76 mm | 86.8 mm | [Open](models/closet-pir/build.md) |
| Closet PIR + LD2410C | 76 mm | 86.8 mm | [Open](models/closet-pir-2410c/build.md) |
| Closet PIR + LD2450 | 76 mm | 86.8 mm | [Open](models/closet-pir-2450/build.md) |
| Closet PIR + LD2460 | 88 mm | 98.8 mm | [Open](models/closet-pir-2460/build.md) |
| Closet PIR + LD2450 + LD2410C | 76 mm | 86.8 mm | [Open](models/closet-pir-2450-2410c/build.md) |
| Closet PIR + LD2460 + LD2410C | 88 mm | 98.8 mm | [Open](models/closet-pir-2460-2410c/build.md) |

[Complete hardware list](HARDWARE.md) · [Assembly and first-article checks](ASSEMBLY.md) · [Machine-readable catalog](variants.json) · [Parametric FreeCAD source](cad/housing.py)

[Verification and open fit measurements](STATUS.md) · [PCB clip and release close-ups](illustrations/retainers.png) · [Light pipe installation](illustrations/light-pipe.png)

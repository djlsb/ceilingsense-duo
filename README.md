# DJLsb CeilingSense Duo

A recessed DIY presence sensor for Home Assistant. Choose a standard dual-radar face or a closet model with a projecting PIR lens. A Seeed Studio XIAO ESP32C6 connects the selected motion sensors, BH1750 light sensor and AHT20 + BMP280 environmental board. The USB-C connection is accessible from the rear.

![Generated product illustration of the standard CeilingSense Duo kit and its electronics](docs/images/standard-components.webp)

![Generated service-side assembly illustration showing the radar boards on the open carrier](docs/images/populated-service-view.webp)

These product illustrations use the enclosure CAD and component photographs as references. For the modeled fit, see the [assembled enclosure](docs/images/assembly-hero.webp) and [open carrier with the board envelopes](docs/images/inside-carrier.webp).

Component photo references include Hi-Link’s [LD2450](https://www.hlktech.net/index.php?cateid=755&id=1157) and [LD2410C](https://www.hlktech.com/Goods-239.html), Seeed Studio’s [XIAO ESP32C6](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/), ElectroPeak’s [GY-302 BH1750 board](https://electropeak.com/gy-302-bh1750-digital-light-intensity-illuminance-module), and the [AHT20 + BMP280 breakout](https://lab-rocks.com/product/86).

## Choose an enclosure and sensor combination

Eight configurations share four print kits. Each has a populated FreeCAD assembly and build guide. The print kit includes fit coupons, a five-plate Bambu Studio project, an aligned two-material 3MF and separate STLs.

| Build | Ceiling opening | Guide and downloads |
| --- | ---: | --- |
| Standard + LD2450 + LD2410C | 52 mm | [Open guide](hardware/housing/models/ld2450/build.md) · [CAD rendering](docs/images/variant-ld2450.webp) |
| Standard + LD2460 + LD2410C | 88 mm | [Open guide](hardware/housing/models/ld2460/build.md) · [CAD rendering](docs/images/variant-ld2460.webp) |
| Closet PIR | 76 mm | [Open guide](hardware/housing/models/closet-pir/build.md) · [CAD rendering](docs/images/variant-closet-pir.webp) |
| Closet PIR + LD2410C | 76 mm | [Open guide](hardware/housing/models/closet-pir-2410c/build.md) · [CAD rendering](docs/images/variant-closet-pir-2410c.webp) |
| Closet PIR + LD2450 | 76 mm | [Open guide](hardware/housing/models/closet-pir-2450/build.md) · [CAD rendering](docs/images/variant-closet-pir-2450.webp) |
| Closet PIR + LD2460 | 88 mm | [Open guide](hardware/housing/models/closet-pir-2460/build.md) · [CAD rendering](docs/images/variant-closet-pir-2460.webp) |
| Closet PIR + LD2450 + LD2410C | 76 mm | [Open guide](hardware/housing/models/closet-pir-2450-2410c/build.md) · [CAD rendering](docs/images/variant-closet-pir-2450-2410c.webp) |
| Closet PIR + LD2460 + LD2410C | 88 mm | [Open guide](hardware/housing/models/closet-pir-2460-2410c/build.md) · [CAD rendering](docs/images/variant-closet-pir-2460-2410c.webp) |

Start with the coupons before cutting a ceiling. Dimensions and clip clearances were checked in CAD. Twenty plates sliced successfully. Printed fit and in-room performance still need first-article testing. [Assembly sequence](hardware/housing/ASSEMBLY.md) · [Validation results](hardware/housing/STATUS.md) · [Parametric CAD source](hardware/housing/cad/)

## Earlier R7 LD2450 files

- [Editable FreeCAD assembly](hardware/r7/ceilingsense-duo-r7.FCStd)
- [Five-plate Bambu Studio project](hardware/r7/ceilingsense-duo-r7.3mf)
- [Twelve printable STLs](hardware/r7/ceilingsense-duo-r7-stl.zip)

The R7 dimensions assume a 52 mm ceiling opening and a 62.8 mm trim. Start with the fit coupon and optical test socket, and check the boards, fasteners and cable against your actual mounting location. Print the structural parts in opaque PLA and the separate light pipe in translucent PETG. The 3MF was sliced for an H3C with 0.4 mm nozzles and 0.20 mm layers. Select and re-slice for your own machine and materials.

R7 accommodates the LD2450 and LD2410C combination. Builds with a different radar or a separate PIR require the matching enclosure revision.

## Project guides

- [Smart Home Development at DJLsb LLC](https://djlsbusa.com/smart-home/)
- [CeilingSense Duo project and supported hardware](https://djlsbusa.com/smart-home/ceilingsense-duo/)
- [Parts, wiring and assembly guide](https://djlsbusa.com/smart-home/ceilingsense-duo/build/)
- [USB setup and Home Assistant onboarding](https://djlsbusa.com/smart-home/ceilingsense-duo/install/)

## Firmware and USB installation

Use the [desktop USB installer](https://djlsbusa.com/smart-home/ceilingsense-duo/install/) to choose the sensor configuration and connection mode, name your device and create an individual device profile. A factory flash erases the connected board. The installer checks the ESP32-C6 and the image digest before writing. Save your generated setup details privately.

The [firmware source](source/) contains the Matter sketch, Bluetooth beacon, recovery sketch and packaging script. The two [factory images and SHA-256 manifest](release/firmware.json) are unprovisioned. Matter over Thread needs a Thread border router. Matter over Wi-Fi needs a 2.4 GHz network. The Bluetooth option advertises local readings for a Home Assistant Bluetooth adapter or proxy.

## Home Assistant companion

[Open the dashboard installation guide](https://djlsbusa.com/smart-home/ceilingsense-duo/release/dashboard.html). After pairing the sensor through Matter or BTHome, install [CeilingSense Duo for Home Assistant](https://github.com/djlsb/ceilingsense-duo-home-assistant). It links a paired device to a local setup panel and creates an editable dashboard for that sensor. The [companion releases](https://github.com/djlsb/ceilingsense-duo-home-assistant/releases) include a manual installation ZIP.

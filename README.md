# DJLsb CeilingSense Duo

A recessed DIY presence sensor for Home Assistant. The R7 enclosure brings an LD2450 multi-target radar, an LD2410C presence radar, a BH1750 light sensor and an AHT20 + BMP280 environmental board together behind a circular ceiling trim. A Seeed Studio XIAO ESP32C6 provides control and a rear USB-C connection.

![CAD rendering of the fully assembled R7 ceiling sensor, showing the room-facing trim and the recessed sleeve](docs/images/assembly-hero.webp)

## Build the LD2450 enclosure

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

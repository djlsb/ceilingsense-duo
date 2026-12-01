# Standard + LD2460 + LD2410C

**Side USB-C and cam wings.** The roof is 57.9 mm behind the finished ceiling. Allow room beside the barrel for the cable. [Current print kit](../side-usb/ld2460/Full-kit.3mf) · [Replacement barrel and bench test](../side-usb/ld2460/Side-USB-and-cams.3mf) · [STL set](../side-usb/ld2460/Full-kit-STLs.zip) · [Mounting guide](../side-usb/README.md)

## Earlier roof-USB housing


![CAD assembly views](assembly.png)

**88 mm round cutout.** Trim Ø98.8 mm. Sleeve Ø87.1 mm. Modeled 12–32 mm drywall clamp range. Reserve 57.9 mm from the finished ceiling to the integral roof, or 81.2 mm to the back of the modeled USB plug, plus cable bend space. The trim is 3.1 mm proud. The room side has climate vents and a flush light inlet.

[Five-plate print project](../ld2460/ld2460.3mf) · [STL set and coupons](../ld2460/ld2460-stl.zip) · [Aligned two-material assembly](../ld2460/ld2460-aligned.3mf) · [Editable assembly](ld2460.FCStd) · [Assembly sequence and fit checks](../../ASSEMBLY.md) · [Hardware configuration](https://djlsbusa.com/smart-home/ceilingsense-duo/install/?radar=ld2460&pir=0&still=1)

## Fitted electronics and connections

| Fitted board | Connections |
|---|---|
| XIAO ESP32C6 | Connect the external low-voltage USB-C plug. Use the 3V3 rail for both I²C boards and a shared ground. |
| GY-302 BH1750 | VCC to 3V3, GND to GND, SDA to D4/GPIO22, SCL to D5/GPIO23. |
| AHT20 + BMP280 | VCC to 3V3, GND to GND, SDA to D4/GPIO22, SCL to D5/GPIO23. |
| HLK-LD2460 | Pin 1 to 5V, pin 2 to common GND. Pin 7 Tx2 to D7/GPIO17 (RX), pin 8 Rx2 to D6/GPIO16 (TX). See Hi-Link Fig. 3 for numbering. Leave pin 5 VDD33 open during normal operation. |
| HLK-LD2410C | VCC to 5V, GND to GND, module TX to D0/GPIO0 (RX), module RX to D2/GPIO2 (TX). OUT goes to D1/GPIO1 when used. |

Use a common ground and insulated low-profile joints. Budget 5 ground connections including the XIAO.

## Fixings

- 2 × M3 × 40 mm fully threaded 90° countersunk screws, nominal 6 mm head
- 2 × M3 DIN 985 nylon-insert locknuts
- 2 × M3 DIN 562 thin square nuts, 5.5 × 5.5 × 1.8 mm

[Complete hardware and consumables list](../../HARDWARE.md)

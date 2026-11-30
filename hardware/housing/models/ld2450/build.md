# Standard + LD2450 + LD2410C

![CAD assembly views](assembly.png)

**52 mm round cutout.** Trim Ø62.8 mm. Sleeve Ø51.1 mm. Modeled 12–32 mm drywall clamp range. Reserve 60.14 mm from the finished ceiling to the rear fork, or 81.9 mm to the back of the modeled USB plug, plus cable bend space. The trim is 3.1 mm proud. The room side has climate vents and a flush light inlet.

[Five-plate print project](../ld2450/ld2450.3mf) · [STL set and coupons](../ld2450/ld2450-stl.zip) · [Aligned two-material assembly](../ld2450/ld2450-aligned.3mf) · [Editable assembly](ld2450.FCStd) · [Assembly sequence and fit checks](../../ASSEMBLY.md) · [Hardware configuration](https://djlsbusa.com/smart-home/ceilingsense-duo/install/?radar=ld2450&pir=0&still=1)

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

- 4 × M3 × 30 mm 90° flat-head screws
- 4 × M3 hex nuts (5.5 mm AF)
- 2 × M2.5 × 8 mm pan-head screws

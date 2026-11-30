# Closet PIR + LD2460 + LD2410C

![CAD assembly views](assembly.png)

**88 mm round cutout.** Trim Ø98.8 mm. Sleeve Ø87.1 mm. Modeled 12–32 mm drywall clamp range. Reserve 60.14 mm from the finished ceiling to the rear fork, or 81.9 mm to the back of the modeled USB plug, plus cable bend space. The trim is 3.1 mm proud. The provisional factory dome projects a further 4.73 mm.

[Five-plate print project](../closet-pir-2460-2410c/closet-pir-2460-2410c.3mf) · [STL set and coupons](../closet-pir-2460-2410c/closet-pir-2460-2410c-stl.zip) · [Aligned two-material assembly](../closet-pir-2460-2410c/closet-pir-2460-2410c-aligned.3mf) · [Editable assembly](closet-pir-2460-2410c.FCStd) · [Assembly sequence and fit checks](../../ASSEMBLY.md) · [Hardware configuration](https://djlsbusa.com/smart-home/ceilingsense-duo/install/?radar=ld2460&pir=1&still=1)

## Fitted electronics and connections

| Fitted board | Connections |
|---|---|
| XIAO ESP32C6 | Connect the external low-voltage USB-C plug. Use the 3V3 rail for both I²C boards and a shared ground. |
| GY-302 BH1750 | VCC to 3V3, GND to GND, SDA to D4/GPIO22, SCL to D5/GPIO23. |
| AHT20 + BMP280 | VCC to 3V3, GND to GND, SDA to D4/GPIO22, SCL to D5/GPIO23. |
| HLK-LD2460 | Pin 1 to 5V, pin 2 to common GND. Pin 7 Tx2 to D7/GPIO17 (RX), pin 8 Rx2 to D6/GPIO16 (TX). See Hi-Link Fig. 3 for numbering. Leave pin 5 VDD33 open during normal operation. |
| HLK-LD2410C | VCC to 5V, GND to GND, module TX to D0/GPIO0 (RX), module RX to D2/GPIO2 (TX). OUT goes to D1/GPIO1 when used. |
| Adafruit #4871 | Use the board markings. Pin 1 (−) to GND, pin 2 (O) to D3/GPIO21, pin 3 (+) to 3V3. Its approximately two-second motion pulse is a separate input. The one-second hallway rule uses radar clearance. |

Use a common ground and insulated low-profile joints. Budget 6 ground connections including the XIAO. Bridge a second ground strip when using five-hole protoboard.

## Fixings

- 4 × M3 × 30 mm 90° flat-head screws
- 4 × M3 hex nuts (5.5 mm AF)
- 2 × M2.5 × 8 mm pan-head screws
- 2 × M2 × 5 mm pan-head screws for the PIR keeper

The same Closet PIR print kit serves several populations. Leave the unlisted radar positions empty. Print the lens coupon and keeper first. Verify the factory rim seats without force and the keeper restrains the module by its rear shoulder. The model is specific to [Adafruit #4871](https://www.adafruit.com/product/4871), also available as [DigiKey 1528-4871-ND](https://www.digikey.com/en/products/detail/adafruit-industries-llc/4871/13922055). AM312-labelled substitutes require a new fit check.

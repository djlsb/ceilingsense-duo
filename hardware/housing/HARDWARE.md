# Hardware for one CeilingSense Duo

The [side USB barrel](models/side-usb/README.md) uses the M3 fasteners listed below and three integral XIAO clips. Print two matching cam wings per barrel.

## Roof-USB housing hardware


This list applies to mechanical revision 4 with the integral roof, wall-mounted XIAO and guided drywall wings. Select the sensor combination before ordering boards. Counts below are for one complete unit. The fit-test parts reuse the same fasteners.

## Fasteners

| Quantity | Exact item | Purpose |
|---:|---|---|
| 2 | M3 × 40 mm fully threaded machine screws, 0.5 mm pitch, 90° countersunk head, approximately 6 mm head diameter | Room-side adjustment screws. The 40 mm length includes the countersunk head. |
| 2 | M3 DIN 562 thin square nuts, 5.5 × 5.5 × 1.8 mm | One slides into each wing's side pocket and supplies the moving thread. |
| 2 | M3 DIN 985 nylon-insert locknuts, nominal 5.5 mm across flats and 4 mm tall | One on each screw tip above its bearing lug, fitted on the bench. |
| 2 for Closet PIR | M2 × 5 mm pan-head screws, approximately 4 mm head diameter | Retain the Adafruit #4871 factory lens assembly with its printed keeper. |

The square nuts are the thin DIN 562 form. Their width and thickness determine whether they fit the pocket. The screw and nut must have matching M3 × 0.5 threads. The digital design uses nominal head and nut envelopes. Check the purchased fasteners in the working clamp sample. [Square-nut manufacturer's drawing](https://www.ettinger.de/en/product-datasheet/16e91da729cb7bd9251411ae2f9ca43a/create)

[Square-nut slot and seated cutaway](models/ld2450/clamp-nut.png)

## Printed installation parts

| Quantity | Part | Material |
|---:|---|---|
| 1 | Carrier, with radar seats and climate chamber | Opaque PLA |
| 1 | Sleeve, integral roof and XIAO guides | Opaque PLA |
| 1 for 52 mm | XIAO_heel_keeper, removable wall-mount retainer | PLA |
| 2 | Guided swing wing, named Swing_clamp_x2 in the STL set | PLA |
| 1 | Air_pod_lid | PLA |
| 1 | Lux_saddle | Opaque PLA |
| 1 | Light_pipe | Clear PETG |
| 1 for Closet PIR | PIR_keeper | PLA |

Use Bambu Support For PLA for every support interface. The Bambu projects assign structural PLA to slot 1, clear PETG to slot 2 and Bambu Support For PLA to slot 3. Support bodies use structural PLA. Keep these roles when mapping your spools. The upright optical control, optical socket and fit coupons are bench-test parts. Print one chosen light pipe for the installed assembly.

## Electronics

Every configuration uses one Seeed XIAO ESP32C6, one GY-302 BH1750 breakout and one AHT20 + BMP280 breakout.

| Configuration | Additional modules, one of each listed |
|---|---|
| Standard LD2450 | HLK-LD2450 and HLK-LD2410C |
| Standard LD2460 | HLK-LD2460 and HLK-LD2410C |
| Closet PIR | Adafruit #4871 with its attached factory Fresnel lens |
| Closet PIR + LD2410C | Adafruit #4871 and HLK-LD2410C |
| Closet PIR + LD2450 | Adafruit #4871 and HLK-LD2450 |
| Closet PIR + LD2460 | Adafruit #4871 and HLK-LD2460 |
| Closet PIR + LD2450 + LD2410C | Adafruit #4871, HLK-LD2450 and HLK-LD2410C |
| Closet PIR + LD2460 + LD2410C | Adafruit #4871, HLK-LD2460 and HLK-LD2410C |

The standard hallway unit therefore uses five boards. Match breakout dimensions to the fit coupons. The Adafruit factory lens and holder are part of #4871.

## Power, connections and consumables

| Quantity | Item |
|---:|---|
| 1 | USB cable ending in USB-C at the XIAO, with length to suit the power location and a service loop. The model allows a 13 × 8 × 23 mm straight plug body and 4.5 mm cable diameter. Test the actual cable. |
| 1 | Existing enclosed low-voltage USB supply, kept outside the printed housing in its original enclosure. |
| 1 per BH1750 | Four-conductor connection for power, ground, SDA and SCL, with a connector matching the fitted header. |
| 1 per AHT20 + BMP280 | Four-conductor connection for power, ground, SDA and SCL, with a connector matching the fitted header. |
| 1 per LD2450 | Four-wire cable for 5V, ground, TX and RX. The purchased Cermant side-entry lead is a 1.50 mm-pitch ZH-style four-pin cable. The alternative exposed header takes a 1×4 female socket on 2.00 mm pitch. Follow the board markings for wire assignment. |
| 1 per LD2410C | Five-conductor connection for power, ground, TX, RX and OUT when OUT is used. Match the fitted header. |
| 1 per LD2460 | Harness providing the four normal power/UART connections from the specified board pins. The drawing specifies 2.00 mm pitch. Connector-body and wire-bend dimensions remain provisional. |
| 1 per Closet PIR | Three-conductor lead matching the Adafruit #4871 header. |
| As fitted | XIAO soldered leads or two 1×7, 2.54 mm headers, plus mating sockets when headers are used. Check the completed harness against the wall-mount coupon. |
| As needed | Insulated hookup wire, solder, heat-shrink insulation and compact insulated shared power/ground/I²C joints. |
| Small amount | Removable putty for the climate chamber's wire notch. Keep the room vents open. |

Harness lengths and mating socket quantities depend on the actual board headers and wiring method. Allow enough slack to lower the carrier and unplug it. The standard five-board configuration has five ground terminations. Closet combinations with both radars have six. Use the selected variant's fitted-only wiring table for pin assignments and the assembly guide for connector keepouts.

## Check before the complete print

Use one adjustment screw, one square nut and one locknut on the working clamp section. Run the wing through its full travel and fold/unfold it at the top. Fit the actual soldered XIAO and USB cable in the wall-mount coupon. Then test the assembled sleeve in a 52 mm sample hole and scrap drywall at the measured thickness.

The modeled drywall range is 12–32 mm. Physical holding strength, nut retention, release friction, material creep and installed sensor performance await first-article testing. See [assembly and fit checks](ASSEMBLY.md).

---
title: "Kaypro keyboard: the level shifter I drew backwards"
summary: "A Pico that looked dead, a power rail reading 1 V where 5 V belonged, and serial data that came out as a single pulse. All three came from one mistake in a schematic symbol."
projects: [kaypro-keyboard]
---

The new Kaypro keyboard PCB came back from the fab. I soldered on the Pico,
plugged in USB, and nothing happened. No drive appeared, and BOOTSEL didn't
respond.

## Meter before you panic

With USB connected, the Pico's rails read:

| Rail | Expected | Measured |
|---|---|---|
| VBUS | ~5.0 V | **1.0 V** |
| VSYS | ~4.7 V | 5.0 V |
| 3V3 | 3.3 V | 3.3 V |

That combination shouldn't be possible. VBUS feeds VSYS through a diode, so
when USB is the power source VBUS is always the higher of the two. A healthy
3V3 meant the chip was almost certainly fine, and the problem was on my board.

## The cause

Tracing it out, the BSS138 level-shifter module had **3V3 going to its GND pin
and GND going to its LV pin**: a direct short across the Pico's 3.3 V rail.

The cause was in the schematic. When I drew the module's symbol, I placed the
pins in the order they appear on the physical board, top to bottom, instead
of by datasheet pin number. That mirrored the whole pinout end to end:

```
drawn:   LV4  LV3  LV  GND  LV2  LV1
actual:  LV1  LV2  GND  LV  LV3  LV4
```

Cutting and rerouting the two power connections brought the Pico back to life.

## The same mistake, again

Then serial didn't work. Each keypress put a single pulse on the line instead
of a UART frame. It was the mirror again: the channels were swapped too
(LV1↔LV4, LV2↔LV3), so the Pico's TX was coming out of the wrong pin on the
5 V side. The firmware only sends to the Kaypro and never receives, so only the
TX channel had to be correct. Swapping the wires on the LV side fixed it.

## And one firmware change

The matrix diodes on this board face the opposite way from the old one. So
the scan polarity flips: rows are driven HIGH to select, columns get
pull-downs, and a pressed key reads HIGH.

## The lesson

**Place symbol pins by number, never by how the module looks.** Then check every
pad against the datasheet for the exact module you're using. I'm fixing the
schematic before any of the spare boards go out, and the README will name the
BSS138 module variant that was checked.

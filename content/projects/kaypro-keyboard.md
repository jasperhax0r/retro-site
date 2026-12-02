---
title: "Kaypro 10 Replacement Keyboard"
machine: kaypro10
kind: Hardware + Firmware
status: Working
order: 3
summary: "A new mechanical keyboard for the Kaypro, driven by a Raspberry Pi Pico running MicroPython that sends keystrokes over the Kaypro's serial keyboard link."
repo: ""
specs:
  - ["MCU", "Raspberry Pi Pico"]
  - ["Firmware", "MicroPython"]
  - ["Level shifting", "BSS138 module, 3.3 V ↔ 5 V"]
  - ["Host link", "Serial (Pico UART TX)"]
---

The Kaypro's keyboard talks to the main unit over a serial line. This
replacement scans a mechanical key matrix with a Raspberry Pi Pico and sends the
matching codes to the Kaypro through a BSS138 level shifter.

I tried a CircuitPython port of the firmware at one point and went back to
MicroPython to match the earlier board and repository.

### Build notes
- Rows are driven HIGH to select, with pull-downs on the columns, so a pressed key
  reads HIGH. This matches the diode orientation on the PCB.
- Check the BSS138 module's pinout against the datasheet pin numbers, not its
  physical layout. See the blog post on the mirrored footprint.

### Next up
- A more optimised key layout

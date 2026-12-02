---
title: "Compaq Portable Replacement Keyboard"
machine: compaq
kind: Hardware + Firmware
status: In progress
order: 4
summary: "A drop-in replacement for the Compaq Portable's foam-and-foil keyboard, using Cherry MX switches on a custom PCB with a Pi Pico speaking the original protocol."
repo: "https://github.com/jasperhax0r/CompaqPortableKeyboard"
specs:
  - ["Keys", "83, Cherry MX"]
  - ["MCU", "Raspberry Pi Pico"]
  - ["Level shifting", "SN74LVC07 and SN74LV14"]
  - ["Connector", "2×3 0.1\" header: +12 V, GND, clock, data, reset"]
  - ["Original controller", "8048-family, 22-908-03A"]
  - ["Design tools", "KiCad, kle_annotate.py, kbplacer"]
---

The Compaq Portable shipped with a foam-and-foil keyboard, and those foam pads
break down with age. This project replaces the whole board with Cherry MX
switches on a new PCB. A Raspberry Pi Pico scans the matrix and speaks the
keyboard protocol the Compaq expects.

The schematic for all 83 keys is generated from a keyboard-layout-editor file
with a script and kbplacer, so the layout can change without placing every
switch again by hand.

### The connector
The Compaq end uses a shielded 2×3 header in the Berg/DuPont square-post
style, the same family IBM used on the PCjr. Its posts are about 10 mm long,
roughly twice a standard right-angle header. The replacement uses a header with
longer posts and a 3D-printed shroud for keying.

### Next up
- Finish the electrical design: ESD protection, pull-ups and input conditioning
- Improve the layout

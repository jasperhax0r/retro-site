---
title: "Compaq Portable keyboard: identifying a 40-year-old connector"
summary: "Before designing a replacement keyboard, I had to work out what the Compaq's keyboard connector actually is. It turned out to be more ordinary than it looked."
projects: [compaq-keyboard]
---

The Compaq Portable's keyboard uses foam-and-foil switches. After forty years
the foam has turned to dust, and the keys stop working one by one. Instead of
re-foaming every key, I'm replacing the whole board: Cherry MX switches on a
new PCB, with a Raspberry Pi Pico taking over from the original 8048-family
controller.

## What's on the original board

- An 8048-family controller marked `22-908-03A`
- A 78M05C regulator, which takes the +12 V from the cable down to 5 V
- A 6-pin 2×3 header carrying +12 V, ground, clock, data and reset

## The connector

The host end is an unmarked right-angle AMP header with a metal shield around
it. The shield is what keys the cable, so it can't be plugged in backwards. At
first it looked like an odd proprietary part. Underneath the shield, though,
it's a standard 0.1" square-post pin field, the Berg/DuPont style that was
everywhere in the 80s. IBM used the same kind of shielded header on the PCjr
keyboard, just with more pins. That also explains the AMP marking: AMP made
parts that mate with that same square-post standard.

A stock right-angle 2×3 header plugs in, but it doesn't sit well. The original
posts are about **10 mm** long, and a normal header gives about 5 mm. On the
prototype I pulled the plastic spacer off a standard header after soldering to
get more post length. The proper version will use a header with longer posts
and a 3D-printed shroud to do the keying the metal shield used to do.

## Generating the schematic

With 83 keys, placing switches and diodes by hand in KiCad would be slow and
easy to get wrong. A small script, `kle_annotate.py`, takes a
keyboard-layout-editor file and annotates it. kbplacer then lays out every
switch and diode from that. If the layout changes, I regenerate it.

Next up: scoping the clock and data lines on a real Compaq to pin down the
protocol, and sorting out level shifting and ESD protection.

---
title: "pico506 — MFM Hard Drive Emulator"
machine: kaypro10
kind: Hardware + Firmware
status: Working
order: 1
summary: "An RP2040 board that stands in for the Kaypro 10's original ST-506 MFM hard drive and stores the disk on an SD card."
repo: "https://github.com/jasperhax0r/pico506"
specs:
  - ["MCU", "Raspberry Pi Pico (RP2040) at 200 MHz"]
  - ["Interface", "ST-506 / MFM, 5 Mbit/s"]
  - ["Host controller", "WD1002-HDO (WD1010)"]
  - ["Geometry", "306 cyl × 4 heads × 17 sectors × 512 B"]
  - ["Buffers", "SN74AHCT245 in, ULN2803 out, 2× SN75176 for read/write data"]
  - ["Storage", "SD card over SPI"]
  - ["Based on", "kuba2k2/pico506"]
---

The Kaypro 10's internal hard drive is a 10 MB ST-506 MFM unit, and the
working ones are getting rare. A ready-made emulator costs about $300. I wanted
a board that costs under $100, that anyone can assemble and flash, and that
works without tuning it for each machine.

This is a fork of kuba2k2's **pico506**, which was written with RLL drives in
mind first. Getting it to work with the Kaypro's WD1002-HDO took months: signal
polarity, head select decoding, write capture, the per-step handshake during a
restore, and SD write-back all needed fixes. The emulator now boots CP/M on the
Kaypro 10 and gives a working console.

### Hardware
- Custom PCB designed in KiCad and fabricated at JLCPCB
- SN74AHCT245 buffers the control inputs, and a ULN2803 drives the control outputs
- Two SN75176 transceivers handle the differential read and write data
- Activity LED and buzzer

### Notes for builders
- The disk image is called `HDD.RLL` even though the drive is MFM. The file holds
  MFM-encoded flux, not raw sectors, so a CP/M image can't be copied in with `dd`.
- Format the drive with the stock `k10hdfmt`. KayPLUS `HDCNFG` writes a
  9 × 1024-byte layout that the stock Kaypro BIOS can't read.
- The Kaypro supports 5 MB per drive, so a 10 MB image appears as B: and C:.
- Keep a labelled, known-good `.uf2`. Holding BOOTSEL at power-up always gets you
  back to the bootloader.

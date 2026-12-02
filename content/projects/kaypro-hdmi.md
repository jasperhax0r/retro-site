---
title: "Kaypro 10 HDMI Video Adapter"
machine: kaypro10
kind: Hardware + Firmware
status: Working, tuning latency
order: 2
summary: "An interposer that reads the Kaypro's character data and CRT controller timing and outputs HDMI, so the machine can run without its built-in CRT."
repo: ""
specs:
  - ["Capture", "Raspberry Pi Pico on the video ROM and CRTC sync"]
  - ["Output", "Raspberry Pi Zero generating HDMI"]
  - ["Link", "Serial between Pico and Pi Zero"]
  - ["Form factor", "Interposer, two-board split"]
---

The Kaypro 10 draws its text through a character ROM, with timing from a CRT
controller. This adapter sits in between: a Pico watches the video ROM and
takes sync from the CRTC, then sends the screen contents over serial to a Pi
Zero, which generates HDMI.

I first tried generating HDMI directly on the Pico and ran into problems. The
Pi Zero was added to the chain to get past them. The design went through three
prototypes before the current board.

### Next up
- Rework the firmware to lower latency and make output smoother

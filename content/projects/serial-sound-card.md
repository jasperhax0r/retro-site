---
title: "Serial Terminal Sound Card"
machine: kaypro10
kind: Hardware + Firmware
status: Working
order: 8
summary: "An RP2040 co-processor on the serial port that gives a CP/M machine tones, FM synthesis, WAV playback, a real-time clock and SD storage through plain-text commands."
repo: ""
specs:
  - ["MCU", "RP2040, CircuitPython"]
  - ["Serial", "MAX3232 to RS-232, 2400 baud 8N1"]
  - ["Audio", "MAX98357A I²S DAC/amp"]
  - ["Clock", "DS3231 RTC"]
  - ["Extras", "OLED status display, SD card"]
---

Any machine with a serial port can use this card. You send it ASCII commands
ending in CR or LF, and it plays tones, FM sounds or WAV files from SD, or
returns the time from its RTC. On the Kaypro it plugs into the modem port
(SIO channel A). It can be driven from MBASIC with `OUT` and `INP`.

### Command set
| Command | Does |
|---|---|
| `T<freq> <ms>` | Play a tone |
| `FM<carrier> <ratio> <depth> <ms>` | FM synthesis voice |
| `W<file>` | Play a WAV from SD |
| `S` | Stop |
| `TIME`, `TIME DATE`, `TIME TIME`, `SETTIME` | Real-time clock |
| `B CLEAR`, `B ADD <cmd>`, `B ADD WAIT <ms>`, `B PLAY` | Queue a sequence |

### Next up
- 3D-printed enclosure
- A Kaypro demo game that uses the card

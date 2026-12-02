---
title: "A sound card that plugs into the serial port"
summary: "CP/M machines can beep, and that's about it. This RP2040 card gives them tones, FM sounds, WAV playback and a real-time clock through plain-text commands."
projects: [serial-sound-card]
---

The Kaypro can beep. That's the whole sound system. Every CP/M machine has a
serial port, though, and a serial port can carry commands to anything that
listens. So the idea was a small co-processor card: send it text, get sound
back.

## Hardware

The hardware is finished:

- **RP2040** running CircuitPython
- **MAX3232** to convert between the Pico's 3.3 V UART and real RS-232
- **MAX98357A** I²S DAC and amplifier
- **DS3231** real-time clock, since a CP/M machine with a clock is a nice bonus
- An **OLED** status display and an **SD card** for WAV files

## The protocol

Everything is plain ASCII at 2400 baud, 8N1, and every command ends with CR or
LF. It's easy to test from a terminal and easy to drive from MBASIC. (The comments after `;` below are annotation, not part of the commands.)

```
T440 500          ; 440 Hz for 500 ms
FM220 2 3 800     ; FM voice: carrier, ratio, depth, ms
WINTRO.WAV        ; play a WAV from SD
S                 ; stop
TIME              ; ask the RTC
B ADD T262 200    ; queue notes, then...
B PLAY            ; ...play the sequence
```

On the Kaypro 10 the card plugs into the modem port, SIO channel A. Data is on
port 4 and status on port 6. Set 2400 baud with `OUT 0,10`, since the Kaypro
powers up at 300 baud every time.

## Lessons so far

- **CP/M files need CRLF.** I sent the card's MBASIC demo with Unix line
  endings, and MBASIC replied "Line buffer overflow". Every line had run
  together into one.
- **Bit-banged I²C was too slow.** With the OLED and RTC on software I²C, the
  main loop lagged behind the serial port. Moving them to hardware I²C0 fixed
  the lag.

Next up: a 3D-printed enclosure, and a small Kaypro game that actually uses
the card.

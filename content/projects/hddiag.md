---
title: "hddiag — Kaypro 10 Hard Drive Diagnostic"
machine: kaypro10
kind: Software
status: Beta, known issue
order: 10
summary: "A Z80 program that talks directly to the Kaypro 10's WD1002-HDO controller to seek, read IDs and test the hard drive, or an emulator standing in for it."
repo: ""
specs:
  - ["CPU", "Z80"]
  - ["Assembler", "pasmo"]
  - ["Target", "WD1002-HDO / WD1010"]
---

`hddiag` drives the WD1002-HDO controller's registers directly instead of going
through CP/M. That makes it useful when a drive or emulator won't boot at all.
It was written alongside the pico506 work.

### Known issue
In its current version, `hddiag` can report **ID NOT FOUND** even when the
flux on the drive is verified good. Changing the SDH base value didn't help.
Until that's fixed, treat a failure as a lead to check, not a verdict. Confirm
with CP/M itself (`DIR B:`, `PIP`).

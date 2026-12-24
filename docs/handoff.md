# Handoff: where the work stands (2026-12-24)

## State of the robot
All boards are separated, the motors are disconnected, and the original CompactFlash card has been removed and put
away. The robot's software has never been run by us, and the CPU board has never been powered by us.

## Done
- The card is imaged and its software read: [cf-card-findings.md](cf-card-findings.md). The image is kept twice,
  outside this repository.
- A working copy is written to a spare 512 MB card and verified: our own root password, and the control program's
  autostart turned off. It has not been booted.
- The control program runs in a virtual machine without the robot, and our own client talks to it: [cf-card-findings.md](cf-card-findings.md).
- The power board has been powered alone once with correct wiring: [first-power.md](first-power.md).
- The rear stack board and power button are identified: [board-observations.md](board-observations.md).
- One side panel is mapped, pin to pin. Results are held privately until reviewed.

## Next, in rough order
1. Map the left side panel (`software/probe-log`, `/map`), panels unplugged and unpowered.
2. Find which side panel connector the rear stack board plugs into, then where the power button's two black wires
   arrive on the power board. Beep them against ground, `PWRON` and `J29 +`, with no power applied.
3. With 24 V on the power board alone, read `J29 +`, `+3.3VSUSC`, `+12VSUSC`, `VSYS` and `+12V`
   ([first-power.md](first-power.md)).
4. Work out how the CPU board is powered before trying to boot it from the working card.

An emulator of the motor electronics is being tried, so that the card's software can run in the virtual machine with
fewer pieces removed. It can present a single board so far; details are held privately.

Software work that needs no hardware: the discrete commands (brakes, lights and so on). What the control program does
when commands stop arriving has been measured in the virtual machine; details are held privately until reviewed.

Do not join the rear stack board to the power board directly: it may only connect through a side panel, and its `U2`
is damaged.

## Open questions
- What drives `PWRON`?
- The card is set up for a different unit from the chassis it was in. Were the card or CPU board swapped?
- Is the power board still sound after the wrong-hole test? It drew no current on 24 V, and its rails are unread.
- Where does the kernel load from? The card's boot sector has no recognisable bootloader (flash on the CPU board is
  a guess).
- Does the BB-2590 adapter for this model have its own logic? The owner understands that it does.
  We have no adapter and are feeding `VMAIN` from a bench supply instead.
- Outer mounting hole spacing of the PC Card board (about 147 mm from photos) still needs a ruler.

## Bench kit
Hanmatek HM305 bench supply, Excel XL830L multimeter with one pair of clip leads, jumper wires (male to female and
male to male), a USB CompactFlash reader and a TRENDnet TU-S9 USB serial adapter.

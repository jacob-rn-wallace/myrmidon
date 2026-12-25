# What is on our CompactFlash card

Read from an image of our unit's 256 MB card on 2026-12-23. Nothing here has been run or tested on the robot. The
image and the files on it are iRobot's and are not in this repository.

## Layout
One Linux partition, ext2, about 70 MB used. Kernel `2.6.17.13-pbapp-2.3.6`. The card's boot sector has no bootloader
we recognise, so the kernel is probably loaded from somewhere else, such as the CPU board's flash (inference).

## The control software is largely readable
- The main program is `/usr/bin/rcv.tcl`, a Tcl script, with its parts in `/usr/lib/tcl/` (also Tcl). Motion control is
  `rcv-motion.tcl`, about 2,350 lines.
- Hardware is reached through compiled tools and a kernel module (`fnpackbot.ko`, `fn*` tools, a "FARnet" bus).
- At boot the system loads an FPGA image, `/lib/packbot/packbot-xilinx.bin.gz`, and then starts `rcv.tcl` in the
  default runlevel. **Assume the control software starts whenever the robot is powered.** What it does to the motors
  at startup has not been checked.
- A serial console runs on `ttyS0` at 115200.

## It runs without the robot
The control program starts in a virtual machine on another computer (QEMU, a current 32-bit kernel, the card's own
files), with stand-ins for the power board and the payload bus. No motor or sensor data is real there. This lets
software be tried against the robot's own program before the robot can run it. A client of our own reads status from
it and sends it drive commands that it accepts. The setup and the interface notes are kept privately until reviewed.

## Motors named in the motion code
| Joint | Motor as written |
|---|---|
| Flipper | RE025 18V |
| Tracks | RE040 |
| Turret, shoulder, elbows | RE025 18V |
| Gripper, "TLIP" | RE016 24V |

The arm joints apply only to a unit with an arm.

These are Maxon RE motors. The electrical and heat figures in the same code fit one standard catalogue winding each
(compared 2026-12-24). The motors fitted may be custom versions of these, with other shafts, leads or connectors, so
take shaft and mounting sizes from the real ones.

| | Tracks | Flipper, turret, shoulder, elbows | Gripper, "TLIP" |
|---|---|---|---|
| Closest standard motor | RE 40, 148867, 24 V, 150 W | RE 25, 118751, 18 V, 20 W | RE 16, 118733 or 118718, 24 V, 4.5 W |
| Resistance, ohm: code / catalogue | 0.316 / 0.299 | 1.33 / 1.33 | 11.2 / 10.7 |
| Torque constant, mNm/A | 30.2 / 30.2 | 16.1 / 16.3 | 16.2 / 16.2 |
| Heat resistance, winding to housing, K/W | 1.90 / 1.9 | 3.1 / 3.1 | 8.5 / 8.5 |
| Highest winding temperature, C | 155 / 155 | 125 / 125 | 85 / 85 |
| Continuous torque, catalogue | 177 mNm | 22.9 mNm | 4.5 mNm |
| Continuous current, catalogue | 6 A | 1.46 A | 0.30 A |
| Size without shafts, catalogue | 40 x 71 mm | 25 x 54.5 mm | 16 x 43.5 mm |
| Weight, catalogue, bare motor | 480 g | 130 g | 40 g |

One of our drive motors, measured by the owner (2026-12-24), is 40 mm across with a body about 68.6 mm long. That fits the
RE 40: the catalogue's 71 mm includes a narrower step at the back, and its drawing, scaled, gives 68.6 mm without it.

The flipper motor is still in its gearbox housing. The exposed rear end of the motor measures about 24.3 mm across (owner,
2026-12-24). That fits the RE 25: its rear cap is slightly narrower than the 25 mm body, about 24.3 to 24.4 mm scaled from the
drawing. Its length and winding are not checked. An exposed disc with a ring of small marks sits on the rear shaft, probably the
encoder disc: do not touch, bend or grip it.

Catalogue: [RE 40](https://www.maxongroup.com/medias/sys_master/root/9398013394974/Cataloge-Page-EN-163.pdf) and
[RE 16](https://www.maxongroup.com/medias/sys_master/root/9398012805150/Cataloge-Page-EN-155.pdf) pages of 2025;
RE 25 on page 136 of the [2020 catalogue](https://people.ece.ubc.ca/leos/pdf/datasheets/Maxon/MaxonCat.pdf).

## Power-on, as read from the scripts
This covers the Tcl code only, not the compiled programs under it.

1. `rc.sysinit` loads the FPGA and starts `fnmgrd`; the default runlevel then starts `rcv.tcl`.
2. `rcv.tcl` **exits if it finds no `PackbotPower` node**, so the power board must be connected for it to run.
3. It sets up brakes and motors, then switches to **closed-loop control**. No command to move at startup was found.
   **Keep motors unplugged, or tracks and flipper off the bench, the first time.**

## The power board needs the CPU board to start it
Read from `rc.sysinit` and a disassembly of the `fnpackbot` kernel module (2026-12-23):

- The power board's Xilinx Spartan has no configuration until the CPU boots. `fn_programpb` hands the image file to
  the driver, which sends it over the ISA bus. The driver pulses a PIIX4 general-purpose output (GPO25) and writes
  bytes to I/O port `0x62`, then to `0x66` for a second image of the same size.
- The file is 260026 bytes, two images of 130013 bytes. That fits an XC2S150 (inference from the size).
- The `PackbotPower1` FARnet node that `rcv.tcl` requires is therefore only there after this step.
- So the CPU board's supply cannot depend on this FPGA. Whatever turns the board on (`PWRON`, a switch) is probably
  in hardware, and nothing read so far says what drives it. The scripts and driver show no software power-on for
  the board itself.

## Power and batteries
- The code's fallback bus voltage is 28 V. That fits two 4S battery sections in series, but it is not a measured input
  requirement.
- A booster can raise the motor supply, up to a setting of 48 V, on power-board versions that have it. Treat large
  capacitors as charged after power has been on.
- Battery status is read over the payload bus. Types in the code: BB-2590, NiCad, NiMH, LiPo and an external DC source.
  No step was found that requires a battery to answer before the software runs.

## Differences from the prior art
The sources in the README describe later software. This card has a Tcl control program and no sign, so far, of the
Aware 2.0 / Python stack, so do not assume their protocols apply here.

# What is on our CompactFlash card

Read from an image of our unit's 256 MB card on 2026-12-23. Nothing here has been run or tested on the robot. The
image and the files on it are iRobot's and are not in this repository.

## Layout
One Linux partition, ext2, about 70 MB used. Kernel `2.6.17.13-pbapp-2.3.6`.

## The control software is largely readable
- The main program is `/usr/bin/rcv.tcl`, a Tcl script, with its parts in `/usr/lib/tcl/` (also Tcl). Motion control is
  `rcv-motion.tcl`, about 2,350 lines.
- Hardware is reached through compiled tools and a kernel module (`fnpackbot.ko`, `fn*` tools, a "FARnet" bus).
- At boot the system loads an FPGA image, `/lib/packbot/packbot-xilinx.bin.gz`, and then starts `rcv.tcl` in the
  default runlevel. **Assume the control software starts whenever the robot is powered.** What it does to the motors
  at startup has not been checked.
- A serial console runs on `ttyS0` at 115200.

## Motors named in the motion code
| Joint | Motor as written |
|---|---|
| Flipper | RE025 18V |
| Tracks | RE040 |
| Turret, shoulder, elbows | RE025 18V |
| Gripper, "TLIP" | RE016 24V |

These look like Maxon RE part numbers (inference). The arm joints apply only to a unit with an arm.

## Differences from the prior art
The sources in the README describe later software. This card has a Tcl control program and no sign, so far, of the
Aware 2.0 / Python stack, so do not assume their protocols apply here.

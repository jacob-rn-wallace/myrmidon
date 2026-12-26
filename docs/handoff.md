# Handoff: where the work stands (2026-12-25)

## Starting a session
This file is the status of the whole project. Work that cannot be public is in the private repository
`myrmidon-private`, cloned beside this one; a session with access starts there and reads its `CLAUDE.md`,
`tools/README.md` and the notes in `held/`. The public repository must stay usable without it.

The work splits in two: hardware, which needs the owner at the bench, and software, which does not.

**Paused by the owner on 2026-12-25**, hardware and software.

## State of the robot
All boards are separated, the motors are disconnected, and the original CompactFlash card has been removed and put
away. The robot's software has never been run on the robot by us (only in a virtual machine), and the CPU board has
never been powered by us.

One main track, three flippers and some smaller parts arrived on 2026-12-25. Whether they fit is not known:
[parts-received.md](../parts/parts-received.md) says what they are and what to check. A second main track is still missing;
the plan is to make a pair ([track-plan.md](../parts/track-plan.md)). The order of the big steps is in [roadmap.md](roadmap.md).

## Done
- The card is imaged and its software read: [cf-card-findings.md](cf-card-findings.md). The image is kept twice,
  outside this repository.
- A working copy is written to a spare 512 MB card and verified: our own root password, and the control program's
  autostart turned off. It has not been booted.
- The control program runs in a virtual machine without the robot, and our own client talks to it: [cf-card-findings.md](cf-card-findings.md).
- The power board has been powered alone once with correct wiring: [first-power.md](first-power.md).
- The rear stack board and power button are identified: [board-observations.md](board-observations.md).
- Both side panels are mapped, pin to pin. Results are held privately until reviewed.

## Next: hardware, in rough order
0. For the sensor head: map the ports on the payload board (paused 2026-12-24, nothing measured yet; instructions are held
   privately). Nothing goes into those ports before that.
1. Find which side panel connector the rear stack board plugs into, then where the power button's two black wires
   arrive on the power board. Beep them against ground, `PWRON` and `J29 +`, with no power applied.
2. With 24 V on the power board alone, read `J29 +`, `+3.3VSUSC`, `+12VSUSC`, `VSYS` and `+12V`
   ([first-power.md](first-power.md)).
3. Work out how the CPU board is powered before trying to boot it from the working card.
4. Independent of the above: try the new track and flippers for fit, and weigh and measure them
   ([parts-received.md](../parts/parts-received.md)).

## Next: software, no hardware needed
1. **Emulate the motor electronics** (the owner asked for this on 2026-12-24). The card's control program now runs in
   the virtual machine with its motor side intact, against pretend boards: the wheels turn, the speed control settles
   and the brakes work. How the pretend boards behave is a simple guess and has not been checked against real ones.
   Payload detection, battery readings and calibration now work the same way, so nothing in the card's scripts is cut
   out or edited any more. The arm joints and
   flipper move too, with no weight or end stops simulated.
2. Our client can now also send brake, light and camera settings and move the arm joints and flipper, and receive both
   camera pictures. All of it is tested in the virtual machine only, the pictures with made-up cameras.
3. A control window for the client, used with a gamepad: driving, flippers, brake and both pictures work in the virtual
   machine. So do turning the camera and moving the arm. For our own head on its tube, one button turns the head round and
   then drives the way it looks, and two swing the arm while the camera keeps its angle to the horizon. The arm stops 5 degrees
   before lying flat: at 2 degrees the head came within 1 mm of the deck in the model. Still to do: the
   gripper, and moving camera or gripper in straight lines. The window can also show a network camera of our own, tried
   with a made-up one.
4. A first model of the robot (sizes, arm lengths, weights; partly guesses) that drives, tilts, climbs and tips over in a
   simple made-up scene, which the pretend cameras show. Its guesses, above all weights, need measuring on the real robot.
   It can also load another place from a folder. One has been made, a London street modelled by hand; it stays on the owner's Mac,
   because photographs and TV pictures that are not ours were used to measure it. Work on it is paused (2026-12-25).
   **Next to try: driving there** with the whole virtual robot, which nobody has done.

**Joint angles after switching on** (found 2026-12-25 in the card's motion code and the virtual machine): the original sensors are
coarse, 5.6 degrees to a step for the arm joints and 2.8 for the flippers. Until a joint has moved a few steps, the angle the
program reports can be wrong by up to one step. Expect that on the real robot, if its original sensors are used. The flipper angle also
needs the calibration values stored in the robot itself, which are not on the card. Until this date our own window always showed the flippers near
-87 degrees and the arm about 3 degrees off, because of mistakes in the pretend boards; both are corrected.

Answered on 2026-12-24, in the virtual machine only: when the link is lost, the control program stops the wheels and
then sets the brakes by itself. Details are held privately until reviewed.

Also in the virtual machine: missing or damaged calibration data does **not** stop the wheels, although the card's own
script says it should. Do not count on it to keep the robot still.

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

## Mast and sensor head of our own
The owner has no arm and does not expect to get one soon (2026-12-24). The plan is a custom mast with a sensor and payload
head, modelled on the flat head of the PackBot Explorer. No design decisions yet.

**Payload bay mounting holes**, from figure 34 of the US Army's GVR-BOT user's guide (version 01.11, 2020, approved for public
release): a rectangle 238.89 mm across by 57.15 mm along, 10-32 threads, with the holes on one side 21.21 mm higher than on
the other. That is for their replacement chassis; the guide says PackBot payload tubs fit its bays, apart from the
connectors. **Measure ours before making anything.** The guide's connectors and pinout are not the original ones.

First results from the model of the robot (with tracks and flippers, which ours did not have then; mast weights are guesses):
- What decides the climb onto a first step is weight forward and low. A mast at the rear of the deck fails it upright,
  even with a 1.2 kg head, but manages it folded forward.
- A camera about 40 to 55 cm above the rear of the deck shows most of the chassis and the floor ahead if its view is about
  120 degrees wide. A 48-degree view shows a fifth of the chassis at best. So a wide driving camera matters more than height.

The model now treats the head as one weight with a camera, floating over the robot, so what holds it up can be decided
later. Highest it could be and still climb and back down 17 cm stairs in the model, by where it is along the robot
(tried at 15, 30, 46 and 60 cm above the deck, at one speed):

| Head, with whatever holds it up | 26 cm behind the middle | over the middle | 26 cm ahead |
|---|---|---|---|
| 1.3 kg | 30 cm | 60 cm or more | 60 cm or more |
| 2.56 kg (said of the original head) | not at 15 cm | 15 cm | 46 cm |

**That table is too kind: it was tried at 0.3 m/s only, and climbing slower is harder.** Tried again with the head 46 cm above the
deck, nose first, flippers up to meet the first step and then flat, at 0.15, 0.3 and 0.8 m/s:

| Head, with whatever holds it up | Climbs at all three speeds from | At 0.3 and 0.8 m/s from |
|---|---|---|
| 1.3 kg | over the middle | 20 cm behind the middle |
| 1.6 kg | 13 cm ahead of the middle | over the middle |

At 26 cm behind the middle, 1.3 kg gets up nose first only at 0.8 m/s, on momentum, and even at 30 cm above the deck it falls at
0.15 m/s.

**Tail first works with the head at the rear** (the owner's way, found by driving it): tail against the first riser, push the
flippers down while driving backwards so that the robot walks up the riser, then bring them flat once the tail is on the step.
In the model this climbs at all three speeds with 1.3, 1.6 and 2.56 kg, 46 cm up and 26 cm behind the middle, leaning at most
about 33 degrees. Leaving the flippers down also works in many cases, but it can get stuck at 0.15 m/s. So the head need not
move forward for stairs if the robot backs up them. The model's flippers go exactly where they are told.

**The flipper motor looks strong enough for this, on paper.** One RE 25 turns both flippers through 811:1 (73002/90 in the
motion code). At the code's limit of 5.5 A that is 72 Nm without losses, about 36 to 50 Nm if the gearing passes on 50 to 70%
(a guess). In the model the climb asks for peaks of 16 to 32 Nm, for less than a second, and under 10 Nm averaged over 10 s; the motor's
catalogue rating allows 10 to 13 Nm for ever, with the same losses. Pushing against the riser is not in these figures, nor is
the strength of the gears, shaft and any slipping clutch, which nobody has checked. First try on the real robot: one low step.

A photo in Wikipedia's PackBot article (pointed out by the owner, 2026-12-24) shows one without arm or head standing upright on its
flipper end, flippers out as a foot. If it got up there by itself, the flippers lifted the whole body about their axle: about
31 Nm with this model's weights (11.7 kg, 27 cm from the axle), as much as the climb's worst peaks. The photo does not show how
it got there, and standing balanced takes much less.

**The model now has an arm to the head:** one straight tube, shoulder at the rear of the deck, pan and tilt in the head, as on the
Explorer. To try, not decided: tube 37 cm (head 46 cm over the deck), 0.25 kg; shoulder motor and bracket 1 kg at the foot (both
weights are guesses). The shoulder holds 5.8 Nm with a 1.3 kg head and the arm level. The 17 cm stairs at 0.15, 0.3 and 0.8 m/s:

| Arm | 1.3 kg head, up nose first | 2.56 kg head, up nose first |
|---|---|---|
| Upright | falls | falls |
| 45 degrees forward | not at 0.15 m/s | only at 0.8 m/s |
| 60 degrees forward | climbs | only at 0.8 m/s |
| Folded flat, forward or back | climbs | climbs |

Up tail first, with the flippers as above, works at every arm angle tried and both weights. Down works too, except tail first with
2.56 kg and the arm upright or only 30 degrees forward.

With the head over the middle, a 120-degree camera still shows both flippers and the floor ahead, but about half of
the deck instead of nine tenths; the part it loses is at the rear. Tracks never slip in the model.

## Bench kit
Hanmatek HM305 bench supply, Excel XL830L multimeter with one pair of clip leads, jumper wires (male to female and
male to male), a USB CompactFlash reader and a TRENDnet TU-S9 USB serial adapter.

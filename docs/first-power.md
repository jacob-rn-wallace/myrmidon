# First power: the power board on its own

**Do not trust the edge socket holes.** The `VMAIN` and `GND` labels on the back mark solder points, not socket holes.
On the first try (2026-12-23) the hole under the last `GND` label was `+12V`: the supply sat at 2.6 V in its 0.25 A
limit for a few seconds. Beep every lead to `J29` (`+` is `VMAIN`, `-` is `GND`) before power.

**Where it stands (2026-12-23, paused):** second run, with `VMAIN` on a socket hole beeped to `J29 +` and ground on a
beeped hole of the other edge connector: supply held 24.00 V at 0.000 A. No voltages measured yet, so it is not known
whether power reaches the board. Next: with output on, read `J29 +`, `+3.3VSUSC`, `+12VSUSC`, `VSYS`, `+12V`.

The aim is only to see whether the board draws a sensible current and which supply rails appear.
No CPU board, no motors, nothing else connected.

After the wrong-hole test, with power off, `J29 +` to `J29 -` still charged like a capacitor and read .477 one way and
open the other in diode mode, so there was no sign of a short. The `+12V` rail has not been checked under power since.

## Before the supply goes on
- Board on a bare wooden table, nothing metal under or near it. All motor connectors empty, and no loose wire ends.
- Supply **off and disconnected**: set **24 V** and a current limit of **0.25 A**.
- Turn the supply on with nothing on its leads and check them with the meter on `200 V` DC: about 24, with no minus
  sign. Turn it off.
- Connect `+` to `VMAIN` and `-` to `GND` (`J29` is the same two nets). With the supply still off, beep from the far end
  of each lead to `J29 +` and `J29 -`, and check the two leads do not beep to each other.

## Power on
Watch the supply's current. **Turn it off at once** if it sits in current limit for more than two seconds, if the
voltage stays well below 24 V, or if anything gets hot, smells, smokes or ticks. Otherwise note the current.

## Rails
Meter on `20 V` DC (`200 V` for `VMAIN` and `VSYS`), black on `GND`, red on one labelled test point at a time. Do not let
the tip bridge to a neighbour.

| Point | Expected | Read |
|---|---|---|
| `VMAIN` | 24 V | |
| `+3.3VSUSC` | 3.3 V (a standby rail: likely on) | |
| `+12VSUSC` | 12 V (a standby rail: likely on) | |
| `VSYS` | unknown | |
| `+3.3V`, `+5V`, `+12V`, `+2.5V`, `+2.0V`, `-5V` | may stay off until something asserts `PWRON` | |

The "expected" column is inferred from the labels. Turn the supply off afterwards, and treat capacitors as charged.

## Why 24 V
The regulator beside `J29` is rated to 30 V operating. The software assumes 28 V. Other parts on `VMAIN` have not been
checked, so start below both.

# Board observations from disassembly photos

Read from photographs of an earlier disassembly of our unit. Nothing here has been measured or traced.

## Model

The maker's plate reads `Model: PackBot EOD`, with no "510". iRobot
[announced the 510 with EOD kit](https://investor.irobot.com/news-releases/news-release-details/irobot-introduces-next-generation-explosive-ordnance-disposal)
in 2007 as a second-generation robot, and our board date code is from 2006. So our unit is probably a
first-generation (500 series) PackBot EOD, not a 510. This is an inference.

## Markings

| Item | What is printed or seen |
|---|---|
| CPU board | `6042-B`, `CPU3 PackBot`, `(c) 2000-2005 iRobot`. Processor and memory are on iRobot's board; no separate single-board computer module is visible |
| Chips on it | Intel `FW82371EB` (PIIX4E southbridge), two SMSC super-I/O chips, Intel `TE28F640J3C120` flash (64 Mbit, soldered) |
| Storage | SanDisk 256 MB CompactFlash in a socket on the underside of the CPU board |
| Radio | 802.11b PC Card, `NL-2511CD PLUS EXT2` |
| Bottom board date code | `0636A` (probably week 36 of 2006) |

## Power labels on the bottom board

- Header pins along two edges are labelled `VMAIN`, `VSYS` and `GND`.
- Test points: `+12V`, `+12VSUSC`, `+5V`, `-5V`, `+3.3V`, `+3.3VSUSC`, `+2.5V`, `+2.0V`.
- Other labels include `VMAINSENSE`, `PWRON`, `BOOST-ISET`, `BMOT+`, `BMOT-`, `SDA` and `SCL`.

`VMAIN` is presumably the battery bus and `VSYS` a switched or derived supply. Neither is confirmed. Do not feed
power into any labelled point until it has been traced from the battery contacts.

## Motor connectors

Each motor's two power wires (pink and black on the pairs we have seen) end in clear-sleeved female spade
connectors on flat blades soldered to the bottom board. To remove one (worked out on our unit, unpowered):

1. The connector is held by a **dimple on the side opposite the curled edges** of its metal receptacle.
2. Push in at the dimple with a small flat screwdriver or similar.
3. At the same time, wiggle the connector off with needle-nose pliers.

Pulling and wiggling alone did not move it. Desoldering the blades is not needed.

Seen near these connectors, read from photos: what appear to be Intersil `HIP4082` H-bridge drivers,
`F3205S` MOSFETs and 5 mΩ resistors (presumably current sensing). The circuit has not been traced.

## PC Card board

Printed `6043-A`, `(c) 2000-2005 iRobot`, `PCMCIA2 PackBot Bd`; date code `0636A`.

| Item | What is printed or seen |
|---|---|
| CardBus controller | Texas Instruments `PCI1225PDV`, two slots |
| Card power switch | Texas Instruments `TPS2206I` |
| Cards fitted | The 802.11b card in one slot; the other slot empty |
| Antennas | Two coax leads from the card end in connectors at the left and right edges of the board |
| Size | Outer mounting holes about 147 mm centre to centre (from photos, not yet checked with a ruler) |

## Power board (the bottom board)

Printed `6045-A`, `(c) 2000-2005 iRobot`, `Power3 PackBot Bd`; date code `0636A`.

| Item | What is printed or seen |
|---|---|
| Power input | `J29`, a small two-pin connector labelled `VMAIN INPUT CONNECTOR`, marked `+` and `-` |
| Regulator beside it | Linear Technology `LTC1628CG-SYNC`. Its [datasheet](https://www.analog.com/en/products/ltc1628-sync.html) gives 3.5 to 30 V operating, 36 V absolute maximum |
| `VMAIN` to `VSYS` | A transistor labelled with `VMAIN` on one side and `VSYS` on the other, in two places |
| Motor connectors | Labelled `RIGHT DRIVE MOTOR`, `LEFT DRIVE MOTOR` and `FLIPPER MOTOR`, with `B` and `R` for the wire colours |
| Test headers | `RIGHT TEST`, `FLIPPER TEST`, `LEFT MOTOR` |
| Probe points on the back | `GND` and `VMAIN` pads near one heat sink; `PWRON`, `VBRAKE`, `VMAINSENSE` and the supply rails |
| Ethernet switch | Kendin `KS8997` with two Pulse `H1164` transformer packs |

Measured unpowered ([results](../hardware/pinouts/power-trace.json)): `J29 +` is `VMAIN`, `J29 -` is `GND`, and `VMAIN`,
`VSYS` and `GND` are not shorted to each other.

Not traced: what else `VMAIN` feeds and at what rating, and whether
something has to assert `PWRON` before the board starts.

## Rear stack board, power button and compass
From the owner's photos, 2026-12-23.

- **`U2` is damaged**: charred pins and soot on the nearby traces, already so when the robot was received. By its
  package and the five capacitors around it, probably an RS-232 transceiver (inference). Do not power this board as
  it is.
- The board at the back is printed `6046-A`, `Rear Stack Bd`, `(c) 2000-2005 iRobot`, date code `0636A` (the same as the power
  board). A stack connector at each end.
- A metal housing on it carries the round rear connector, a sealed push button (the power button, per the owner) and
  two small lenses, one clear and one amber (indicator lights, inference). An antenna lead ends beside it.
- The button is momentary: its contacts beep only while it is held. It has a six-terminal block, with two black wires
  running from it to the board. Where they go from there has not been traced. It is the first place to look for what
  drives `PWRON` (inference).
- The two indicator LEDs have four thin bare leads, beside silkscreen reading `INDICATOR LED`.
- The daughterboard on it is a PNI compass module, printed `TCM2.5 V2.4`, with a tilt and heading sensor
  ([sales sheet](https://dtsheet.com/doc/1368485/tcm2.5_sales-sheet.indd); it talks RS-232).

## Side panels
The robot's two side panels each carry a large connector (4 rows of 21 pins on the right panel) and a small one (2
rows of 12). Some or all of the small ones probably take the rear stack board and the large ones the power board
(inference, not checked by fitting them). The sources in the README warn that the outside accessory ports mix 24 V pins
with signal pins, so do not probe them with power on without a pinout.

## Differences from the prior art

The sources in the README describe a Kontron single-board computer with a Celeron M, a 512 MB card and, for the
510, 802.11g radios. Our unit differs in all three, so check their software findings against our card image
before relying on them. The flash chip is separate storage that a CompactFlash image does not include.

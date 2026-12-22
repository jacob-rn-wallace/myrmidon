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

## Differences from the prior art

The sources in the README describe a Kontron single-board computer with a Celeron M, a 512 MB card and, for the
510, 802.11g radios. Our unit differs in all three, so check their software findings against our card image
before relying on them. The flash chip is separate storage that a CompactFlash image does not include.

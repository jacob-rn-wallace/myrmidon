# CLAUDE.md — Myrmidon

Myrmidon is an open source preservation, restoration, and reverse engineering
project for the iRobot PackBot unmanned ground vehicle. The goal is to
fully document the platform so that hobbyists can repair, modify, and build
new parts for existing units — and ultimately to make the robot operable
without dependence on original iRobot hardware or military-spec consumables.

**Which model:** our unit's plate reads `PackBot EOD`. It is probably a first-generation (500 series) robot rather
than the later PackBot 510. The two appear to be largely the same platform, but that is not confirmed, so material
about the 510 is used here and checked against our hardware. See `docs/board-observations.md`.

---

## Project status

The project is in its earliest stage. The robot has been fully disassembled
and reassembled with outside guidance, so the physical structure is understood
at a hands-on level. Electrical and software work began in December 2026: see `docs/handoff.md` for where it
stands.

**What exists:**
- One bare PackBot EOD chassis (no payloads, no accessories, no tracks —
  wheels only)
- Removable antennae
- One dissected BB-2590 military battery, disassembled to understand internal
  structure

**What does not exist yet:**
- Electrical diagrams (only a few measurements so far)
- Any firmware of our own (there are small bench tools in `software/`)
- Protocol documentation
- Replacement or replica parts

---

## Goals

**Near-term:** Get the robot operational in any capacity. The current approach (owner, December 2026) is to power
the original electronics from a bench supply and communicate with them. Reusing the chassis and motors with different,
more accessible control electronics is the fallback.

**Medium-term:** Break the robot's dependence on the BB-2590 military battery.
This includes understanding the battery interface, designing replica BB-2590
units, and identifying or designing civilian power alternatives that are
compatible with the PackBot's power system.

**Long-term:** Complete reverse engineering of the original platform —
electrical, firmware, and protocols — so the robot can be operated and
understood on its own terms.

---

## Battery work

Battery documentation and replica design are part of this project, not a
separate one. The BB-2590 is the PackBot's primary power source, and making
the robot usable requires either replicating it or replacing it. Both
directions are in scope.

---

## Key external references

Two bodies of public hands-on work are known:

- [Emily Astranova](https://emilyastranova.dev/posts/owning-the-packbot/) and Patrick Kiley (2026) — teardown, software stack, network protocols and control of a PackBot 510; also presented as [Black Hat USA 2026 slides](https://i.blackhat.com/BH-USA-26/Presentations/BHUS26-Kiley-Render_Safe-Slides.pdf). The article describes itself as work in progress; verify against hardware.
- [@Alpha10six on Twitter](https://twitter.com/Alpha10six) — refurbishment and disassembly of several PackBot models. Their work provided the disassembly guidance that started this project.

Check both before duplicating effort or making assumptions about undocumented systems.

---

## Information environment

Official technical information about the PackBot is not publicly available.
The third-party work above covers parts of the system and has not been checked
against this unit. Treat anything not measured or traced here as unverified. Do
not fill gaps with plausible-sounding inferences.

---

## ITAR and export control

**Open question — not yet resolved.**

The PackBot is a former controlled military item. Reverse engineering a
unit you own is generally understood to be legal, but publishing detailed
technical findings — particularly around communications interfaces, protocols,
or cryptographic systems — may implicate ITAR or EAR depending on specifics.

Do not make legal determinations here. Flag any findings that touch comms,
crypto, or payload interfaces as potentially sensitive and treat them as
requiring separate review before publication.

---

## Repository structure

The default modus-operandi structure applies as a starting point. Expect it
to evolve significantly as the project develops. Battery-related work lives
under a `battery/` directory at the root level.

---

## Conventions

Inherited from modus-operandi. File names: lowercase with hyphens. Directory
names: lowercase, single word where possible. Placeholders: `[BRACKETED
UPPERCASE]`. License model: CERN-OHL-S-2.0 (hardware), GPL-3.0 (firmware and
software), CC BY 4.0 (documentation).

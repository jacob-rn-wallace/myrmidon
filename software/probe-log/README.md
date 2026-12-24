# probe-log

Records continuity tests on the unpowered robot. It names the two points to touch next; you tap the result.

```
python3 probe.py          # on this computer: http://localhost:8770/
python3 probe.py --lan    # also from a phone on the same network, using the printed link
```

With `--lan` the link is also drawn as a QR code to scan with the phone's camera. This needs
[qrencode](https://fukuchi.org/works/qrencode/) (`brew install qrencode`); without it only the link is printed.

Results go to `hardware/pinouts/power-trace.json`. Connector photos go to `../myrmidon-private/data/probe-photos/`,
so nothing is published until the photos have been checked. `--lan` uses unencrypted HTTP with a token in the link;
use it only on a network you trust.

`node test_plan.js` checks the test order.

## Pin mapping (`/map`)
For finding which pins of an unplugged part connect to each other. Add each connector as rows by pins per row, hold the
red probe on the pin named, sweep the black probe, and tap every pin that beeps. A pin already found is not probed
again. The buttons at the top choose which part you are mapping. Keep maps that may show communications or payload interfaces out of this repository:

    python3 probe.py --results ../../../myrmidon-private/held/side-panels.json --port 8771

`python3 labels.py out.pdf` makes printable column-number strips to hold above and below the pins, so you do not lose
count. Print at 100%. If you know the pin spacing, give it: `--pitch 2.54 --cols 21 12`.

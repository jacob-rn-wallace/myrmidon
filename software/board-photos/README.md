# Board photos

Markers for photographing the boards flat, without sticking anything to them.

```
python3 make_markers.py markers.pdf
```

Print at 100% ("actual size"), check the 100 mm line with a ruler, and cut along the grey lines.

## Shooting

- Work on a wooden or other hard table, not carpet, because of static.
- Lay the board flat and tape eight or more cards to the table around it. Do not move cards or board until that side is done.
- One **overview** per side: straight down, whole board and all cards in frame.
- **Close-ups**: straight down, in a grid, each overlapping the last by about half.
- Even, indirect light. Use the main camera (not ultra-wide) and lock focus and exposure.
- Measure one distance on the board, such as between two mounting holes, and note it.
- Transfer the original files (AirDrop or cable). Chat uploads are shrunk.

Originals go in the private repository: they carry location data.

## Processing

- `rectify.py` flattens an overview into a to-scale, top-down image.
- `merge.py` combines two shots of one side so the spare card disappears.
- `overlay.py` lays the mirrored back over the front.

If a board sits raised or uneven, put one spare card flat on it: that gives its height. Shoot twice with the card in
different places, so nothing stays hidden.

Matching close-ups to the overview is not written yet. Parts that stand above the board shift with the viewing angle,
so only the board surface can line up exactly.

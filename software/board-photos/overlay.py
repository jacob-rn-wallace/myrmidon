#!/usr/bin/env python3
"""Lay the mirrored back of a board over its front, using holes that go right through.

  overlay.py front.png back.png holes.json out.jpg
holes.json: {"front": [[x, y], ...], "back": [[x, y], ...]}, the same holes in the same order, in image pixels
(at least four, spread widely). Inputs are images flattened by rectify.py.
"""
import json
import sys

import cv2
import numpy as np


def main():
    front_path, back_path, holes_path, out = sys.argv[1:5]
    front, back = cv2.imread(front_path), cv2.imread(back_path)
    with open(holes_path) as f:
        holes = json.load(f)
    fp, bp = np.float32(holes['front']), np.float32(holes['back'])
    bp[:, 0] = back.shape[1] - 1 - bp[:, 0]
    h = cv2.findHomography(bp, fp)[0]
    error = np.linalg.norm(cv2.perspectiveTransform(bp[None], h)[0] - fp, axis=1)
    under = cv2.warpPerspective(back[:, ::-1], h, front.shape[1::-1])
    cv2.imwrite(out, cv2.addWeighted(front, 0.5, under, 0.5, 0))
    print(f'{out}: hole error rms {np.sqrt(np.mean(error ** 2)):.1f} px, max {error.max():.1f} px')


if __name__ == '__main__':
    main()

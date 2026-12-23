#!/usr/bin/env python3
"""Turn an overview photo of a board with table markers around it into a flat, to-scale, top-down image.

The markers only have to lie flat and stay still; their positions are solved from the photo.
  rectify.py photo.jpg out.png --crop X0 Y0 X1 Y1 [--on-board ID] [--height-scale 1.02] [--px-per-mm 12]
--crop is the board's bounding box in photo pixels. --on-board names a marker resting on the board: it is left
out of the table fit and used to correct for the board's height. Without one, pass --height-scale.
"""
import argparse

import cv2
import numpy as np
from scipy.optimize import least_squares

MARKER_MM = 30
SQUARE = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]], float) * MARKER_MM / 2


def detect(img):
    params = cv2.aruco.DetectorParameters()
    params.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
    detector = cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50), params)
    corners, ids, _ = detector.detectMarkers(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
    return {} if ids is None else {int(i): c[0] for i, c in zip(ids.ravel(), corners)}


def project(h, points):
    q = np.c_[points, np.ones(len(points))] @ h.T
    return q[:, :2] / q[:, 2:]


def placed(x, y, angle):
    c, s = np.cos(angle), np.sin(angle)
    return SQUARE @ np.array([[c, s], [-s, c]]) + [x, y]


def table_fit(markers):
    """Homography photo -> table millimetres, and the RMS error in photo pixels."""
    ids = sorted(markers)
    h0 = cv2.getPerspectiveTransform(markers[ids[0]].astype(np.float32), SQUARE.astype(np.float32))
    poses = []
    for i in ids:
        q = project(h0, markers[i])
        side = q[1] - q[0]
        poses.append([*q.mean(0), np.arctan2(side[1], side[0])])
    g0 = np.linalg.inv(h0)
    start = np.r_[(g0 / g0[2, 2]).ravel()[:8], np.ravel(poses[1:])]

    def residuals(z):                          # first marker stays put: it fixes the table's origin
        g = np.r_[z[:8], 1].reshape(3, 3)
        all_poses = [poses[0], *z[8:].reshape(-1, 3)]
        return np.concatenate([(project(g, placed(*p)) - markers[i]).ravel() for i, p in zip(ids, all_poses)])

    z = least_squares(residuals, start, loss='soft_l1', x_scale='jac').x
    return np.linalg.inv(np.r_[z[:8], 1].reshape(3, 3)), float(np.sqrt(np.mean(residuals(z) ** 2)))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('photo')
    ap.add_argument('out')
    ap.add_argument('--crop', type=float, nargs=4, required=True)
    ap.add_argument('--on-board', type=int)
    ap.add_argument('--height-scale', type=float, default=1.0)
    ap.add_argument('--px-per-mm', type=float, default=12)
    ap.add_argument('--margin-mm', type=float, default=5)
    a = ap.parse_args()

    img = cv2.imread(a.photo)
    markers = detect(img)
    on_board = markers.pop(a.on_board) if a.on_board is not None else None
    assert len(markers) >= 4, f'only {len(markers)} table markers found'
    h, rms = table_fit(markers)

    scale = a.height_scale
    if on_board is not None:
        q = project(h, on_board)
        scale = float(np.linalg.norm(q - np.roll(q, -1, 0), axis=1).mean() / MARKER_MM)

    # turn the result so that "up" matches the photo
    x0, y0, x1, y1 = a.crop
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    left, right = project(h, np.array([[cx - 500, cy], [cx + 500, cy]]))
    angle = -np.arctan2(*(right - left)[::-1])
    turn = np.array([[np.cos(angle), -np.sin(angle), 0], [np.sin(angle), np.cos(angle), 0], [0, 0, 1]])
    k = a.px_per_mm / scale
    to_out = np.diag([k, k, 1]) @ turn @ h
    box = project(to_out, np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]))
    margin = a.margin_mm * a.px_per_mm
    lo, hi = box.min(0) - margin, box.max(0) + margin
    shift = np.array([[1, 0, -lo[0]], [0, 1, -lo[1]], [0, 0, 1]])
    size = tuple(int(v) for v in np.ceil(hi - lo))
    cv2.imwrite(a.out, cv2.warpPerspective(img, shift @ to_out, size, flags=cv2.INTER_CUBIC))
    print(f'{a.out}: {len(markers)} table markers, fit {rms:.2f} px, height scale {scale:.4f}, '
          f'{size[0]}x{size[1]} at {a.px_per_mm:g} px/mm')


if __name__ == '__main__':
    main()

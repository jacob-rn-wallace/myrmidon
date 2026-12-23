#!/usr/bin/env python3
"""Combine two flattened shots of one board side, each with the spare card in a different place.

  merge.py first.png second.png out.png --card ID
The second is aligned to the first by features on the board, and fills in only where the card lay on the first.
"""
import argparse

import cv2
import numpy as np


def features(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    board = ((hsv[..., 2] < 150) | (hsv[..., 1] > 90)).astype(np.uint8) * 255      # skip white table and card
    return cv2.SIFT_create(20000).detectAndCompute(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY),
                                                   cv2.erode(board, np.ones((9, 9))))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('first')
    ap.add_argument('second')
    ap.add_argument('out')
    ap.add_argument('--card', type=int, required=True)
    a = ap.parse_args()
    one, two = cv2.imread(a.first), cv2.imread(a.second)
    (k1, d1), (k2, d2) = features(one), features(two)
    matches = cv2.BFMatcher().knnMatch(d2, d1, k=8)
    p1, p2 = np.float32([k.pt for k in k1]), np.float32([k.pt for k in k2])
    sure = [p1[m[0].trainIdx] - p2[m[0].queryIdx] for m in matches if m[0].distance < 0.6 * m[1].distance]
    rough = np.median(sure, axis=0)                  # repeated patterns: only accept matches near this shift
    pairs = []
    for m in matches:
        near = [c for c in m if np.linalg.norm(p1[c.trainIdx] - p2[c.queryIdx] - rough) < 80]
        if near and (len(near) == 1 or near[0].distance < 0.9 * near[1].distance):
            pairs.append((near[0].queryIdx, near[0].trainIdx))
    src, dst = p2[[p[0] for p in pairs]], p1[[p[1] for p in pairs]]
    h, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 3)
    keep = inliers.ravel() > 0
    error = np.linalg.norm(cv2.perspectiveTransform(src[None], h)[0] - dst, axis=1)[keep]

    detector = cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50))
    corners, ids, _ = detector.detectMarkers(cv2.cvtColor(one, cv2.COLOR_BGR2GRAY))
    card = next(c[0] for c, i in zip(corners, ids.ravel()) if i == a.card)
    card = card.mean(0) + (card - card.mean(0)) * 1.85                  # from the black square to the whole card
    mask = np.zeros(one.shape[:2], np.float32)
    cv2.fillConvexPoly(mask, card.astype(np.int32), 1)
    mask = cv2.GaussianBlur(mask, (0, 0), 6)[..., None]
    warped = cv2.warpPerspective(two, h, one.shape[1::-1])
    cv2.imwrite(a.out, (one * (1 - mask) + warped * mask).astype(np.uint8))
    print(f'{a.out}: {keep.sum()} matches, median error {np.median(error):.2f} px')


if __name__ == '__main__':
    main()

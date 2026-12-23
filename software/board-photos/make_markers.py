#!/usr/bin/env python3
"""Make a printable Letter page of ArUco markers to lay around a board being photographed.

Usage: make_markers.py [out.pdf]   (needs opencv-python and Pillow)
"""
import sys
import zlib

import cv2
import numpy as np
from PIL import Image, ImageDraw

DPI = 300
MARKER_MM, CARD_MM, COLS, ROWS = 30, 45, 4, 5
DICTIONARY = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)


def px(mm):
    return round(mm / 25.4 * DPI)


def page():
    img = Image.new('L', (px(215.9), px(279.4)), 255)
    draw = ImageDraw.Draw(img)
    left, top = (215.9 - COLS * CARD_MM) / 2, 14
    for i in range(COLS * ROWS):
        x, y = left + i % COLS * CARD_MM, top + i // COLS * CARD_MM
        draw.rectangle([px(x), px(y), px(x + CARD_MM), px(y + CARD_MM)], outline=170)   # cut line
        marker = cv2.aruco.generateImageMarker(DICTIONARY, i, px(MARKER_MM))
        img.paste(Image.fromarray(marker), (px(x + 7.5), px(y + 6)))
        draw.text((px(x + 8), px(y + CARD_MM - 6)), f'{i}', fill=0, font_size=px(4))
    y = top + ROWS * CARD_MM + 12                                                       # print-scale check
    draw.line([px(left), px(y), px(left + 100), px(y)], fill=0, width=px(0.5))
    for mm in (0, 100):
        draw.line([px(left + mm), px(y - 3), px(left + mm), px(y + 3)], fill=0, width=px(0.5))
    draw.text((px(left + 105), px(y - 2.5)), 'this line must measure 100 mm', fill=0, font_size=px(4))
    return img


def write_pdf(img, path):
    """One Letter page holding the image losslessly (612 x 792 pt is exactly 215.9 x 279.4 mm)."""
    data = zlib.compress(img.tobytes())
    draw = b'q 612 0 0 792 0 0 cm /I Do Q'
    objects = [
        b'<< /Type /Catalog /Pages 2 0 R >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R '
        b'/Resources << /XObject << /I 5 0 R >> >> >>',
        b'<< /Length %d >>\nstream\n%s\nendstream' % (len(draw), draw),
        b'<< /Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace /DeviceGray /BitsPerComponent 8 '
        b'/Filter /FlateDecode /Length %d >>\nstream\n%s\nendstream' % (*img.size, len(data), data),
    ]
    out, offsets = bytearray(b'%PDF-1.4\n'), []
    for n, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += b'%d 0 obj\n%s\nendobj\n' % (n, body)
    xref = len(out)
    out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objects) + 1)
    out += b''.join(b'%010d 00000 n \n' % o for o in offsets)
    out += b'trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (len(objects) + 1, xref)
    with open(path, 'wb') as f:
        f.write(out)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else 'markers.pdf'
    img = page()
    found = cv2.aruco.ArucoDetector(DICTIONARY).detectMarkers(np.array(img.getdata(), np.uint8).reshape(img.size[::-1]))[1]
    ids = sorted(found.ravel().tolist()) if found is not None else []
    assert ids == list(range(COLS * ROWS)), f'markers not all detected: {ids}'
    write_pdf(img, out)
    print(f'wrote {out}: {len(ids)} markers, all detected')


if __name__ == '__main__':
    main()

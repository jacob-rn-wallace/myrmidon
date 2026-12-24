#!/usr/bin/env python3
"""Printable column-number strips to hold above and below a connector. Standard library only.

    python3 labels.py out.pdf                              21 and 12 columns, in three common pin spacings
    python3 labels.py out.pdf --pitch 2.54 --cols 21 12    one known spacing, in mm
"""
import argparse

MM = 72 / 25.4
PAGE_W, PAGE_H = 612, 792       # US Letter; the content also fits A4


def text(x, y, size, s, bold=False):
    s = s.replace('\\', r'\\').replace('(', r'\(').replace(')', r'\)')
    return f'BT /{"B" if bold else "R"} {size:.2f} Tf {x:.2f} {y:.2f} Td ({s}) Tj ET'


def number(x, y, size, n):      # centred: every digit in Helvetica Bold is 0.556 of the size wide
    return text(x - len(str(n)) * 0.556 * size / 2, y, size, str(n), True)


def line(x1, y1, x2, y2, w):
    return f'{w} w {x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S'


def strip(x, y, cols, pitch, above):
    """One strip with its lower left corner at x, y. Lines meet the pins at the bottom edge (above) or the top edge."""
    p, h, end = pitch * MM, 10 * MM, 3 * MM
    w, size = (cols - 1) * p + 2 * end, min(9, 1.45 * p)
    out = []
    for n in range(5, cols + 1, 5):                             # shade every fifth column, to find your place
        out.append(f'0.85 g {x + end + (n - 1.5) * p:.2f} {y:.2f} {p:.2f} {h:.2f} re f 0 g')
    for n in range(1, cols + 1):
        cx, far = x + end + (n - 1) * p, n % 2 == 0             # even numbers sit further out, so all can be larger
        length = (5.5 if far else 1.8) * MM
        edge, tip = (y, y + length) if above else (y + h, y + h - length)
        out.append(line(cx, edge, cx, tip, 0.4))
        out.append(number(cx, tip + 1.2 if above else tip - 1.2 - 0.72 * size, size, n))
    out.append(f'0.3 w {x:.2f} {y:.2f} {w:.2f} {h:.2f} re S')
    return out, w


def page(pitches, columns):
    left, y = 45, PAGE_H - 60
    out = [text(left, y, 15, 'Pin column labels', True),
           text(left, y - 16, 9.5, 'Print at 100% / "Actual size", not "Fit to page". Check: this line must measure exactly 100 mm.')]
    y -= 32
    out += [line(left, y, left + 100 * MM, y, 0.8)]
    out += [line(left + i * 10 * MM, y - 4, left + i * 10 * MM, y + 4, 0.8) for i in range(11)]
    y -= 24
    for i, s in enumerate(('Hold each set against the connector. Use the one whose first AND last lines both meet a pin.',
                           'Hold the panel the same way as when you mapped it, with column 1 on the left.',
                           'Even numbers sit further out than odd ones. Every fifth column is shaded.')):
        out.append(text(left, y - 13 * i, 9.5, s))
    y -= 52
    for pitch in pitches:
        out.append(text(left, y, 11, f'{pitch:.2f} mm between pins', True))
        out.append(text(left + 150, y, 9, ',  '.join(f'{c} columns: {(c - 1) * pitch:.1f} mm from first pin to last' for c in columns)))
        for above in (True, False):
            y -= 10 * MM + 9
            x = left
            for c in columns:
                s, w = strip(x, y, c, pitch, above)
                out += s
                x += w + 22
            out.append(text(x - 12, y + 10, 8.5, 'goes ABOVE the pins' if above else 'goes BELOW the pins'))
            if x > PAGE_W - 95:
                raise SystemExit('too wide for the page; ask for fewer columns')
        y -= 34
        if y < 20:
            raise SystemExit('too many spacings for one page')
    return '\n'.join(out).encode()


def pdf(content):
    font = '<< /Type /Font /Subtype /Type1 /BaseFont /%s >>'
    objects = [b'<< /Type /Catalog /Pages 2 0 R /ViewerPreferences << /PrintScaling /None >> >>',
               b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
               f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] /Contents 4 0 R '
               '/Resources << /Font << /R 5 0 R /B 6 0 R >> >> >>'.encode(),
               b'<< /Length %d >>\nstream\n%s\nendstream' % (len(content), content),
               (font % 'Helvetica').encode(), (font % 'Helvetica-Bold').encode()]
    out, at = b'%PDF-1.4\n', []
    for i, o in enumerate(objects, 1):
        at.append(len(out))
        out += b'%d 0 obj\n%s\nendobj\n' % (i, o)
    table = b''.join(b'%010d 00000 n \n' % a for a in at)
    return out + b'xref\n0 %d\n0000000000 65535 f \n%strailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (
        len(at) + 1, table, len(at) + 1, len(out))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--pitch', type=float, nargs='+', default=[2.54, 2.0, 1.27], help='mm between pins')
    ap.add_argument('--cols', type=int, nargs='+', default=[21, 12])
    a = ap.parse_args()
    data = pdf(page(a.pitch, a.cols))
    with open(a.out, 'wb') as f:
        f.write(data)
    print('wrote', a.out)

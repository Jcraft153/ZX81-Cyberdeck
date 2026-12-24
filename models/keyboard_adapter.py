"""Issue 8. Substitute a fit gauge for Option D's entire Matrix group, in mm."""
import csv
import sys
from pathlib import Path

import cadquery as cq

import build as b
import layouts as lay
import option_d as deck

OUT = Path(__file__).parent / 'keyboard-adapter'
# Unmeasured plan dimensions. Do not use these for footprints.
BOARD = (109, 53, 10.35, 49, 10.5, 1.57)
SOCKET_H = 4.83
PITCH = 2.54
# Number of contacts, tail centre X, paper width, assumed housing width
TAILS = [(8, 122.5, 21, 25), (5, 146, 14, 18)]
MOUTH = 63.5
HEADER_Y = 34.04
HEADER_Z = 14.9


def paths():
    # Rev3d J2 and JP1 are rotated on the board. Option D rotates the
    # Leonardo another 180 degrees. Preserve the break between the headers.
    origin_x, origin_y, _, yaw = lay.CONFIG['D-saddle'][4]
    assert yaw == 180 and abs(origin_y - 50.8 - HEADER_Y) < 1e-6
    for n, centre, _, _ in TAILS:
        header, start, x0 = ('J2', 0, 54.61 + 8.89) if n == 8 else ('JP1', 8, 30.226 + 11.43)
        for i in range(n):
            yield (f'T{n}.{i+1}', f'{header}.{i+1}', f'D{start+i}',
                   round(centre + (i-(n-1)/2)*PITCH, 3), round(origin_x-x0+i*PITCH, 3))


def gauge(rows):
    p = []
    x, y, z, w, depth, thickness = BOARD
    assert y + depth == MOUTH
    b.add(p, 'K1 PCB blank', b.box(*BOARD), deck.TEAL)
    for n, centre, width, housing in TAILS:
        b.add(p, f'S{n} socket allowance',
              b.box(centre-housing/2, MOUTH-10, z+thickness, housing, 10, SOCKET_H), deck.IVORY)
        # Allow for nominal post projection plus solder, location unverified.
        b.add(p, f'S{n} underside allowance',
              b.box(centre-width/2, 55.5, z-1.2, width, 2, 1.2), deck.BRASS)
        tail = deck.lead(f'T{n}', [(centre, 68.1, 20.25), (centre, 68.1, 14, 3.8),
                                  (centre, MOUTH, 14)], .2, (1, 0, 0), width)
        b.add(p, f'T{n} local tail', tail, 'e7dabc')
    for i, sx in enumerate((134, 154), 1):
        b.add(p, f'P{i} removable support allowance', b.box(sx, 54, 2, 3.5, 8, z-2), deck.GRAPHITE)

    left, right = rows[0][-1]-1, rows[-1][-1]+1
    b.add(p, 'H1 header cap allowance',
          b.box(left, HEADER_Y-1, HEADER_Z, right-left, 2, .4), deck.BLACK)
    for tail, pad, pin, _, px in rows:
        b.add(p, f'H1 {tail} to {pad} {pin}',
              b.box(px-.3, HEADER_Y-.3, HEADER_Z-3.2, .6, .6, 3.2), deck.BRASS)
    # The loft is a keep-out only. Stock rectangular FFC cannot shear like this.
    sections = []
    for ax, ay, az, span in [(left, HEADER_Y+1, HEADER_Z+.24, right-left),
                             (x+1, y, z+thickness/2, 16)]:
        plane = cq.Workplane('XZ', origin=(ax+span/2, ay, az))
        sections.append(plane.rect(span, .28).val())
    b.add(p, 'F1 flex corridor', cq.Solid.makeLoft(sections, True), deck.COPPER)
    return p


def check(rows, parts):
    assert [r[2] for r in rows] == [f'D{i}' for i in range(13)]
    assert len(set(r[0] for r in rows)) == len(set(r[1] for r in rows)) == 13
    assert [r[-1] for r in rows] == [62.08, 64.62, 67.16, 69.7, 72.24, 74.78,
                                      77.32, 79.86, 83.924, 86.464, 89.004, 91.544, 94.084]
    hits = deck.audit(parts)
    assert not hits, hits
    lid = lay.solid(parts['Lid'])
    for name, shape, _ in parts['Matrix']:
        if 'socket' in name or 'cap' in name or 'corridor' in name:
            other, target = 'lid', lid
        elif 'underside' in name:
            other, target = 'Leonardo', lay.solid(parts['Leonardo'])
        elif name.startswith(('K1', 'P')):
            other, target = 'USB', lay.solid(parts['USB'])
        else:
            continue
        gap = shape.distance(target)
        print(name, 'to', other, round(gap, 3))
        assert gap > 0, (name, other)
    print('Local paths', {key: round(deck.lengths[key], 2) for key in ('T8', 'T5')})


if __name__ == '__main__':
    rows = list(paths())
    if '--option-e' in sys.argv:
        import option_e
        parts = option_e.project(return_x=160)
        print('Trial E USB length', deck.lengths['USB'])
    else:
        parts = deck.project()
    for key in ('8 way', '5 way'):
        deck.lengths.pop(key, None)
    parts['Matrix'] = gauge(rows)
    check(rows, parts)
    if '--check' not in sys.argv:
        OUT.mkdir(exist_ok=True)
        with (OUT / 'pin-map.csv').open('w', newline='', encoding='utf8') as fp:
            writer = csv.writer(fp, lineterminator='\n')
            writer.writerow(['trial_contact', 'rev3d_pad', 'gpio', 'tail_x_mm', 'header_x_mm'])
            writer.writerows(rows)
        lay.OUT = OUT
        lay.write_layout('KB-fit', {'Matrix': parts['Matrix']})

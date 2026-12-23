"""Option D-v2. Side ports and a flush rear insert. Millimetres, +Y rear."""
from pathlib import Path
import json
import sys

import cadquery as cq
import build as b
import layouts as lay
import option_d as d
from build import box, add, cyl, along_x

OUT = Path(__file__).parent / 'option-d-v2'
OUT.mkdir(exist_ok=True)
DX = 25
POWER_X = 146
HDMI_X = 129.5
# Centres in YZ, shell width, height, depth, window width and height, colour.
SIDE = {
    'USB1': (82, 16.3, 14, 6.6, 15, 15, 12, '16bbcf'),
    'USB2': (110, 16.3, 14, 6.6, 15, 15, 12, '7590ef'),
    'LAN': (130, 14, 16, 14, 21, 17, 15, '50b878'),
}


def side_cuts(parts):
    # Subtract the same tool from both case halves. Leave the middle jack intact.
    tool = b.group([box(-1, y-cw/2, z-ch/2, 7, cw, ch).edges('|X').fillet(.8)
                    for y, z, _, _, _, cw, ch, _ in SIDE.values()])
    for k in ('Base', 'Lid'):
        name, shell, colour = parts[k][0]
        cut = shell.cut(tool).clean()
        assert cut.Volume() < shell.Volume() and len(cut.Solids()) == 1
        parts[k] = [(name+' with side windows', cut, colour)]


def side_ports(parts):
    # Three independent sockets in a bonded internal carrier, flush at X=0.
    carrier = box(9.5, 73, 2.4, 10, 67, 2.2, .9)
    mount = []
    for key, (y, z, w, h, depth, cw, ch, colour) in SIDE.items():
        shell = box(0, y-w/2, z-h/2, depth, w, h).edges('|X').fillet(.45)
        if key == 'LAN':
            slot = box(-1, y-6.1, z-5, 15, 12.2, 8.3).union(box(-1, y-3, z+3, 15, 6, 2.5))
            add(parts[key], 'RJ45 rear insulator',
                slot.intersect(box(13.5, y-7, z-6, .5, 14, 12)), d.BLACK)
            add(parts[key], 'RJ45 contact allowance', b.group([
                box(5, y-3.75+i, z-5, 8.5, .5, .65) for i in range(8)]), b.GOLD)
        else:
            slot = box(-1, y-6.1, z-2.7, 13, 12.2, 5.4)
            add(parts[key], key+' tongue', box(1, y-5.5, z+.05, 11, 11, 1.45), colour)
            # Infill above and below the new sockets, within the original recess.
            for bottom in (z-5.85, z+3.5):
                lip = box(3.2, y-7.25, bottom, 7, 14.5, 2.3).edges('|X').fillet(.55)
                shoulder = box(5.4, y-8.1, bottom, 9.6, 16.2, 2.3)
                carrier = carrier.union(lip.union(shoulder))
        add(parts[key], key+' flush socket', shell.cut(slot), b.METAL)
        # Bond to a flat shelf. Ribs at either side leave the lead exit clear.
        span = min(depth, 19.5)-9.5
        seat = box(9.5, y-w/2-1.5, 4, span, w+3, z-4+h/2+1.65)
        seat = seat.cut(box(9, y-w/2-.2, z-h/2-.25, span+1, w+.4, h+2.5))
        carrier = carrier.union(seat)
        add(mount, key+' bond pad', box(10.8, y-w/2+.5, z-h/2-.25, span-1.5, w-1, .25), d.TEAL)
    # Tie both USB surrounds together behind the thin webs. Leave the old
    # centre aperture uncut, with a recessed blank and 0.2 mm wall clearance.
    carrier = carrier.union(box(5.2, 89.3, 10.4, 2.2, 13.4, 11.8))
    assert len(carrier.solids().vals()) == 1
    add(mount, 'Floor pad', box(10, 74, 2, 9, 65, .4, .6), d.BLACK)
    add(mount, 'Side carrier', carrier.clean(), d.GRAPHITE)
    parts['Carrier'] = mount


def insert():
    """The original D bridge keeps its grip and screw positions."""
    parts = []
    q = box(94.4, 171.5, 4, 62.2, 3.5, 16.1, .4)
    q = q.cut(box(95.35, 170, 14.6, 17.3, 7, 2.4).edges('|Y').fillet(.55))
    q = q.union(d.jaw(True).translate((d.FLEX_X, 175, 15.8)))
    q = q.cut(cq.Workplane('XZ', origin=(POWER_X, 176, 8.45)).circle(2.25).extrude(6))
    # Rebate captures the HDMI socket flange when both halves close.
    q = q.cut(box(HDMI_X-8.25, 170, 6.5, 16.5, 6, 7.5).edges('|Y').fillet(.4))
    q = q.cut(box(HDMI_X-9.45, 172.4, 6.5, 18.9, 1.55, 7.5))
    for x in (117.7, 152):
        q = q.cut(cyl(x, 173.25, 3, .85, 13)).cut(cyl(x, 173.25, 3, 1.46, 2.3))
        add(parts, f'Insert screw {x}', d.screw(x, 173.25, 5.3, .77, 10, 1.4, 1.15, True), d.STEEL)
    for x in (94, 156.6):
        add(parts, f'Edge pad {x}', box(x, 173.18, 11.5, .4, .92, 4.8), d.BLACK)
    for name, lo, hi in [('base', 3, 8.45), ('jaw', 8.45, 21)]:
        add(parts, 'Insert '+name, q.intersect(box(89, 170, lo, 70, 22, hi-lo)), d.GRAPHITE)
    return parts


def rear_io():
    hdmi, power = [], []
    x = HDMI_X
    shell = box(x-8, 161, 6.75, 16, 14, 7).edges('|Y').fillet(.45)
    shell = shell.union(box(x-9.2, 172.6, 6.75, 18.4, 1.15, 7))
    slot = (cq.Workplane('XZ', origin=(x, 176, 10.25))
            .polyline([(-6.8, 2.45), (6.8, 2.45), (6.8, -.9), (5.25, -2.45),
                       (-5.25, -2.45), (-6.8, -.9)]).close().extrude(12))
    add(hdmi, 'HDMI rear socket', shell.cut(slot), b.METAL)
    add(hdmi, 'HDMI tongue', box(x-5.1, 164, 9.85, 10.2, 10, .8), d.BLACK)
    add(hdmi, 'HDMI Pi plug', box(103, 143.5, 6.25, 18, 8, 8).edges('|Y').fillet(.8), d.BLACK)
    # A custom dog-leg board envelope, below the blind post at (128,153).
    adapter = (cq.Workplane(origin=(0, 0, 7.2))
               .polyline([(104, 151.5), (120, 151.5), (137, 156), (137, 161),
                          (122, 161), (104, 157)]).close().extrude(1.2))
    add(hdmi, 'HDMI offset PCB allowance', adapter, 'b680df')
    add(power, 'Side exit micro B', box(128.4, 143.25, 6.45, 10, 10, 4).edges('|Y').fillet(.9), d.BLACK)
    add(power, 'External feed stub', d.lead('Power', [(138.4, 149.5, 8.45),
        (POWER_X, 149.5, 8.45, 7), (POWER_X, 195, 8.45)], 1.85), d.RED)
    return hdmi, power


def harness():
    # Two outer sockets feed the side ports. Use the next stack for the Leonardo.
    original, _ = d.round_cables()
    usb = []
    for name, s, c in original:
        if name == 'Data cable':
            add(usb, name, d.lead('USB', [(41, 113, 11.15), (32.5, 113, 11.15, 8),
                (32.5, 95, 5.8, 9), (32.5, 25.5, 7.85, 9), (152, 25.5, 7.85, 9),
                (152, 46.74, 7.85, 8.5), (141, 46.74, 7.85)], 1.35), d.BLUE)
        else:
            if name.startswith(('A ', 'Boot ridges 16')):
                s = s.translate((DX, 18, 0))
            usb.append((name, s, c))
    d.lengths.pop('Power stub')
    result = {'USB': usb, **{k: [] for k in SIDE}}
    for key, z in [('USB1', 11.15), ('USB2', 18.85)]:
        add(result[key], key+' Pi plug', box(44, 87.65, z-3.5, 13, 14.7, 7).edges('|X').fillet(1), d.BLACK)
        add(result[key], key+' boot', along_x(41, 95, z, 2.4, 3), SIDE[key][-1])
    add(result['LAN'], 'RJ45 plug', box(40, 125.65, 8.1, 16, 12.2, 10).edges('|X').fillet(1)
        .union(box(56, 126.6, 8.8, 1, 10.3, 8.6)), d.BLACK)
    add(result['LAN'], 'Latch', box(44, 129.25, 18.1, 13, 5, 1.6), d.STEEL)
    paths = {
        'USB1': [(41, 95, 11.15), (35, 95, 11.15, 8), (21, 82, 16.3, 8), (15, 82, 16.3)],
        'USB2': [(41, 95, 18.85), (20.4, 95, 18.85, 8), (20.4, 110, 16.3, 5), (15, 110, 16.3)],
        'LAN': [(40, 131.75, 13.1), (36, 131.75, 13.1, 12), (25, 130, 14, 12), (21, 130, 14)],
    }
    for k, points in paths.items():
        add(result[k], k+' jacket', d.lead(k, points, 1.8 if k == 'LAN' else 1.35), SIDE[k][-1])
    result['HDMI'], result['Power'] = rear_io()
    return result


def project():
    d.lengths.clear()
    parts, _ = lay.assemble('D-saddle', lay.parts())
    parts['Pi'] = b.shift(parts['Pi'], (DX, 0, 0))
    parts['Mounts'] = [(n, s.translate((DX, 0, 0)) if n.startswith('Pi ') else s, c)
                       for n, s, c in d.hardware()]
    parts['Saddle'], parts['Fasteners'] = d.cradle()
    parts['Matrix'] = d.keyboard_flex()
    parts['DSI'] = d.dsi(DX)
    parts['Relief'], parts['Guard'] = d.protection()
    parts.update(harness())
    parts['Insert'] = insert()
    side_cuts(parts)
    side_ports(parts)
    return parts


def verify(parts):
    # Simultaneous 40 mm plug-body envelopes from each flush mating face.
    gauges = []
    for k, (y, z, *_) in SIDE.items():
        w, h = (17, 16) if k == 'LAN' else (16, 9.5)
        add(gauges, k+' external plug', box(-40, y-w/2, z-h/2, 40, w, h), d.BLACK)
    add(gauges, 'HDMI external plug', box(HDMI_X-10, 175, 5.25, 20, 40, 10), d.BLACK)
    hits = d.audit(dict(parts, Gauges=gauges), unchanged=set(parts))
    assert not hits, hits
    assert abs(d.lengths['DSI path']-279.21-DX) < .01
    travel, feed = d.check_guard(parts, ('Insert', 'Carrier', 'HDMI', 'USB1', 'USB2', 'LAN'))
    lid, base = (lay.solid(parts[key]) for key in ('Lid', 'Base'))
    pcb = parts['Pi'][0][1]
    plug = parts['Power'][0][1]
    gaps = {
        'Guard travel to fixed parts': travel,
        'Guard travel to power': feed,
        'HDMI plug to guard': gauges[-1][1].distance(lay.solid(parts['Guard'])),
        'Ethernet plug to tray clamp': gauges[2][1].distance(lay.solid(parts['Fasteners']+parts['Saddle'])),
        'Upper USB jacket to lid': parts['USB2'][2][1].distance(lid),
        'Lower USB jacket to Leonardo USB': parts['USB1'][2][1].distance(lay.solid(parts['USB'])),
        'Power plug to lid': plug.distance(lid),
        'Power plug to base': plug.distance(base),
        'HDMI adapter to lid': parts['HDMI'][-1][1].distance(lid),
        'DSI to heatsinks': lay.solid(parts['DSI']).distance(lay.solid(
            [p for p in parts['Pi'] if 'heatsink' in p[0]])),
        'DSI to base': lay.solid(parts['DSI']).distance(base),
        'PCB to Leonardo': pcb.distance(lay.solid(parts['Leonardo'])),
    }
    for k in SIDE:
        socket = next(s for n, s, _ in parts[k] if 'flush socket' in n)
        assert abs(socket.BoundingBox().xmin) < .001
        gaps[k+' socket to shell'] = min(socket.distance(base), socket.distance(lid))
    for dx in (24, 25, 26):
        delta = (dx-DX, 0, 0)
        gaps[f'PCB to base at +{dx}'] = pcb.translate(delta).distance(base)
        gaps[f'USB1 boot to lid at +{dx}'] = parts['USB1'][1][1].translate(delta).distance(lid)
    print('Gaps', gaps)
    assert min(gaps.values()) > 0
    return {name: {k: round(v, 3) for k, v in values.items()}
            for name, values in [('paths_mm', d.lengths), ('gaps_mm', gaps)]}


def export(parts, report):
    pieces = {'bridge-print-twice': d.jaw(False).val(), 'tray': parts['Saddle'][0][1]}
    pieces['side-carrier'] = parts['Carrier'][-1][1]
    for layer in ('Insert', 'Guard'):
        for n, s, _ in parts[layer]:
            if n in ('Insert base', 'Insert jaw') or layer == 'Guard':
                pieces[n.lower().replace(' ', '-')] = s
    assert len(pieces) == 7
    d.write_stls(OUT/'D-v2-mockup.zip', pieces)
    lay.OUT = OUT
    lay.write_layout('D-v2', parts)
    (OUT/'fit.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf8')


if __name__ == '__main__':
    parts = project()
    hits = d.audit(parts, unchanged={'Base', 'Lid', 'Keys', 'Leonardo', 'Display', 'Trim'})
    assert not hits, hits
    report = verify(parts)
    if '--check' not in sys.argv:
        export(parts, report)

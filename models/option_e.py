"""Option E. Elastic-mounted Pi/display module. Tray coordinates in mm before tilt."""
import json
import math
from pathlib import Path
import sys

import cadquery as cq
import layouts as lay
import option_d as d
from build import add, box, cyl, group, tube, along_x
from option_d import screw, lead
import e_mount as mount
from e_mount import place as screenpos

OUT = Path(__file__).parent / 'option-e'
OUT.mkdir(exist_ok=True)
RISE = 14
RADIUS = 8
RETURN_Z = -17.3


def on_tray(items):
    return [(n, screenpos(s), colour) for n, s, colour in items]


def module(pi, lcd):
    # The screen and Pi share the four inner bosses. Both sockets open down.
    screen = lay.placed(lcd, (23, 1.2, RISE))
    board = lay.placed(pi, (56.9, 67.2, RISE-13), rx=180)
    flex = []
    path = [(37.4, 39.2, RISE-14.68), (37.4, 39.2, RETURN_Z, RADIUS),
            (60.4, 39.2, RETURN_Z, RADIUS), (60.4, 39.2, RISE-20.1)]
    add(flex, 'Internal return', lead('DSI path', path, .24, (0, 1, 0)), d.AMBER)
    expected = 23 + (math.pi-4)*RADIUS + 2*(RISE-RETURN_Z)-14.68-20.1
    assert abs(d.lengths['DSI path']-expected) < 1e-6
    assert RISE-20.1-RETURN_Z-RADIUS >= 3
    d.lengths['Remaining from 50 mm'] = 50-expected
    d.lengths['DSI centreline radius'] = RADIUS
    return on_tray(screen), on_tray(board), on_tray(flex)


# Socket centres in tray coordinates, including the inverted Pi placement.
HDMI_X, HDMI_Z = 56.9 + 32, RISE - 13 - 4.85
AV_X, AV_Z = 56.9 + 53.5, RISE - 13 - 4.6


def av_barrel(radius):
    return cq.Workplane('XZ', origin=(AV_X, 109.7, AV_Z)).circle(radius).extrude(40)


def plug_gauges():
    # Straight plug bodies from the socket faces through the rear wall.
    gauges = []
    add(gauges, 'HDMI 20 x 10', screenpos(box(HDMI_X-10,68.7,HDMI_Z-5,20,40,10)), d.BLACK)
    add(gauges, 'AV diameter 12', screenpos(av_barrel(6)), d.BLACK)
    return gauges


def housing():
    tray = box(17,-5,-26,133,87,26+RISE,4).cut(box(19,-3,-24,129,83,40,2))
    # Rear ports are recessed, so admit the plug overmoulds too.
    tray = tray.cut(box(HDMI_X-11.5,78,HDMI_Z-6.5,23,6,13).edges('|Y').fillet(1.5))
    tray = tray.cut(av_barrel(7))
    tray = tray.cut(box(59,78,-8,17,6,12).edges('|Y').fillet(1.5))
    tray = tray.cut(box(146,10,-18,6,57,20).edges('|X').fillet(1.5))
    tray = tray.cut(group([box(x,y,-27,3.2,16,5,1.5)
                            for x in range(70,130,7) for y in (13,47)]))
    # Soft support under the 7 mm straight section of the return.
    tray = tray.union(box(45.9,29.2,-24,6,20,RETURN_Z-.12-1+24,1))
    relief = []
    add(relief, 'Foam rest', screenpos(box(45.9,30.2,RETURN_Z-1.12,6,18,1,.75)), d.TEAL)
    bolts, spacers, inner = [], [], []
    for x in (27,140):
        for y in (5.2,73.2):
            tray = tray.cut(cyl(x,y,-27,1.45,5))
            bolts.append(screenpos(screw(x,y,-26,1.2,30,up=True)))
            spacers.append(screenpos(tube(x,y,-24,2.72,1.4,25)))
    for x in (60.4,118.4):
        for y in (14.7,63.7):
            inner.append(screenpos(screw(x,y,-.64,1.2,4,up=True)))
    fix = []
    add(fix,'Panel M2.5 x 30',group(bolts),d.STEEL)
    add(fix,'25 mm hollow spacers',group(spacers),d.BRASS)
    add(fix,'Pi M2.5 x 4',group(inner),d.STEEL)
    saddle = []
    add(saddle,'Vented tray with elastic slots',mount.mounted(tray),'3a444e')
    rim=box(17,-5,RISE,133,87,.65,4).cut(box(20.6,-2.35,RISE-1,125.8,81.9,3,2.6))
    add(saddle,'Bezel flange',screenpos(rim),'343e49')
    return saddle, fix, relief


def harness(return_x=160):
    power, usb, insert = [], [], []
    add(power,'Micro B plug',screenpos(box(62,68.45,-4.7,11,14,5.3)
                                       .edges('|Y').fillet(1.1)),d.BLACK)
    add(power,'Supply stub',screenpos(cq.Workplane('XZ',origin=(67.5,119,-2.05))
                                     .circle(1.85).extrude(36.55)),d.RED)
    # A right-exit cable with an accessible USB-A plug. The free end stays
    # attached to the Leonardo when the entire upper unit is lifted off.
    add(usb,'Micro B plug',box(127.48,41.74,5.35,10.52,10,5).edges('|X').fillet(1.1),d.BLACK)
    add(usb,'Micro B boot',along_x(138,46.74,7.85,2.15,3),d.GRAPHITE)
    add(usb,'A plug',screenpos(box(143.9,12.85,-15.95,13,14.7,7)
                               .edges('|X').fillet(1.3)),d.BLACK)
    add(usb,'A boot',screenpos(along_x(156.9,20.2,-12.45,2.52,3)),d.GRAPHITE)
    y,z = mount.point(20.2,-12.45)
    points = [(141,46.74,7.85),(return_x,46.74,7.85,8),(return_x,79,7.85,11),
              (141,110,13,12),(141,195,13,11),(141,195,z,12),
              (182,195,z,12),(182,y,z,10),(159.9,y,z)]
    add(usb,'Detachable USB tether',lead('USB',points,1.35),d.BLUE)
    body = box(94.4,171.5,4,62.2,3.5,16.1,.4)
    body = body.cut(cq.Workplane('XZ',origin=(141,176,13)).circle(1.9).extrude(6))
    halves = []
    for base,height in [(4,9),(13,7.1)]:
        half = body.intersect(box(94,170,base,64,7,height))
        for x in (102,137):
            half = half.cut(cyl(x,173.25,3,.85,13)).cut(cyl(x,173.25,3,1.46,2.3))
        halves.append(half)
    add(insert,'USB split insert',group(halves),d.GRAPHITE)
    add(insert,'Insert screws',group([screw(x,173.25,5.3,.77,10,1.4,1.15,True)
                                      for x in (102,137)]),d.STEEL)
    add(insert,'Insert pads',group([box(x,173.18,7,.4,.92,4.8)
                                    for x in (94,156.6)]),d.BLACK)
    return power, usb, insert


def project(return_x=160):
    d.lengths.clear()
    stock = lay.parts()
    base, lid, keys, pi, leo, lcd = stock
    parts = dict(Base=base,Lid=lid,Keys=keys,Leonardo=lay.placed(leo,(125.58,84.84,4.8),rz=180))
    parts['Display'],parts['Pi'],parts['DSI'] = module(pi,lcd)
    parts['Saddle'],parts['Fasteners'],parts['Relief'] = housing()
    parts['Mounts'] = [v for v in d.hardware() if not v[0].startswith('Pi ')]
    parts['Power'],parts['USB'],parts['Insert'] = harness(return_x)
    parts['Matrix'] = d.keyboard_flex()
    parts['Feet'],parts['Elastic'] = [],[]
    add(parts['Elastic'],'25 mm elastic loop',mount.loop(),'ed8537')
    for x in (16,151):
        add(parts['Feet'],f'Front {x}',mount.foot().translate((x,16,0)),'41b7b0')
        add(parts['Feet'],f'Split rear {x}',mount.rear(True).translate((x,143,0)),'41b7b0')
    return parts


if __name__ == '__main__':
    parts = project()
    hits = d.audit(dict(parts, Gauges=plug_gauges()),unchanged={'Base','Lid','Keys','Leonardo'})
    assert not hits,hits
    tether = next(s for n,s,c in parts['USB'] if n=='Detachable USB tether')
    assert tether.distance(parts['Elastic'][0][1]) > 4
    if '--check' not in sys.argv:
        lower,upper = sorted(parts['Insert'][0][1].Solids(),key=lambda s:s.Center().z)
        d.write_stls(OUT/'E-mockup.zip',{'insert-top':upper,'insert-bottom':lower,
                     'front-foot':mount.foot().val(),'rear-split':mount.rear(True).val(),
                     'tray':parts['Saddle'][0][1],'bezel':parts['Saddle'][1][1]})
        lay.OUT = OUT
        lay.write_layout('E-module',parts)
        report = {k:round(v,2) for k,v in d.lengths.items()}
        (OUT/'paths.json').write_text(json.dumps(report,indent=2),encoding='utf8')

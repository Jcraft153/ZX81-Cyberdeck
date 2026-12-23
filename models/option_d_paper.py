"""Print a full-size, unpowered routing trial from Option D's path report."""
import json
import math
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

out = Path(__file__).parent / 'option-d'
lengths = json.loads((out / 'paths.json').read_text())
length = lengths['DSI path']
ink, teal, rust = '#203340', '#097478', '#a24329'
c = Canvas(str(out / 'paper-fit.pdf'), pagesize=landscape(A4), invariant=True)
c.setTitle('ZX81 / Option D / Paper ribbon fit')
c.scale(mm, mm)


def text(x, y, label, size=10, bold=False, colour=ink):
    c.setFillColor(HexColor(colour))
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size/mm)
    c.drawString(x, y, label)


def line(x, y, u, v, colour=ink, width=.22):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(colour))
    c.line(x, y, u, v)


def profile(rear):
    # True-size side elevation from insert face to tray face. Tangency at
    # the upper corner is set by the 25 degree tray and the 11 mm radius.
    a = math.radians(25)
    y = 87 + 82*math.cos(a) + 20.4*math.sin(a)
    z = 57 + 82*math.sin(a) - 20.4*math.cos(a)
    corner = z + (rear-y)*math.tan(a)
    top = corner - 11*math.tan(math.radians(57.5))
    points = [(175, 15.8)]
    for cy, cz, r, start, end in [(rear-10, 25.8, 10, -90, 0),
                                  (rear-11, top, 11, 0, 115)]:
        for deg in range(start, end+1):
            angle = math.radians(deg)
            points.append((cy+r*math.cos(angle), cz+r*math.sin(angle)))
    return points + [(y, z)]


text(12, 191, 'ZX81   /   Paper ribbon fit', 22, True)
text(219, 192, 'OPTION D     /     UNPOWERED TRIAL', 10, True, rust)
line(12, 185, 285, 185, ink, .6)
text(12, 176, 'Print A4 landscape at 100%. Check the 100 mm bar before cutting.', 11, True)
line(179, 177, 279, 177, teal, .5)
for i in range(11):
    line(179+i*10, 175, 179+i*10, 179, teal)

external = profile(202)
span = sum(math.dist(p, q) for p, q in zip(external, external[1:]))
assert abs(span-sum(math.dist(p, q) for p, q in zip(profile(193), profile(193)[1:]))
           - lengths['Extra vs uncovered loop']) < .1
tray = length - 36 - lengths['Panel DSI mitre'] - lengths['Panel DSI exit']
insert = tray - span
x = (297-length)/2
assert x > 7
for y, name in [(151, 'A   /   Bare guide'), (128, 'B   /   Split cover')]:
    c.setStrokeColor(HexColor(ink))
    c.setLineWidth(.22)
    c.rect(x, y, length, 16)
    for i in range(0, int(length)+1, 5):
        line(x+i, y, x+i, y+(3 if i%10==0 else 1.5), teal)
        if i%20==0:
            text(x+i+1, y+1.5, str(i), 6, colour=teal)
    for pos, label in [(insert,'INSERT'), (tray,'TRAY')]:
        line(x+pos, y, x+pos, y+16, rust, .35)
        text(x+pos+2, y+9, label, 8, True, rust)
    text(x+2, y+9, 'Pi', 9, True)
    text(x+22, y+9, name, 10, True)
    text(x+119, y+9, f'{length:.1f} x 16 mm   /   FACE A', 9, True, teal)
    text(x+length-13, y+9, 'LCD', 9, True)

text(12, 115, '01    Fit both paper strips', 14, True)
text(12, 106, 'Disconnect power. Cut on the outlines. Use the printed face to track any twists.')
text(12, 100, 'Align the strip ends to the socket mouths. Keep paper out of the sockets. The red marks')
text(12, 94, 'show estimated exit faces. Make trial turns in paper only. Never crease a real flex to match.')
text(12, 84, 'Try A against an open radius guide, then B with both covers and the power lead in place.')
text(12, 78, 'Mark any slip at the grips. Release the cover and tray bridge, then simulate unplugging')
text(12, 72, 'the LCD before lifting the tray. If short, splice in paper and measure the added length.')
text(12, 59, '02    Record the fit in millimetres', 14, True)
for i, label in enumerate(['A    Bare guide, including slack', 'B    Covered, including slack',
                           'Pi insertion  /  LCD insertion', 'Movement, marks or pinch points']):
    y = 49-10*i
    text(12, y, label, 10, True)
    line(74, y-.5, 160, y-.5, '#82959b')
line(169, 18, 169, 118, '#82959b')
text(180, 115, '03    Side profile   /   1:1', 14, True)
text(180, 106, 'Lay the edge of the paper along each centreline.')
for rear, colour in [(193, '#8b969a'), (202, teal)]:
    pts = profile(rear)
    p = c.beginPath()
    for i, (u, v) in enumerate(pts):
        (p.lineTo if i else p.moveTo)(u+65, v+10)
    c.setStrokeColor(HexColor(colour))
    c.setLineWidth(.65)
    c.drawPath(p)
text(180, 85, 'Tray exit', 10, True)
line(203, 86, 233, 83.5)
text(180, 68, 'Original loop', 10, True, '#677276')
line(207, 69, 258, 69, '#8b969a')
text(180, 54, 'Trial loop', 10, True, teal)
line(207, 55, 267, 55, teal)
text(180, 45, f"+{lengths['Extra vs uncovered loop']} mm in the loop", 9, True, teal)
text(180, 25, 'Insert exit', 10, True)
line(203, 26, 239, 26)
text(12, 9, 'Paper estimates exclude insertion. Check the actual cable, contact faces and bend limits before use.', 9, True, rust)
c.showPage()
c.scale(mm, mm)
text(12, 190, 'ZX81   /   Cable length trial', 21, True)
text(12, 178, 'Print A4 at 100%. Verify this bar measures 100 mm.', 11, True)
line(12, 170, 112, 170, teal, .6)
for i in range(11):
    line(12+i*10, 168, 12+i*10, 172, teal)
text(12, 153, 'D    /    300 mm candidate', 14, True, teal)
text(12, 145, f'The covered route leaves about {300-length:.1f} mm for both insertions')
text(12, 139, 'and any further slack. Mark the actual depths from each')
text(12, 133, 'end. Compare with the face marks on page 1.')
text(12, 127, 'Keep paper out of the sockets. Test with power off.')
text(185, 80, 'Short ribbon    /    50 mm on hand', 13, True, teal)
text(185, 71, 'Mark both insertion depths. Try the remaining span')
text(185, 65, 'between the display and Pi on the inner bosses.')
text(185, 59, 'Check for a smooth return and no pull on either end.')
for cx, cy, size, angle in [(148.5,105,300,30), (210,39,50,0)]:
    c.saveState()
    c.translate(cx,cy)
    c.rotate(angle)
    c.translate(-size/2,-8)
    c.setStrokeColor(HexColor(ink))
    c.setLineWidth(.22)
    c.rect(0,0,size,16)
    for i in range(1,size):
        line(i,0,i,4 if i%10==0 else 2.5 if i%5==0 else 1,teal,.15)
        if i%10==0:
            text(i-1.4,5,str(i),6,colour=teal)
    text(2,10,'Pi',8,True)
    text(size/2-11,10,f'{size} x 16 mm',9,True,teal)
    text(size-9,10,'LCD',8,True)
    c.restoreState()
text(185, 17, 'Width assumed. Check against the actual flex.', 10, True, rust)
c.save()

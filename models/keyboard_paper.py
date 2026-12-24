"""A4 bench sheet for the issue 8 fit gauge. Print at actual size."""
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

from keyboard_adapter import BOARD, HEADER_Y, MOUTH, OUT, TAILS, paths

OUT.mkdir(exist_ok=True)
c = Canvas(str(OUT / 'KB-paper.pdf'), pagesize=A4, invariant=True)
c.setTitle('ZX81 | Keyboard adapter | Unpowered fit trial')
c.scale(mm, mm)
ink, teal, rust = '#193342', '#006c68', '#9e401c'
pale, grey, light = '#d2efea', '#577180', '#e8eff1'


def label(x, y, s, size=9, colour=ink, bold=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size/mm)
    c.setFillColor(HexColor(colour))
    c.drawString(x, y, s)


def stroke(colour, width=.25):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(colour))


def line(x, y, u, v, colour=grey, width=.25):
    stroke(colour, width)
    c.line(x, y, u, v)


def rect(x, y, w, h, edge=ink, fill=None):
    stroke(edge)
    if fill:
        c.setFillColor(HexColor(fill))
    c.rect(x, y, w, h, fill=bool(fill))


def heading(y, title):
    label(15, y, title, 11, teal, True)
    line(15, y-2.5, 195, y-2.5, teal)


label(15, 281, 'ZX81    /    OPTION D                                      08    /    KEYBOARD ADAPTER', 10, teal, True)
label(15, 268, 'Check the fit before choosing sockets', 21, ink, True)
label(15, 260, 'A4   /   100%   /   Verify the 100 mm line', 9, rust, True)
line(95, 261, 195, 261, ink, .45)
for i in range(11):
    line(95+10*i, 259.5, 95+10*i, 262.5, ink)

heading(249, '01   /   Plan from above with lid removed     -     front 90 mm of case')
x, y, z, w, d, t = BOARD
rows = list(paths())
c.saveState()
c.translate(21.5, 150)
rect(0, 0, 167, 90, grey)
label(5, 83, 'REAR   /   cropped', 8, grey, True)
label(5, 5, 'FRONT   /   left corner is X0, Y0', 8, grey, True)
rect(57, 31.5, 68.58, 53.34, grey, light)
label(66, 75, 'Leonardo outline', 9, grey, True)
for px, py in [(18, 17), (149, 17), (51, 80), (111.61, 82.3), (110.34, 34.04),
               (59.54, 77.22), (59.54, 49.28)]:
    stroke(grey)
    c.circle(px, py, 2)
    line(px-3, py, px+3, py)
    line(px, py-3, px, py+3)
rect(127.48, 41.74, 10.52, 10, grey, light)
label(140, 45, 'USB boot', 8, grey)
rect(110, 66.6, 49, 3, rust)
label(128, 73, 'Lid slot projection', 8, rust, True)
rect(x, y, w, d, teal, pale)
for n, cx, width, housing in TAILS:
    rect(cx-housing/2, MOUTH-10, housing, 10, teal)
    for i, row in enumerate(r for r in rows if r[0].startswith(f'T{n}.')):
        line(row[3], MOUTH-2, row[3], 68.1, rust if i == 0 else teal, .5)
    label(cx-7, 56, f'S{n}   /   {n} way', 7, teal, True)
for ax, bx in [(rows[0][-1]-1, x+1), (rows[-1][-1]+1, x+17)]:
    line(ax, HEADER_Y+1, bx, y, rust)
label(65, 58, 'Flex space only', 8, rust, True)
line(80, 56, 95, 44, rust)
for i, row in enumerate(rows):
    px = row[-1]
    colour = rust if i in [0, 8] else teal
    rect(px-.5, HEADER_Y-.5, 1, 1, colour, colour)
for px, pin in [(60, 'D0'), (76, 'D7'), (83, 'D8'), (92, 'D12')]:
    label(px, 27, pin, 7, teal, True)
label(55, 15, 'Orange marks the first contact of each group.', 8, grey)
c.restoreState()

heading(140, '02   /   Cut out the trial pieces     -     all sizes in mm')
rect(16, 119, w, d, teal, pale)
label(20, 123, 'K1    /    PCB    49 x 10.5', 8, teal, True)
for ax, (n, _, _, housing) in zip((73, 106), TAILS):
    rect(ax, 119, housing, 10, teal, pale)
    label(ax+2, 123, f'S{n}', 8, teal, True)
for ax, h, name in [(132, z-2, 'P'), (163, t+4.83, 'S + K1')]:
    rect(ax, 119, 26, h, rust)
    label(ax+2, 121, f'{name}    /    {h:.2f}', 8, rust, True)
label(16, 111, 'Build up K1 to 1.57 and both socket blocks to 4.83 each. Orange profiles show stack heights.', 9)
label(16, 105, 'Add 1.20 below K1 for solder. Use two 8.35 high supports clear of the solder and USB plug.', 9)
label(16, 99, 'Use scrap strips at the measured widths and lengths. Keep paper and gauges out of sockets.', 9)

heading(88, '03   /   Record the replacement membrane     -     power disconnected')
for xx, title in [(16, 'Tail'), (35, 'Width'), (57, 'Span*'), (80, 'Tip thick.'), (106, 'Face up/down'),
                  (139, 'Free reach'), (169, 'Exposed ink')]:
    label(xx, 78, title, 8, grey, True)
for yy, name in [(68, 'T8'), (58, 'T5')]:
    label(16, yy, name, 9, teal, True)
    line(16, yy-2, 194, yy-2, grey, .15)
label(16, 49, '* First to last stripe centre. Divide by 7 or 4 for pitch. Photograph the installed orientation.', 9)
label(16, 40, 'Minimum gaps     Lid __________     Solder __________     Header __________     USB __________', 9)
label(16, 32, 'Opening travel before tension __________      Tail storage and release access __________________', 9)
label(16, 20, 'Stop if the lid resists or either strip pulls. Leave the case screws out for the trial.', 10, rust, True)
label(16, 13, 'Fit envelopes only. No drill pattern, approved bends or confirmed socket footprints.', 8, grey)
c.save()

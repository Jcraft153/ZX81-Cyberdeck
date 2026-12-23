"""ZX81 planning geometry. All coordinates are in mm. Run with Python build.py."""
from pathlib import Path
import math, sys
import cadquery as cq
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parent
for folder in ['step','stl','preview']:
    (ROOT / folder).mkdir(exist_ok=True)
XY = cq.Workplane
ABS, BASE, DARK, INK = '30353b','252b32','151a21','212630'
WHITE, RED, METAL, GOLD = 'e5e5da','cc4238','bdc6ce','db9731'
results = {}

def box(x,y,z,w,d,h,r=0):
    q = XY().box(w,d,h,centered=False).translate((x,y,z))
    return q.edges('|Z').fillet(r) if r else q

def cyl(x,y,z,r,h):
    return XY(origin=(x,y,z)).circle(r).extrude(h)

def tube(x,y,z,r,ri,h):
    return XY(origin=(x,y,z)).circle(r).circle(ri).extrude(h)

def group(items):
    return cq.Compound.makeCompound([s for item in items for s in item.solids().vals()])

def section(points,x=-1,w=169):
    return XY('YZ',origin=(x,0,0)).polyline(points).close().extrude(w)

def along_x(x,y,z,r,length):
    return XY('YZ',origin=(x,y,z)).circle(r).extrude(length)

def lettering(label,x,y,z,size,h):
    return XY(origin=(x,y,z)).text(label,size,h,font='Arial',kind='bold',
        halign='center',valign='center',combine=False)

def shift(part,xyz):
    return [(n,s.translate(xyz),c) for n,s,c in part]

def add(part,name,q,color):
    part.append((name,group([q]) if isinstance(q,cq.Workplane) else q,color))

def export(name,parts,stl=False):
    print('Building',name,flush=True)
    assy = cq.Assembly(name=name)
    scene = trimesh.Scene(base_frame='world')
    for label,s,c in parts:
        assert s.isValid() and s.Volume()>0, (name,label)
        assy.add(s,name=label,color=cq.Color('#'+c))
        vv,ff=s.tessellate(0.04,0.16)
        mesh=trimesh.Trimesh(vertices=np.array([v.toTuple() for v in vv]),faces=ff,process=True)
        mesh.update_faces(mesh.nondegenerate_faces())
        mesh.visual=trimesh.visual.ColorVisuals(mesh,face_colors=list(bytes.fromhex(c))+[255])
        scene.add_geometry(mesh,node_name=label,geom_name=label)
    assy.export(str(ROOT/'step'/(name+'.step')))
    if stl:
        assert len(parts)==1 and len(parts[0][1].Solids())==1
        target=ROOT/'stl'/(name+'.stl')
        parts[0][1].exportStl(str(target),0.025,0.12)
        m=trimesh.load_mesh(target)
        m.update_faces(m.nondegenerate_faces())
        m.export(target)
        m=trimesh.load_mesh(target)
        assert m.is_volume and m.body_count==1,(name,m.is_watertight,m.body_count)
    results[name] = {'envelope_mm': np.round(scene.extents,3).tolist(),
                     'solids':sum(len(s.Solids()) for _,s,_ in parts)}
    # glTF uses metres and Y-up
    scene.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2,[1,0,0]))
    scene.apply_scale(0.001)
    scene.export(str(ROOT/'preview'/(name+'.glb')))
    print(results[name],flush=True)

# ----- Sinclair housing, front left at (0,0), expansion slot at +Y -----
W,D = 167.,175.
wall=2.
# stations estimated from the gridded open case and side photos
join0,join1=9.5,20.5
def seam(y): return join0+(join1-join0)*y/D
def keys(y): return 16.4+0.071*y
def deck(y): return 28.5+0.071*(y-76)
# (estimated X, estimated Y, measured projection from the local inside skin)
# S posts meet a seat in the lower shell. X posts have no matching seat.
S = [(18,17,7),(149,17,7),(27,112,17),(86,150,22),(149,140,20)]
X = [(51,80,15),(128,153,22)]
POST_OD, BORE_D = 4.5, 2.0
RIB_LENGTH, RIB_WIDTH = 2.0, 1.0
RIB_SETBACK = 1.0  # estimated axial distance below free end

def inner_z(y):
    # Same YZ stations used in the cavity cutter below. The bore is blind.
    if y <= 71:
        return keys(y)-wall-0.8
    if y < 77:
        return inner_z(71)+(y-71)*(inner_z(77)-inner_z(71))/6
    if y <= 145:
        return deck(y)-wall
    return deck(145)-wall+(y-145)*(36.9-(deck(145)-wall))/25.5

def post_end(y,height):
    return inner_z(y)-height

def ports(q):
    # Rounded TV window and three openings in an inset connector strip
    window=box(-2,123,7,15,14,14).edges('|X').fillet(2.3)
    return q.cut(window).cut(group([along_x(-2,y,16.3,5.7,15) for y in [82,96,110]]))

def lower():
    # Intersect orthogonal profiles to preserve the tapered undersides.
    floor=section([(0,9.5),(6,0),(171,0),(175,16),(175,join1)])
    sides=XY('XZ',origin=(0,D+1,0)).polyline([(0,25),(0,10),(8,0),
        (159,0),(167,10),(167,25)]).close().extrude(D+2)
    b=floor.intersect(sides)
    b=b.edges('|Z').fillet(0.7) if b.edges('|Z').size() else b
    cavity=section([(2,30),(2,10),(7.3,wall),(169.4,wall),(173,16.5),(173,30)])
    inner=XY('XZ',origin=(0,D+1,0)).polyline([(wall,30),(wall,10.7),(9,wall),
        (158,wall),(W-wall,10.7),(W-wall,30)]).close().extrude(D+2)
    b=b.cut(cavity.intersect(inner))
    # Rear cartridge/edge connector slot
    b=b.cut(box(94,164,3.5,63,13,23))
    b=b.union(box(29,153,1.8,61,12,1.4,1))
    for x in [35,86]:
        b=b.union(cyl(x,161,1.9,3.65,5)).cut(cyl(x,161,-1,1.5,10))
    for i in range(5):
        b=b.cut(box(31,32+10*i,-1,26,3,5,0.45))
    for x,y in [(16,16),(151,16),(16,143),(151,143)]:
        b=b.cut(box(x-7,y-5,-1,14,10,1.65,0.5))
    for x,y,height in S:
        # The lower seats were not measured. Mate to the revised lid tips.
        z=post_end(y,height)
        b=b.union(cyl(x,y,1.8,3.8,z-1.8))
        b=b.cut(cyl(x,y,-1,1.65,z+2)).cut(cyl(x,y,-1,3.05,z-2.5))
    # Form a recessed wall below the three jacks.
    b=b.union(box(1,74,8,4,44,10).intersect(floor).intersect(sides))
    b=b.cut(box(-1,75,8.5,4,42,15).edges('|X').fillet(3))
    b=ports(b).clean()
    part=[]
    add(part,'Vented lower shell',b,BASE)
    return part

def upper():
    outer=section([(0,join0),(D,join1),(D,36.5),(171,39),(145,deck(145)),
        (76,deck(76)),(70,keys(70)),(0,keys(0))],0,W)
    # Soften long outside edges, keeping a sharp split line.
    topedges=[e for e in outer.edges().vals() if e.Center().z>seam(e.Center().y)+4 and
              (abs(e.Center().x-83.5)>80 or e.Center().y in (0,175,76,145,171))]
    outer=outer.newObject(topedges).fillet(1.55)
    cavity=section([(wall,0),(D-wall,0),(D-wall,35.4),(170.5,36.9),
        (145,inner_z(145)),(77,inner_z(77)),(71,inner_z(71)),
        (wall,inner_z(wall))],wall,W-2*wall)
    p=outer.cut(cavity)
    # Membrane recess and a pass-through at the rear right of the key field.
    p=p.cut(keyplane(box(3.2,3,-0.8,160.6,66,4,2)))
    p=p.cut(box(110,66.6,14,49,3,12,0.65))
    p=p.union(box(1,74,13,4,44,11).intersect(outer))
    p=p.cut(box(-1,75,10,4,42,13).edges('|X').fillet(2))
    p=ports(p)
    for x,y,height in S+X:
        z=post_end(y,height)
        # Extend into the sloped skin to join all four ribs at their roots.
        radius=POST_OD/2
        boss=cyl(x,y,z,radius,height+1.1)
        fin=box(x,y-RIB_WIDTH/2,z+RIB_SETBACK,radius+RIB_LENGTH,
                RIB_WIDTH,height+1.1-RIB_SETBACK)
        for a in (0,90,180,270):
            boss=boss.union(fin.rotate((x,y,0),(x,y,1),a))
        p=p.union(boss).cut(cyl(x,y,z-0.5,BORE_D/2,height+0.5))
    # A shallow raised type designation on the equipment deck
    badge=lettering('ZX81',20,11,-0.18,9,0.72).rotate((0,0,0),(1,0,0),
        math.degrees(math.atan(0.071))).translate((0,76,28.5))
    p=p.union(badge)
    # Geometric lower-case wordmark across the steeper rear strip
    strokes = [
        ('11111','10000','11111','00001','11111'),
        ('1','1','1','1','1'),('11111','10001','10001','10001','10001'),
        ('11111','10000','10000','10000','11111'),('1','1','1','1','1'),
        ('11111','00001','11111','10001','11111'),('1','1','1','1','1'),
        ('11111','10000','10000','10000','10000')]
    blocks=[]
    x=9
    for idx,rows in enumerate(strokes):
        for j,row in enumerate(rows):
            for i,v in enumerate(row):
                if v=='1':
                    block=box(x+i*2.45,20-1.53*j,-0.2,2.48,1.56,0.78)
                    blocks.append(block.val())
        if idx in [1,4,6]:
            blocks.append(box(x,21.3 if idx==4 else 22,-0.2,2.48,
                2.5 if idx==4 else 1.72,0.78).val())
        x+=len(rows[0])*2.45+0.48
    p=p.union(rearplane(XY().newObject(blocks).combine()))
    return [('Upper shell',group([p.clean()]),ABS)]

def rearplane(q):
    return q.rotate((0,0,0),(1,0,0),math.degrees(math.atan((39-deck(145))/26))).translate((0,145,deck(145)))

def keyplane(q):
    return q.rotate((0,0,0),(1,0,0),math.degrees(math.atan(0.071))).translate((0,0,16.4))

def keyboard():
    k=[]
    add(k,'Membrane',keyplane(box(3.6,3.4,-0.8,159.8,65.2,0.73,1.8)),INK)
    tiles,legends,accent=[],[],[]
    for row,labels in enumerate([list('1234567890'),list('QWERTYUIOP'),
            list('ASDFGHJKL')+['ENTER'],['SHIFT']+list('ZXCVBNM.')+['SPACE']]):
        for col,label in enumerate(labels):
            x,y= [15,22.2,25.8,18.6][row]+14.25*col,57.4-14.1*row
            tiles.append(keyplane(box(x-5.8,y-4.4,-0.07,11.6,8.8,0.045,0.95)))
            (accent if label=='SHIFT' else legends).append(keyplane(
                lettering(label,x,y,-0.025,4.9 if len(label)==1 else 2.55,0.025)))
    add(k,'Printed pads',group(tiles),WHITE)
    add(k,'Primary legends',group(legends),DARK)
    add(k,'Shift legend',group(accent),RED)
    return k

def enclosure():
    b=lower()
    export('zx81-base',b,True)
    u=upper()
    export('zx81-lid',u,True)
    assert b[0][1].intersect(u[0][1]).Volume()<0.001
    k=keyboard()
    export('zx81-keyboard',k)
    export('zx81-case',b+u+k)
    return b,u,k

if __name__=='__main__' and 'electronics' not in sys.argv:
    base,lid,membrane=enclosure()

# ----- Board components ---------------------------------------------------
def drilled(board,holes,rad,z=0):
    return board.cut(group([cyl(x,y,z-0.5,rad,3) for x,y in holes]))

def header(part,x,y,n,m=2):
    bx=box(x-1.27,y-1.27,1.6,n*2.54,m*2.54,2.5)
    pins=[]
    for i in range(n):
        for j in range(m):
            a,b=x+2.54*i-0.32,y+2.54*j-0.32
            pins.extend([box(a,b,4.1,0.64,0.64,6).edges('>Z').chamfer(0.12),
                         box(a,b,-1.6,0.64,0.64,1.6)])
    add(part,'Pin spacer',bx,DARK)
    add(part,'Header pins',group(pins),GOLD)

def heatsink(x,y,w,count,h):
    b=box(x-w/2,y-w/2,0,w,w,1.5)
    step=(w-1.15)/(count-1)
    for i in range(count):
        b=b.union(box(x-w/2+i*step,y-w/2,1.4,1.15,w,h-1.4).edges('|Y and >Z').fillet(0.28))
    return b

def pi():
    p=[]
    holes=[(x,y) for x in (3.5,61.5) for y in (3.5,52.5)]
    add(p,'3B v1.2 PCB',drilled(box(0,0,0,85,56,1.6,3),holes,1.375),'21734c')
    add(p,'Mounting pads',group([tube(x,y,1.6,3,1.375,0.04) for x,y in holes]),GOLD)
    header(p,7.87,51.23,20)
    for i,y in enumerate([29,47]):
        housing=box(69.5,y-6.6,1.6,17.5,13.2,16).edges('|X').fillet(0.55)
        for j,z in enumerate((3.05,10.75)):
            housing=housing.cut(box(73.4,y-6.05,z,14.1,12.1,5.4))
            add(p,'USB tongue %s%s'%(i,j),box(73.4,y-5.5,z+2.75,13,11,1.45),DARK)
        add(p,'Dual USB '+str(i+1),housing,METAL)
    eth=box(65.6,2.25,1.6,21.4,16,13.5).edges('|X').fillet(0.5)
    eth=eth.cut(box(72,4.15,3.2,16,12.2,8.3)).cut(box(72,7.15,11,16,6.2,3))
    add(p,'RJ45',eth,METAL)
    add(p,'Network LEDs',group([box(87,y,12.3,0.08,2,1.65) for y in (3.4,15.1)]),'9fc444')
    hdmi=box(24.75,-1.5,1.6,14.5,14,6.5).edges('|Y').fillet(0.55)
    slot=XY('XZ',origin=(0,6,0)).polyline([(25.5,7.25),(38.5,7.25),(38.5,4.3),
        (36.9,2.55),(27.1,2.55),(25.5,4.3)]).close().extrude(9)
    add(p,'HDMI socket',hdmi.cut(slot),METAL)
    add(p,'HDMI tongue',box(26.9,-1,4.85,10.2,7,0.8),DARK)
    micro=box(6.65,-1.25,1.6,7.9,5.8,2.95).edges('|Y').fillet(0.55)
    add(p,'Micro USB power',micro.cut(box(7.3,-2,2.15,6.6,4.8,1.85)),METAL)
    jack=box(50.5,0,1.6,6,12,6).union(XY('XZ',origin=(53.5,0.2,4.6)).circle(3).extrude(2.7))
    add(p,'AV jack',jack.cut(XY('XZ',origin=(53.5,9,4.6)).circle(1.75).extrude(12)),DARK)
    for key,x,y in [('DSI',3.5,28),('CSI',45,11.5)]:
        add(p,key+' socket',box(x-1.45,y-11.25,1.6,2.9,22.5,4.3),WHITE)
        add(p,key+' latch',box(x-1.45,y-10.4,5.9,1.35,20.8,1.2),DARK)
        add(p,key+' contacts',group([box(x+0.45,y+j-0.2,5.9,0.55,0.4,0.5)
              for j in range(-7,8)]),GOLD)
    add(p,'microSD socket',box(0,21,-1.6,14,14,1.6),METAL)
    add(p,'Card lip allowance',box(-2,22,-1.4,2,11,1,0.25),DARK)
    for name,x,y,w,n,h in [('Processor',27,31.5,15,4,13.7),('LAN',60,33.5,10,3,8.3)]:
        add(p,name+' package',box(x-w/2,y-w/2,1.6,w,w,1.5,0.3),DARK)
        add(p,name+' heatsink',heatsink(x,y,w,n,h).translate((0,0,3.1)),GOLD)
    add(p,'Power components',group([box(x,y,1.6,w,d,h,0.18) for x,y,w,d,h in
        [(2,7,4.2,4,2.3),(8,7,4.5,4,2.3),(13,6,4,4,1.6),(4,13,3,3,1.2),
         (17,13,4,4,1.4),(1,42,2,5,1),(59,18,4,4,1.3),(39,29,4,4,1)]]),DARK)
    add(p,'Silkscreen',group([lettering('Pi 3 B   V1.2',44,44,1.6,3,0.035),
        lettering('HDMI',32,15,1.6,2.1,0.035)]),WHITE)
    return p

# Arduino Leonardo Rev3d mechanical landmarks. See README for attribution.
def leonardo():
    p=[]
    holes=[(13.97,2.54),(15.24,50.8),(66.04,7.62),(66.04,35.56)]
    board=XY().moveTo(1,0).lineTo(65.04,0).radiusArc((66.04,1),-1)
    for pt in [(66.04,2.54),(68.58,5.08),(68.58,37.846),(66.04,40.386),
               (66.04,51.816),(64.516,53.34),(1,53.34)]:
        board=board.lineTo(*pt)
    board=board.radiusArc((0,52.34),-1).lineTo(0,1).radiusArc((1,0),-1).close().extrude(1.6)
    add(p,'Leonardo PCB',drilled(board,holes,1.6),'147281')
    add(p,'Mounting pads',group([tube(x,y,1.6,2.15,1.6,0.04) for x,y in holes]),METAL)
    tails=[]
    for k,(x,y,n) in enumerate([(30.226,50.8,10),(54.61,50.8,8),(36.83,2.54,8),(57.15,2.54,6)]):
        block=box(x-1.27*n,y-1.27,1.6,2.54*n,2.54,8.5)
        for j in range(n):
            xx=x+2.54*(j-(n-1)*0.5)
            block=block.cut(box(xx-0.575,y-0.575,3,1.15,1.15,8))
            tails.append(box(xx-0.3,y-0.3,-2,0.6,0.6,2))
        add(p,'Female header '+str(k+1),block,DARK)
    add(p,'Solder tails',group(tails),METAL)
    header(p,63.627,25.4,2,3)
    plug=box(-4.8,3.882,1.6,14.3,9,10.8).edges('|X and >Z').fillet(2.5)
    add(p,'Barrel socket',plug.cut(along_x(-5,8.382,7.7,3.15,10)),DARK)
    add(p,'DC pin',along_x(-3.7,8.382,7.7,1,8.7),METAL)
    usb=box(-1.9,34.3,1.6,5.95,7.6,2.9).edges('|X').fillet(0.55)
    add(p,'Micro USB',usb.cut(box(-2.1,34.95,2.1,4.9,6.3,1.86)),METAL)
    add(p,'Reset body',box(3.35,46.403,1.6,6,6,2.5,0.4),METAL)
    add(p,'Reset button',cyl(6.35,49.403,4.1,1.65,1.1),'eea754')
    add(p,'ATmega32U4',box(41.99,11.51,1.6,10,10,1.5,0.28),DARK)
    legs=[]
    for i in range(-5,6):
        for d in [-6,5]:
            legs.extend([box(46.83+i*0.8,16.51+d,1.6,0.32,1,0.4),
                         box(46.99+d,16.35+i*0.8,1.6,1,0.32,0.4)])
    add(p,'Controller leads',group(legs),METAL)
    add(p,'ICs and diode',group([box(x,y,1.6,w,d,h,0.22) for x,y,w,d,h in
        [(13,14.8,7,4.5,2),(18.8,32.8,4.4,3.1,1.3),(20.19,6,2.8,3.4,2.3),
         (23,16,3.25,2.6,1.2),(16.4,27,3.1,3,1.2)]]),DARK)
    add(p,'Capacitors',group([box(10.5,26.8,1.6,4.4,3.5,2.1,0.2),
        box(16.1,5.45,1.6,3.35,4.35,2.1,0.2),box(23.75,5.45,1.6,3.35,4.35,2.1,0.2)]), 'ad754e')
    add(p,'Indicator row',group([box(3.9,y-1,1.6,1.1,2,0.8) for y in
        [16.51,20.32,24.13,27.94]]),'edbd66')
    add(p,'Board ID',lettering('LEONARDO',43,39,1.6,4.1,0.04),WHITE)
    return p

def screen():
    # Rear-facing coordinates for components, then turn over for viewing.
    p=[]
    pane=box(0.15,-1.2,0,120.7,77.2,2,0.45)
    active=box(6,7.1,-0.05,109,65.8,0.13,0.25)
    add(p,'Touch glass surround',pane.cut(active),'101219')
    add(p,'Visible area',box(6,7.1,0,109,65.8,0.08,0.25),'273948')
    add(p,'LCD panel',box(0.15,-0.8,2,120.7,76.8,3.4,0.5),'454c53')
    add(p,'Backing strips',group([box(1.15,64.9,5.4,118.7,10,2),
        box(1.15,1.1,5.4,10,62.8,2),box(109.85,1.1,5.4,10,62.8,2)]),DARK)
    outer=[(x,y) for x in [4,117] for y in [4,72]]
    inner=[(x,y) for x in [25.6,83.6] for y in [13.5,62.5]]
    add(p,'Controller PCB',drilled(box(0,0,7.4,121,76,1.6,0.5),outer+inner,1.25,7.4),'124478')
    add(p,'Outer M2.5 bosses',group([tube(x,y,9,2.75,1.25,4) for x,y in outer]),GOLD)
    add(p,'Pi M2.5 bosses',group([tube(x,y,9,2.75,1.25,4) for x,y in inner]),GOLD)
    add(p,'DSI connector',box(104.08,26.8,9,5.07,22.4,5.3,0.28),DARK)
    add(p,'DSI locking bar',box(105.12,27.9,14.3,1.52,20.2,0.38),WHITE)
    add(p,'LCD FFC socket',box(72.9,39.15,9,23.5,6,2,0.2),WHITE)
    add(p,'Panel ribbon',box(74.65,19.4,9,20,19.75,0.35),'ba651b')
    add(p,'Panel contacts',group([box(75.4+i,20.1,9.35,0.36,18.75,0.025)
        for i in range(19)]),'ebac4c')
    add(p,'Touch socket',box(16.9,29,9,6.5,6.8,2,0.18),WHITE)
    add(p,'Touch flex',box(17.75,21.8,9,4.8,7.2,0.35),'ba651b')
    add(p,'Driver packages',group([box(x,y,9,w,d,h,0.12) for x,y,w,d,h in
        [(17,42,6,7,1.5),(34.8,42,6,7,1.5),(100,56.5,7.1,7,1.25),
         (66,55,5.95,6,1.32),(38,55,4,3,1.2)]]),DARK)
    add(p,'Passives',group([box(x,y,9,1.25,2.1,0.8,0.11)
        for x in [14,25,32,43,49,53] for y in [42,45,48]]),'bb9776')
    add(p,'Panel ID',group([lettering('5 inch DSI LCD',54,22,9,4.25,0.04),
        lettering('800 x 480',54,17,9,3,0.04)]),WHITE)
    # glass face at Z=0. Looking at the rear reverses X.
    return [(n,s.rotate((0,0,0),(0,1,0),180).translate((121,0,0)),c) for n,s,c in p]

def electronics():
    r=pi()
    export('raspberry-pi-3b',r)
    a=leonardo()
    export('arduino-leonardo',a)
    d=screen()
    export('waveshare-5-dsi',d)
    return r,a,d

if __name__=='__main__' and 'case' not in sys.argv:
    raspberry,arduino,display=electronics()

def stack(pi_parts,lcd_parts):
    # Pi on the four inner pillars. Turn the USB end toward the left
    # in rear view, leaving the DSI connector outside the board footprint.
    mounted=[(n,s.rotate((0,0,0),(1,0,0),180).translate((33.9,66,-13)),c)
             for n,s,c in pi_parts]
    return lcd_parts+mounted

if __name__=='__main__' and 'case' not in sys.argv:
    export('display-pi-study',stack(raspberry,display))


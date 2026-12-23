"""Reversible Option D packaging study. Millimetres, Z up, front at Y=0."""
import math
from pathlib import Path
import sys, itertools, json
import numpy as np
import cadquery as cq
import build as b
import layouts as lay
from build import box,cyl,tube,add,group,along_x

OUT=Path(__file__).parent/'option-d'
OUT.mkdir(exist_ok=True)
STEEL='b6c2cb'
BLACK='18212a'
GRAPHITE='404b54'
BRASS='c98a36'
TEAL='248d95'
COPPER='db712e'
AMBER='f2b745'
RED='d04432'
BLUE='2182bb'
IVORY='e4e5da'
lengths={}
def screenpos(obj):
    return lay.tilted(obj,25,87,57)

def screw(x,y,z,r,l,hr=2.22,h=1.5,up=False):
    # z is the bearing surface. Thread crests are represented by a cylinder.
    head=cyl(0,0,0,hr,h).edges('>Z').fillet(0.38)
    slot=box(-1.33,-.27,h-.68,2.66,.54,1).union(box(-.27,-1.33,h-.68,.54,2.66,1))
    q=head.cut(slot).union(cyl(0,0,-l,r,l))
    if up:q=q.rotate((0,0,0),(1,0,0),180)
    return q.translate((x,y,z))

def hardware():
    p=[]
    for board,points,z in [('Pi',[(x,y) for x in [57.5,115.5] for y in [89.5,138.5]],5.4),
        ('Leonardo',[(111.61,82.3),(110.34,34.04),(59.54,77.22),(59.54,49.28)],4.8)]:
        pads=[];bush=[];screws=[]
        for x,y in points:
            foot=3.05 if board=='Leonardo' else 3.8
            pads.append(cyl(x,y,2,foot,.35))
            flange=tube(x,y,2.35,foot,1.27,.52)
            hexagon=cq.Workplane(origin=(x,y,2.87)).polygon(6,5.2).extrude(z-2.87)
            bush.append(flange.union(hexagon.cut(cyl(x,y,2.3,1.27,4))))
            screws.append(screw(x,y,z+1.64,1.2,4))
        add(p,board+' removable pad discs',group(pads),'aab5b3')
        add(p,board+' low profile bushes',group(bush),BRASS)
        add(p,board+' M2.5 x 4',group(screws),STEEL)
    case=[screw(x,y,b.post_end(y,h)-3.5,.94,8,2.15,1.5,True) for x,y,h in b.S]
    add(p,'Original case screws, nominal',group(case),'737c84')
    return p

def cradle():
    tray=box(17,-5,-26,133,87,26,4).cut(box(19,-3,-24,129,83,27,2))
    tray=tray.cut(box(93,78,-23.5,23,6,7).edges('|Y').fillet(1.25))
    # Vent slots punched through the tray floor.
    slots=[box(x,y,-27,3.2,15,5,1.48) for x in range(38,87,7) for y in (13,48)]
    tray=tray.cut(group(slots))
    bolts=[];spacers=[]
    for x in (27,140):
        for y in (4,72):
            tray=tray.cut(cyl(x,y,-27,1.45,5))
            bolts.append(screenpos(screw(x,y,-26,1.2,16,2.22,1.5,True)))
            spacers.append(screenpos(tube(x,y,-24,2.72,1.4,11)))
    p=[];fix=[]
    add(fix,'Panel M2.5 x 16',group(bolts),STEEL)
    add(fix,'11 mm hollow spacers',group(spacers),BRASS)
    # One-piece wings, tied into the tray. The shoes carry the vertical load.
    pads=[];barrels=[];knobs=[]
    tan=math.tan(math.radians(25))
    def bottom(y):return 57+(y-87)*tan-26/math.cos(math.radians(25))
    for side in range(2):
        wing=box(-8 if not side else 150,43,-26,25,16,6).edges('|Z').fillet(1)
        tray=tray.union(wing)
    assembly=screenpos(tray)
    for side in range(2):
        x=-8 if not side else 170
        ear=b.section([(140,15),(152,15),(152,bottom(152)+1),(140,bottom(140)+1)],x,5)
        ear=ear.cut(along_x(x-1,146,25,1.55,7))
        assembly=assembly.union(ear)
        # Inward nylon foot, thread and fluted finger wheel
        pad=along_x(-3,146,25,4,3)
        shaft=along_x(-10.5,146,25,1.47,7.5)
        knob=along_x(-15,146,25,6.7,4.5).edges('>X').fillet(.4)
        for angle in range(0,360,30):
            a=math.radians(angle)
            knob=knob.cut(along_x(-16,146+6.95*math.sin(a),25+6.95*math.cos(a),.93,7))
        knob=knob.cut(box(-16,145.5,21,2.4,1,8))
        for q,ls in [(pad,pads),(shaft,barrels),(knob,knobs)]:
            ls.append(q.mirror('YZ',(83.5,0,0)) if side else q)
        xx=[19.5,142.5][side]
        pad=b.section([(99,b.deck(99)),(144,b.deck(144)),(144,b.deck(144)+.9),
                       (99,b.deck(99)+.9)],xx,5)
        rib=b.section([(99,b.deck(99)+.9),(144,b.deck(144)+.9),(144,bottom(144)+.25),
                       (99,bottom(99)+.25)],xx,5)
        rib=rib.cut(b.section([(117,b.deck(117)+4),(139,b.deck(139)+4),
                       (139,bottom(139)-3),(117,bottom(117)-3)],xx-1,7).edges('|X').fillet(1))
        assembly=assembly.union(rib)
        add(fix,'Deck cushion '+str(side+1),pad,'767e7c')
    assert len(assembly.solids().vals())==1
    add(p,'Vented tray with clamp arms',assembly,'3a444e')
    add(fix,'Padded side contacts',group(pads),BLACK)
    add(fix,'M3 clamp spindles',group(barrels),STEEL)
    add(fix,'Slotted thumb wheels',group(knobs),RED)
    # A thin removable bezel bridges the original cosmetic trim to the housing.
    rim=box(17,-5,0,133,87,.65,4).cut(box(20.6,-2.35,-1,125.8,81.9,3,2.6))
    add(p,'Bezel flange',screenpos(rim),'343e49')
    return p,fix

def lead(name,points,rad,axis=None,width=16):
    # Circular cable cross section swept on a centreline of lines and fillets.
    edges=[]
    v=[cq.Vector(*pt[:3]) for pt in points]
    start=v[0]
    for i in range(1,len(v)-1):
        a=(v[i-1]-v[i]).normalized()
        d=(v[i+1]-v[i]).normalized()
        angle=math.acos(a.dot(d))/2
        r=points[i][3]
        run=r/math.tan(angle)
        u=v[i]+a*run
        w=v[i]+d*run
        assert (u-start).dot(a)<1e-5,(name,i)
        if (u-start).Length>1e-5:edges.append(cq.Edge.makeLine(start,u))
        centre=v[i]+(a+d).normalized()*(r/math.sin(angle))
        mid=centre-(a+d).normalized()*r
        edges.append(cq.Edge.makeThreePointArc(u,mid,w))
        start=w
    if (start-v[-1]).Length>1e-5:edges.append(cq.Edge.makeLine(start,v[-1]))
    wire=cq.Wire.assembleEdges(edges)
    lengths[name]=round(wire.Length(),1)
    if axis:
        plane=cq.Plane(v[0],xDir=axis,normal=v[1]-v[0])
        return cq.Workplane(plane).rect(width,rad).sweep(wire,isFrenet=True)
    return cq.Workplane(cq.Plane(v[0],normal=v[1]-v[0])).circle(rad).sweep(wire)

def round_cables():
    usb=[];power=[]
    # Outermost lower USB-A port to the Leonardo micro-B. Plug faces abut
    # the connectors. The inserted contacts are omitted.
    add(usb,'A plug',box(19,87.65,7.65,13,14.7,7).edges('|X').fillet(1.3),BLACK)
    add(usb,'A collar',along_x(16,95,11.15,2.52,3),GRAPHITE)
    add(usb,'Micro B plug',box(127.48,41.74,5.35,10.52,10,5).edges('|X').fillet(1.1),BLACK)
    add(usb,'Micro B collar',along_x(138,46.74,7.85,2.15,3),GRAPHITE)
    add(usb,'Data cable',lead('USB',[(16,95,11.15),(8.8,95,11.15,6.4),
        (8.8,25.5,7.85,9),(152,25.5,7.85,9),(152,46.74,7.85,8.5),
        (141,46.74,7.85)],1.35),BLUE)
    for x,y,z in [(16,95,11.15),(138,46.74,7.85)]:
        add(usb,'Boot ridges '+str(x),group([along_x(x+i,y,z,2.7 if x==16 else 2.35,.42)
            .cut(along_x(x+i-.1,y,z,2.52 if x==16 else 2.15,.7)) for i in (.3,1.2,2.1)]),BLACK)
    add(power,'Pi power plug',box(102.9,143.25,5.8,11,11.75,5.3).edges('|Y').fillet(1.2),BLACK)
    add(power,'Power relief',cq.Workplane('XZ',origin=(108.4,160,8.45)).circle(2.42).extrude(5),RED)
    add(power,'External feed stub',lead('Power stub',[(108.4,160,8.45),(108.4,192,8.45,12),
        (137,209,8.45)],1.85),RED)
    # Split rear insert with a rounded power passage and ribbon window.
    body=box(94.4,171.5,4,62.2,3.5,16.1,.4)
    body=body.cut(cq.Workplane('XZ',origin=(108.4,176,8.45)).circle(2.35).extrude(6))
    body=body.cut(box(95.35,170,14.6,17.3,7,2.4).edges('|Y').fillet(.55))
    # The insert separates at the cable centre. Cross-head screws from
    # below retain the two pieces and the end pads locate it in the slot.
    halves=[]
    for z,h in [(4,4.45),(8.45,11.65)]:
        half=body.intersect(box(94,170,z,64,7,h))
        for x in (118,149):
            half=half.cut(cyl(x,173.25,3,.85,13)).cut(cyl(x,173.25,3,1.46,2.3))
        halves.append(half)
    body=group(halves)
    add(power,'Two part slot protector',body,'4c565e')
    add(power,'Insert screws',group([screw(x,173.25,5.3,.77,10,1.4,1.15,True)
                                     for x in (118,149)]),STEEL)
    add(power,'Insert edge pads',group([box(x,173.18,11.5,.4,.92,4.8)
                                        for x in (94,156.6)]),BLACK)
    return usb,power

def dsi():
    p=[]
    def folded_end(name,x,y,start,level,direction,roll,screen=False):
        transform=screenpos if screen else lambda part:part
        tangent=x-roll
        z2=level+direction*1.1
        bend=lead(name+' exit',[(x,y,start),(x,y,level,roll),(tangent,y,level)],
                  .24,(0,1,0))
        add(p,name+' curved end',transform(bend),AMBER)
        # A doubled-over 45 degree mitre changes the direction of a flat
        # cable without an in-plane curve. This is a packaging approximation.
        def polygon(points,z):
            return cq.Workplane(origin=(0,0,z-.12)).polyline(points).close().extrude(.24)
        l,r=(96,y+8),(112,y-8)
        first=polygon([r,(tangent,y-8),(tangent,y+8),l],level)
        second=polygon([l,r,(112,y+8)],z2)
        add(p,name+' inner leaf',transform(first),COPPER)
        add(p,name+' outer leaf',transform(second),AMBER)
        # Semi-annular return across the diagonal crease.
        pl=cq.Plane((112,y-8,(level+z2)/2),xDir=(-1,-1,0),normal=(-1,1,0))
        crease=(cq.Workplane(pl).moveTo(0,-.67).threePointArc((.67,0),(0,.67))
                .lineTo(0,.43).threePointArc((.43,0),(0,-.43)).close().extrude(math.sqrt(512)))
        add(p,name+' fold',transform(crease),COPPER)
        lengths[name+' mitre']=round(tangent-104+8+math.pi*.55,1)
    folded_end('Pi DSI',115.5,114,12.5,24.9,1,3.2)
    folded_end('Panel DSI',129.6,38,-14.68,-19.3,-1,3.4,True)
    add(p,'Tray flex',screenpos(box(96,46,-20.52,16,36,.24)),AMBER)
    angle=math.radians(25)
    y=87+82*math.cos(angle)+20.4*math.sin(angle)
    z=57+82*math.sin(angle)-20.4*math.cos(angle)
    height=z+(193-y)*math.tan(angle)
    path=[(104,122,26),(104,132,26,12),(104,164,15.8,14),
          (104,193,15.8,10),(104,193,height,11),(104,y,z)]
    add(p,'Rear DSI loop',lead('DSI loop',path,.24,(1,0,0)),AMBER)
    lengths['DSI path']=round(36+sum(v for k,v in lengths.items() if 'DSI' in k and k!='DSI path'),1)
    return p

def keyboard_flex():
    p=[]
    # Two membrane tails sit below the original membrane. The narrow adapter
    # bridges them to a conceptual low-profile 13-contact printed fanout.
    for x,width,n in [(112,21,8),(139,14,5)]:
        centre=x+width/2
        path=[(centre,68.1,20.25),(centre,68.1,13.4,3.8),(centre,61,13.4)]
        tail=lead(str(n)+' way',path,.2,(1,0,0),width)
        add(p,str(n)+' way tail',tail,'e7dabc')
        # Separate conductive stripes on the visible side of each tail
        traces=[]
        for i in range(n):
            cx=centre+(i-(n-1)/2)*2.54
            traces.append(lead('Trace',[(cx,67.98,20.25),(cx,67.98,13.52,3.68),
                            (cx,61,13.52)],.04,(1,0,0),1.1))
        add(p,str(n)+' way stripes',group(traces),BRASS)
        add(p,str(n)+' way socket',box(x-1,56,12.1,width+2,5,2.4,.35),IVORY)
        add(p,str(n)+' way latch',box(x-.5,59,14.5,width+1,1,.6),BLACK)
    add(p,'Flex adapter',box(109,53,11.3,47,9,.8,.85),TEAL)
    # Fit pads beneath the sloping keyboard tray.
    for x in (110,151):
        pad=b.section([(54,12.1),(54,b.inner_z(54)),(55.7,b.inner_z(55.7)),(55.7,12.1)],x,4)
        add(p,'Adapter saddle '+str(x),pad,GRAPHITE)
    contacts=[67.16+2.54*i for i in range(6)]+[83.924+2.54*i for i in range(7)]
    add(p,'Low-profile pin strip',box(66.1,33.05,14.9,34.2,2,.40,.2),BLACK)
    pins=[box(x-.3,33.74,11.7,.6,.6,3.2) for x in contacts]
    add(p,'Thirteen pins',group(pins),BRASS)
    def fan(x1,x2,w1,w2,offset,h):
        # Planar sloped flex ending at the front of the adapter.
        wires=[]
        for x,y,w,z in [(x1,35.05,w1,15.14),(x2,53,w2,11.7)]:
            wires.append(cq.Workplane('XZ',origin=(x+w/2,y,z+offset)).rect(w,h).val())
        return cq.Workplane(obj=cq.Solid.makeLoft(wires,True))
    add(p,'Keyboard flex substrate',fan(66.1,110,34.2,44,0,.2),'a45328')
    tracks=[fan(x-.3,111+i*3.38,.6,.8,.12,.04) for i,x in enumerate(contacts)]
    add(p,'Matrix traces',group(tracks),AMBER)
    lengths.pop('Trace',None)
    return p

def project():
    parts,_=lay.assemble('D-saddle',lay.parts())
    parts['Saddle'],parts['Fasteners']=cradle()
    parts['Mounts']=hardware()
    parts['USB'],parts['Power']=round_cables()
    parts['DSI']=dsi()
    parts['Matrix']=keyboard_flex()
    return parts

def audit(parts):
    # Cache solid bounds to test individual fasteners and small cable contacts.
    allparts=[]
    for k,items in parts.items():
        for name,s,c in items:
            assert s.isValid() and s.Volume()>0,(k,name)
            for sh in s.Solids():
                v=sh.BoundingBox()
                allparts.append((k,name,sh,np.array([v.xmin,v.ymin,v.zmin]),np.array([v.xmax,v.ymax,v.zmax])))
    print('Solids',len(allparts),'paths',lengths,flush=True)
    issues=[]
    orig={'Base','Lid','Keys','Pi','Leonardo','Display','Trim'}
    for (ka,a,sa,la,ha),(kb,bb,sb,lb,hb) in itertools.combinations(allparts,2):
        if ka in orig and kb in orig:continue
        if any(np.minimum(ha,hb)-np.maximum(la,lb)<.00001):continue
        overlap=abs(sa.intersect(sb).Volume())
        if overlap>1e-5:
            print('Overlap',a,bb,round(overlap,5),flush=True)
            issues.append((a,bb))
    return issues

if __name__=='__main__':
    print('Building option D',flush=True)
    parts=project()
    hits=audit(parts)
    assert not hits,hits
    if '--check' not in sys.argv:
        lay.OUT=OUT
        lay.write_layout('D-detailed',parts)
        (OUT/'paths.json').write_text(json.dumps(lengths,indent=2),encoding='utf8')

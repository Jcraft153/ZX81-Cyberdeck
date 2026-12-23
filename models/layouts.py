"""Four clearance studies using the measured ZX81 shell. Dimensions in mm."""
from pathlib import Path
import sys,math,zipfile,tempfile
from itertools import combinations
import cadquery as cq
import trimesh
import numpy as np
import build as b

OUT=Path(__file__).resolve().parent/'layouts'
OUT.mkdir(exist_ok=True)
box=b.box
# Name, screen tilt, screen front edge Y and Z, Pi and Leonardo (X,Y,Z,yaw).
# Coordinates refer to the local board origins in build.py. A stacked Pi
# uses the existing Waveshare inner mounting pattern instead.
CONFIG={
 'A-low':(8,84,36,(119,142,5.4,180),(94.58,83.34,4.85,180)),
 'B-stack':(24,81,39,None,(44,62,5.0,0)),
 'C-rear':(40,87,44,(144,82.5,21.3,90),(82,96.34,5.1,180)),
 'D-saddle':(25,87,57,(119,142,5.4,180),(125.58,84.84,4.8,180))
}
def placed(items,xyz,rx=0,rz=0):
    def move(s):
        if rz:s=s.rotate((0,0,0),(0,0,1),rz)
        if rx:s=s.rotate((0,0,0),(1,0,0),rx)
        return s.translate(xyz)
    return [(name,move(s),c) for name,s,c in items]

def clearance(name,*dims):
    return (name,box(*dims).val(),None)

def solid(items):
    return cq.Compound.makeCompound([s for _,s,_ in items])

def parts():
    return b.lower(),b.upper(),b.keyboard(),b.pi(),b.leonardo(),b.screen()

def tilted(s,deg,y,z):
    return s.rotate((0,0,0),(1,0,0),deg).translate((0,y,z))

def shell(original,k,deg,y,z):
    # Keep the original keyboard shelf and front towers on the replacement.
    # The rear of the proposed moulding is a 2 mm hood around the display.
    ca=math.cos(math.radians(deg))
    slope=math.tan(math.radians(deg))
    def top(t):return z+(t-y)*slope
    end=y+83*ca
    tail={'A':40,'B':56,'C':43}[k]
    start=70
    if k=='C':start=76
    if k=='B':start=73
    # The common front ends immediately after the membrane and tail opening.
    front=original[0][1].intersect(box(-1,-1,-1,170,71,50).val())
    def profile(points,x,w):
        return b.section(points,x,w)
    outline=[(70,b.seam(70)),(175,b.join1),(175,tail),(end,top(end)),
             (start+2,top(start+2)),(start,b.keys(70)+0.5),(70,b.keys(70))]
    void=[(69,0),(173,0),(173,tail-1),(end-1,top(end-1)-2/ca),
          (start+3.8,top(start+3.8)-2/ca),(start+1.8,b.keys(70)-2.6),(69,b.inner_z(69))]
    hood=profile(outline,0,167).cut(profile(void,2,163))
    # Clear the glass and controller. Glass is flush with the deck surface.
    window=tilted(box(22.2,-0.75,-12,122.6,78.7,15,1.1),deg,y,z)
    hood=hood.cut(window)
    if k=='C':
        hood=hood.cut(box(87,169,19.9,65,8,20.8,1))
    # Slot vents high on the ramp, leaving both flanking rails intact.
    vents=[tilted(box(x,t,-5,8,2.25,8,1),deg,y,z)
           for x in (7,152) for t in range(40,71,5)]
    hood=hood.cut(b.group(vents))
    combined=front.fuse(hood.val()).clean()
    assert combined.isValid() and len(combined.Solids())==1
    return [('Replacement upper',combined,'353b43')]

def saddle(deg,y,z):
    # Reversible display housing shown above the untouched lid.
    pack=[]
    case=box(17,-5,-26,133,87,26,4).cut(box(19,-3,-24,129,83,27,2))
    # Rear cable exit
    case=case.cut(box(102,78,-23.5,35,6,10,0.6))
    b.add(pack,'Screen tray',tilted(case,deg,y,z),'3e474f')
    c=math.cos(math.radians(deg))
    def rail_top(t):return z+(t-y)*math.tan(math.radians(deg))-26/c
    for i,x in enumerate([19.5,142.5]):
        rib=b.section([(99,b.deck(99)),(144,b.deck(144)),(144,rail_top(144)),
                       (99,rail_top(99))],x,5)
        b.add(pack,'Saddle rail '+str(i),rib,'464f56')
    return pack

def assemble(key,stock):
    base,original,keys,pi,leo,lcd=stock
    deg,y,z,rp,ar=CONFIG[key]
    k=key[0]
    top=original if k=='D' else shell(original,k,deg,y,z)
    mount=saddle(deg,y,z) if k=='D' else []
    # Thin highlight around the proposed screen aperture, outside the glass.
    rim=box(20.6,-2.35,0,125.8,81.9,0.65,2.6).cut(
             box(22.2,-0.75,-1,122.6,78.7,3,1.1))
    trim=[('Display reveal',tilted(rim.val(),deg,y,z),'bd513b')]
    # Connector exit and initial bend allowances. Never export these boxes.
    usb_y=47
    usb_length=18 if k=='B' else 23
    pi_boxes=[clearance('USB A',87,usb_y-8,1,usb_length,16,9.5),
              clearance('Power',4.6,-17.25,0.1,12,16,6.3),
              clearance('DSI fold',1.5,17,7.1,11.5,22,7.5)]
    ar_boxes=[clearance('Leonardo USB',-21.9,32.1,0.15,20,12,5.7)]
    display_boxes=[clearance('LCD fold',9,26,-22.68,12,24,8)]
    # Reserve the region directly below the original membrane slot.
    tails=[clearance('Membrane',110,65,9,49,5,9)]
    # Independent sections across the existing expansion mouth. The other
    # ends of the cables are checked separately, without prescribing routes.
    tails.append(clearance('Rear power passage',101,161,6,12,18,7))
    if k=='D':
        tails.append(clearance('Rear DSI passage',122,157,7,23,22,4))
    if k=='C':
        tails.append(clearance('Rear USB return',125,157,6,16,22,10))
    def screen_fit(items):
        if k in ('A','D'):
            items=placed(items,(121,74.8,0),rz=180)
        return placed(items,(23,y+1.2*math.cos(math.radians(deg)),
                             z+1.2*math.sin(math.radians(deg))),deg)
    def pi_fit(items):
        if rp:return placed(items,rp[:3],rz=rp[3])
        return screen_fit(placed(items,(33.9,66,-13),rx=180))
    def ar_fit(items):return placed(items,ar[:3],rz=ar[3])
    bodies={'Base':base,'Lid':top,'Keys':keys,'Pi':pi_fit(pi),
            'Leonardo':ar_fit(leo),'Display':screen_fit(lcd),'Trim':trim}
    if mount:bodies['Saddle']=mount
    spaces=pi_fit(pi_boxes)+ar_fit(ar_boxes)+screen_fit(display_boxes)+tails
    return bodies,spaces

def check(bodies,spaces,detail=False):
    # Exact B-rep intersection on cross-group pairs. Bounding box broad phase.
    groups={k:solid(v) for k,v in bodies.items()}
    groups.update({n:s for n,s,c in spaces})
    bad=[]
    for (ka,sa),(kb,sb) in combinations(groups.items(),2):
        x,y=sa.BoundingBox(),sb.BoundingBox()
        if any(min(getattr(x,t+'max'),getattr(y,t+'max'))-
               max(getattr(x,t+'min'),getattr(y,t+'min'))<1e-6 for t in 'xyz'):continue
        v=sa.intersect(sb).Volume()
        if abs(v)>1e-4:
            bad.append((ka,kb,round(v,4)))
            if detail:
                for name,s,c in bodies.get(ka,[]):
                    if abs(s.intersect(sb).Volume())>1e-4:print('  ',name,kb,flush=True)
                for name,s,c in bodies.get(kb,[]):
                    if abs(s.intersect(sa).Volume())>1e-4:print('  ',ka,name,flush=True)
    return bad

def write_layout(name,items):
    # Use the part names as layer prefixes for the viewer. Clearance solids
    # never enter this function. Pack STEP to keep the four studies small.
    groups=[(key+' / '+n,s,c) for key,group in items.items() for n,s,c in group]
    with tempfile.TemporaryDirectory(dir=OUT) as folder:
        temp=Path(folder)
        (temp/'preview').mkdir()
        (temp/'step').mkdir()
        old=b.ROOT
        try:
            b.ROOT=temp
            b.export(name,groups)
        finally:
            b.ROOT=old
        step=temp/'step'/(name+'.step')
        model=cq.importers.importStep(str(step))
        assert len(model.solids().vals())==sum(len(s.Solids()) for _,s,_ in groups)
        assert model.val().isValid()
        with zipfile.ZipFile(OUT/(name+'.step.zip'),'w',zipfile.ZIP_DEFLATED) as f:
            f.write(step,step.name)
        glb=temp/'preview'/(name+'.glb')
        scene=trimesh.load_scene(glb)
        assert len(scene.geometry)==len(groups)
        # Create in the destination so the preview inherits project permissions.
        (OUT/glb.name).write_bytes(glb.read_bytes())

if __name__=='__main__':
    stock=parts()
    for name in CONFIG:
        if len(sys.argv)>1 and name[0] not in sys.argv[1]:continue
        print(name,flush=True)
        items,reserve=assemble(name,stock)
        hits=check(items,reserve,True)
        assert not hits,hits
        print('Rigid parts and connector allowances clear',flush=True)
        if '--check' not in sys.argv:
            write_layout(name,items)

"""#10 C2 prototype. Integral strap tunnels on a deck-parallel pod."""
import math
import cadquery as cq
import layouts as l
from build import box, deck, section, add, group
from prototype_10 import out, orange, teal

angle=math.degrees(math.atan(.071))
def floor(y): return deck(y)+8.5
def lidline(y): return deck(y) if y<=145 else deck(145)+(39-deck(145))*(y-145)/26
# Locate the front tangent of the tray floor at y=85.
def place(s):
    a=math.radians(angle)
    y=85+5*math.cos(a)-26*math.sin(a)
    return l.tilted(s,angle,y,floor(y)+26/math.cos(a))

def foot():
    return (box(-7.5,-5.5,-5,15,11,5,1.6).edges('<Z').fillet(.7)
            .union(box(-6.7,-4.7,0,13.4,9.4,.5,.75)))

def assembly():
    base,lid,keys,pi,leo,lcd=l.parts()
    p=dict(Base=base,Lid=lid,Keys=keys,Leonardo=l.placed(leo,(125.58,84.84,4.8),rz=180),
           Pi=l.placed(pi,(56.9,67.2,1),rx=180),Display=l.placed(lcd,(23,1.2,14)),
           Saddle=[],Trim=[],Lock=[],Feet=[])
    for key in ('Pi','Display'):
        p[key]=[(n,place(s),c) for n,s,c in p[key]]
    tray=box(17,-5,-26,133,87,40,4).cut(box(19,-3,-24,129,83,40,2))
    tray=tray.cut(box(59,78,-8,17,6,12)).cut(box(146,10,-18,6,57,20))
    tray=tray.cut(group([box(x,y,-27,3.2,16,5,1.5) for x in range(70,130,7) for y in (13,47)]))
    pod=place(tray)
    # Keep raised lettering free. Round both mouths of each integral tunnel.
    for x in (21,130):
        rail=section([(94,lidline(94)),(144,lidline(144)),(146,lidline(146)),(169,lidline(169)),
                      (169,floor(169)+.5),(94,floor(94)+.5)],x,16)
        if x==21:rail=rail.cut(box(20,153,30,18,17,10))
        tunnel=box(x-1,105,36,18,27,2.6).edges('|X').fillet(.6)
        rail=rail.cut(tunnel)
        mouths=[e for e in rail.edges('|Y').vals() if abs(e.Length()-25.8)<.01]
        assert len(mouths)==4
        pod=pod.union(rail.newObject(mouths).fillet(.65))
    assert len(pod.solids().vals())==1
    add(p['Saddle'],'One piece tray and belt tunnels',pod,'414e5d')
    rim=box(19,-3,14,129,83,1,2).cut(box(22,0,13,123,77.2,4,1))
    add(p['Trim'],'Reveal',place(rim),'cf4934')
    # Installed envelope of the elastic, following the underside bevels.
    inside=[(0,36),(167,36),(167,10),(159,0),(8,0),(0,10)]
    outside=[(-1.5,37.5),(168.5,37.5),(168.5,9.47),(159.72,-1.5),(7.28,-1.5),(-1.5,9.47)]
    def wrap(path):return cq.Workplane('XZ',origin=(0,131,0)).polyline(path).close().extrude(25)
    belt=wrap(outside).edges('|Y').fillet(1.5).cut(wrap(inside))
    add(p['Lock'],'25 mm sewn elastic loop',belt,orange)
    for x in (16,151):
        for y in (16,143):
            add(p['Feet'],f'Foot {x} {y}',foot().translate((x,y,0)),teal)
    return p

if __name__=='__main__':
    p=assembly()
    hits=l.check(p,[])
    print(hits,flush=True)
    assert not hits
    l.write_layout('10C2',p)
    foot().translate((0,0,5)).val().exportStl(str(out/'C2-foot.stl'),.02,.1)


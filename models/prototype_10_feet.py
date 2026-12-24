"""Optional C2 rear-foot prototypes. No changes to the C2 tray, front feet or case."""
import cadquery as cq
from prototype_10_c2 import assembly,foot,box,add,l,out,orange,teal

def rear(split):
    # Local origin at the old foot pocket. Forward is negative Y.
    guide=box(-6,-41,-4.5,12,38,4.5,1)
    slot=box(-7,-37.5,-3.25,14,26,2.05).edges('|X').fillet(.35)
    guide=guide.cut(slot)
    if split:
        guide=guide.cut(box(-7,-31,-6,14,13,4))
        tips=[e for e in guide.edges('|X').vals() if any(abs(e.Center().y-y)<.01 for y in (-31,-18))]
        guide=guide.newObject(tips).fillet(.48)
    q=foot().union(guide)
    assert len(q.solids().vals())==1
    return q

def loop():
    # The loaded band rides against the roofs of the two guides.
    def wrap(points):
        return cq.Workplane('XZ',origin=(0,131,0)).polyline(points).close().extrude(25)
    outer=wrap([(-1.5,37.5),(168.5,37.5),(168.5,9.45),(159.77,-2.7),(7.23,-2.7),(-1.5,9.45)])
    inner=wrap([(0,36),(167,36),(167,10),(159,-1.2),(8,-1.2),(0,10)])
    return outer.edges('|Y').fillet(1.5).cut(inner)

if __name__=='__main__':
    base=assembly()
    for k in ['C2S','C2T']:
        p=dict(base,Feet=[],Lock=[])
        q=rear(k=='C2S')
        for x in (16,151):
            add(p['Feet'],f'Front {x}',foot().translate((x,16,0)),teal)
            add(p['Feet'],f'Rear {x}',q.translate((x,143,0)),teal)
        add(p['Lock'],'25 mm elastic',loop(),orange)
        hits=l.check(p,[])
        print(k,hits,flush=True)
        assert not hits
        # Translate the lower run forward to confirm the front stop engages.
        for travel in (.1,.65):
            strip=box(10,106-travel,-2.7,147,25,1.5)
            v=strip.intersect(q.translate((16,143,0))).val().Volume()
            print(travel,v,flush=True)
            assert (v>0.01)==(travel>.5)
        q.translate((0,0,5)).val().exportStl(str(out/(k+'-rear.stl')),.02,.1)
        l.write_layout('10'+k,p)


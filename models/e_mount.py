"""Low-profile Option E mount. All dimensions in millimetres."""
import math
import cadquery as cq
from build import box, deck, section, cyl
from layouts import tilted

angle=math.degrees(math.atan(.071))
def floor(y): return deck(y)+8.5
def lidline(y): return deck(y) if y<=145 else deck(145)+(39-deck(145))*(y-145)/26
# Locate the front tangent of the tray floor at y=85.
def origin():
    a=math.radians(angle)
    y=85+5*math.cos(a)-26*math.sin(a)
    return y,floor(y)+26/math.cos(a)

def place(s):
    return tilted(s,angle,*origin())

def point(y,z):
    a=math.radians(angle)
    y0,z0=origin()
    return y0+y*math.cos(a)-z*math.sin(a),z0+y*math.sin(a)+z*math.cos(a)

def foot():
    return (box(-7.5,-5.5,-5,15,11,5,1.6).edges('<Z').fillet(.7)
            .union(box(-6.7,-4.7,0,13.4,9.4,.5,.75)))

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

def mounted(tray):
    pod=place(tray)
    # Keep raised lettering free. Round both mouths of each integral tunnel.
    for x in (21,130):
        rail=section([(100,lidline(100)),(144,lidline(144)),(146,lidline(146)),(169,lidline(169)),
                      (169,floor(169)+.5),(100,floor(100)+.5)],x,16)
        if x==21:rail=rail.cut(box(20,153,30,18,17,10))
        # Leave the rear panel screws accessible through the runners.
        rail=rail.cut(place(cyl(27 if x==21 else 140,73.2,-40,3.3,15)))
        tunnel=box(x-1,105,36,18,27,2.6).edges('|X').fillet(.6)
        rail=rail.cut(tunnel)
        mouths=[e for e in rail.edges('|Y').vals() if abs(e.Length()-25.8)<.01]
        assert len(mouths)==4
        pod=pod.union(rail.newObject(mouths).fillet(.65))
    assert len(pod.solids().vals())==1
    return pod

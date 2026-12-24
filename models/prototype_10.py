"""Throwaway #10 attachment studies. Run with the project CAD environment."""
import math,sys
from pathlib import Path
import layouts as l
from build import box, cyl, section, add, deck, along_x, group

out = l.OUT = Path(__file__).parent/'prototype-10'
orange, teal, frame = 'ed8537','41b7b0','566676'
def tilt(q):
    return l.tilted(q,25,87,57)

def floor(y):
    return 57+(y-87)*math.tan(math.radians(25))-26/math.cos(math.radians(25))

def slope(q):
    return l.tilted(q,math.degrees(math.atan(.071)),0,deck(0))

def study(k,stock):
    base,lid,keys,pi,leo,lcd=stock
    tray=box(17,-5,-26,133,87,40,4).cut(box(19,-3,-24,129,83,40,2))
    tray=tray.cut(box(59,78,-8,17,6,12)).cut(box(146,10,-18,6,57,20))
    tray=tray.cut(group([box(x,y,-27,3.2,16,5,1.5) for x in range(70,130,7) for y in (13,47)]))
    rim=box(19,-3,14,129,83,1,2).cut(box(22,0,13,123,77.2,4,1))
    parts=dict(Base=base,Lid=lid,Keys=keys,Leonardo=l.placed(leo,(125.58,84.84,4.8),rz=180),
        Pi=l.placed(pi,(56.9,67.2,1),rx=180),Display=l.placed(lcd,(23,1.2,14)),
        Saddle=[],Trim=[],Rails=[],Contact=[],Lock=[])
    for key in ('Pi','Display'):
        parts[key]=[(n,tilt(s),c) for n,s,c in parts[key]]
    add(parts['Saddle'],'Pod',tilt(tray),'39444f')
    add(parts['Trim'],'Reveal',tilt(rim),'cf4934')
    def rail(n,q):add(parts['Rails'],n,q,frame)
    def pad(n,q):add(parts['Contact'],n,q,teal)
    def lock(n,q):add(parts['Lock'],n,q,orange)
    # Thickness normal to the sloping deck.
    t={'A':4,'B':1.5,'C':1.5,'D':3.5}[k]
    def top(y):return deck(y)+t*math.hypot(1,.071)
    for x in (42 if k=='D' else 38,130):
        rib=section([(104,top(104)),(144,top(144)),(144,floor(144)),(104,floor(104))],x-9,18)
        if k=='C':rib=rib.cut(box(0,115,36,167,8,3))
        if k=='B':rib=rib.cut(box(0,119,36,167,13,5))
        rail('Wedge '+str(x),rib)
        if k in 'BC':
            pad('Shoe '+str(x),slope(box(x-8,105,0,16,38,t,1)))
        for y in (112,133):
            n=f'{x}-{y}'
            if k=='A':
                pad('Cover strip '+n,slope(box(x-8, y-7,0,16,14,2,1)))
                lock('Tray strip '+n,slope(box(x-8,y-7,2,16,14,2,1)))
            if k=='D':
                pad('Inner steel '+n,slope(cyl(x,y,-2/math.hypot(1,.071)-1,8,1)))
                pad('Grip film '+n,slope(cyl(x,y,0,7,.5)))
                lock('Magnet '+n,slope(cyl(x,y,.5,7,3)))
    if k=='B':
        rail('Bridge',box(-7,119,36,186,13,5))
        rail('Fixed cheek',box(-7,119,22,5,13,14))
        pad('Fixed liner',box(-2,119,22,2,13,6))
        rail('Threaded cheek',box(174,119,20,5,13,16).cut(along_x(173,125.5,25,2,7)))
        pad('Moving shoe',box(167,119,22,3,13,6))
        lock('Spindle',along_x(170,125.5,25,1.9,13))
        lock('Thumb wheel',along_x(183,125.5,25,7,5))
    if k=='C':
        # One continuous band, shown closed. The cam takes up the free end.
        def band(n,x,z,w,h):lock(n,box(x,116,z,w,6,h))
        band('Top run',-2,36,171,1)
        band('Left return',-2,-1,1,37)
        band('Under case',-2,-2,171,1)
        band('Right tail',168,-1,1,16)
        band('Right anchor',168,25,1,11)
        rail('Cam housing',box(167.5,114,15,5,10,10,1))
        lock('Release lever',box(172.5,115,17,3,8,14,1))
    return {n:p for n,p in parts.items() if p}

if __name__=='__main__':
    stock=l.parts()
    for k in (sys.argv[1] if len(sys.argv)>1 else 'ABCD'):
        p=study(k,stock)
        hits=l.check(p,[])
        print(k,hits,flush=True)
        assert not hits
        l.write_layout('10'+k,p)



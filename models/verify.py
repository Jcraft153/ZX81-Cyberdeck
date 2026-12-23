"""Re-import released solids, test envelopes, check overlaps and inspect shell meshes."""
from pathlib import Path
from itertools import combinations
import cadquery as cq
import trimesh
import numpy as np

ROOT=Path(__file__).parent
# Number of solids and XYZ spans (mm), in CAD coordinates.
expected={
    'zx81-case':(95,[167,175,39]),
    'zx81-lid':(1,[167,175,31.17]),
    'zx81-base':(1,[167,175,20.5]),
    'zx81-keyboard':(93,[159.8,65.09,5.35]),
    'raspberry-pi-3b':(160,[89.08,58.5,19.2]),
    'waveshare-5-dsi':(82,[121,77.2,14.68]),
    'arduino-leonardo':(124,[73.38,53.34,14.4]),
    'display-pi-study':(242,[121,77.2,30.6])
}

def check_posts(lid):
    """Inspect the manufactured features in the exported STEP, independent of build.py."""
    posts=[(18,17,7),(149,17,7),(51,80,15),(27,112,17),
           (149,140,20),(86,150,22),(128,153,22)]
    circles=[(e.arcCenter(),e.radius()) for e in lid.Edges()
             if e.geomType()=='CIRCLE' and e.IsClosed()]
    for x,y,h in posts:
        at_axis=[(c.z,r) for c,r in circles if abs(c.x-x)+abs(c.y-y)<1e-5]
        end,root=sorted(z for z,r in at_axis if abs(r-1)<1e-5)
        assert abs(root-end-h)<1e-5,(x,y,root-end)
        assert any(abs(z-end)+abs(r-2.25)<1e-5 for z,r in at_axis)
        for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
            def inside(length,offset):
                return lid.isInside((x+length*dx-offset*dy,y+length*dy+offset*dx,end+2))
            assert inside(4.24,0) and not inside(4.26,0)
            for sign in [-1,1]:
                assert inside(3,sign*0.49) and not inside(3,sign*0.51)
        print(f'  Lid ({x}, {y})  {root-end:.1f} mm, four ribs OK',flush=True)

def verify(name,count,dims):
    model=cq.importers.importStep(str(ROOT/'step'/(name+'.step')))
    solids=model.solids().vals()
    assert len(solids)==count,(name,len(solids))
    assert all(s.isValid() and s.Volume()>0 for s in solids),name
    if name=='zx81-lid':
        check_posts(solids[0])
    bounds=cq.Compound.makeCompound(solids).BoundingBox()
    spans=np.array([bounds.xlen,bounds.ylen,bounds.zlen])
    assert np.allclose(spans,dims,atol=0.05),(name,spans)
    glb=trimesh.load_scene(ROOT/'preview'/(name+'.glb'))
    assert np.allclose(glb.extents[[0,2,1]]*1000,spans,atol=0.05),name
    # Only check the complete assemblies and the standalone Arduino.
    if name in ('zx81-case','display-pi-study','arduino-leonardo'):
        shapes=[(s,s.BoundingBox()) for s in solids]
        for (a,x),(b,y) in combinations(shapes,2):
            if (min(x.xmax,y.xmax)>max(x.xmin,y.xmin)+0.0001 and
                min(x.ymax,y.ymax)>max(x.ymin,y.ymin)+0.0001 and
                min(x.zmax,y.zmax)>max(x.zmin,y.zmin)+0.0001):
                overlap=a.intersect(b).Volume()
                assert overlap<1e-5,(name,a.Center(),b.Center(),overlap)
    if count==1:
        m=trimesh.load_mesh(ROOT/'stl'/(name+'.stl'))
        assert m.is_watertight and m.is_volume and m.body_count==1
        assert np.allclose(m.extents,spans,atol=0.05)
        assert abs(m.volume/solids[0].Volume()-1)<0.001
    print(name,count,spans.round(3),'OK',flush=True)

if __name__=='__main__':
    for name,(count,dims) in expected.items():
        verify(name,count,dims)


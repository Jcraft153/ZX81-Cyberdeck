"""Render an orthographic model index straight from the GLB triangles."""
from pathlib import Path
import numpy as np
import trimesh
from numba import njit
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from matplotlib import font_manager
P=Path(__file__).parent/'preview'
@njit
def paint(tris,colors,z,img):
    H,W=z.shape
    for k in range(len(tris)):
        t=tris[k]
        x,y,d=t[0]
        u,v,a=t[1]-t[0]
        r,s,b=t[2]-t[0]
        det=u*s-r*v
        if det>=-1.e-7: continue
        for j in range(max(0,int(y+min(0.,v,s))),min(H,int(y+max(0.,v,s))+1)):
            for i in range(max(0,int(x+min(0.,u,r))),min(W,int(x+max(0.,u,r))+1)):
                w=((i-x)*s-(j-y)*r)/det
                q=((j-y)*u-(i-x)*v)/det
                if min(w,q,1-w-q)<-1.e-6: continue
                depth=d+w*a+q*b
                if depth>z[j,i]:
                    z[j,i]=depth
                    img[j,i,:]=colors[k]
def unit(v):return v/np.linalg.norm(v)
def view(name,camera,W,H):
    scene=trimesh.load_scene(P/(name+'.glb'))
    scene.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]))
    m=scene.to_geometry()
    n=unit(np.array(camera))
    right=unit(np.cross([0,0,1 if camera[2]>0 else -1],n))
    rot=np.array([right,np.cross(right,n),n]).T
    vs=m.vertices@rot
    vs-=(vs.min(axis=0)+vs.max(axis=0))/2
    vs*=min((W-80)/np.ptp(vs[:,0]),(H-80)/np.ptp(vs[:,1]))
    vs += [W/2,H/2,0]
    N=m.face_normals@rot
    diffuse=np.clip(N@unit([-0.48,-0.63,0.78]),0,1)
    spec=np.clip(N@unit([-0.26,-0.32,0.95]),0,1)**22
    side=np.clip(N@unit([1.,-0.3,0.1]),0,1)
    col=m.visual.face_colors[:,:3]*(0.57+0.64*diffuse+0.27*side)[:,None]+(18*spec+5*side)[:,None]
    z=np.full((H,W),-1.e5,dtype='float32')
    img=np.zeros((H,W,3),dtype='float32')
    paint(vs[m.faces],col,z,img)
    mask=(z>-1.e4)
    occ=np.zeros_like(z)
    for r in [3,8,16,31]:
        for i,j in [(r,0),(-r,0),(0,r),(0,-r)]:
            delta=np.roll(z,(i,j),axis=(0,1))-z
            occ+=np.clip(delta/r-0.25,0,1)*np.clip(1-delta/(9*r),0,1)
    img *= (1-gaussian_filter(occ,1)*0.048)[:,:,None]
    shade=gaussian_filter(np.roll(mask.astype('float32'),(12,6),axis=(0,1)),13)
    img[~mask]=np.array([247,248,247])-(shade[~mask]*45)[:,None]
    return Image.fromarray(np.clip(img,0,255).astype('uint8'))

def font(size,bold=False):
    return ImageFont.truetype(font_manager.findfont(font_manager.FontProperties(
        family='DejaVu Sans',weight='bold' if bold else 'normal')),size)
def label(x,y,t,size,fill='#202731',bold=False):
    pen.text((x,y),t,font=font(size,bold),fill=fill)
if __name__=='__main__':
    sheet=Image.new('RGB',(1800,1480),'#f7f8f7')
    pen=ImageDraw.Draw(sheet)
    label(56,33,'ZX81  /  CYBERDECK',56,bold=True)
    label(1295,59,'MECHANICAL STUDY     /     01',25,'#9b4036',True)
    pen.line((56,126,1744,126),fill='#30343a',width=3)
    entries=[
        ('zx81-case',[-0.45,-1,1.22],'Sinclair ZX81','Case and detachable membrane'),
        ('zx81-base',[0.45,1,1.75],'Lower shell','Vents, rear slot and screw seats'),
        ('zx81-lid',[-0.5,1,-1.75],'Upper shell','Underside and ribbon opening'),
        ('raspberry-pi-3b',[0.62,-1,1.32],'Raspberry Pi 3 Model B','V1.2 with both heatsinks'),
        ('waveshare-5-dsi',[-0.31,-1,-1.5],'Waveshare 5″ DSI','Controller side and mounting posts'),
        ('arduino-leonardo',[-0.55,-1,1.44],'Arduino Leonardo','Micro USB and keyboard headers')]
    for i,(name,eye,title,subtitle) in enumerate(entries):
        print(name,flush=True)
        x,y=16+590*(i%3),146+614*(i//3)
        sheet.paste(view(name,eye,1160,990).resize((580,495),Image.Resampling.LANCZOS),(x,y))
        label(x+38,y+502,title,31,bold=True)
        label(x+38,y+548,subtitle,24,'#515f68')
    pen.line((56,1384,1744,1384),fill='#a4adb2',width=2)
    label(56,1412,'Individual views scaled to fit. Verify shell dimensions on the original before cutting.',25,'#515f68')
    sheet.save(P/'overview.png')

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
def view(name,camera,W,H,marks=None,framing=None):
    scene=trimesh.load_scene(P/(name+'.glb'))
    scene.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]))
    m=scene.to_geometry()
    n=unit(np.array(camera))
    right=unit(np.cross([0,0,1 if camera[2]>0 else -1],n))
    rot=np.array([right,np.cross(right,n),n]).T
    vs=m.vertices@rot
    centre=(vs.min(axis=0)+vs.max(axis=0))/2
    scale=min((W-80)/np.ptp(vs[:,0]),(H-80)/np.ptp(vs[:,1]))
    if framing is not None:
        target_mm,width_mm=framing
        centre=np.array(target_mm)*.001@rot
        scale=W*1000/width_mm
    vs-=centre
    vs*=scale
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
    plate=Image.fromarray(np.clip(img,0,255).astype('uint8'))
    if marks:
        draw=ImageDraw.Draw(plate)
        for point,t,colour,offset in marks:
            px,py,_=(np.array(point)*0.001@rot-centre)*scale+[W/2,H/2,0]
            draw.ellipse((px-39,py-39,px+39,py+39),outline=colour,width=5)
            draw.text((px+offset[0],py+offset[1]),t,font=font(52,True),fill=colour,
                      anchor='mm',stroke_fill='#232830',stroke_width=5)
    return plate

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

    from build import S,X,post_end,POST_OD,BORE_D,RIB_LENGTH,RIB_WIDTH
    palette={7:'#68ecf1',15:'#ff86f6',17:'#ffdf57',20:'#b0f570',22:'#ff8982'}
    offsets=[(100,54),(-76,84),(-10,106),(-78,-65),(-78,-74),(-70,-72),(-107,-3)]
    marks=[((x,y,post_end(y,h)),str(h),palette[h],offset)
           for (x,y,h),offset in zip(S+X,offsets)]
    sheet=Image.new('RGB',(1260,898),'#f7f8f7')
    pen=ImageDraw.Draw(sheet)
    label(42,26,'ZX81   /   Upper shell',42,bold=True)
    label(868,42,'POST HEIGHTS     /     mm',23,'#9b4036',True)
    pen.line((42,96,1218,96),fill='#30343a',width=2)
    sheet.paste(view('zx81-lid',[-0.5,1,-1.75],1640,1390,marks).resize(
        (820,695),Image.Resampling.LANCZOS),(6,108))
    label(855,139,'Post end view',28,bold=True)
    cx,cy,k=1029,345,31
    outer=POST_OD*k/2
    half=RIB_WIDTH*k/2
    ext=outer+RIB_LENGTH*k
    for a,b in [(ext,half),(half,ext)]:
        pen.rectangle((cx-a,cy-b,cx+a,cy+b),fill='#343e48')
    for radius,col in [(outer,'#343e48'),(BORE_D*k/2,'#f7f8f7')]:
        pen.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),fill=col)
    for i,(key,v) in enumerate([('Bore',BORE_D),('Outer diameter',POST_OD),
                                ('Rib length',RIB_LENGTH),('Rib width',RIB_WIDTH),
                                ('Across ribs',POST_OD+2*RIB_LENGTH)]):
        y=521+49*i
        label(855,y,key,23)
        pen.text((1205,y),f'{v:.1f} mm',font=font(23,True),fill='#202731',anchor='ra')
    pen.line((42,808,1218,808),fill='#a4adb2',width=2)
    label(42,830,'Height runs from the local inside surface to the post tip. Centre positions are estimated.',23,'#515f68')
    sheet.save(P/'lid-posts.png')

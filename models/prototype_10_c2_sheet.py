from pathlib import Path
import tempfile
import render as r
import trimesh
from PIL import Image,ImageDraw
out=Path(__file__).parent/'prototype-10'
r.P=out
sheet=Image.new('RGB',(1500,900),'#f7f8f7')
d=ImageDraw.Draw(sheet)
def panel(name,cam,w,h,x,y,label):
    pic=r.view(name,cam,w*2,h*2)
    sheet.paste(pic.resize((w,h),Image.Resampling.LANCZOS),(x,y+50))
    d.text((x+25,y+8),label,font=r.font(25,True),fill='#273544')
panel('10C2',[.75,-1,.65],800,790,0,30,'C2    /    25 mm elastic loop')
panel('10C2',[1,0,.0001],690,355,806,10,'4.1° deck angle    /    5 mm feet')
with tempfile.TemporaryDirectory(dir=out) as folder:
    sc=trimesh.load_scene(out/'10C2.glb')
    for n in list(sc.geometry):
        if not n.startswith('Saddle'):sc.delete_geometry(n)
    r.P=Path(folder)
    sc.export(str(r.P/'tray.glb'))
    panel('tray',[1,-.48,-.48],690,355,806,450,'Tray underside    /    27 × 2.6 mm slots')
d.line((801,15,801,885),fill='#cdd2d7',width=2)
d.line((802,436,1480,436),fill='#cdd2d7',width=2)
sheet.save(out/'C2.png')

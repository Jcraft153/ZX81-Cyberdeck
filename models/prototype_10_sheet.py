from pathlib import Path
import tempfile
import render as r
import trimesh
from PIL import Image,ImageDraw
out=Path(__file__).parent/'prototype-10'
sheet=Image.new('RGB',(1600,1120),'#e0e4e4')
draw=ImageDraw.Draw(sheet)
with tempfile.TemporaryDirectory(dir=out) as folder:
    r.P=Path(folder)
    for i,(k,name,sub) in enumerate(zip('ABCD',['Interlocking pads','Side clamp','Wraparound strap','Magnetic feet'],['Peel from one end · four patches stay on the lid','Back off the wheel · lift both jaws clear','Open the cam · pull the belt out from under the base','Tip to release · steel discs stay inside the lid'])):
        sc=trimesh.load_scene(out/f'10{k}.glb')
        for n in list(sc.geometry):
            if n.split(' / ')[0] in ('Display','Saddle','Pi','Trim','Leonardo'):
                sc.delete_geometry(n)
            elif k in 'AD' and n.startswith('Rails'):
                sc.delete_geometry(n)
        sc.export(str(r.P/f'{k}.glb'))
        pic=r.view(k,[.60,-1,.83],1600,1020,framing=([84,116,32],239))
        x,y=i%2*800,i//2*560
        draw.rectangle((x,y,x+797,y+557),fill='#f7f8f7')
        sheet.paste(pic.crop((0,60,1600,960)).resize((798,450),Image.Resampling.LANCZOS),(x,y+62))
        draw.text((x+30,y+15),k+'   '+name,font=r.font(30,True),fill='#182636')
        draw.text((x+30,y+516),sub,font=r.font(19),fill='#304459')
sheet.save(out/'Mounts.png')

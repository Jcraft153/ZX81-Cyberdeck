"""#10 optional rear feet. Matched underside and threading views."""
from pathlib import Path
import tempfile,trimesh
import render as r
from PIL import Image,ImageDraw
out=Path(__file__).parent/'prototype-10'
sheet=Image.new('RGB',(1500,900),'#f7f8f7')
d=ImageDraw.Draw(sheet)
with tempfile.TemporaryDirectory(dir=out) as folder:
    r.P=Path(folder)
    for i,(k,title,sub) in enumerate([('C2S','Split slot','Tuck the sewn loop under the two lips.'),('C2T','Closed tunnel','Thread both feet before sewing the loop.')]):
        sc=trimesh.load_scene(out/f'10{k}.glb')
        for name in list(sc.geometry):
            if not name.startswith(('Feet / Rear 151','Lock')):sc.delete_geometry(name)
        x=i*750
        d.text((x+35,20),k+'   /   '+title,font=r.font(34,True),fill='#20303e')
        d.text((x+35,74),sub,font=r.font(23),fill='#3a5065')
        for j in range(2):
            sc.export(str(r.P/'part.glb'))
            pic=r.view('part',[1,-.56,-.65 if not j else -.32],1500,740,framing=([151,125,-2.3],66))
            sheet.paste(pic.resize((750,370),Image.Resampling.LANCZOS),(x,120+j*385))
            for name in list(sc.geometry):
                if name.startswith('Lock'):sc.delete_geometry(name)
        mesh=trimesh.load_mesh(out/f'{k}-rear.stl')
        assert mesh.is_volume and mesh.body_count==1
d.line((750,15,750,885),fill='#bdc7ce',width=2)
sheet.save(out/'Rear-feet.png')

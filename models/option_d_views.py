"""Render the Option D CAD study and package its offline 3D inspector."""
import base64
import tempfile
from pathlib import Path
import zipfile
from PIL import Image,ImageDraw
import trimesh
import render
from render import font
OUT=Path(__file__).parent/'option-d'
GLB=OUT/'D-detailed.glb'

def preview():
    page=Image.new('RGB',(1800,1410),'#f7f8f7')
    pen=ImageDraw.Draw(page)
    ink='#202a33'
    def text(x,y,t,sz=26,col=ink,strong=False):
        pen.text((x,y),t,font=font(sz,strong),fill=col)
    text(48,27,'ZX81   /   Clip-on display',50,strong=True)
    text(1350,48,'OPTION D    /    FIT STUDY',26,'#ac4938',True)
    pen.line((48,108,1752,108),fill=ink,width=3)
    def plate(x,y,w,h,eye,show=None):
        scene=trimesh.load_scene(GLB)
        if show:
            for name in list(scene.geometry):
                if name.split(' / ')[0] not in show.split():
                    scene.delete_geometry(name)
        scene.export(str(render.P/'parts.glb'))
        frame=render.view('parts',eye,w*2,h*2)
        page.paste(frame.resize((w,h),Image.Resampling.LANCZOS),(x,y))
    with tempfile.TemporaryDirectory() as folder:
        render.P=Path(folder)
        plate(20,128,846,590,[.77,-1,.69])
        plate(20,798,846,433,[-.54,1,.45])
        plate(895,132,875,930,[0,-.13,1],'Base Pi Leonardo USB Power Mounts Matrix DSI')
        text(54,718,'01   Complete assembly',29,strong=True)
        text(54,759,'Padded clamp arms grip the original case.',24,'#4c5b64')
        text(54,1232,'02   Rear opening',29,strong=True)
        text(54,1273,'Power and display flex share a removable insert.',24,'#4c5b64')
        text(948,1070,'03   Wiring and board mounts',29,strong=True)
        for i,(col,t) in enumerate([('#db9728','DSI ribbon'),('#2182bb','USB data'),
                                     ('#ce4433','Power input'),('#965130','Keyboard flex')]):
            x=952+(i%2)*355
            y=1140+(i//2)*58
            pen.rounded_rectangle((x,y+4,x+32,y+25),radius=4,fill=col)
            text(x+46,y-4,t,26)
        text(950,1273,'Upper shell and screen hidden for inspection.',24,'#4c5b64')
    pen.line((48,1332,1752,1332),fill='#abb6bc',width=2)
    text(48,1353,'Proposed hardware and cable paths. Confirm the folds, keyboard adapter and clamp fit on the real parts.',25,'#455462')
    page.save(OUT/'assembly.png')

def viewer():
    html=(OUT.parent/'option_d_view.html').read_text(encoding='utf8')
    html=html.replace('__MODEL__',base64.b64encode(GLB.read_bytes()).decode())
    (OUT/'viewer.html').write_text(html,encoding='utf8')
    with zipfile.ZipFile(OUT/'viewer.zip','w',zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('ZX81-D.html',html)
if __name__=='__main__':
    preview()
    viewer()

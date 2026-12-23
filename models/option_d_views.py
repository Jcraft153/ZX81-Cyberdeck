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
        plate(895,132,875,930,[0,-.13,1],'Base Pi Leonardo USB Power Mounts Matrix DSI Relief')
        text(54,718,'01   Complete assembly',29,strong=True)
        text(54,759,'Padded clamp arms grip the original case.',24,'#4c5b64')
        text(54,1232,'02   Rear opening',29,strong=True)
        text(54,1273,'A split channel shields the loop above the power lead.',24,'#4c5b64')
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

def guard_preview():
    page=Image.new('RGB',(1520,960),'#f7f8f7')
    pen=ImageDraw.Draw(page)
    def label(x,y,t,size=24,strong=False,colour='#23333d'):
        pen.text((x,y),t,font=font(size,strong),fill=colour)
    label(42,26,'ZX81   /   Rear ribbon guard',44,True)
    label(1120,42,'OPTION D    /    PAPER FIT',23,True,'#ac4938')
    pen.line((42,100,1478,100),fill='#23333d',width=3)
    with tempfile.TemporaryDirectory() as folder:
        render.P=Path(folder)
        for i,eye in enumerate(([.65,1,.22],[1,.32,.12])):
            scene=trimesh.load_scene(GLB)
            for name in list(scene.geometry):
                layer,part=name.split(' / ',1)
                keep=(layer=='Guard' and not (i and part=='Right cover') or
                      layer=='Relief' or part=='Rear DSI loop' or
                      layer=='Power' and part in ('Two part slot protector','External feed stub'))
                if not keep:scene.delete_geometry(name)
            scene.export(str(render.P/'guard.glb'))
            frame=render.view('guard',eye,1440,1260)
            page.paste(frame.resize((720,630),Image.Resampling.LANCZOS),(20+i*750,118))
    label(42,754,'01    Closed channel',30,True)
    label(792,754,'02    Right cover removed',30,True)
    label(42,805,'Both halves slide sideways after the tape comes off.')
    label(792,805,'Two soft-lined bridges hold the amber strip.')
    pen.line((42,875,1478,875),fill='#abb6bc',width=2)
    label(42,900,'The tray, its fixed upper jaw and the case are hidden. Test grip and access with paper before fitting a live cable.',22)
    page.save(OUT/'guard.png')

def viewer(out=OUT,glb=GLB,option='D'):
    html=(OUT.parent/'option_d_view.html').read_text(encoding='utf8')
    html=html.replace('__OPTION__',option).replace('__MODEL__',base64.b64encode(glb.read_bytes()).decode())
    (out/'viewer.html').write_text(html,encoding='utf8')
    with zipfile.ZipFile(out/'viewer.zip','w',zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(f'ZX81-{option}.html',html)
if __name__=='__main__':
    preview()
    guard_preview()
    viewer()

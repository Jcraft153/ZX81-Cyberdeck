"""Generate the module inspection sheet and offline viewer."""
from pathlib import Path
import tempfile
import trimesh
from PIL import Image, ImageDraw

import render
from option_d_views import viewer

OUT = Path(__file__).parent/'option-e'
GLB = OUT/'E-module.glb'


def preview():
    page = Image.new('RGB', (1600, 1270), '#f7f8f7')
    pen = ImageDraw.Draw(page)
    def text(x, y, line, size=23, bold=False, color='#24333e'):
        pen.text((x,y),line,font=render.font(size,bold),fill=color)

    def view(x,y,w,h,eye,layers=None,detail=False):
        scene = trimesh.load_scene(GLB)
        if layers:
            for name in list(scene.geometry):
                layer, part = name.split(' / ',1)
                if (layer not in layers or
                    (layer=='Fasteners' and not part.startswith(('Pi ','Panel ','25 mm'))) or
                    (detail and layer in ('Pi','Display') and 'DSI' not in part)):
                    scene.delete_geometry(name)
        scene.export(str(render.P/'module.glb'))
        image = render.view('module',eye,2*w,2*h)
        page.paste(image.resize((w,h),Image.Resampling.LANCZOS),(x,y))

    text(42,28,'ZX81   /   Removable Pi and display',45,True)
    text(1240,47,'OPTION E    /    FIT STUDY',22,True,'#a3422c')
    pen.line((42,104,1558,104),fill='#24333e',width=3)
    with tempfile.TemporaryDirectory() as folder:
        render.P = Path(folder)
        view(16,119,810,543,[1,-1,.73])
        view(840,119,735,543,[0,-.1,-1],{'Display','Pi','DSI','Relief','Fasteners'})
        view(20,767,794,365,[.35,-1,-2])
        view(862,767,700,365,[-.48,-1,-.46],{'Display','Pi','DSI','Relief'},True)
    text(46,665,'01    Both shells stay intact',29,True)
    text(46,709,'The tray follows the 4.1° slope of the cover.')
    text(875,665,'02    Tray hidden',29,True)
    text(875,709,'The Pi mounts to the four inner screen bosses.')
    text(46,1135,'03    25 mm elastic and split rear feet',27,True)
    text(875,1135,'04    Internal DSI return',27,True)
    pen.line((42,1195,1558,1195),fill='#a0b0b4',width=2)
    text(43,1210,'43.95 mm between socket faces. A 50 mm ribbon leaves 6.05 mm for both insertions and slack. Verify on paper first.',22)
    render.P = OUT
    rear = render.view('E-module',[0,1,.071],2200,680,framing=([83.5,170,65],156))
    rear.resize((1100,340),Image.Resampling.LANCZOS).save(OUT/'rear-ports.png')
    page.save(OUT/'assembly.png')


if __name__ == '__main__':
    viewer(OUT, GLB, 'E')
    preview()

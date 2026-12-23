"""Illustrate the exported layouts and package the self-contained 3D viewer."""
import base64,json,zipfile,struct
from pathlib import Path
from PIL import Image, ImageDraw
import tempfile
import trimesh
import render as r
OUT=Path(__file__).parent/'layouts'
names=['A-low','B-stack','C-rear','D-saddle']
titles=['Low deck','Display stack','Rear access','Clip-on display']
pitch=[8,24,40,25]
notes=['Flat Pi behind the keys','Pi on the screen posts','Pi raised to the rear opening','Original upper and lower shells']
lower=['Leonardo under the keys','Leonardo left of centre','Leonardo along the left side','Screen sits above the original lid']
def draw():
    sheet=Image.new('RGB',(2080,1415),'#f7f8f7')
    pen=ImageDraw.Draw(sheet)
    def text(x,y,t,sz=25,bold=False,c='#242b30'):
        pen.text((x,y),t,font=r.font(sz,bold),fill=c)
    text(47,25,'ZX81   /   Layout studies',53,True)
    text(1430,52,'5″ DSI     +     Pi 3B     +     Leonardo',29,True,'#455463')
    pen.line((48,112,2030,112),fill='#30343a',width=3)
    with tempfile.TemporaryDirectory() as folder:
        r.P=Path(folder)
        for i,key in enumerate(names):
            print(key,flush=True)
            p=OUT/(key+'.glb')
            scene=trimesh.load_scene(p)
            x=28+i*511
            text(x+22,149,key[0],34,True,'#ad4734')
            text(x+70,149,titles[i],34,True)
            text(x+22,201,f'{pitch[i]}° tilt    /    {scene.extents[1]*1000:.0f} mm high',26,False,'#4c5761')
            (r.P/'full.glb').write_bytes(p.read_bytes())
            for layer in list(scene.geometry):
                if layer.split(' / ')[0] not in ['Base','Pi','Leonardo']:
                    scene.delete_geometry(layer)
            scene.export(str(r.P/'inside.glb'))
            for m,eye,yt,h in [('full',[.54,-1,.78],265,436),('inside',[0,-.06,1],785,446)]:
                frame=r.view(m,eye,1000,2*h)
                sheet.paste(frame.resize((500,h),Image.Resampling.LANCZOS),(x,yt))
            text(x+19,1244,notes[i],23,True)
            text(x+19,1283,lower[i],23,False,'#455463')
    pen.line((48,716,2030,716),fill='#a5acae',width=2)
    text(48,739,'INSIDE   /   Cover and display hidden',24,True)
    text(1360,739,'Rear ports at top   ·   Keyboard at bottom',24,False,'#4c5761')
    pen.line((48,1337,2030,1337),fill='#a5acae',width=2)
    text(48,1360,'A–C use a replacement lid and the original base. D keeps both halves intact. Heights include the display. Mounts are provisional.',24)
    sheet.save(OUT/'comparison.png')
def viewer():
    payload=[]
    for key in names:
        glb=(OUT/(key+'.glb')).read_bytes()
        info=json.loads(glb[20:20+struct.unpack_from('<I',glb,12)[0]])
        # Browser reads the CAD vertices directly, before the single common
        # node transform from millimetres/Z-up to metres/Y-up.
        assert all(n.get('matrix')==info['nodes'][0]['matrix'] for n in info['nodes'])
        assert all(m['name'].split(' / ')[0] in
                   ('Base','Keys','Lid','Display','Trim','Saddle','Pi','Leonardo')
                   for m in info['meshes'])
        payload.append(base64.b64encode(glb).decode())
    template=(OUT.parent/'viewer_template.html').read_text(encoding='utf8')
    html=template.replace('__GLB_DATA__',json.dumps(payload))
    (OUT/'viewer.html').write_text(html,encoding='utf8')
    with zipfile.ZipFile(OUT/'viewer.zip','w',zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('ZX81-layouts.html',html)

if __name__=='__main__':
    draw()
    viewer()

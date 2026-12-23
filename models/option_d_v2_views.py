"""Render the CAD assembly and bundle the repository viewer for offline use."""
import base64
from pathlib import Path
import tempfile
import zipfile

from PIL import Image, ImageDraw
import trimesh

import render

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'models'/'option-d-v2'
GLB = OUT/'D-v2.glb'


def viewer():
    html = (ROOT/'index.html').read_text(encoding='utf8')
    css = (ROOT/'viewer/style.css').read_text(encoding='utf8')
    js = (ROOT/'viewer/viewer.js').read_text(encoding='utf8')
    encoded = base64.b64encode(GLB.read_bytes()).decode()
    blob = f"""const raw = Uint8Array.from(atob('{encoded}'), ch => ch.charCodeAt(0));
    window.embeddedModel = {{key:'D-v2', url:URL.createObjectURL(new Blob([raw], {{type:'model/gltf-binary'}}))}};
    """
    html = html.replace('<link rel="stylesheet" href="viewer/style.css" />',
                        '<style>'+css+'nav, #versions {display:none} article {margin-top:22px}</style>')
    html = html.replace('3D layout studies', 'Option D-v2').replace('id="download" download',
                        'id="download" download="D-v2.glb"')
    html = html.replace('<script src="viewer/viewer.js"></script>', '<script>'+blob+js+'</script>')
    (OUT/'viewer.html').write_text(html, encoding='utf8')
    with zipfile.ZipFile(OUT/'viewer.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('ZX81-D-v2.html', html)


def preview():
    page = Image.new('RGB', (1800, 1470), '#f7f8f7')
    pen = ImageDraw.Draw(page)
    ink, muted, accent = '#202e3b', '#485b68', '#ab432d'

    def label(x, y, t, size=24, bold=False, colour=ink):
        pen.text((x, y), t, font=render.font(size, bold), fill=colour)

    def plate(x, y, w, h, eye, layers='', omit=(), framing=None):
        scene = trimesh.load_scene(GLB)
        for n in list(scene.geometry):
            layer, part = n.split(' / ', 1)
            if (layers and layer not in layers.split()) or part.startswith(omit):
                scene.delete_geometry(n)
            elif layers and part == 'Rear DSI loop':
                # Stop at the start of the rear upturn in the plan.
                world, _ = scene.graph[n]
                mesh = scene.geometry[n]
                xyz = trimesh.transform_points(mesh.vertices, world)
                mesh.update_faces((xyz[mesh.faces, 2] >= -.1921).all(axis=1)
                                  & (xyz[mesh.faces, 1] < .03).all(axis=1))
                mesh.remove_unreferenced_vertices()
        scene.export(str(render.P/'detail.glb'))
        frame = render.view('detail', eye, w*2, h*2, framing=framing)
        page.paste(frame.resize((w, h), Image.Resampling.LANCZOS), (x, y))

    label(49, 28, 'ZX81   /   Flush side ports', 50, True)
    label(1284, 48, 'OPTION D-v2    /    FIT STUDY', 26, True, accent)
    pen.line((48, 109, 1752, 109), fill=ink, width=3)
    with tempfile.TemporaryDirectory() as folder:
        render.P = Path(folder)
        plate(28, 121, 848, 607, [-1, .22, .53])
        plate(900, 130, 870, 955, [0, 0.03, 1],
              'Base Pi Mounts Leonardo Matrix USB Power HDMI LAN USB1 USB2 DSI Insert Relief Carrier',
              ('Panel ', 'Tray flex'))
        plate(47, 871, 807, 340, [-1, 0, .055], framing=((0, 106, 16), 90))
    label(48, 727, '01   Side access and protected DSI', 29, True)
    label(48, 774, 'HDMI and power fit beside the guard in the rear slot.', 23, False, muted)
    label(48, 1258, '02   Three enlarged side openings', 27, True)
    label(48, 1303, 'Ethernet at left. USB-A on either side of the blank.', 23, False, muted)
    label(937, 1094, '03   Pi shifted 25 mm to the left', 29, True)
    label(937, 1140, 'Rear edge down. The sockets sit on an internal carrier.', 23, False, muted)
    for i, (colour, title) in enumerate([('f2b745', 'DSI'), ('d04432', 'Power'), ('50b878', 'Ethernet'),
                                       ('16bbcf', 'USB front'), ('7590ef', 'USB rear'), ('b680df', 'HDMI')]):
        x, y = 938+262*(i%3), 1202+58*(i//3)
        pen.rounded_rectangle((x, y+3, x+31, y+26), radius=4, fill='#'+colour)
        label(x+44, y, title, 23)
    pen.line((48, 1373, 1752, 1373), fill='#99aaae', width=2)
    label(48, 1398, 'Fit check', 25, True, accent)
    label(300, 1398, 'Test the 0.8 mm strips beside the round opening on a mock-up before cutting either shell.', 24, False, muted)
    page.save(OUT/'assembly.png')


if __name__ == '__main__':
    viewer()
    preview()

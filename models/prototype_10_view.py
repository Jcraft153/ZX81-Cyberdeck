"""Build the offline #10 comparison from the existing layout viewer."""
import json,base64,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'models/prototype-10'
options=[
['Interlocking pads',25,104.4,'Press four pairs of 16 × 14 mm strips together. To release, support the lid and peel up one end of the pod. Four teal patches stay on the cover.','Test adhesive on scrap first. Check for residue, lifting at the edges and flex during removal.'],
['Side clamp',25,104.4,'Seat the fixed left jaw, then snug the orange wheel against the right side. The two padded rails carry the weight. Back off the wheel and lift everything away.','Check the left jaw above the TV opening. Limit pressure on the thin side walls and leave room for the USB plug.'],
['Wraparound strap',25,106.4,'Thread a 6 mm belt through both rails and under the base. Pull it tight in the right cam buckle. Flip the orange lever and feed the tail back out to release.','The band adds 2 mm underneath. Check foot height, rocking and the narrow gap between the left openings.'],
['Magnetic feet',25,104.4,'Bond four steel discs inside the lid once. Four magnets pull through the plastic onto thin grip pads. Tilt up one edge to release. The outside stays bare.','Open the shell for installation. Test shear and pull through the 2 mm skin plus film and adhesive. Check the keyboard tails.']]
options.append(['Elastic loop',4.1,89.6,'Thread 25 mm elastic through the two slots in the tray bottom, then sew the ends together. Stretch the loop over the case from the rear to fit or remove it.','The band covers the left jack at Y 110 and part of the TV opening. The feet leave 3.5 mm under the band. Check stretch, marks and USB clearance under load.'])
keys=['A','B','C','D','C2']
feet='--feet' in sys.argv
if feet:
    keys=['C2','C2S','C2T']
    options=[options[-1],
        ['Split slot',4.1,89.6,'Pinch the slack elastic and tuck its edges under the two rounded lips on each rear foot. To release, lift the base and work the edges out through the centre gap.','Try this first with the sewn loop. Check whether a sideways twist can peel the band out or lift a foot from its shallow pocket.'],
        ['Closed tunnel',4.1,89.6,'Feed the elastic through both rear feet before sewing the loop. The front wall catches the band if it moves toward the keyboard.','The feet stay threaded onto the pod. To lift it off, release both rear feet from the case or open the seam. Check foot retention first.']]
html=(root/'index.html').read_text(encoding='utf8')
css=(root/'viewer/style.css').read_text()
html=html.replace('<link rel="stylesheet" href="viewer/style.css" />','''<style>'''+css+'''
nav{grid-template-columns:repeat(5,1fr)}body{padding-bottom:78px}
#bar{position:fixed;bottom:12px;left:50%;transform:translateX(-50%);background:#17202a;color:white;display:flex;align-items:center;gap:14px;padding:6px;border-radius:28px;box-shadow:0 4px 16px #0004;white-space:nowrap;z-index:10}
#bar button{border-radius:50%;color:white;background:#344353;width:36px;padding:6px}
@media(max-width:700px){nav{grid-template-columns:repeat(2,1fr)}}
</style>''')
html=html[:html.index('      <a href="#E"')]+''.join(f'<a href="#{k}"><b>{k}</b> {o[0]}</a>' for k,o in zip(keys,options))+html[html.index('</nav>'):]
html=html.replace('Mechanical studies &nbsp; / &nbsp; 3D','Prototype #10 · Option E mounts').replace('3D layout studies','Mount studies #10').replace('Rotate with arrow keys','Drag to rotate').replace('Right-drag to pan','Right-drag to pan · Unplug power and USB before release')
js=(root/'viewer/viewer.js').read_text(encoding='utf8')
js='const data='+json.dumps(options)+';\n'+js[js.index('const paths'):]
js=js.replace('index === 3 ? "Original" : "Replacement"','"Original"').replace('key !== "D" && key !== "E"','true').replace('pod = key === "E"','pod = false').replace('key !== "D" && key !== "D-layout"','true')
js=js.replace('Concept · mounts and cables omitted','Orange · retention   /   Teal · contact').replace('["Closed", "Inside", "Electronics", "Exploded"]','["Fitted", "On cover", "Mount only", "Exploded"]')
js=js.replace('!["Base", "Pi", "Leonardo"].includes','!["Base","Lid","Keys","Contact","Rails","Lock"].includes').replace('!["Pi", "Leonardo", "Display"].includes','!["Rails","Contact","Lock"].includes')
js=js[:js.index('        lift = {')]+'''        lift = {Pi:80,Display:80,Trim:80,Saddle:80};
'''+js[js.index('      } else {\n        if (!active'):]
js=js.replace('? 345','? 292').replace('mode === 3 ? 108 : mode === 1 ? 17','mode === 3 ? 88 : mode === 1 ? 26').replace('camera(0.48, 0.57)','camera(0.91, 0.32)').replace('ArrowLeft: [-0.1, 0, 0],','').replace('ArrowRight: [0.1, 0, 0],','')
js=js.replace('window.embeddedModel?.url ?? "models/" + paths[key] + ".glb"','models[key]').replace('id("download").href = url;', 'id("download").href = url; id("download").download="10"+key+".glb";')
js=js.replace('"ABCDE".indexOf(key[0])','keys.indexOf(key)').replace('rearPorts ? key : key[0]','key')
js=js.replace('"Keys","Contact"','"Keys","Feet","Contact"').replace('if (mode === 2 && !["Rails","Contact","Lock"].includes(m.group))','if (mode === 2 && !(index === 4 ? ["Saddle"] : ["Rails","Contact","Lock"]).includes(m.group))')
js=js.replace('const names = layout','const names = index === 4 ? ["Fitted","Band path","Tray slots","Exploded"] : layout')
js=js.replace('if (keepCamera) draw();','if (index===4 && mode===2) {pan=[0,0]; camera(1.04,-0.51,1.32);} else if (keepCamera) draw();')
js=js.replace('id("rear").onclick =','id("side").onclick = () => {pan=[0,0];camera(Math.PI/2,0,1.1)}; id("rear").onclick =')
html=html.replace('<button id="rear">','<button id="side">Side</button><button id="rear">')
js=js[:js.index('function route()')]+'''
const keys=["A","B","C","D","C2"];
let current;
function show(key){
 current=keys.includes(key)?key:"C2";
 const url=new URL(location.href);
 url.searchParams.set("variant",current);
 try{history.replaceState(null,"",url)}catch{}
 id("choice").textContent=current+" · "+data[keys.indexOf(current)][0];
 selectModel(current);
}
document.querySelectorAll("nav a").forEach(a=>a.onclick=e=>{e.preventDefault();show(a.hash.slice(1))});
function cycle(dir){show(keys[(keys.indexOf(current)+dir+5)%5])}
window.addEventListener("keydown",e=>{
 if(e.target.matches("input,textarea")||e.target.isContentEditable||e.altKey||e.ctrlKey||e.metaKey)return;
 if(["ArrowLeft","ArrowRight"].includes(e.key)){e.preventDefault();cycle(e.key==="ArrowLeft"?-1:1)}
});
show(new URLSearchParams(location.search).get("variant")||"C2");
'''
if feet:
    html=html.replace('repeat(5,1fr)','repeat(3,1fr)').replace('Option E mounts','Optional rear feet').replace('Option E mounts','C2 rear feet')
    js=js.replace('["A","B","C","D","C2"]',json.dumps(keys)).replace('dir+5)%5','dir+3)%3').replace('||"C2"','||"C2S"')
    js=js.replace('index === 4 ? ["Fitted","Band path","Tray slots","Exploded"]','true ? ["Underside","Band path","Rear foot","Fitted"]')
    js=js.replace('index === 4 ? ["Saddle"]','true ? ["Feet"]').replace('mode === 3 ? lift[m.group] || 0 : 0','0')
    js=js.replace('if (index===4 && mode===2) {pan=[0,0]; camera(1.04,-0.51,1.32);} else if (keepCamera) draw();','if (keepCamera) draw();')
    js=js.replace('camera(0.91, 0.32);','camera(...[[0.35,-1.12,1],[0.6,-0.8,1],[1.24,-0.48,1],[0.91,0.32,1]][mode]);').replace('preset(i, layout)','preset(i, false)')
    js=js.replace('mode === 3 ? 88 : mode === 1 ? 26','mode === 2 ? -2 : mode === 3 ? 38 : mode === 1 ? 18').replace('83.5,\n        87.5,','mode===2 ? 151 : 83.5,\n        mode===2 ? 125 : 87.5,')
    js=js.replace('? 292','? 240').replace(': 240',': mode===2 ? 57 : 240')
    js=js.replace('Orange · retention   /   Teal · contact','Orange · elastic   /   Teal · feet')
models={k:'data:model/gltf-binary;base64,'+base64.b64encode((out/f'10{k}.glb').read_bytes()).decode() for k in keys}
html=html[:html.index('<script src=')]+'''<div id="bar"><button aria-label="Previous" onclick="cycle(-1)">←</button><span id="choice"></span><button aria-label="Next" onclick="cycle(1)">→</button></div>
<script>const models='''+json.dumps(models)+';\n'+js+'</script></html>'
(out/('Rear-feet.html' if feet else 'Compare.html')).write_text(html,encoding='utf8')



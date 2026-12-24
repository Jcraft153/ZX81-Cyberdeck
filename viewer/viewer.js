const data = [
  [
    "Low deck",
    8,
    48,
    "The Pi lies flat behind the keyboard. The Leonardo sits under the left half of the keys. This keeps the original footprint and adds about 9 mm in height.",
    "Check the low header clearance and airflow over the bottom vents. The Pi sockets face inward.",
  ],
  [
    "Display stack",
    24,
    73,
    "The Pi fastens face down behind the screen. The Leonardo sits beneath its front edge, leaving more of the base free.",
    "The right side needs a short USB plug. In the Inside view the green underside of the Pi faces you.",
  ],
  [
    "Rear access",
    40,
    97,
    "The raised Pi points its USB and Ethernet sockets towards the rear. The Leonardo lies on the left.",
    "A new rear opening is in the replacement lid. The keyboard USB lead may need to loop back through the expansion slot.",
  ],
  [
    "Clip-on display",
    25,
    92,
    "Both original shells stay in use. The screen sits in an external tray above the lid, with the Leonardo shifted to the right inside.",
    "Check the display ribbon length and the bend through the original rear opening. Clip retention still needs design work.",
  ],
];

const paths = {
  A: "layouts/A-low",
  B: "layouts/B-stack",
  C: "layouts/C-rear",
  "D-layout": "layouts/D-saddle",
  D: "option-d/D-detailed",
  "D-v2": "option-d-v2/D-v2",
  E: "option-e/E-module",
};
const common = [
  ["Base", "Lower shell"],
  ["Lid Keys", "Lid and OEM keyboard"],
  ["Saddle Trim", "Tray and bezel"],
  ["Display", "Touchscreen"],
  ["Pi Leonardo", "Pi and Leonardo"],
  ["Mounts Fasteners", "Mounting hardware"],
  ["USB", "USB data", "#2182bb"],
  ["DSI", "DSI ribbon", "#d89523"],
  ["Power", "Power and insert", "#d04432"],
  ["Matrix", "Keyboard adapter", "#a45328"],
  ["Relief", "Padded bridges"],
  ["Left", "Left cover"],
  ["Right", "Right cover"],
];
const moduleLayers = common.slice();
moduleLayers[4] = ["Pi", "Pi 3B"];
moduleLayers[8] = ["Power", "Power input", "#d04432"];
moduleLayers[10] = ["Relief", "Foam rest"];
moduleLayers[11] = ["Insert", "Rear insert"];
moduleLayers[12] = ["Leonardo", "Leonardo"];
moduleLayers.push(["Elastic", "Elastic loop", "#ed8537"], ["Feet", "Feet", "#41b7b0"]);
const rearLayers = [
  ...common,
  ["Insert", "Split insert"],
  ["Carrier", "Internal side carrier"],
  ["LAN", "Ethernet", "#50b878"],
  ["USB1", "USB-A · front", "#16bbcf"],
  ["USB2", "USB-A · rear", "#7590ef"],
  ["HDMI", "HDMI adapter", "#b680df"],
];
rearLayers[6] = ["USB", "Leonardo USB", "#2182bb"];
rearLayers[8] = ["Power", "Power lead", "#d04432"];
let pod,
  rearPorts,
  layout,
  index,
  settings,
  nav = [],
  switches = [],
  request;
const id = (s) => document.getElementById(s),
  canvas = id("model"),
  msg = id("msg");
const gl = canvas.getContext("webgl2", { antialias: true, alpha: true });
if (!gl) {
  msg.textContent =
    "WebGL 2 is unavailable. Download the GLB to inspect it locally.";
}
function renderer() {
  const program = gl.createProgram();
  function shader(type, source) {
    let s = gl.createShader(type);
    gl.shaderSource(s, source);
    gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS))
      throw Error(gl.getShaderInfoLog(s));
    gl.attachShader(program, s);
  }
  shader(
    gl.VERTEX_SHADER,
    `#version 300 es
layout(location=0) in vec3 pos;
uniform vec3 eye, rightward, up, centre;
uniform vec2 scale,pan;
uniform float dz;
out vec3 v;
out vec2 sectionYZ;
void main(){
sectionYZ=pos.yz;
vec3 p=pos-centre+vec3(0,0,dz);
v=vec3(dot(p,rightward),dot(p,up),dot(p,eye));
gl_Position=vec4(v.xy*scale+pan,-v.z/430.,1.);
}`,
  );
  shader(
    gl.FRAGMENT_SHADER,
    `#version 300 es
precision highp float;
in vec3 v;
in vec2 sectionYZ;
uniform bool rearSection;
uniform vec3 paint;
out vec4 outColor;
void main(){
if(rearSection && (sectionYZ.x < 170. || sectionYZ.y > 28.)) discard;
vec3 n=normalize(cross(dFdx(v),dFdy(v)));
float l=max(dot(n,normalize(vec3(-.4,.75,.72))),0.);
float rim=max(dot(n,normalize(vec3(.8,.2,.15))),0.);
float shine=pow(max(dot(n,normalize(vec3(-.24,.4,1.))),0.),18.);
outColor=vec4(paint*(.56+.63*l+.23*rim)+vec3(.073*shine+.025*rim),1.);
}`,
  );
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS))
    throw Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  gl.enable(gl.DEPTH_TEST);
  const u = (n) => gl.getUniformLocation(program, n);
  let parts = [],
    mode = 0,
    az = 0.48,
    el = 0.57,
    zoom = 1;
  function unpack(data) {
    const v = new DataView(data),
      len = v.getUint32(12, true),
      info = JSON.parse(
        new TextDecoder().decode(new Uint8Array(data, 20, len)),
      );
    const read = (i) => {
      const a = info.accessors[i],
        b = info.bufferViews[a.bufferView],
        T = { 5121: Uint8Array, 5125: Uint32Array, 5126: Float32Array }[
          a.componentType
        ];
      return new T(
        data,
        28 + len + (b.byteOffset || 0) + (a.byteOffset || 0),
        a.count * { VEC3: 3, VEC4: 4, SCALAR: 1 }[a.type],
      );
    };
    return info.meshes.map((m) => {
      const p = m.primitives[0],
        pts = read(p.attributes.POSITION),
        idx = read(p.indices),
        rgb = read(p.attributes.COLOR_0);
      const buffers = [];
      const vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      for (const [target, arr] of [
        [gl.ARRAY_BUFFER, pts],
        [gl.ELEMENT_ARRAY_BUFFER, idx],
      ]) {
        const buffer = gl.createBuffer();
        buffers.push(buffer);
        gl.bindBuffer(target, buffer);
        gl.bufferData(target, arr, gl.STATIC_DRAW);
      }
      gl.enableVertexAttribArray(0);
      gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
      return {
        buffers,
        vao,
        name: m.name.split(" / ")[1],
        group: m.name.split(" / ")[0],
        rgb: [rgb[0] / 255, rgb[1] / 255, rgb[2] / 255],
        count: idx.length,
      };
    });
  }

  let pan = [0, 0],
    dragButton = 0;
  function inspections(pod) {
    return pod
      ? [
          [
            "Elastic-mounted Pi and screen",
            "A 25 mm elastic loop runs through the 4.1° tray and split rear feet. Select Strap and feet to inspect the underside.",
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
            0.88,
            0.52,
          ],
          [
            "USB return",
            "The blue cable runs from the Leonardo through the rear insert to the right-hand Pi port. The Pi is hidden.",
            [0, 5, 6, 9, 11, 12],
            0,
            1.4,
          ],
          [
            "Behind the display",
            "The Pi uses the four inner bosses. Enable the tray and select Rear to inspect HDMI, 3.5 mm AV and power access.",
            [3, 4, 5, 7, 8, 10],
            -0.3,
            -1,
          ],
          [
            "Module removal",
            "Unplug USB and power. Free the elastic from both split feet and stretch it clear of the base. The Pi, screen and DSI loop lift together. Elastic is hidden.",
            [0, 1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 14],
            0.77,
            0.37,
          ],
          [
            "Internal return",
            "One smooth return joins the sockets. The 50 mm flex must accommodate both insertions, stiffeners and bend limits.",
            [3, 4, 7, 10],
            -0.32,
            -0.43,
          ],
          ["Strap and feet", "The split slots catch the band toward the keyboard. Hide the lower shell to inspect the guides. Foot fixings are pending measurement.", [0, 1, 2, 13, 14], 0.35, -1.13],
        ]
      : [
          [
            "Closed case",
            "The display sits on cushioned rails at 25°. Select DSI guard to inspect the protected rear loop.",
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
            0.55,
            0.56,
          ],
          [
            "Inside the base",
            "Follow the amber ribbon to the padded bridge above the power lead. The diagonal fold needs a paper trial.",
            [0, 4, 5, 6, 7, 8, 9, 10],
            0,
            1.39,
          ],
          [
            "Tray underside",
            "The service opening exposes the panel latch. Check tool access with the tray clamped in place.",
            [2, 3, 5, 7, 10],
            -0.54,
            -0.8,
          ],
          [
            "Hardware stack",
            "The assemblies are separated vertically. Cables and the rear guard stay in their fitted positions when enabled.",
            [0, 1, 2, 3, 4, 5],
            0.65,
            0.34,
          ],
          [
            "Rear channel",
            "Toggle the left and right covers to inspect the loop between the two padded bridges. Bend limits are unverified.",
            [0, 1, 2, 3, 7, 8, 10, 11],
            2.1,
            0.12,
          ],
        ];
  }

  function preset(i, keepCamera = false) {
    mode = i;
    nav.forEach((b, k) => b.setAttribute("aria-pressed", k === i));
    if (layout) {
      const [title, angle, height, desc, issue] = data[index];
      const labels = {
        title,
        desc,
        issue,
        tilt: angle + "°",
        height: height + " mm",
        lid: index === 3 ? "Original" : "Replacement",
      };
      for (const [key, value] of Object.entries(labels))
        id(key).textContent = value;
      if (keepCamera) draw();
      else {
        pan = [0, 0];
        camera(0.48, 0.57);
      }
    } else {
      const [title, desc, show, a, e] = settings[i];
      id("title").textContent = title;
      id("desc").textContent = desc;
      switches.forEach((s, k) => (s.checked = show.includes(k)));
      pan = [0, 0];
      camera(a, e);
    }
  }
  function draw() {
    if (!parts.length) return;
    const span = layout
      ? mode === 3
        ? 345
        : 240
      : (rearPorts ? [275, 222, 225, 349, 128, 89, 89]
        : pod ? [270, 252, 245, 312, 68, 233] : [271, 243, 225, 349, 114])[mode];
    const w = canvas.width,
      h = canvas.height,
      sz = (2 * Math.min(w, h) * zoom) / span;
    gl.viewport(0, 0, w, h);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    const ca = Math.cos(az),
      sa = Math.sin(az),
      ce = Math.cos(el),
      se = Math.sin(el);
    gl.uniform3f(u("eye"), sa * ce, -ca * ce, se);
    gl.uniform3f(u("up"), -sa * se, ca * se, ce);
    gl.uniform3f(u("rightward"), ca, sa, 0);
    if (layout)
      gl.uniform3f(
        u("centre"),
        83.5,
        87.5,
        mode === 3 ? 108 : mode === 1 ? 17 : data[index][2] * 0.42,
      );
    else if (pod)
      gl.uniform3f(
        u("centre"),
        mode === 4 ? 49 : 83.5,
        [96, 96, 127, 96, 128, 94][mode],
        [40, 22, 61, 86, 61, 10][mode],
      );
    else
      gl.uniform3f(
        u("centre"),
        mode === 4 ? 104 : mode === 5 ? 0 : mode === 6 ? 124 : 83.5,
        [94, 96, 135, 87, 182, 106, 175][mode],
        [40, 16, 49, 120, 47, 16, 14][mode],
      );
    gl.uniform2f(u("scale"), sz / w, sz / h);
    gl.uniform1i(u("rearSection"), rearPorts && mode === 6 ? 1 : 0);
    gl.uniform2fv(u("pan"), pan);
    const active = new Set(
      switches.filter((s) => s.checked).flatMap((s) => s.value.split(" ")),
    );
    for (const m of parts) {
      let lift;
      if (layout) {
        if (mode === 1 && !["Base", "Pi", "Leonardo"].includes(m.group))
          continue;
        if (mode === 2 && !["Pi", "Leonardo", "Display"].includes(m.group))
          continue;
        lift = {
          Base: 0,
          Leonardo: 36,
          Pi: 65,
          Lid: 98,
          Keys: 98,
          Trim: 145,
          Display: 145,
          Saddle: 145,
        };
      } else {
        if (!active.has(m.group === "Guard" ? m.name.split(" ")[0] : m.group))
          continue;
        if (
          m.group === "Relief" &&
          ((mode === 1 && m.name.startsWith("Panel")) ||
            (mode === 2 && m.name.startsWith("Insert")))
        )
          continue;
        if (mode === 2 && m.group === "Mounts") continue;
        if (mode === 1 && m.group === "Fasteners") continue;
        if (mode === 2 && m.group === "DSI" && m.name.startsWith("Pi"))
          continue;
        if (mode === 2 && m.name === "Rear DSI loop") continue;
        if (
          mode === 1 &&
          m.group === "DSI" &&
          (m.name.startsWith("Panel") || m.name === "Tray flex")
        )
          continue;
        lift = pod
          ? {
              Pi: 92,
              Display: 92,
              Saddle: 92,
              Fasteners: 92,
              Relief: 92,
              DSI: 92,
            }
          : {
              Base: 0,
              Leonardo: 33,
              Pi: 33,
              Lid: 83,
              Keys: 83,
              Trim: 155,
              Display: 155,
              Saddle: 110,
              Fasteners: 110,
              Mounts: m.name.includes("M2.5") ? 48 : 12,
            };
      }
      gl.bindVertexArray(m.vao);
      gl.uniform1f(u("dz"), mode === 3 ? lift[m.group] || 0 : 0);
      gl.uniform3fv(u("paint"), m.rgb);
      gl.drawElements(gl.TRIANGLES, m.count, gl.UNSIGNED_INT, 0);
    }
  }
  id("top").onclick = () => {
    pan = [0, 0];
    camera(0, Math.PI / 2);
  };
  id("under").onclick = () => {
    pan = [0, 0];
    camera(0, -Math.PI / 2);
  };
  id("rear").onclick = () => {
    pan = [0, 0];
    camera(Math.PI, pod ? Math.atan(0.071) : 0.17);
  };
  id("home").onclick = () => preset(mode);
  function camera(a, e, z = 1) {
    az = a;
    el = Math.max(-1.5708, Math.min(1.5708, e));
    zoom = Math.max(0.6, Math.min(3.6, z));
    id("zoom").value = zoom * 100;
    draw();
  }
  id("zoom").oninput = (e) => camera(az, el, e.target.value / 100);
  canvas.oncontextmenu = (e) => e.preventDefault();
  canvas.onpointerdown = (e) => {
    dragButton = e.button;
    canvas.setPointerCapture(e.pointerId);
  };
  canvas.onpointermove = (e) => {
    if (!canvas.hasPointerCapture(e.pointerId)) return;
    if (dragButton === 2) {
      pan[0] += (2 * e.movementX) / canvas.clientWidth;
      pan[1] -= (2 * e.movementY) / canvas.clientHeight;
      draw();
    } else camera(az - e.movementX * 0.009, el + e.movementY * 0.009, zoom);
  };
  canvas.onwheel = (e) => {
    e.preventDefault();
    camera(az, el, zoom * Math.exp(-e.deltaY * 0.001));
  };
  canvas.onkeydown = (e) => {
    const step = {
      ArrowLeft: [-0.1, 0, 0],
      ArrowRight: [0.1, 0, 0],
      ArrowUp: [0, 0.1, 0],
      ArrowDown: [0, -0.1, 0],
      "+": [0, 0, 0.1],
      "-": [0, 0, -0.1],
    }[e.key];
    if (step) {
      e.preventDefault();
      camera(az + step[0], el + step[1], zoom + step[2]);
    }
  };
  new ResizeObserver(() => {
    const s = Math.min(devicePixelRatio, 2);
    canvas.width = canvas.clientWidth * s;
    canvas.height = canvas.clientHeight * s;
    draw();
  }).observe(canvas);

  async function select(key) {
    request?.abort();
    const controller = (request = new AbortController());
    rearPorts = key === "D-v2";
    const nextLayout = !rearPorts && key !== "D" && key !== "E";
    const keep = layout && nextLayout;
    layout = nextLayout;
    index = "ABCDE".indexOf(key[0]);
    pod = key === "E";
    settings = inspections(pod);
    if (rearPorts) {
      const io = [13, 14, 15, 16, 17, 18];
      settings[0] = ["Flush side ports", "Two USB-A sockets and Ethernet use enlarged side openings. HDMI and power share the rear insert with the protected ribbon.", rearLayers.map((_, i) => i), -1.8, 0.48];
      settings[1] = ["Short side leads", "The blue lead runs to the Leonardo. Toggle the amber ribbon to inspect the proposed HDMI adapter below it.", [0, 4, 5, 6, 7, 8, 9, 10, ...io], Math.PI, 1.47];
      settings[4][2].push(...io);
      settings.push(["Side ports", "The TV window takes Ethernet. The outer jack holes take USB-A. Both shell halves need trimming. The centre hole has a recessed blank.", [0, 1, 2, 5, 14, 15, 16, 17], -Math.PI/2, 0.07]);
      settings.push(["Rear insert", "Power and HDMI sit beside the split guard. The cutaway hides the upper loop. Unplug HDMI before sliding the covers off.", [7, 8, 10, 11, 12, 13, 18], Math.PI, 0.2]);
    }
    for (const part of parts) {
      gl.deleteVertexArray(part.vao);
      part.buffers.forEach((buffer) => gl.deleteBuffer(buffer));
    }
    parts = [];
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    msg.textContent = "Loading model…";
    id("specs").hidden = !layout;
    id("versions").hidden = key !== "D" && key !== "D-layout";
    id("code").textContent =
      "Option " + (rearPorts ? key : key[0]) + (layout ? " / Layout" : " / Assembly");
    id("stamp").textContent = layout
      ? "Concept · mounts and cables omitted"
      : "Simulated cable routes";
    const url = window.embeddedModel?.url ?? "models/" + paths[key] + ".glb";
    id("download").href = url;
    document.querySelectorAll('a[href^="#"]').forEach((a) => {
      const target = key;
      if (a.hash === "#" + target) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    const names = layout
      ? ["Closed", "Inside", "Electronics", "Exploded"]
      : [
          "Assembly",
          "Wiring",
          "Screen tray",
          "Exploded",
          pod ? "DSI loop" : "DSI guard",
        ];
    if (pod) names.push("Strap and feet");
    if (rearPorts) names.push("Side ports", "Rear insert");
    nav = names.map((name, i) => {
      const b = document.createElement("button");
      b.textContent = name;
      b.onclick = () => preset(i, layout);
      return b;
    });
    id("modes").replaceChildren(...nav);
    id("layers").replaceChildren();
    switches = layout
      ? []
      : (rearPorts ? rearLayers : pod ? moduleLayers : common).map(([group, name, color]) => {
          const label = document.createElement("label");
          label.className = "item";
          const box = document.createElement("input");
          box.type = "checkbox";
          box.value = group;
          box.onchange = draw;
          label.append(box);
          if (color) {
            const dot = document.createElement("span");
            dot.className = "swatch";
            dot.style.background = color;
            label.append(dot);
          }
          label.append(name);
          id("layers").append(label);
          return box;
        });
    preset(keep ? mode : 0, keep);
    try {
      const response = await fetch(url, { signal: controller.signal });
      if (!response.ok) throw Error(response.status);
      const bytes = await response.arrayBuffer();
      if (controller.signal.aborted) return;
      parts = unpack(bytes);
      msg.textContent = "";
      draw();
    } catch (error) {
      if (controller.signal.aborted) return;
      console.error(error);
      msg.textContent = "Model unavailable. ";
      const retry = document.createElement("button");
      retry.textContent = "Retry";
      retry.onclick = () => select(key);
      msg.append(retry);
    }
  }
  return select;
}
const selectModel = gl
  ? renderer()
  : (key) => {
      id("download").href = window.embeddedModel?.url ?? "models/" + paths[key] + ".glb";
    };
function route() {
  const key = window.embeddedModel?.key ?? location.hash.slice(1);
  const selected = Object.hasOwn(paths, key) ? key : "E";
  const archived = !!id("archive").querySelector('a[href="#' + selected + '"]');
  id("archive-toggle").classList.toggle("active", archived);
  showArchive(archived);
  selectModel(selected);
}
function showArchive(open) {
  id("archive").hidden = !open;
  id("archive-toggle").setAttribute("aria-expanded", String(open));
}
id("archive-toggle").onclick = () => showArchive(id("archive").hidden);
window.addEventListener("hashchange", route);
route();

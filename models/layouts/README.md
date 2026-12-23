# ZX81 Cyberdeck · four layout studies

The [detailed Option D assembly](../option-d/README.md) adds simulated cable routes, a keyboard interposer and mounting hardware to the original clip-on layout.

[Download the offline 3D viewer](viewer.zip) · [Full-size comparison](comparison.png)

Extract the ZIP and open **ZX81-layouts.html** in a WebGL 2 browser. Drag to rotate or use the arrow keys. Choose **Inside** to hide the display and upper shell, **Electronics** to leave all three devices visible, or **Exploded** to separate the parts. Use **Rear** on C to see the port opening. Changing layouts keeps the viewing angle. All placements are at 1:1 scale in the CAD files.

![Closed housings above an overhead view of the four board placements](comparison.png)

## Which one to try

**A** keeps everything inside and comes closest to the stock silhouette. It would add about 9 mm to the maximum height. **B** is worth testing if the desk viewing angle matters more than the extra height. **C** prioritises access to the Pi ports. **D** keeps both original shells in service and moves the screen above the lid.

| Layout | Screen from horizontal | Height including screen | CAD assembly | 3D preview |
| --- | ---: | ---: | --- | --- |
| A · Low deck | 8° | 47.7 mm | [STEP ZIP](A-low.step.zip) | [GLB](A-low.glb) |
| B · Display stack | 24° | 72.8 mm | [STEP ZIP](B-stack.step.zip) | [GLB](B-stack.glb) |
| C · Rear access | 40° | 97.4 mm | [STEP ZIP](C-rear.step.zip) | [GLB](C-rear.glb) |
| D · Clip-on display | 25° | 91.7 mm | [STEP ZIP](D-saddle.step.zip) | [GLB](D-saddle.glb) |

The 167 × 175 mm base, original keyboard position and stock lower screw seats are common to all four. A–C use a replacement upper shell modelled around the OEM keyboard. The original lid can be stored intact. The front towers are retained on the new part. Rear fixings still need design. D adds a separate screen tray and two proposed support rails. The retaining clips are still to be designed. All heights are from the outside base plane, excluding rubber feet.

### A · Low deck

The Pi lies flat at the rear with USB facing left. The Leonardo sits under the left half of the keyboard. The display is turned 180° in its plane to separate the two DSI connector exits. Allow for reversing both image and touch orientation. The controller covers much of the vent pattern in plan. Check the air gap and cooling before settling on a carrier.

### B · Display stack

The Pi sits on the four inner Waveshare bosses, component side down, with the Leonardo in front and slightly to the left. The inverted board in the overhead view is intentional. The Pi and screen would lift together for servicing. Check the short USB plug on the right first. Preserve room for the interconnect when opening the lid.

### C · Rear access

The Pi is elevated on the right and rotated so that its USB and Ethernet sockets face a new cutout in the printed upper shell. The left side holds the Leonardo. An external USB loop returning through the original expansion port is possible in principle. A wholly internal connection would need a different plug or adapter. Check the recessed reach of your network plug as well as the right-side Pi power plug.

### D · Clip-on display

The original case stays assembled. The Pi lies flat and the Leonardo moves right to avoid the original 15 mm post. The LCD sits in its own angled cradle above the case, rotated 180° as in A. The rear expansion opening is the proposed passage for power and the display ribbon. Confirm ribbon length, flex direction, edge protection and tray stability before building. This is the external-screen alternative.

## What was checked

The [layout generator](../layouts.py) tests intersections between different component groups, including the actual case halves, the Pi and both heatsinks, the Leonardo, the LCD, the membrane and the proposed trim. It checks the following **invisible allowances** as separate solids. None are exported into the assemblies or shown in the renders.

| Location | Allowance in mm |
| --- | --- |
| One lower Pi USB-A port for the Leonardo | 16 wide × 9.5 high, projecting 23 from the socket face in A/C/D and 18 in B |
| Pi micro-USB power | 12 wide × 6.3 high × 16 projection |
| Leonardo micro-USB | 12 wide × 5.7 high × 20 projection |
| DSI first folds | 11.5 × 22 × 7.5 over the Pi socket and 12 × 24 × 8 behind the LCD socket |
| OEM keyboard tails | 49 × 5 × 9 under the keyboard slot |
| Original expansion opening | 12 × 7 power passage, plus 23 × 4 ribbon passage in D or 16 × 10 USB return in C |

**Limits.** The allowances check local space for compact connectors, the beginnings of bends and selected entry points. They do not establish complete cable paths, minimum bend radii, strain relief, power distribution, accessibility of every port or thermal performance. The keyboard controller needs low-profile connections, especially in A and D. Standing jumper plugs, a keyboard adapter PCB and any battery are outside the study. The shell centres and base seat elevations are still estimates. No mounting screws, carriers or manufacturing tolerances have been added. Use these as layout references before designing the fixtures.

## Rebuild

From the parent models directory with the [CAD dependencies](../requirements.txt) installed, run

```sh
python layouts.py ABCD --check
python layouts.py
python layout_sheet.py
```

The first command checks fit only. The second generates the four zipped STEP assemblies and GLBs and reopens them for validation. The third renders the comparison and packages the standalone viewer. The [component references and licence notes](../README.md#references) apply to the included models, including the Arduino Leonardo under CC BY-SA 4.0.

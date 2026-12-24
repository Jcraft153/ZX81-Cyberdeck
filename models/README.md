# ZX81 Cyberdeck · mechanical references

[Shopping list and PCB suppliers](SHOPPING.md)

[Materials, screw locations and foot trials](MATERIALS.md)

[Option D-v2 flush side ports](option-d-v2/README.md) · [Offline viewer](option-d-v2/viewer.zip) · [CAD clearances](option-d-v2/fit.json)

[Option D with cabling, screen clamps and board mounts](option-d/README.md) · [Inspect the detailed assembly](option-d/viewer.zip)

[Option E with the Pi behind the display](option-e/README.md) · [Compare D and E](option-e/README.md#compare-the-two-prototypes) · [Full-size DSI trials](option-d/paper-fit.pdf)

[Compare four cyberdeck layouts](layouts/README.md) · [Download the interactive viewer](layouts/viewer.zip)

[Open the full-size overview](preview/overview.png) · [Assembled case](step/zx81-case.step) · [Display with Pi](step/display-pi-study.step)

![Two rows of orthographic renders showing the ZX81, both shells and three electronic modules](preview/overview.png)

These are planning models of the photographed hardware. The reference housing stays intact. D-v2 models enlarged side openings on its own copies of the shells. Use the STEP solids to try placement and measure clearance. **Check the original shell before drilling, cutting or ordering a replacement keyboard.**

## Files

All dimensions below are in millimetres, including connector overhangs. STEP and STL use mm. GLB uses metres and Y-up. The shell STLs use the same coordinates as the assembled case.

| Part | STEP | GLB | Overall X × Y × Z |
| --- | --- | --- | --- |
| Complete ZX81 case with membrane | [CAD](step/zx81-case.step) | [3D](preview/zx81-case.glb) | 167 × 175 × 38.98 |
| Upper shell with posts and ribbon slot | [CAD](step/zx81-lid.step) | [3D](preview/zx81-lid.glb) | 167 × 175 × 31.17 |
| Lower shell with vents and screw seats | [CAD](step/zx81-base.step) | [3D](preview/zx81-base.glb) | 167 × 175 × 20.50 |
| Original keyboard reference | [CAD](step/zx81-keyboard.step) | [3D](preview/zx81-keyboard.glb) | 159.8 × 65.09 × 5.35 installed |
| Raspberry Pi 3 Model B V1.2 with two heatsinks | [CAD](step/raspberry-pi-3b.step) | [3D](preview/raspberry-pi-3b.glb) | 89.08 × 58.5 × 19.2 |
| Waveshare 5-inch DSI LCD, 800 × 480 | [CAD](step/waveshare-5-dsi.step) | [3D](preview/waveshare-5-dsi.glb) | 121 × 77.2 × 14.68 |
| Arduino Leonardo with headers | [CAD](step/arduino-leonardo.step) | [3D](preview/arduino-leonardo.glb) | 73.38 × 53.34 × 14.4 |
| Display and Pi mounting study | [CAD](step/display-pi-study.step) | [3D](preview/display-pi-study.glb) | 121 × 77.2 × 30.6 |

GitHub also previews the [lid STL](stl/zx81-lid.stl) and [base STL](stl/zx81-base.stl). Each is one watertight body. The electronics are multi-part assemblies. Use STEP for individual features and GLB for viewing.

## What fits on paper

- **Display and Pi** · The inner M2.5 bosses and the Pi's Ø2.75 holes share 58 × 49 centres. The study seats the PCB underside on the 13 mm posts with the USB end to the left when looking at the rear. The tallest USB sockets reach 30.6 mm from the glass. The display connector reaches 14.68 mm and sits outside the Pi footprint. Its ribbon, screw heads, external plugs and cable bends need additional space.
- **Case** · The main upper slope between the keyboard step and rear change of angle spans about 69 mm in plan. The glass is 77.2 mm deep. A landscape screen would cross a change of slope if centred there. Try a raised bezel or a hinge before cutting. The maximum case height includes the plastic and varies substantially front to back. No internal placement has been signed off.
- **Keyboard** · Hide the membrane, printed pads and legends, or load the two bare shells. The estimated 159.8 × 65.2 × 0.8 membrane lies on a 4.06° slope. The 5.35 mm figure in the table is the vertical span of the tilted part. Its key legends are simplified. A replacement keyboard is still undecided. Its switch depth, matrix, controller wiring and USB cable need separate layout space.

## Datums and accuracy

The ZX81 origin is the front-left corner of its bounding box on the base plane. X runs right, Y runs to the expansion port, Z runs up. Both halves and the keyboard use that same origin. The empty shell was reconstructed from the owner's gridded photos, rear and side tape views, and published overall dimensions. The tape and grid are at different heights from some features, so the photo measurements have perspective error.

### Upper-shell measurements

![Lid underside showing the seven post heights and a dimensioned end view](preview/lid-posts.png)

The owner's annotated photo gives heights along the post axes from the local inside surface to the free end. The model uses a 4.5 mm outside diameter, a 2 mm bore and four radial ribs per post. Each rib extends 2 mm beyond the cylinder and is 1 mm wide, giving 8.5 mm across opposite ribs. The rib setback of 1 mm and the blind bore depth are estimates.

| Mark | Estimated XY centres (mm) | Reported lid height (mm) | Inferred lower seat Z from base underside (mm) |
| --- | --- | ---: | ---: |
| Cyan | (18, 17) and (149, 17) | 7 | 7.8 each |
| Magenta | (51, 80) | 15 | No seat |
| Yellow | (27, 112) | 17 | 12.1 |
| Green | (149, 140) | 20 | 11.0 |
| Red | (86, 150) and (128, 153) | 22 | 10.5 at (86, 150) only |

Each lower seat meets its lid post in the current closed model. These five seat elevations depend on the estimated inner profile and assume direct contact. Check the spacing on the real base before designing brackets, particularly if a spacer or PCB sits between the two parts.

The case video shows the tape across the opening at about 10 seconds and lengthwise at about 29 seconds. The tape and post tips are at different levels. The model retains its nominal 167 × 175 footprint and photo-estimated centres. The new screen edge photo is consistent with roughly 13 mm from front glass to the mounting faces. It does not independently resolve the DSI connector height.

Nominal wall thickness is 2 mm. Wall draft, port profiles, seam, lettering and key recess remain approximate. Mould details, rubber feet, fasteners, keyboard tails and tape are omitted. There is no manufacturing tolerance or shrink allowance.

| Hardware | CAD origin and reference geometry |
| --- | --- |
| Pi | PCB lower left, underside at Z = 0, USB to the right. PCB 85 × 56, mounting centres at X = 3.5 and 61.5, Y = 3.5 and 52.5. Both gold heatsinks are estimated from the owner's photos. |
| Leonardo | PCB lower left, underside at Z = 0, USB to the left. Outline 68.58 × 53.34. Ø3.2 holes at (13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56). Check connector projection against the actual board. |
| Waveshare | Glass faces +Z at Z = 0. Origin aligned to the PCB's lower left as seen from the front. PCB 121 × 76, glass 120.7 × 77.2, viewing area 109 × 65.8. Outer bosses 113 × 68 centres. |

The boards include mounting holes, principal sockets, headers and representative components. Small parts and connector interiors are simplified. Threaded bores use nominal diameters. The models exclude cable paths and electrical connectivity.

## References

- [European Society for Computer Preservation](https://www.esocop.org/model.php?id=55) and [Carleton University](https://carleton.ca/scs/vintage-computing/item/vin72/) list a 167 × 175 footprint and heights of 38 and approximately 40 mm. The model uses a nominal 39 mm rear crown. [Wojciech Pędzich's top photograph](https://commons.wikimedia.org/wiki/File:Sinclair_ZX81_computer.jpg) informed the missing top view.
- [Raspberry Pi 3 Model B mechanical drawing](https://pip-assets.raspberrypi.com/categories/520-raspberry-pi-3-model-b/documents/RP-008335-DS-1-raspberry-pi-3-b-mechanical-drawing.pdf) for PCB outline, holes, socket centres and heights.
- [Waveshare dimension sheet](https://files.waveshare.com/wiki/5inch%20DSI%20LCD/5inch%20DSI%20LCD.pdf) and [manufacturer STEP assembly](https://files.waveshare.com/upload/e/ed/5inch_DSI_LCD_3D_Drawing.zip) for the glass, PCB, posts and connector depth. The included geometry is a simplified reconstruction. The manufacturer archive and personal photos are excluded.
- [Arduino Leonardo documentation and CAD](https://docs.arduino.cc/hardware/leonardo/) · Arduino, Leonardo Rev3d, A000057. The Leonardo geometry uses the board outline, drilling and component coordinates with newly modelled simplified solids. The Leonardo model and corresponding generator section are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), following the Arduino archive's hardware licence.

## Rebuilding and checking

Use Python 3.14 with an isolated environment. From this directory run

```sh
python -m pip install -r requirements.txt
python build.py
python verify.py
python render.py
```

[build.py](build.py) also accepts `case` or `electronics` for a partial build. Adjust the shell stations, post tables and connector positions there. The release used Arial for raised labels. A font substitution can change the solid count. [verify.py](verify.py) reopens the exports, compares bounds and solid counts, checks positive-volume intersections within the three assemblies, and verifies both shell STLs against STEP volumes. Update its expected values after intentional geometry changes. These are digital checks only.


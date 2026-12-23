# Option D · clip-on touchscreen

[Download the interactive inspection viewer](viewer.zip) · [STEP assembly](D-detailed.step.zip) · [GLB assembly](D-detailed.glb) · [Large preview](assembly.png)

Extract the viewer ZIP and open **ZX81-D.html** in a WebGL 2 browser. Use **Wiring** for the base, **Screen tray** for the panel fixings and **Exploded** for vertical separation. Toggle the layers to inspect individual leads. Right-drag pans. The cable layers retain their fitted geometry in exploded view.

![Option D with two side thumbscrews, a shared rear cable exit and a low-profile keyboard adapter](assembly.png)

The 25° display sits above the untouched ZX81 case. The original keys, seven upper posts, lower screw seats and original openings remain in their reference positions. The Pi and Leonardo use the same placements as [layout D](../layouts/README.md). Width across the two knobs is 197 mm. Maximum height is approximately 92 mm. The cropped power lead takes the illustrated depth to about 211 mm.

## Proposed harness

| Lead | Modelled path | Physical checks |
| --- | --- | --- |
| Amber DSI | 16 mm wide by 0.24 mm thick, two folded corners and a loop through the original expansion port. Approximately **256 mm** between socket faces. | Confirm contact orientation, available cable length, service slack and permitted bends. The schematic 0.55 mm fold radii are unverified. Test the path with a paper strip first. Consider a purpose-made flex if a stock ribbon cannot make the turns. |
| Blue USB | 2.7 mm jacket from the outer lower Pi USB-A port, around the left and front walls, to Leonardo micro-B. Approximately **238 mm** between boots. | Check compact plugs, especially the bend beside the Pi. Smallest simulated centreline radius is 6.4 mm. |
| Red power | Pi micro-B through the rear insert. Only 64 mm of the external supply route is shown. | The free end represents a cropped lead. Verify plug dimensions and provide strain relief. |
| Keyboard | Two short tails through the original slot into a proposed 8 + 5 contact interposer, with a low-profile printed flex to the Leonardo. | Verify actual membrane pitch, tail length, orientation and pin assignments. The model depicts only the local tail run. Excess length will need space. The adapter is a custom proposal without a validated electrical design. |

The [Waveshare 5inch DSI LCD documentation](https://www.waveshare.com/wiki/5inch_DSI_LCD) describes power through DSI and M2.5 mounting screws. There is no second power cable to the screen. Verify that the specific revision matches. Route lengths in [paths.json](paths.json) are centreline estimates, excluding insertion and service allowance. They are unsuitable as exact purchase or cut lengths.

## Mechanical proposal

| Qty | Hardware | Placement |
| ---: | --- | --- |
| 1 | Vented tray with integrated arms, two cushioned deck rails and separate bezel | Upper shell, with no new holes |
| 2 | M3-style side adjusters with fluted wheels and soft contact pads | Grip the case above the seam. The rails take the vertical load. |
| 4 | M2.5 × 16 screws with 11 mm hollow spacers | Through the tray into the outer display bosses. Check the nominal 3 mm engagement against actual thread depth. |
| 8 | Low-profile bushes, thin removable adhesive pads and M2.5 × 4 screws | Four per board. Total support height above the inside floor is 3.4 mm for the Pi and 2.8 mm for the Leonardo. |
| 1 | Split rear insert with two M1.6 × 10 screws and end pads | Separate passages for the DSI flex and power. The halves split at the round cable centre. Feed the flat ribbon before seating the insert. |
| 5 | Original case fasteners, approximate geometry | Reuse the donor screws. The simulation omits threads. |

The printed components, bushes and interposer are packaging concepts. Allowances for manufacturing, tap sizes, insert retention and clamp force still need prototyping. Check the adhesive on an inconspicuous surface, particularly on aged plastic. An adhesive-free installation would need a separate board carrier.

## Fit checks and limits

The CAD check tests every new solid against other new solids and the existing assembly, using bounding boxes followed by solid intersections. The baseline case and board arrangement was checked separately in the layout study. The assembled STEP is reimported for solid-count and validity checks. In the fitted model, all new parts pass the positive-volume interference test.

| Closest surfaces | Approximate nominal gap |
| --- | ---: |
| Keyboard adapter pin strip to lid | 0.65 mm |
| Pi assembly to lid including posts | 0.75 mm |
| Leonardo to lid | 1.02 mm |
| DSI ribbon to original base | 2.0 mm |
| Blue USB cable and plugs to base | 2.42 mm |

**Check the keyboard clearance first.** Several gaps are smaller than the likely error in the photo-derived housing. Dry-fit the electronics with a nonconductive clearance gauge and without tightening the case screws. The model does not verify cable durability, electrical operation, adhesion, clamp loads, cooling or the sequence for opening the case. Unplug the display ribbon before separating the screen from the base.

## Rebuild

Use the [model environment](../README.md#rebuilding-and-checking) from the parent models directory.

```sh
python option_d.py
python option_d_views.py
```

The [CAD generator](../option_d.py) accepts `--check` for a geometry-only pass. The [render and viewer script](../option_d_views.py) builds the overview and offline viewer from the GLB. See the [source notes](../README.md#references) for original component references, including the Arduino Leonardo model under CC BY-SA 4.0.

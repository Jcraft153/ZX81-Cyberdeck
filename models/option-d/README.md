# Option D · clip-on touchscreen

[Download the interactive inspection viewer](viewer.zip) · [STEP assembly](D-detailed.step.zip) · [GLB assembly](D-detailed.glb) · [Large preview](assembly.png)

[DSI guard and test procedure](#dsi-guard) · [Full-size A4 paper trial](paper-fit.pdf) · [Mock-up STLs](DSI-mockup.zip)

[Compare with Option E](../option-e/README.md#compare-the-two-prototypes), which moves the Pi into the display tray and keeps the DSI ribbon inside.

Extract the viewer ZIP and open **ZX81-D.html** in a WebGL 2 browser. Use **Wiring** for the base, **Screen tray** for the panel fixings and **Exploded** for vertical separation. Toggle the layers to inspect individual leads. Right-drag pans. The cable layers retain their fitted geometry in exploded view.

![Option D with two side thumbscrews, a shared rear cable exit and a low-profile keyboard adapter](assembly.png)

The 25° display sits above the untouched ZX81 case. The original keys, seven upper posts, lower screw seats and original openings remain in their reference positions. The Pi and Leonardo use the same placements as [layout D](../layouts/README.md). Width across the two knobs is 197 mm. Maximum height is approximately 92 mm. The cropped power lead takes the illustrated depth to about 211 mm.

## Proposed harness

| Lead | Modelled path | Physical checks |
| --- | --- | --- |
| Amber DSI | Assumed 16 × 0.24 mm flex through the expansion port. **279.2 mm estimated between socket faces**, including the extended loop. | Paper trial only. The two diagonal folds at 0.55 mm radius are unverified. Confirm the cable and test latch access before using hardware. |
| Blue USB | 2.7 mm jacket from the outer lower Pi USB-A port, around the left and front walls, to Leonardo micro-B. Approximately **238 mm** between boots. | Check compact plugs, especially the bend beside the Pi. Smallest simulated centreline radius is 6.4 mm. |
| Red power | Pi micro-B through the rear insert. Only 64 mm of the external supply route is shown. | The free end represents a cropped lead. Verify plug dimensions and provide strain relief. |
| Keyboard | Two short tails through the original slot into a proposed 8 + 5 contact interposer, with a low-profile printed flex to the Leonardo. | **Do not wire from the viewer.** The placeholder reaches GND at its last pin. Use the [#8 adapter requirements, corrected trial map and fit sheet](../keyboard-adapter/README.md) to check the membrane and header before choosing parts. |

The [Waveshare 5inch DSI LCD documentation](https://www.waveshare.com/wiki/5inch_DSI_LCD) describes power through DSI and M2.5 mounting screws. There is no second power cable to the screen. Verify that the specific revision matches. The [centreline estimates](paths.json) exclude insertion. Measure service travel before selecting a cable.

## DSI guard

**[Issue #2](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/2) remains open for physical testing.** Select **05 DSI guard** in the viewer and toggle each cover. Use **03 Screen tray** to inspect the opening beneath the latch. Only the proposed tray and rear insert change. Both donor shells stay intact.

![Closed channel over the power lead and cutaway showing the rear loop between padded bridges](guard.png)

The [inventory in #1](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/1#issuecomment-7997520615) confirms the supplied ribbons are **50 mm each**. [Waveshare's 5inch DSI LCD parts list](https://www.waveshare.com/5inch-dsi-lcd.htm) specifies 15 contacts at 1 mm pitch, exposed on opposite faces. Confirm the actual revision, markings, width, thickness, pitch, contact faces, stiffeners and manufacturer bend limits. Page 2 of the [paper trial](paper-fit.pdf) includes a full 300 mm strip. After the covered route it leaves **20.8 mm** for both insertions and any additional slack. **Do not fold or order a ribbon from this drawing.**

| Paper trial | What to check |
| --- | --- |
| A · Open radius guide | Use one cover half as a former. The edge remains exposed to a snag. Check for the strip walking out during gentle movement. |
| B · Split channel, preferred | Two halves surround the loop. Independent padded bridges at the insert and tray should keep motion away from both sockets. Check retention and whether the guard binds when the tray moves. |
| Shift exit or rotate display | Moving the exit sideways changes the reach but leaves both socket widths running front to back. A 180° turn also preserves that axis. A 90° turn could remove the panel mitre, but the 121 mm screen would overhang the 87 mm tray depth by at least 34 mm and require a new mount. The Pi turn remains. |

The trial pushes the centreline from Y = 193 to 202 mm. The 10 and 11 mm rear radii give **23.1 mm more path** than the original roughly 256 mm layout. This is already included in 279.2 mm. Only some may be recoverable when the cover comes off. Neither this length nor the 3.2 and 3.4 mm socket bends establish acceptable cable strain. If either diagonal turn is unsupported, stop at paper and redesign the path or investigate a purpose-shaped flex.

### Mock-up and service sequence

1. Disconnect power. Print the [A4 trial](paper-fit.pdf) at 100% and measure its 100 mm bar. Compare both routes with paper at the socket faces. Keep paper out of the sockets. Repeat at actual cable width if different.
2. For a dry fit, use the [six STL files](DSI-mockup.zip) in mm. Print one of each except **bridge-print-twice**. Orient the covers on their flat split faces. Smooth all edges and inspect the seam, insert window and tray slot for burrs. The nominal channel is 18.5 × 3 mm with 1.5 mm walls. The insert window is tighter at 17.3 × 2.4 mm. Check that the stiffened end passes freely.
3. Fit two 17 × 6 mm compliant liners per bridge, adhesive facing the printed parts only. Shoulders leave a 3 mm gap. Each liner occupies 1.38 mm with a 0.24 mm strip in place. Trial the compression on a dummy of matching thickness. Paper alone cannot prove grip. Check the M2 pilot holes and thread engagement on scrap before using four M2 × 6 screws from below.
4. With the strip relaxed at both ends, close the bridges evenly against their stops. Mark the paper at each grip. Seat both halves sideways. Use removable tape across the exterior seam and from each end to the corresponding printed jaw, clear of the power lead and screws. Tape is omitted from CAD. Check that the insert itself stays put.
5. For removal, support the screen with the tray still clamped. Peel the tape, slide the halves apart and remove the tray bridge. Leave the insert grip seated. Feed the freed loop towards the panel. Check access through the underside window before trying the actual latch. Release the latch, withdraw the stiffener straight and lower the tail through the open slot before lifting the tray. Stop if the latch is inaccessible or either end pulls.

### Bench record

All entries below await the physical deck. Photograph both ends, the closed rear exit with power lead, the uncovered loop and the released panel tail. Include a ruler and record the results with #2.

| Test | Result to record |
| --- | --- |
| Unpowered closure and gentle movement | Both grips stay on their marks, both latches stationary, no rubbing, pinching, sharp creases or exposed snag point |
| Repeated removal and reassembly | Cycle count, tool access, wear, insert movement and available travel before any pull |
| Length | Relaxed paper path including usable slack, plus each insertion depth separately. Count slack once. |
| Display and touch | After confirming cable suitability and reassembling, check image stability and touch at centre and all four corners. Disconnect power again before adjustments. |

## Mechanical proposal

| Qty | Hardware | Placement |
| ---: | --- | --- |
| 1 | Vented tray with integrated arms, two cushioned deck rails and separate bezel | Upper shell, with no new holes |
| 2 | M3-style side adjusters with fluted wheels and soft contact pads | Grip the case above the seam. The rails take the vertical load. |
| 4 | M2.5 × 16 screws with 11 mm hollow spacers | Through the tray into the outer display bosses. Check the nominal 3 mm engagement against actual thread depth. |
| 8 | Low-profile bushes, thin removable adhesive pads and M2.5 × 4 screws | Four per board. Total support height above the inside floor is 3.4 mm for the Pi and 2.8 mm for the Leonardo. |
| 1 | Split rear insert with two M1.6 × 10 screws and end pads | Separate passages for the DSI flex and power. The halves split at the round cable centre. Feed the flat ribbon before seating the insert. |
| 1 set | Two cover halves, two bridges, four liners, four M2 × 6 screws and removable tape | Rear loop between the fixed jaws on the tray and insert |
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
| Cover during 20 mm sideways travel to external power lead | 2.5 mm |
| Blue USB cable and plugs to base | 2.42 mm |

**Check the keyboard clearance first.** Several gaps are smaller than the likely error in the photo-derived housing. Dry-fit the electronics with a nonconductive clearance gauge and without tightening the case screws. The model does not verify cable durability, electrical operation, adhesion, clamp loads, cooling or the sequence for opening the case. Unplug the display ribbon before separating the screen from the base.

## Rebuild

Use the [model environment](../README.md#rebuilding-and-checking) from the parent models directory.

```sh
python option_d.py
python option_d_views.py
python option_d_paper.py
```

The [CAD generator](../option_d.py) accepts `--check` for a geometry-only pass. The [render and viewer script](../option_d_views.py) builds the overview and offline viewer from the GLB. See the [source notes](../README.md#references) for original component references, including the Arduino Leonardo model under CC BY-SA 4.0.

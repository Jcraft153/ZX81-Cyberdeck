# Option D-v2 · Flush side ports

[Offline 3D viewer](viewer.zip) · [Assembly STEP](D-v2.step.zip) · [GLB](D-v2.glb) · [Mock-up STLs](D-v2-mockup.zip) · [CAD checks](fit.json)

In this [issue #9](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/9) revision, **Ethernet and two USB-A sockets sit flush with the left side of the ZX81**. The rear box is gone. HDMI and the power lead share the existing expansion slot with the protected DSI ribbon. The Pi remains 25 mm left of its original [Option D](../option-d/README.md) position as seen from behind (+X in CAD). The Leonardo and 25° tray stay put.

![D-v2 assembly, left side and short internal wiring](assembly.png)

Extract the viewer ZIP and open **ZX81-D-v2.html**. In the repository viewer choose [D-v2 · Side ports](https://jcraft153.github.io/ZX81-Cyberdeck/#D-v2) or use the `#D-v2` fragment. Select **Side ports** to inspect the three enlarged holes. In **Wiring**, toggle the lid and the amber DSI ribbon to see the carrier and HDMI adapter. **Rear insert** shows the connector faces in section. **DSI guard** removes one cover.

## Side openings

Both shell halves need trimming along their seam. The changes apply only to this assembly. The reference shell STEP and STL files and the other layouts stay unchanged. The proposed carrier with a 10 × 67 mm foot sits on a 0.4 mm pad and supports three sockets on 0.25 mm bond pads. The USB surrounds sit in the original recess. A crosspiece ties them together and hides the cables behind the middle hole. It leaves 0.2 mm to the inner wall, so the original plastic still needs a strength check. All three mating faces are at X = 0.

| Opening from front to rear | Centre Y / Z | Modelled window | Proposed socket body W × H × D |
| --- | ---: | ---: | ---: |
| Front jack → USB-A | 82 / 16.3 | 15 × 12 | 14 × 6.6 × 15 |
| Middle jack retained | 96 / 16.3 | Ø11.4, unchanged | Recessed blank |
| Rear jack → USB-A | 110 / 16.3 | 15 × 12 | 14 × 6.6 × 15 |
| TV window → Ethernet | 130 / 14 | 17 × 15 | 16 × 14 × 21 |

All measurements are nominal mm from the front and underside of the case, excluding feet. Corner radii are 0.8 mm in CAD. **Do a scrap fit before cutting the donor case.** The old round openings are narrower than the USB plug metalwork. Only 0.8 mm of plastic remains on either side of the middle hole at its widest point. Check both halves for fragile edges, socket alignment, seam clearance and room for the network latch beside the thumb wheel. Measure the actual case and all connectors before committing to these cuts. The adhesive mount needs a plug-force test.

## Routing comparison

| Cable | Earlier rear box | Side version | Modelled jacket diameter / tightest centreline radius |
| --- | ---: | ---: | ---: |
| Front USB-A, lower Pi port | 167.2 mm | 31.1 mm | 2.7 / 8 mm |
| Rear USB-A, upper Pi port | 177.3 mm | 35.6 mm | 2.7 / 5 mm |
| Ethernet | 178.2 mm | 19.2 mm | 3.6 / 12 mm |
| Leonardo USB | 263.1 mm | 233.7 mm | 2.7 / 8 mm |

The three side extensions together use about 86 mm of jacket instead of 523 mm. These are exposed cable paths between modelled plug and socket bodies, **excluding** the ends and slack. They assume very short custom links. Check the actual [Ethernet extender](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/7) and USB cables for excess length, boot sizes, contact orientation and bend limits. The fourth USB port stays inside. The Leonardo now plugs into the lower port of the stack next to Ethernet. The keyboard layer uses the Option D placeholder.

## Rear connections and DSI service

The HDMI socket sits at X = 129.5 mm in the split insert, 17.5 mm across from the Pi connector. The purple part represents the space for a custom offset adapter PCB. Its electrical design and connector sourcing are open. A side-exit micro-B plug routes the supply to X = 146 mm. The free end is cropped and needs strain relief. The rear shell opening stays unchanged. The assembly measures 197 × 205 × 92.2 mm including knobs and the protected loop.

The [original guard](../option-d/README.md#dsi-guard) retains its padded bridges, hard stops, two sliding covers, tray access and 17.3 × 2.4 mm ribbon window. Keep the loop aligned at X = 104 mm. The longer run across the Pi brings the path to **304.2 mm before insertion or service slack**. A 300 mm strip is too short. Try a longer 16 mm wide paper strip outside the sockets, then check stiffeners, contact faces, grip marks, service travel and bend limits. The two 0.55 mm diagonal turns still need validation. Do not crease or order a live ribbon from these drawings.

Disconnect power and HDMI before servicing. Remove the tape, slide the covers sideways, release the tray bridge and free the panel latch through the underside opening before lifting the screen. Stop if either latch or grip mark moves. The lower bridge stays seated. Follow the [bench checks in #2](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/2) before fitting a live cable.

## Model checks and hardware

The [generator](../option_d_v2.py) tests the modified parts against the assembly and all four external plug bodies simultaneously over 40 mm of straight travel. Allowances are 16 × 9.5 mm per USB, 17 × 16 mm for Ethernet and 20 × 10 mm for HDMI. The check omits physical reach, flexing and manufacturing tolerances.

- The nominal 10 × 4 mm micro-B plug clears the lid by 0.67 mm. The HDMI adapter clears it by 2.72 mm.
- All three side sockets have 0.5 mm nominal case clearance. The Ethernet plug body clears the tray clamp by 1.38 mm. Check finger access to its latch.
- The fitted guard clears the HDMI plug by 4.75 mm. The 20 mm sideways cover sweep leaves 10.21 mm to the power cable and 0.25 mm at adjacent fixed parts.
- The DSI ribbon clears the base by 2 mm and the heatsinks by 2.58 mm. Check for sag and heat.
- PCB clearance to the base is 2.26, 1.26 and 0.27 mm at shifts of 24, 25 and 26 mm respectively. Only +25 mm received the full harness check.

Print one of each STL in mm and two copies of the bridge for a mock-up. Use the new side carrier and split insert with two nominal M1.6 × 10 screws. Reuse the Option D guard, tray, four bridge liners, four M2 × 6 screws and removable tape. Check edge finish, fasteners and adhesive retention first. The STL pack excludes the donor shells and electronics.

## Rebuild and validation

From the models directory with the [CAD environment](../README.md#rebuilding-and-checking) installed, run

```sh
python option_d_v2.py --check
python option_d_v2.py
python option_d_v2_views.py
```

The STEP is reimported for validity and solid count. Each mock-up STL is checked as one closed volume. The [component sources and licences](../README.md#references) apply.

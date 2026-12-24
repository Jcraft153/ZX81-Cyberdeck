# ZX81 keyboard adapter · requirements and first fit trial

[Issue #8](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/8) · [A4 fit sheet](KB-paper.pdf) · [13 paths](pin-map.csv) · [STEP gauge](KB-fit.step.zip) · [GLB gauge](KB-fit.glb)

**Use this revision for an unpowered mock-up only.** Keep the replacement membrane, both shells and the Leonardo intact. The adapter has one job, to carry all 13 independent matrix lines to the Leonardo. The Leonardo scans the keys and sends USB keyboard events to the Pi. If [#4](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/4) selects the wireless fallback, omit this assembly.

The first decision is whether the real tails can enter two horizontal sockets and still let the lid open. The second is how to make a removable connection above the Leonardo with only about **1.04 mm total headroom** at the front edge of the proposed cap. Neither interface is ready for fabrication.

## Measure before selecting parts

Use the sheet at 100% and verify its 100 mm scale. Photograph both tails with a ruler, the key legends facing up and the slot visible. Mark the first stripe on the **photo**. Record the following separately for T8 and T5 in #4.

| Check | Required evidence |
| --- | --- |
| Contact geometry | Overall width, stripe width, centre span divided by 7 or 4, edge margins, exposed length, thickness at the tip including any stiffener and thickness in the bend |
| Orientation | Which tail is on the left, conductive face at the socket after routing, first stripe, insertion direction and required seating depth. Check against the manufacturer's drawing. |
| Reach and service | Free length from slot to tip along the relaxed path, allowable bend, spare length when closed, room to store it and usable lift before tension. Include insertion once. |
| Matrix | With the membrane isolated, identify the contact pair closed by each key. Record each of the 40 distinct pairs, including Shift, and the open state on release. |

Do not trim, crease, solder to or add tape to the membrane to make a connector fit. Change the socket or placement if the contact face, engagement or reach fails.

## Electrical interface

**Do not wire from the original Option D artwork.** Its six positions starting at D2 and seven starting at D8 end on JP1.7, **GND**. This trial uses the following mapping, checked against the [Leonardo Rev3d board file](https://docs.arduino.cc/hardware/leonardo/) and [Arduino pinout](https://docs.arduino.cc/resources/pinouts/A000057-full-pinout.pdf).

| Trial contacts in order | Leonardo pads in order | GPIO | Proposed scan |
| --- | --- | --- | --- |
| T8.1 through T8.8 | J2.1 through J2.8 | D0 through D7 | Select one row low at a time, leave all other rows high impedance |
| T5.1 through T5.5 | JP1.1 through JP1.5 | D8 through D12 | Read five inputs with pull-ups |

In the [CSV](pin-map.csv) and paper plan, look down into the base with the case front nearest you. Each group starts at **lowest X** and counts rightward. T8.1 and T5.1 name physical stripes in this view. Confirm the correspondence to actual socket pad 1 and the key map before routing. Mark both first contacts and the mating faces on the board. The two Leonardo groups have **4.064 mm** between D7 and D8 centres. A single uniform 13-pin strip will miss the second group.

Keep power, GND, AREF and D13 off the adapter. Reserve D0/D1 for scanning and leave Serial1 disabled. D2/D3 also appear on SDA/SCL, so leave I²C unused. Use native USB. Never drive an unselected row high. Test ambiguous multi-key combinations in firmware since the adapter adds no per-key diodes.

## Candidate parts and fit limits

| ID and quantity | Trial choice | What must be resolved |
| --- | --- | --- |
| S8 and S5, one each | TE TRIO-MATE [5-520314-8](https://www.te.com/en/product-5-520314-8.html) and [5-520314-5](https://www.te.com/en/product-5-520314-5.html) | Horizontal entry, 2.54 mm pitch, through-hole, 1.57 mm recommended PCB. Compare both tails with drawing 520314 and application spec 114-2062. Confirm material compatibility, contact face, force, retention and room for straight withdrawal. |
| K1, one | Passive PCB with 13 isolated paths and accessible continuity points | Confirm hole pattern, edge distances, solder projection, flex termination and insulation over the Leonardo. Allow room to probe without touching the membrane. |
| H1 and F1, one set | Two pin groups on a thin custom flex with a supported termination at K1 | No qualified part yet. Validate engagement depth, retention, insulation, solder and stiffener height on a separate header sample. If the stack fails, relocate the transition or revise the mounting. |
| P1 and P2, two supports | Removable insulated feet on the base | Include pad thickness. Check stability under insertion force, especially at the unsupported left end. Add removable strain relief on the adapter side and keep the release path clear. |

The [8-way](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/5-520314-8/688388) and [5-way](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/5-520314-5/1136900) listings give top contact, 0.13–0.38 mm cable thickness and 4.83 mm height above the PCB. These are screening values. The replacement membrane pitch and thickness are unknown. The gauge uses **assumed** housing widths and depths. It does not establish a latch or retention mechanism. Model the actual release motion, including an open latch if fitted, before approving a footprint.

### Why the board moved

At the old board underside of Z 11.30, the 1.57 + 4.83 stack reaches Z 17.70. The modelled lid at the old socket front edge (Y 56) is only Z 17.58. The trial lowers the board by **0.95 mm**. Moving it further down trades lid space for solder clearance.

| Surfaces in the revised closed model | Nominal shortest gap |
| --- | ---: |
| H1 cap to lid | 0.644 mm |
| S8 and S5 housings to lid | 0.647 mm |
| S8 solder allowance to Leonardo | 0.650 mm |
| F1 flex corridor to lid | 0.806 mm |
| K1 blank to USB assembly | 1.504 mm |

The 24-solid gauge passed the [Option D](../option-d/README.md) static intersection check with the original Matrix group removed. These are nominal distances in a photo-derived model. For each critical gap subtract measured build variation, shell movement, insulation and any extra hardware. Require positive remaining clearance and free closure with no contact marks. There is no measured tolerance budget yet.

### Option E cable conflict

The [Option E](../option-e/README.md) USB return at X 150 intersects the S5 solder allowance by 0.049 mm³. The preferred assembly moves the two cable waypoints at Y 46.74 and 79 to X 160. This clears the gauge in CAD and leaves about 1.1 mm to support P2. The revised path between boots is **338.74 mm** before service slack. Check the bend and the sloped right wall with a dummy cable. The E viewer uses the wider route and retains the placeholder keyboard adapter.

## Fit trial and routing handoff

For [#7](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/7), hide **Matrix** in Option D and import the gauge at the same origin. STEP uses mm and GLB uses metres. The following dimensions are in mm from the front-left base datum.

1. **Make the dummy.** Cut K1 to 49 × 10.5, underside at (109, 53, 10.35). Build up S8 and S5 to 25 × 10 × 4.83 and 18 × 10 × 4.83, centred at X 122.5 and 146 with mouths at Y 63.5 facing the slot. Add 1.2 beneath the board at Y 55.5–57.5 for solder. Fit 3.5 × 8 × 8.35 supports at X 134 and 154, starting Y 54. Use nonconductive scrap and no permanent fixings.
2. **Check the header separately.** H1 reserves 0.40 above the header at Z 14.90 and assumes 3.2 insertion. Use an external thickness gauge only. F1 reserves a 0.28 thick diagonal path to K1. It represents space for a shaped flex. Trace bends, stiffeners, termination and strain relief still need design.
3. **Trial the tails.** T8 and T5 assume widths 21 and 14, thickness 0.20 and a 3.8 centreline radius. Each short segment is 9.22 from the model start at Y 68.1, Z 20.25 to the socket face. Replace these assumptions with the actual measurements. Use dummy strips to test seating, storage away from posts and USB, and access to both releases. Do not use 9.22 as a cut length.
4. **Check service access for [#3](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/3).** Fit the boards and USB boot with power disconnected. Lower the lid without screws and check the gaps above and below. Support the lid and try to free the strips before they tighten. If this fails, investigate attaching K1 to the lid and putting the service loop in the replaceable flex. Repeat after adding actual retention and strain relief.

## Prototype acceptance record

All physical tests are pending. Save the measured drawing, schematic, layout, parts list, photos of both faces and installed routing, and results with #8.

- [ ] Confirm the 40-pair matrix and working USB scan on the bench. Freeze socket and header details only after the full-size trial passes.
- [ ] With the completed adapter isolated from both devices and all power, verify all 13 end-to-end paths against the CSV. Check all 78 distinct pairs for shorts and repeat while gently moving the flex.
- [ ] Confirm the real assembly seats freely, has no pinching or load on the membrane and can be disconnected and reassembled without damage.
- [ ] On the Pi, repeat all 40 keys, Shift combinations, holds, releases and USB reconnect after installation and again after reopening and closing. Record failures as well as passes.

Rebuild with the [model dependencies](../README.md#rebuilding-and-checking) from the models directory. Run `python keyboard_adapter.py --check` for the in-memory D trial or add `--option-e` for the wider E route. Run `python keyboard_adapter.py` for the gauge and CSV, and `python keyboard_paper.py` for the A4 sheet. The original Option D exports remain unchanged.

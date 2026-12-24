# ZX81 Cyberdeck shopping list

One Option E Pi/display module with the C2 elastic mount and a Leonardo keyboard adapter. [Materials and trial log](MATERIALS.md) · [Cable inventory #1](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/1#issuecomment-7997520615) · [Mounts #10](https://github.com/Jcraft153/ZX81-Cyberdeck/tree/prototype/10-cover-mounts/models/prototype-10)

**First batch** — check stock of TPU 95A, 25 mm woven elastic and thread. Print one plain foot and check all four pockets. Keep the remaining prints, hardware and custom boards on hold until their fit checks pass. Tick a box when the item is in hand and usable. Quantities are for one build including trials, independent of supplier minimums.

## 3D print

| Done | Qty | Part and file | When to print |
| --- | ---: | --- | --- |
| ☐ | 4 | [Plain C2 foot](prototype-10/C2-foot.stl) · TPU 95A | One first, then three more. Two shared front feet and two plain rear controls. |
| ☐ | 2 | [C2S split guide](prototype-10/C2S-rear.stl) · TPU 95A | Preferred rear pair. Trial insertion and release with the sewn loop. |
| ☐ | 2 | [C2T closed guide](prototype-10/C2T-rear.stl) · TPU 95A | Thread onto open elastic before sewing. Compare against C2 and C2S. |
| ☐ | 1 set | Final four feet | Only if the samples need revising. Fit three screw seats if feasible and keep the fourth foot clear for an adhesive pad. |
| ☐ | 1 | [Option E tray with integral runners](option-e/E-mockup.zip) · PETG candidate | Hold for [#5](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/5). Check the integrated Pi mounts and DSI support with the real hardware before printing. |
| ☐ | 1 | Display bezel | Use the matching Option E mock-up. Check screen and touch area. |
| ☐ | 2 halves | Rear USB insert | Hold for [#7](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/7). Confirm lead diameter and strain relief before adapting the [E mock-up](option-e/E-mockup.zip). |
| ☐ | 2 + 1 | Insulated adapter supports P1/P2 and strain relief | Conditional on #8. Decide whether to print or source after checking headroom. |

The eight test feet are alternatives, four installed at once. Their solid tabs cover the screw locations. The original shells stay intact. Omit the old clamp wings, knobs and brackets from the C2 order.

## Buy only what is missing

| Done | Qty | Item | Decision |
| --- | ---: | --- | --- |
| ☐ | 1 batch | TPU 95A | Slice the eight samples first to determine grams. Use the same spool for comparison. |
| ☐ | 1 length + thread | Soft woven elastic, 25 mm wide × about 1.5 mm thick | Allow for a trial loop, seam and an open piece for C2T. Set relaxed length using actual stretch. No buckle. |
| ☐ | 1 batch | PETG | Determine grams after slicing the final tray, bezel and any insert. |
| ☐ | 1 | Thin removable adhesive pad | Rear foot opposite expansion opening. Test residue and grip on representative material. |
| ☐ | 3 positions | Case screws and possible rigid collars | Reuse both keyboard-side screws and the rear one by the opening if possible. Measure the [offsets and seats](MATERIALS.md#foot-attachment-map) before selecting replacements. |
| ☐ | 4 + 4 | M2.5 × 4 screws | Four Pi screws and four Leonardo screws if both use the trial hardware. Count existing stock first. |
| ☐ | 4 sets | Low-profile insulated mounting bushes and thin removable pads | Leonardo only. Check height, lid clearance and adhesive compatibility. |
| ☐ | 4 + 4 | M2.5 × 30 panel screws and 25 mm hollow spacers | Trial dimensions from [Option E](option-e/README.md#paper-test-and-hardware). Confirm actual threads, boss depth and revised tray thickness. |
| ☐ | 1 | 6 × 18 × 1 mm foam support | Only if the E ribbon pedestal is retained. |
| ☐ | 2 + 1 set | M1.6 × 10 screws and insert end pads | Only if the split USB insert is retained. |
| ☐ | 1 each | T8 and T5 membrane sockets | Candidates only, TE [5-520314-8](https://www.te.com/en/product-5-520314-8.html) and [5-520314-5](https://www.te.com/en/product-5-520314-5.html). Select after measuring the tails. Exclude from loose purchases if supplied assembled. |

## Order from a PCB manufacturer — hold for #8

**Preferred vendor is [PCBWay](https://www.pcbway.com/).** Target one working adapter. Record the quoted batch quantity and any spare boards separately. The local drafts `keyboard-adapter/README.md` and `keyboard-adapter/pin-map.csv` describe an unpowered fit trial. The STEP, GLB and paper gauge are not fabrication data.

| Done | Required | Custom item | Release condition |
| --- | ---: | --- | --- |
| ☐ | 1 | K1 passive rigid PCB, 13 independent matrix paths | Confirm both socket footprints, orientations, board thickness, solder clearance, test points and mounting. |
| ☐ | 1 set if retained | H1 Leonardo header interface and F1 flexible circuit | Qualify the two pin groups, connector engagement, stiffener, flex thickness, bend and strain relief. Quote flex separately if custom. A uniform 13-pin header misses the gap between groups. |

### Before requesting a quote

- [ ] Confirm the membrane route in [#4](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/4). Verify the 40-key matrix and both tails. Omit the adapter, sockets and Leonardo-specific hardware if the wireless fallback wins.
- [ ] Complete [#8](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/8). Verify all 13 paths, pin 1 and connector faces. Check the estimated 1.04 mm clearance above the cap, lid opening and USB route. Exclude the old D artwork.
- [ ] Freeze the board revision, check the layout against the selected manufacturer's rules and inspect copper, mask, legend, outline and drill exports. Include a fabrication drawing with thickness and finish. Add flex stack, coverlay and stiffener details if needed.
- [ ] Choose bare boards or assembly. For assembly, prepare the component BOM with manufacturer part numbers, placement data and orientation drawing. Mark supplied parts to avoid duplicate purchases.

### Compare quotes for the same revision

| Supplier | Intended quote | Batch qty | Delivered GBP incl. shipping and taxes | Delivery date |
| --- | --- | --- | --- | --- |
| [PCBWay](https://www.pcbway.com/orderonline.aspx) · preferred | K1 rigid board and [flex](https://m.pcbway.com/quoteflexible.aspx) separately if retained | Pending | — | — |
| [PCB Train](https://www.pcbtrain.co.uk/products-and-services/pcb-manufacture-and-fabrication/) · UK | K1 rigid prototype | Pending | — | — |
| [Merlin PCB Group](https://www.merlinpcbgroup.com/) · UK | Ask Merlin Flex about F1 and prototype minimums if the flex survives the trial | Pending | — | — |

Compare bare boards with bare boards. Record tooling, assembly, electrical test and spare quantities. No vendor selected beyond preference. No files submitted.

## Reuse and test before ordering replacements

- [ ] Confirm one each of the original ZX81 shell pair, replacement keyboard membrane, Arduino Leonardo, Raspberry Pi 3B, Waveshare 5-inch DSI display and bootable microSD card.
- [ ] Use the existing Pi supply directly at the module. Check under load with the display attached.
- [ ] Test the supplied 50 mm DSI ribbons against the [paper trial](option-d/paper-fit.pdf). Check both insertions, contact faces, pitch and relaxed bend. Choose a different length only if the actual route requires it.
- [ ] Test the existing short USB-A to micro-B lead for Leonardo data, then try one right-angle extension. If the joint or reach fails, buy one data lead sized to the actual C2 route including unplugging slack. Earlier clamp-route lengths do not determine this order.
- [ ] Check direct Ethernet access before using the existing RJ45 extender. Keep the panel power extension optional and the unidentified branched USB cable aside.

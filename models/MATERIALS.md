# ZX81 materials and fit trials

[Shopping list and PCB suppliers](SHOPPING.md)

[Mounting study #10](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/10) · [Compare the three feet offline](prototype-10/Rear-feet.html) · [C2 assembly](https://github.com/Jcraft153/ZX81-Cyberdeck/tree/prototype/10-cover-mounts/models/prototype-10)

**Current preference — C2S split slot.** Keep all three options for a physical comparison. The two front feet, tray, 25 mm band and unmodified ZX81 shells are common to every trial. No filament, screw or adhesive has passed a physical trial yet.

## First print batch

Use one spool and matching print settings for the first comparison. Print one plain sample first to check the pockets. Count that sample toward the batch if it fits.

| File | Quantity | Role | Question |
| --- | ---: | --- | --- |
| [C2 plain](prototype-10/C2-foot.stl) | 4 | Two shared front feet and one plain rear pair | How far does the pod move without guides? |
| [C2S split](prototype-10/C2S-rear.stl) | 2 | Interchangeable rear pair | Can the lips retain the elastic through a bump and still release by hand? |
| [C2T closed](prototype-10/C2T-rear.stl) | 2 | Interchangeable rear pair | Does captive threading improve retention enough to justify the extra work? |

**Eight feet total, four fitted at a time.** The existing STLs are solid fit samples. They cover the three screw locations. Check seat and guide fit before bonding anything. A screw-mounted revision will need distinct left and right geometry.

## Material requirements

| Part | Trial material and quantity | Acceptance checks |
| --- | --- | --- |
| Feet and integral guides | TPU 95A for all eight samples | Grip without marks, level support, no permanent lean. Lips should spring back without tearing, curling away from the base or dropping the band. |
| Pi and screen tray | One PETG trial body with integral runners and slots | Stays flat under band tension and operating heat. Smooth slot mouths, no sharp seams, clear vents and USB access. Use a dummy load first. |
| Band | Soft woven elastic, 25 mm wide, nominal 1.5 mm thick, plus matching thread | Measure stretched width and thickness. Check for fraying, dye transfer, recovery and seam clearance. Set length on the dummy load before sewing. Reserve an open length for C2T. |
| Screw retention | Inspect the three existing fasteners and seats first. Consider rigid sleeves or load spreaders if needed. | Preserve case closure, thread engagement and access for servicing. No exposed metal at desk level or contact with the band. |
| Adhesive fallback | One thin removable pad for the rear foot opposite the expansion opening, subject to compatibility tests | Must bond to the printed material and release from representative shell plastic without residue, discolouration or damage. Include compressed thickness in the foot height. |

The starting choices draw on the flexibility and wear resistance described for [TPU 95A](https://www.prusa3d.com/product/prusament-tpu-95a-filament/) and the mechanical applications described in [Prusa’s PETG guide](https://help.prusa3d.com/article/petg_2059). These are candidate grades. If the TPU lips fold or a screw head sinks in, trial a rigid carrier with a compliant sole before changing every foot.

## Foot attachment map

The owner confirmed three holes and one blank pocket. Names below refer to the case in typing position, keyboard nearest you. The expansion opening identifies the rear screw side even when the machine is flipped. Coordinates come from [the shell model](build.py), in mm from the front left, with X increasing right and Y increasing toward the rear. They are estimates for measurement planning.

| Position | Pocket centre X, Y | Screw centre X, Y | Offset from pocket | Preferred fixing |
| --- | --- | --- | --- | --- |
| Keyboard left | 16, 16 | 18, 17 | 2 right, 1 rearward | Existing screw location |
| Keyboard right | 151, 16 | 149, 17 | 2 left, 1 rearward | Existing screw location |
| Rear by expansion opening | 151, 143 | 149, 140 | 2 left, 3 forward | Existing screw location |
| Other rear | 16, 143 | None | — | Removable pad, no drilling |

### Before cutting screw seats into the foot models

- Measure each pocket, screw centre from two pocket edges, recess depth, head diameter and height, shank diameter, under-head length and original seating depth. Keep the screws identified by location.
- Establish whether the screws clamp the shell halves. A clearance hole can expose a recessed screw without retaining the foot. For capture, check whether a rigid collar can reach the existing bearing surface while trapping a flange on the foot. Avoid using soft TPU as the sole spacer in the case joint.
- Check the rear seat first. The estimated screw axis is only 2 mm from the forward pocket edge. Check the remaining wall, driver access and clearance to the guide. Do not assume a longer screw will fit the blind post or that a centred hole will work.
- Prefer the three existing positions wherever capture is feasible. If the original seating or engagement would change, retain screw access and trial a removable fixing instead. Keep both original shells intact.

## Physical comparison

1. Check the modeled 14 × 10 × 0.65 mm recesses against the real case. Try the 13.4 × 9.4 × 0.5 mm locating tab in each pocket. Check all four feet sit level at 5 mm lift.
2. Point both rear guides toward the keyboard. Check the 26 × 2.05 mm channel after printing. For C2S tuck both edges under the rounded lips. Thread C2T before sewing. Use equivalent loop tension and seam position for each trial.
3. With the same dummy load, desk surface and initial pod position, measure the starting gap to the keyboard. Apply the same gentle forward push three times. Record maximum travel and residual movement separately. Watch whether the band stretches, a foot lifts or the whole case slides.
4. Check clearance under load. The guided designs have just 0.5 mm nominal clearance beneath the guides and 2.3 mm under the elastic before compression. Check for desk contact, rocking, scuffs, blocked ports and seam interference. Repeat after a loaded dwell and several removal cycles.

| Trial | Material, settings and fixing | Starting gap | Peak / residual travel | Foot lift or escape | Desk clearance and marks | Removal and verdict |
| --- | --- | --- | --- | --- | --- | --- |
| C2 plain | Pending | — | — | — | — | — |
| C2S split | Pending | — | — | — | — | — |
| C2T closed | Pending | — | — | — | — | — |

Choose after testing. Reject any arrangement that lets the pod reach the keyboard, pulls a foot loose, marks the case or compromises case closure.

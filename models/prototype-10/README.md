# Prototype #10 · removable Option E mounts

[Shopping list and PCB suppliers](../SHOPPING.md)

[Materials, screw locations and foot trials](../MATERIALS.md)

[Offline comparison](Compare.html) · [Issue #10](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/10)

## C2 · low-profile elastic loop

[Offline comparison](Compare.html?variant=C2) · [STEP](10C2.step.zip) · [Foot sample STL](C2-foot.stl)

![Installed loop, side profile and underside](C2.png)

C2 is the preferred strap direction for a trial. The tray floor sits 8.5 mm above the main deck, parallel to its 4.1° slope. Two integral runners follow the rise at Y 145, with relief over the raised wordmark. The underside vent rows remain open. Overall size is 170 × 175 × 89.6 mm. The earlier A–D notes below still describe the original comparison.

Thread 25 × 1.5 mm elastic through both rounded 27 × 2.6 mm tunnels before sewing a loop. Keep the seam outside the tunnels and check its clearance under the base. Choose the relaxed length by trial with the actual elastic. Disconnect USB and power and stretch the lower run clear of the rear feet to remove the pod. Exploded shows separation only. The loop is drawn in its fitted position.

The band spans Y 106–131 mm. It overlaps the left jack at Y 110 and part of the TV opening. Check the external USB lead, stretch, load retention and marks on a dummy case. No wiring or hardware inside the tray is specified by this study.

The four feet use the modeled 14 × 10 × 0.65 mm pockets. Each sample has a 13.4 × 9.4 × 0.5 mm locating tab, a 15 × 11 mm shoulder and 5 mm lift. The tab locates the foot without locking it. Try one in flexible material before deciding on removable adhesive. Nominal belt clearance is 3.5 mm before seam thickness and foot compression.

Regenerate C2 with models/prototype_10_c2.py, models/prototype_10_c2_sheet.py and models/prototype_10_view.py in the CAD environment.

## Earlier A–D studies

Open Compare.html in a WebGL 2 browser. Use ← / → or the tabs to change mounts at the same angle. Append ?variant=D to open the magnetic study. On cover hides the pod. Mount only hides the ZX81 as well. Exploded separates the common pod for inspection. The wedges would travel with the pod in use. Orange shows retention hardware and teal marks the contact pieces.

![Mount details with the wedges hidden for A and D](Mounts.png)

All four use the stock shell models and the same 133 × 87 mm tray at 25°. The Pi rides behind the screen. This simplified envelope omits wiring, fasteners and the detailed bezel. Disconnect power and USB before releasing any mount.

| STEP assembly | How it holds | What stays behind | Main uncertainty |
| --- | --- | --- | --- |
| [A](10A.step.zip) | Four pairs of reclosable adhesive strips | Four 16 × 14 mm patches | Residue and peeling load on the cover |
| [B](10B.step.zip) | A hand screw presses padded jaws against the upper side walls | Nothing | Local flex above the TV opening and 195 mm overall width |
| [C](10C.step.zip) | A cam buckle tensions a belt through the wedges and under the case | Nothing | The 6 mm belt at Y 116–122 has little room to wander and sits 2 mm below the base |
| [D](10D.step.zip) | Four 14 mm magnets pull against 16 mm steel discs | Discs bonded inside the cover | Opening the case, available pull through the plastic and resistance to sliding |

**Earlier recommendation — B.** It leaves the deck and underside clear after removal and avoids adhesives. Try the jaw on a dummy wall first. If the wall bends before the pod resists a corner tap, try C with enough foot clearance. Compare against the existing E saddle with equal dummy loads and the same centre of gravity. Check tip, slip, marks, access to keys and ports, and USB clearance through repeated removal. No physical trial or load rating yet.

Run models/prototype_10.py, models/prototype_10_sheet.py and models/prototype_10_view.py in that order with the repository CAD Python environment to regenerate. The local branch is prototype/10-cover-mounts. No production decision has been made.
## Optional rear strap guides for C2

[Compare both with C2](Rear-feet.html) · [Detail image](Rear-feet.png)

Keep the plain C2 front feet. Print two identical rear samples of one type in millimetres, with both guides pointing towards the keyboard. The recess tabs locate the feet but do not latch. The tray and both shell halves are unchanged.

| Option | Installation and removal | Files |
| --- | --- | --- |
| C2S split slot | With the band slack, tuck each edge under a rounded lip through the 13 mm gap. Reverse to remove. Check that a twist cannot free one edge. | [Foot STL](C2S-rear.stl) · [Assembly STEP](10C2S.step.zip) |
| C2T closed tunnel | Thread the two feet before sewing the band. Lift both feet out with the module or undo the seam. Permanent attachment would prevent easy removal. | [Foot STL](C2T-rear.stl) · [Assembly STEP](10C2T.step.zip) |

Both guide a 25 × 1.5 mm band through a 26 × 2.05 mm slot. Keep the sewn joint clear of the guides. Nominal desk clearance is 2.3 mm under the band and 0.5 mm under the guide. Print the sample on its side with the slot axis vertical to avoid a long bridge. Check the fit before making a pair.

The lower band clears at 0.1 mm forward displacement and meets the stop by 0.65 mm in CAD. This says nothing about how far the pod can move as the band stretches or the tabs lift. Try C2S first with a dummy load. Compare pod travel and foot movement against C2 under the same gentle forward push. Check the lips, foot retention and desk clearance under load. Both variants are optional.

Regenerate with models/prototype_10_feet.py, models/prototype_10_feet_sheet.py and models/prototype_10_view.py --feet in the CAD environment.

# Option E · removable Pi and display

[Offline viewer](viewer.zip) · [Assembly STEP](E-module.step.zip) · [GLB](E-module.glb) · [Mock-up STLs](E-mockup.zip) · [Paper strips, page 2](../option-d/paper-fit.pdf)

**Try the 50 mm paper strip before printing.** The Pi 3B bolts to the four inner bosses behind the Waveshare display. The two DSI sockets face the same way and their centres line up across the ribbon width. The flex makes one smooth return inside the tray. Removing the module leaves both latches seated. The original ZX81 shells need no cuts.

![Option E assembly, exposed Pi, rear USB route and detail of the internal DSI return](assembly.png)

Extract the viewer and open **ZX81-E.html**. Select **05 DSI loop** for the return, **03 Screen tray** for the Pi mounting pattern and **04 Exploded** for removal. The exploded view shows separation after unplugging. It does not simulate cable motion.

## Compare the two prototypes

| Check | [D · guarded rear loop](../option-d/README.md) | E · removable module |
| --- | --- | --- |
| Pi position | Inside the case | Behind the display, components towards the tray floor |
| DSI path between socket faces | 279.2 mm with two unverified diagonal folds | 43.95 mm with two 90° arcs of 8 mm centreline radius |
| Paper trial | 300 mm leaves 20.8 mm | 50 mm leaves 6.05 mm |
| Leads to release for tray removal | Open guard and tray bridge, release panel DSI | Unplug power and USB at the Pi |
| Leonardo USB between boots | 238.1 mm | 324.92 mm around the outside of the right arm |
| Height in CAD | 92.2 mm | 107.1 mm |
| Main trade-off | Long ribbon and delicate servicing | Heavier module, taller tray and external USB tether |

The [inventory in #1](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/1#issuecomment-7997520615) confirms 50 mm ribbons on hand. Both remaining lengths above must cover **both insertions and any further slack**. Neither is a purchase recommendation. Check pin count, pitch, contact faces and pin 1 against the actual sockets before connecting anything.

## Paper test and hardware

1. With power disconnected, check the 100 mm bar on the [A4 sheet](../option-d/paper-fit.pdf). Cut the 50 × 16 mm paper strip on page 2. Match the real ribbon width and mark both insertion depths and the ends of the stiffeners. Keep paper out of the connectors.
2. Align the Pi on the inner bosses. In tray coordinates the socket mouths are 23 mm apart laterally and 5.42 mm apart in depth. The proposed return has 8.62 mm straight at the screen, two 8 mm radius quarters separated by a 7 mm flat, and 3.2 mm straight at the Pi. Check these straight lengths against the stiffeners and required bend setbacks. Verify the cable maker's bend limits. Never force the return tighter to make it reach.
3. Reject this fit if the strip pulls, twists, buckles, or would bend a stiffener. Even two 3 mm insertions leave only about 0.05 mm spare on this path. Measure the actual relaxed route before deciding on cable length or changing the tray support.
4. The [STL pack](E-mockup.zip) contains the deep tray, bezel and two insert halves in millimetres. Trial four M2.5 × 4 Pi screws, four M2.5 × 30 panel screws and four 25 mm hollow spacers. Confirm boss depths and screw engagement first. The 6 × 18 × 1 mm foam pad on the integral pedestal supports the flat section. Attach it to the pedestal only. Check that closing the tray does not push on the flex. The common rigid mounting isolates the latches from tray movement. The pad provides support without clamping the cable.
5. Reuse the [D clamp and cushion concept](../option-d/README.md#mechanical-proposal). The split insert uses two M1.6 × 10 screws and end pads. It passes the Leonardo USB cable alone. Power enters the module directly. The screen orientation differs by 180° from D. Confirm image and touch orientation together.

## Service and validation

Shut down, disconnect power and unplug the blue USB-A lead at the module. Move the loose plug clear of the right clamp. Support the unit, release both side adjusters, then lift the complete assembly. To separate the display itself, work on the bench with the Pi still attached until the DSI latches are accessible.

The [path report](paths.json) gives simulated lengths in millimetres. USB is measured between boots. Check the actual data cable and its exit direction, allow slack to unplug it, and secure the exposed length against snagging. The model shows a single lead and omits an extension joint. Check the recessed USB, power and network ports for plug and finger access. The clamp must support the added Pi mass. Test for slip and tipping before applying power.

The generator checks solid interference, USB clearance around the arm, the return length, STEP validity and STL meshes. Bench checks remain open in [#2](https://github.com/Jcraft153/ZX81-Cyberdeck/issues/2). Record measurements and photos, repeated unpowered removal, latch stability, clearance, abrasion and cable condition. After reassembly check USB keyboard operation, cooling, display stability and touch at the centre and corners.

From the [models environment](../README.md#rebuilding-and-checking) run `python option_e.py` and `python option_e_views.py`. Use `python option_e.py --check` for geometry only. The two options share the clamp geometry, keyboard proposal and viewer template. See [model sources and licences](../README.md#references).

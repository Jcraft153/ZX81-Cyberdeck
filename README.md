# ZX81 Cyberdeck

[Open the interactive viewer](https://jcraft153.github.io/ZX81-Cyberdeck/)

Compare the case designs in one WebGL 2 viewer. Option E opens first. D-v2 requires cuts to both original shell halves. Use the option links to share a design, or switch among the original layouts to compare them from the same angle.

| Option | Design | What to inspect |
| --- | --- | --- |
| [A](https://jcraft153.github.io/ZX81-Cyberdeck/#A) | Low deck | Header clearance and vent space |
| [B](https://jcraft153.github.io/ZX81-Cyberdeck/#B) | Display stack | Pi placement behind the display |
| [C](https://jcraft153.github.io/ZX81-Cyberdeck/#C) | Rear access | USB and Ethernet openings |
| [D-layout](https://jcraft153.github.io/ZX81-Cyberdeck/#D-layout) | Original clip-on layout | Both original shells and external tray |
| [D](https://jcraft153.github.io/ZX81-Cyberdeck/#D) | Detailed clip-on display | Wiring, padded bridges and split DSI guard |
| [D-v2](https://jcraft153.github.io/ZX81-Cyberdeck/#D-v2) | [Flush side ports](models/option-d-v2/README.md) | Two USB-A ports and Ethernet on the side, HDMI and power beside the DSI guard |
| [E](https://jcraft153.github.io/ZX81-Cyberdeck/#E) | Removable Pi and display | USB return, Pi mounts and internal DSI loop |

Drag to rotate, right-drag to pan, and scroll to zoom. With the model focused, use the arrow keys and + or −. Reset restores the current inspection view. These models still need physical fit checks.

## Creator Comments

Option D & E are the current 'best' option for me, still WIP with component placement and designs.
This is purely a 'for-fun' project, looking to make use of some electronics I had lying around.  
Not intended to be practical for everyday use - just as a cool thing to take to events.

See the [CAD overview](models/README.md), [layout comparison](models/layouts/README.md), [D assembly](models/option-d/README.md) and [E assembly](models/option-e/README.md) for offline viewers, dimensions and trial procedures.

## Local preview

From the repository root, run `python -m http.server 8000 --bind 127.0.0.1` and open [localhost](http://127.0.0.1:8000/). The viewer loads each GLB over HTTP when selected.

## Static export

Run `python viewer/export.py ../zx81-site` with a fresh destination. Publish only the exported directory. It includes the viewer, seven GLBs and a .nojekyll marker. Regenerate the export after changing a model or the viewer.

The [Pages workflow](.github/workflows/pages.yml) publishes this export when viewer files or layout GLBs change on main. You can also run it manually from GitHub Actions.

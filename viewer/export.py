"""Export the static viewer without copying private repository contents."""
import argparse
import hashlib
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "index.html",
    "viewer/style.css",
    "viewer/viewer.js",
    "models/layouts/A-low.glb",
    "models/layouts/B-stack.glb",
    "models/layouts/C-rear.glb",
    "models/layouts/D-saddle.glb",
    "models/option-d/D-detailed.glb",
    "models/option-d-v2/D-v2.glb",
    "models/option-e/E-module.glb",
)


def export(destination):
    # A fresh directory prevents unrelated files from entering the site.
    destination.mkdir(parents=True, exist_ok=False)
    for name in FILES:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    # Keep the HTML and its assets in sync across browser cache lifetimes.
    page = destination / "index.html"
    html = page.read_text(encoding="utf8")
    for asset in ("viewer/style.css", "viewer/viewer.js"):
        version = hashlib.sha256((destination / asset).read_bytes()).hexdigest()[:12]
        html = html.replace(f'"{asset}"', f'"{asset}?v={version}"')
    page.write_text(html, encoding="utf8")
    (destination / ".nojekyll").touch()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New output directory")
    export(parser.parse_args().destination)

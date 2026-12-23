"""Export the static viewer without copying private repository contents."""
import argparse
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
    "models/option-e/E-module.glb",
)


def export(destination):
    # A fresh directory prevents unrelated files from entering the site.
    destination.mkdir(parents=True, exist_ok=False)
    for name in FILES:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    (destination / ".nojekyll").touch()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New output directory")
    export(parser.parse_args().destination)

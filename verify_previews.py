"""Validate the exact external consumer output inventory."""
import argparse
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET

NAMES = {f"{design}-{theme}{suffix}"
         for design in ("comet", "cartographer", "starforge")
         for theme in ("night", "paper")
         for suffix in ("-still.svg", "-animated.svg", ".gif")}

def verify(root, full=False):
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Invalid preview directory")
    if {p.name for p in root.iterdir()} != NAMES:
        raise ValueError("Unexpected preview inventory")
    for name in sorted(NAMES):
        path = root / name
        if path.is_symlink() or not path.is_file() or not 0 < path.stat().st_size <= 20 * 1024 * 1024:
            raise ValueError(f"Invalid preview file: {name}")
        if name.endswith(".svg"):
            svg = ET.parse(path).getroot()
            if svg.tag != "{http://www.w3.org/2000/svg}svg" or svg.get("data-source") != "github_contribution_calendar":
                raise ValueError(f"Unexpected SVG provenance: {name}")
        else:
            with path.open("rb") as stream:
                if stream.read(6) not in (b"GIF87a", b"GIF89a"):
                    raise ValueError(f"Invalid GIF signature: {name}")
            if full:
                from PIL import Image
                with Image.open(path) as image:
                    if image.size != (720, 234) or image.n_frames < 8:
                        raise ValueError(f"Invalid GIF dimensions or frames: {name}")
                    duration = sum((image.seek(i) or image.info["duration"]) for i in range(image.n_frames))
                    if duration != 16000:
                        raise ValueError(f"Unexpected GIF duration: {name}")
    print("Verified twelve official SVGs and six GIFs")

def publish(stage):
    dest = Path("assets/constellation")
    for parent in (dest.parent, dest):
        if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
            raise ValueError("Unsafe publication directory")
    if dest.exists():
        verify(dest)
    dest.mkdir(parents=True, exist_ok=True)
    for name in sorted(NAMES):
        shutil.copyfile(stage / name, dest / name)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    verify(args.root, args.full)
    if args.publish:
        publish(args.root)

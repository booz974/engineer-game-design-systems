"""Create a new design packet, refusing existing destinations."""
import argparse
import json
from pathlib import Path
from shutil import copyfile
from audit import template

ASSETS = Path(__file__).resolve().parents[1]/"assets"


def create(folder, example):
    src = ASSETS/"examples"/(example+".json")
    if example not in ("cash","clues","retry"):
        raise ValueError("unknown example")
    folder.mkdir(parents=True, exist_ok=False)
    for f in (ASSETS/"templates").glob("*.md"):
        copyfile(f,folder/f.name)
    copyfile(src, folder/"model.json")
    (folder/"evidence.json").write_text(json.dumps(template(),indent=2)+"\n", encoding="utf8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder",type=Path)
    p.add_argument("--example",choices=["cash","retry","clues"],default="cash")
    a = p.parse_args()
    try:
        create(a.folder,a.example)
    except OSError as exc:
        p.error(str(exc))

"""Locate candidate game files by path only. No source execution."""
import argparse
import json
import os
import re
from pathlib import Path


def scan(root):
    if not root.is_dir():
        raise ValueError("expected repository directory")
    patterns = {"rules":"rules|reducer|simulat|turn|state.machine|econom",
                "input":"input|control|gesture|pointer|keyboard",
                "render":"render|sprite|canvas|viewport|camera|shader|scene",
                "content":"quest|level|story|dialog|mission|tutorial",
                "persistence":"save|persist|migration|snapshot|checkpoint|storage",
                "learning":"skill|lesson|mastery|competenc|curricul",
                "tests":"test|spec|fixture|replay|playwright",
                "metrics":"telemetry|analytics|metric|consent"}
    found = {k: [] for k in patterns}
    skip = {"node_modules","vendor","build","target","dist","coverage","__pycache__","Library"}
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in skip)
        for f in sorted(files):
            path = Path(base)/f
            if f.startswith(".") or path.is_symlink():
                continue
            name = path.relative_to(root).as_posix()
            for k, pattern in patterns.items():
                if len(found[k]) < 15 and re.search(pattern,name,re.I):
                    found[k].append(name)
    return found


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    try:
        print(json.dumps(scan(p.parse_args().root), indent=2))
    except ValueError as exc:
        p.error(str(exc))

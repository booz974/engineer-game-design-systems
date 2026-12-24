"""Explore an explicitly bounded deterministic game. No eval or remote I/O."""
import argparse
import json
from collections import deque
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def names(items):
    return (isinstance(items, list) and all(isinstance(s, str) and s.strip()
            for s in items) and len(items) == len(set(items)))


def validate(m):
    require(isinstance(m, dict) and set(m) == {
        "start", "scenes", "goals", "losses", "resources", "actions"}, "wrong model fields")
    scenes = m["scenes"]
    require(names(scenes) and m["start"] in scenes, "bad scenes/start")
    g, l = m["goals"], m["losses"]
    require(names(g) and g and names(l) and not set(g) & set(l)
            and set(g+l) <= set(scenes) and m["start"] not in g+l, "bad terminals")
    require(isinstance(m["resources"], dict), "resources must be an object")
    for k, v in m["resources"].items():
        require(k.strip() and isinstance(v, list) and len(v) == 3
                and all(type(x) is int for x in v) and v[0] <= v[1] <= v[2],
                f"expected [min, initial, max] for {k}")
    require(isinstance(m["actions"], list) and m["actions"], "missing actions")
    ids = []
    for a in m["actions"]:
        require(isinstance(a, dict) and {"id", "from", "to"} <= set(a)
                <= {"id", "from", "to", "min", "max", "delta"}, "bad action fields")
        ids.append(a["id"])
        require(a["from"] in scenes and a["from"] not in g+l and a["to"] in scenes,
                f"bad edge {ids[-1]}")
        for field in ("min", "max", "delta"):
            d = a.get(field, {})
            require(isinstance(d, dict) and set(d) <= set(m["resources"])
                    and all(type(x) is int for x in d.values()), f"bad {field} in {ids[-1]}")
    require(names(ids), "invalid or duplicate action id")


def explore(m, limit=20000):
    validate(m)
    require(limit > 0, "positive limit required")
    keys = sorted(m["resources"])
    lo, initial, hi = ([m["resources"][k][i] for k in keys] for i in range(3))
    start = (m["start"], *initial)
    pred, back, queue = {start: None}, {start: []}, deque([start])
    used, wins, dead, escapes = set(), {}, [], []
    def trace(s):
        steps = []
        while pred[s]:
            s, action = pred[s]
            steps.append(action)
        return steps[::-1]
    while queue:
        s = queue.popleft()
        if s[0] in m["goals"]:
            wins.setdefault(s[0], s)
            continue
        if s[0] in m["losses"]:
            continue
        moved = False
        for a in m["actions"]:
            if a["from"] != s[0] or any(not a.get("min", {}).get(k, lo[i]) <= s[i+1]
                    <= a.get("max", {}).get(k, hi[i]) for i, k in enumerate(keys)):
                continue
            used.add(a["id"])
            vals = [s[i+1]+a.get("delta", {}).get(k, 0) for i, k in enumerate(keys)]
            if any(not x <= v <= y for x, v, y in zip(lo, vals, hi)):
                if len(escapes) < 3:
                    escapes.append({"path": trace(s)+[a["id"]], "values": dict(zip(keys, vals))})
                continue
            moved = True
            t = (a["to"], *vals)
            if t not in pred:
                if len(pred) >= limit:
                    return {"status": "UNKNOWN", "states": len(pred), "reason": "state limit",
                            "bounds_examples": escapes}
                pred[t], back[t] = (s, a["id"]), []
                queue.append(t)
            back[t].append(s)
        if not moved:
            dead.append(s)
    good = {s for s in pred if s[0] in m["goals"]+m["losses"]}
    queue.extend(good)
    while queue:
        for s in back[queue.popleft()]:
            if s not in good:
                good.add(s)
                queue.append(s)
    traps = [s for s in pred if s not in good]
    missing = sorted(set(m["scenes"]) - {s[0] for s in pred})
    unused = sorted({a["id"] for a in m["actions"]}-used)
    return {"status": "FAIL" if traps or missing or escapes or unused else "PASS",
            "states": len(pred), "resource_order": keys,
            "goal_paths": {k: trace(v) for k, v in wins.items()},
            "dead_ends": len(dead), "no_terminal_path": len(traps),
            "trap_examples": [{"state": s, "path": trace(s)} for s in traps[:3]],
            "bounds_examples": escapes, "unreachable_scenes": missing, "unused_actions": unused}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("model", type=Path)
    p.add_argument("--limit", type=int, default=20000)
    args = p.parse_args()
    try:
        result = explore(json.loads(args.model.read_text(encoding="utf8")), args.limit)
    except (OSError, ValueError, TypeError) as err:
        p.error(str(err))
    print(json.dumps(result, indent=2))
    raise SystemExit({"PASS": 0, "FAIL": 1, "UNKNOWN": 2}[result["status"]])

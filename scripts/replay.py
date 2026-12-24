"""Small executable specification for local turn games. No durable storage layer."""
import argparse
import json
from pathlib import Path
from explore import validate, require


def initial(model):
    validate(model)
    return {"version": 1, "scene": model["start"],
            "values": {k:v[1] for k,v in model["resources"].items()}, "log": []}


def step(model, state, cmd):
    require(isinstance(cmd,dict) and set(cmd) == {"token","action","revision"}
            and isinstance(cmd["token"],str) and cmd["token"].strip()
            and isinstance(cmd["action"],str) and type(cmd["revision"]) is int,
            "invalid command")
    for previous in state["log"]:
        if previous["token"] == cmd["token"]:
            require(previous == cmd, "token collision")
            return state
    require(cmd["revision"] == len(state["log"]), "stale command")
    edge = next((a for a in model["actions"] if a["id"] == cmd["action"]
                 and a["from"] == state["scene"]), None)
    require(edge is not None, "illegal action")
    updated = {}
    for k, v in state["values"].items():
        low, _, high = model["resources"][k]
        require(edge.get("min",{}).get(k,low) <= v <= edge.get("max",{}).get(k,high),
                "guard failed")
        updated[k] = v+edge.get("delta",{}).get(k,0)
        require(low <= updated[k] <= high, "outside bounds")
    return {"version":1,"scene":edge["to"],"values":updated,"log":state["log"]+[cmd.copy()]}


def restore(model, raw):
    saved = json.loads(raw)
    require(isinstance(saved,dict) and type(saved.get("version")) is int
            and saved["version"] == 1 and isinstance(saved.get("log"),list), "unsupported save")
    state = initial(model)
    for cmd in saved["log"]:
        state = step(model, state, cmd)
    require(json.dumps(state, sort_keys=True) == json.dumps(saved, sort_keys=True),
            "save diverges from replay")
    return state


def run(model, actions):
    state = initial(model)
    for i, action in enumerate(actions):
        cmd = {"token":str(i),"action":action,"revision":i}
        before = restore(model,json.dumps(state))
        expected = step(model,state,cmd)
        after = restore(model,json.dumps(expected))
        require(step(model,before,cmd) == expected == step(model,after,cmd), "resume mismatch")
        state = after
    return state


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("model",type=Path)
    p.add_argument("actions",nargs="+")
    a = p.parse_args()
    try:
        print(json.dumps(run(json.loads(a.model.read_text(encoding="utf8")),a.actions),indent=2))
    except (ValueError,TypeError,OSError) as exc:
        p.error(str(exc))

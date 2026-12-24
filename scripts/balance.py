"""Stress-test a teaching economy with paired demand paths and explicit policies."""
import argparse
import json
import random
from statistics import median


def simulate(c, runs=200, seed=7):
    fields = {"turns", "opening", "fixed", "price", "unit_cost", "capacity", "demand", "lag"}
    if (not isinstance(c, dict) or set(c) != fields or type(runs) is not int or runs < 1
            or any(type(c[k]) is not int or c[k] < 0 for k in fields-{"demand"})
            or not isinstance(c["demand"], list) or not c["demand"]
            or any(type(x) is not int or x < 0 for x in c["demand"])
            or not 1 <= c["turns"] <= 10000 or runs*c["turns"] > 2000000):
        raise ValueError("check nonnegative integers, demand, horizon or simulation budget")
    rng = random.Random(seed)
    data = {k: [] for k in ["idle", "full", "reserve", "match"]}
    for _ in range(runs):
        path = rng.choices(c["demand"], k=c["turns"])
        for policy, rows in data.items():
            cash, owed, failed = c["opening"], {}, False
            for t, d in enumerate(path):
                cash += owed.pop(t, 0)
                cash -= c["fixed"]
                if cash < 0:
                    failed = True
                    break
                unit = c["unit_cost"]
                budget = max(0, cash - (c["fixed"]*c["lag"] if policy == "reserve" else 0))
                cap = min(c["capacity"], budget//unit if unit else c["capacity"])
                qty = 0 if policy == "idle" else min(cap, d) if policy == "match" else cap
                cash -= qty*unit
                owed[t+c["lag"]] = c["price"]*min(qty, d)
                cash += owed.pop(t, 0)
            rows.append((failed, cash, sum(owed.values())))
    return {"runs": runs, "seed": seed, "policies": {
        k: {"shortfalls": sum(x[0] for x in v), "median_cash": median(x[1] for x in v),
            "median_receivable": median(x[2] for x in v),
            "median_net": median(x[1]+x[2] for x in v)} for k,v in data.items()}}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("config")
    p.add_argument("--runs", type=int, default=200)
    p.add_argument("--seed", type=int, default=7)
    a = p.parse_args()
    try:
        with open(a.config, encoding="utf8") as f:
            print(json.dumps(simulate(json.load(f), a.runs, a.seed), indent=2))
    except (ValueError, OSError) as exc:
        p.error(str(exc))

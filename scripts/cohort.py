"""Summarize one anonymized row per starter in a single variant, at a fixed cutoff."""
import argparse
import csv
import json
from math import sqrt


def estimate(success, total):
    out = {"yes": success, "n": total}
    if total:
        p, z = success/total, 1.96
        a = p + z*z/(2*total)
        b = z*sqrt((p*(1-p)+z*z/(4*total))/total)
        out["rate"] = round(p, 4)
        out["wilson95"] = [round((a+s*b)/(1+z*z/total), 4) for s in (-1, 1)]
    return out


def summarize(rows):
    seen = set()
    fields = ["id", "age_days", "d1", "d7", "d30", "transfer7", "assisted7"]
    scores = {k: [] for k in fields[2:5]+["independent_transfer7", "transfer_observed7"]}
    for r in rows:
        if (set(r) != set(fields) or not all(isinstance(v, str) for v in r.values())
                or not r["id"].strip() or r["id"].strip() in seen or not r["age_days"].isdigit()):
            raise ValueError("bad columns, age or duplicate id")
        seen.add(r["id"].strip())
        age = int(r["age_days"])
        for k in fields[2:]:
            eligible = age > (int(k[1:]) if k.startswith("d") else 7)
            valid = ("0","1") if eligible and k.startswith("d") else ("0","1","") if eligible else ("",)
            if r[k] not in valid:
                raise ValueError(f"incomplete window or invalid value in {k}")
            if eligible and k.startswith("d"):
                scores[k].append(int(r[k]))
        if bool(r["transfer7"]) != bool(r["assisted7"]):
            raise ValueError("transfer and assistance must be paired")
        if age > 7:
            scores["transfer_observed7"].append(int(bool(r["transfer7"])))
            if r["assisted7"] == "0":
                scores["independent_transfer7"].append(int(r["transfer7"]))
    if not seen:
        raise ValueError("empty cohort")
    return {"starters": len(seen), **{k: estimate(sum(v), len(v)) for k,v in scores.items()}}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    try:
        with open(p.parse_args().csv, encoding="utf8", newline="") as f:
            print(json.dumps(summarize(csv.DictReader(f)), indent=2))
    except (ValueError, OSError) as exc:
        p.error(str(exc))

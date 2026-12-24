"""Lint a scoped evidence ledger. Human review of evidence is always required."""
import argparse
import json
from pathlib import Path

RULES = {
    "decision": "Show an input and alternative with materially different outcomes.",
    "rules": "Replay success, failure and a recovery. Check reachability and exploits.",
    "experience": "Observe target players interpreting the result and planning another move.",
    "access": "Exercise target devices, alternative controls and equivalent cues.",
    "continuity": "Interrupt before/after commit. Reopen, migrate and retry exactly once.",
    "agency": "Verify exit, absence and consent. Document any pressure or data collection.",
    "transfer": "Demonstrate independent performance in a materially different task.",
    "delivery": "Show build, regression, budgets, version and rollback evidence."
}


def template():
    return {"scope": "", "revision": "", "educational": True,
            "gates": {k: {"status": "UNKNOWN", "evidence": "", "next": v} for k,v in RULES.items()}}


def audit(m):
    if (not isinstance(m,dict) or set(m) != set(template()) or type(m["educational"]) is not bool
            or not isinstance(m["gates"],dict) or set(m["gates"]) != set(RULES)):
        raise ValueError("use the generated ledger shape and all gates")
    errors, failures, pending = [], [], []
    def meaningful(s):
        return isinstance(s,str) and s.strip().lower() not in ("", "todo","tbd","unknown","n/a","pass","-")
    for key in ("scope","revision"):
        if not meaningful(m[key]):
            errors.append(key)
    for k,g in m["gates"].items():
        if not isinstance(g,dict) or set(g) != {"status","evidence","next"}:
            raise ValueError("wrong gate fields")
        st = g["status"]
        if st not in ("PASS","FAIL","UNKNOWN","NA"):
            raise ValueError("invalid status")
        if st == "NA" and (k in ("decision","rules","agency") or k == "transfer" and m["educational"]):
            errors.append(k+": applicability")
        if st != "UNKNOWN" and not meaningful(g["evidence"]):
            errors.append(k+": evidence")
        if st in ("FAIL","UNKNOWN") and not meaningful(g["next"]):
            errors.append(k+": next")
        if st == "FAIL":
            failures.append(k)
        if st == "UNKNOWN":
            pending.append(k)
    status = "BLOCKED" if errors or failures else "INCOMPLETE" if pending else "REVIEW"
    return dict(status=status, invalid=errors, failed=failures, unknown=pending)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    try:
        report = audit(json.loads((p.parse_args().folder/"evidence.json").read_text(encoding="utf8")))
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if report["status"] == "REVIEW" else 1)

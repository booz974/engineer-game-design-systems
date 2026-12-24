"""Offline regression suite. Run from any directory."""
import sys
sys.dont_write_bytecode = True
import csv
import json
import re
import tempfile
import unittest
from pathlib import Path
from audit import audit, template
from balance import simulate
from cohort import summarize
from explore import explore
from inspect_repo import scan
from replay import initial, restore, run, step
from scaffold import create
from water import evaluate

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT/"assets"/"examples"


def sample(key):
    return json.loads((EX/(key+".json")).read_text(encoding="utf8"))


class Rules(unittest.TestCase):
    def setUp(self):
        self.m = sample("cash")

    def test_examples(self):
        for key,n in [("cash",7),("retry",4),("clues",6)]:
            r = explore(sample(key))
            self.assertEqual((r["status"],r["states"]), ("PASS",n))

    def test_no_overclaim_at_cap(self):
        self.assertEqual(explore(self.m,2)["status"], "UNKNOWN")

    def test_unreachable(self):
        self.m["scenes"].append("ghost")
        self.assertEqual(explore(self.m)["unreachable_scenes"], ["ghost"])

    def test_bounds(self):
        self.m["resources"]["cash"][2] = 9
        self.assertEqual(explore(self.m)["bounds_examples"][0]["path"], ["discount_for_cash"])

    def test_closed_cycle(self):
        self.m["scenes"].append("loop")
        self.m["actions"].extend([dict(id="trap",to="loop",**{"from":"order"}),
                                  dict(id="wait",to="loop",**{"from":"loop"})])
        r = explore(self.m)
        self.assertEqual((r["dead_ends"],r["no_terminal_path"]), (0,1))

    def test_dead_end(self):
        self.m["actions"].pop(3)
        self.assertGreater(explore(self.m)["dead_ends"], 0)

    def test_reject_schema(self):
        for val in [True,2.5,"3"]:
            self.m["resources"]["cash"][1] = val
            with self.assertRaises(ValueError):
                explore(self.m)

    def test_duplicate_id(self):
        self.m["actions"].append(self.m["actions"][0])
        with self.assertRaises(ValueError):
            explore(self.m)

    def test_water(self):
        r = evaluate()
        self.assertEqual(r["winning_plans"], ["ACC","BBC"])
        self.assertEqual(r["model_check"]["states"], 10)

    def test_restore_cash(self):
        self.assertEqual(run(self.m,["invoice","factor","pay_rent"])["values"],dict(cash=2,due=0))

    def test_invalid_pay(self):
        with self.assertRaisesRegex(ValueError,"guard"):
            run(self.m,["invoice","pay_rent"])

    def test_conflict(self):
        s = run(self.m,["invoice"])
        for token in ("0","other"):
            with self.assertRaises(ValueError):
                step(self.m,s,dict(token=token,action="factor",revision=0))

    def test_corrupt(self):
        s = initial(self.m)
        s["values"]["cash"] = 9
        with self.assertRaises(ValueError):
            restore(self.m,json.dumps(s))

    def test_future_version(self):
        with self.assertRaises(ValueError):
            restore(self.m,'{"version":2,"log":[]}')

    def test_two_orders(self):
        m = sample("clues")
        for a,b in [("interview","inspect_record"),("inspect_record","interview")]:
            self.assertEqual(run(m,[a,b,"present","explain_sequence"])["scene"],"resolved")

    def test_timeout(self):
        for action,count in [("new_order_key",2),("repeat_same_key",1)]:
            self.assertEqual(run(sample("retry"),["lost_receipt",action])["values"]["charges"],count)


class Research(unittest.TestCase):
    def setUp(self):
        with (EX/"cohort.csv").open(encoding="utf8") as f:
            self.rows = list(csv.DictReader(f))

    def test_eligibility(self):
        r = summarize(self.rows)
        self.assertEqual([r[k]["n"] for k in ("d1","d7","d30","independent_transfer7")],[4,3,1,1])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            summarize(self.rows*2)

    def test_censoring(self):
        self.rows[-1]["d7"] = "0"
        with self.assertRaises(ValueError):
            summarize(self.rows)

    def test_missing_assistance(self):
        self.rows[0]["assisted7"] = ""
        with self.assertRaises(ValueError):
            summarize(self.rows)

    def test_empty_window(self):
        self.assertNotIn("rate",summarize(self.rows[-1:])["d1"])

    def test_seed(self):
        self.assertEqual(simulate(sample("market")), simulate(sample("market")))

    def test_cash_timing(self):
        c = dict(opening=6,turns=2,fixed=2,unit_cost=4,capacity=1,price=7,demand=[1],lag=2)
        self.assertEqual(simulate(c,1)["policies"]["full"]["shortfalls"],1)
        c["lag"] = 0
        self.assertEqual(simulate(c,1)["policies"]["full"]["median_cash"],8)

    def test_demand(self):
        with self.assertRaises(ValueError):
            simulate(dict(sample("market"),demand=[]))


class Package(unittest.TestCase):
    def test_links(self):
        for f in ROOT.rglob("*.md"):
            for name in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding="utf8")):
                if not name.startswith("https://"):
                    self.assertTrue((f.parent/name).is_file(), (f,name))

    def test_entry(self):
        doc = (ROOT/"SKILL.md").read_text(encoding="utf8")
        self.assertTrue(doc.startswith("---\nname: engineer-game-design-systems\ndescription:"))
        for f in (ROOT/"references").glob("*.md"):
            self.assertIn("references/"+f.name,doc)
        for f in (ROOT/"scripts").glob("*.py"):
            self.assertIn("scripts/"+f.name,doc)

    def test_packet(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)/"game"
            create(folder,"retry")
            self.assertEqual(len(list(folder.glob("*.md"))),5)
            self.assertEqual(json.loads((folder/"model.json").read_text()),sample("retry"))
            self.assertIn("rules.md",scan(folder)["rules"])
            with self.assertRaises(FileExistsError):
                create(folder,"cash")

    def test_ledger(self):
        m = template()
        self.assertEqual(audit(m)["status"],"BLOCKED")
        m.update(scope="Demo",revision="build1")
        self.assertEqual(audit(m)["status"],"INCOMPLETE")
        for g in m["gates"].values():
            g.update(status="PASS",evidence="synthetic record")
        self.assertEqual(audit(m)["status"],"REVIEW")
        m["gates"]["transfer"]["status"]="NA"
        self.assertEqual(audit(m)["status"],"BLOCKED")
        m["educational"]=False
        m["gates"]["rules"]["status"]="FAIL"
        self.assertEqual(audit(m)["failed"],["rules"])

    def test_false_pass(self):
        m = template()
        m["gates"]["decision"]["status"]="PASS"
        self.assertIn("decision: evidence",audit(m)["invalid"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

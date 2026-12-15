"""Offline tests for scripts/ldw.py. Run: python -m unittest discover -s tests"""
# harvestwright: 1y66rh1-play https://github.com/kevintngo/cinderwatch tier - 2026-11-28
# harvestwright: kevintngo-lumenwake https://github.com/kevintngo/lumenwake tier - 2026-11-28
# harvestwright: kevintngo-procedural-rpg https://github.com/kevintngo/procedural-rpg tier - 2026-11-28
import contextlib
# harvestwright: sjrussell-longevitygame https://github.com/SJRussell/LongevityGame tier - 2026-12-15
import io
import json
import math
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "ludowright", "scripts"))
import ldw  # noqa: E402


def good_finding(**kw):
    f = {"id": "F-001", "severity": "major", "category": "dominant-strategy", "title": "One card wins every run",
         "location": {"file": "docs/cards.txt", "rule": "Overclock"}, "principle": {"name": "no dominant strategy", "source": "kb/review-rubric.md R-03"},
         "evidence": "Overclock costs 1 and doubles output; nothing else at cost 1 comes close", "suggestion": "Cost 2, or exhaust on use",
         "impact": "high", "effort": "S", "confidence": "high"}
    f.update(kw)
    return f


def doc(findings, kind="review"):
    return {"format": "ludowright-findings", "version": "1.0", "game": "Test", "kind": kind, "date": "2026-10-29",
            "sources_read": ["docs/cards.txt"], "findings": findings}


class Findings(unittest.TestCase):
    def test_valid_file_passes(self):
        errs, warns = ldw.validate_findings(doc([good_finding()]))
        self.assertEqual(errs, [])

    def test_missing_principle_and_bad_severity_fail(self):
        f = good_finding(severity="huge")
        del f["principle"]
        errs, _ = ldw.validate_findings(doc([f]))
        self.assertTrue(any("severity" in e for e in errs))
        self.assertTrue(any("missing principle" in e for e in errs))

    def test_duplicate_ids_and_unknown_category(self):
        errs, _ = ldw.validate_findings(doc([good_finding(), good_finding(category="vibes")]))
        self.assertTrue(any("duplicate id" in e for e in errs))
        self.assertTrue(any("unknown category" in e for e in errs))

    def test_improve_needs_impact_and_effort(self):
        f = good_finding()
        del f["effort"]
        errs, _ = ldw.validate_findings(doc([f], kind="improve"))
        self.assertTrue(any("impact and effort" in e for e in errs))

    def test_feel_finding_warns_without_handoff(self):
        _, warns = ldw.validate_findings(doc([good_finding(category="feel")]))
        self.assertTrue(any("juice-scan" in w for w in warns))

    def test_wrong_major_version_fails(self):
        d = doc([])
        d["version"] = "2.0"
        errs, _ = ldw.validate_findings(d)
        self.assertTrue(any("version" in e for e in errs))

    def test_md_ranks_by_severity(self):
        md = ldw.findings_md(doc([good_finding(id="F-002", severity="minor", title="Minor thing"), good_finding()]))
        self.assertLess(md.index("F-001 · One card"), md.index("F-002 · Minor thing"))
        self.assertIn("Principle: no dominant strategy (kb/review-rubric.md R-03)", md)

    def test_stage_and_built_are_checked_and_shown(self):
        d = doc([good_finding(built="no"), good_finding(id="F-002", built="maybe")])
        d["stage"] = "prototype"
        errs, _ = ldw.validate_findings(d)
        self.assertEqual([e for e in errs if "built" in e], ["F-002: built must be one of no, partial"])
        d["findings"].pop()
        md = ldw.findings_md(d)
        self.assertIn("Stage: prototype", md)
        self.assertIn("1 of them on parts not built yet", md)
        self.assertIn("(not built yet)", md)
        d["stage"] = "beta"
        self.assertTrue(any("stage" in e for e in ldw.validate_findings(d)[0]))

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "f.json")
            with open(p, "w", encoding="utf-8") as fh:
                json.dump(doc([good_finding(id="X")]), fh)
            with contextlib.redirect_stdout(io.StringIO()) as out:
                code = ldw.main(["findings", "validate", p])
            self.assertEqual(code, 1)
            self.assertIn("INVALID", out.getvalue())


class Maths(unittest.TestCase):
    def test_deck_shape_flags_and_counts(self):
        rows = [{"cost": c, "keywords": k, "pool": p, "upgrades": u} for c, k, p, u in
                [(0, "exhaust", "a", 2), (1, "exhaust;retain", "a", 2), (1, "", "a", 1), (2, "exhaust", "b", 2), (3, "", "b", 2)]]
        r = ldw.deck_shape(rows)
        self.assertEqual(r["cost_hist"], {0: 1, 1: 2, 2: 1, 3: 1})
        self.assertAlmostEqual(r["mean_cost"], 1.4)
        self.assertAlmostEqual(r["keywords"]["exhaust"], 0.6)
        self.assertAlmostEqual(r["branching_share"], 0.8)
        self.assertEqual(r["flags"], [])
        r = ldw.deck_shape(rows + [{"cost": 0, "keywords": "exhaust", "pool": "a"}] * 3)
        self.assertTrue(any(f.startswith("ZERO_COST") for f in r["flags"]))
        self.assertTrue(any(f.startswith("KEYWORD_EVERYWHERE exhaust") for f in r["flags"]))
        self.assertTrue(any(f.startswith("POOL_UNEVEN") for f in r["flags"]))

    def test_ev_golden(self):
        s = ldw.ev_stats([{"outcome": "miss", "value": 0, "weight": 1}, {"outcome": "hit", "value": 6, "weight": 2},
                          {"outcome": "crit", "value": 12, "weight": 1}])
        self.assertAlmostEqual(s["ev"], 6.0)
        self.assertAlmostEqual(s["sd"], math.sqrt(18))

    def test_curve_recovers_weights_and_flags_outlier(self):
        rows = [{"name": f"c{i}", "damage": d, "block": b, "cost": 1 + 0.5 * d + 0.25 * b} for i, (d, b) in
                enumerate([(2, 0), (4, 0), (0, 4), (0, 8), (2, 4), (6, 2)])]
        rows.append({"name": "bargain", "damage": 8, "block": 4, "cost": 2.0})  # fair cost is 6
        fit = ldw.fit_curve(rows, ["damage", "block"])
        self.assertIsNotNone(fit)
        bargain = [i for i in fit["items"] if i["name"] == "bargain"][0]
        self.assertLess(bargain["delta"], 0)
        clean = ldw.fit_curve(rows[:-1], ["damage", "block"])
        self.assertAlmostEqual(clean["weights"]["damage"], 0.5, places=4)
        self.assertAlmostEqual(clean["intercept"], 1.0, places=4)

    def test_curve_folds_several_currencies(self):
        self.assertEqual(ldw.parse_rates("gold:1,wood:0.5,ore"), {"gold": 1.0, "wood": 0.5, "ore": 1.0})
        rows = [{"name": f"b{i}", "gold": g, "wood": w, "power": 1 + 0.5 * (g + 0.5 * w)} for i, (g, w) in
                enumerate([(2, 0), (4, 2), (0, 4), (6, 2), (2, 6), (8, 0)])]
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "t.json")
            with open(p, "w", encoding="utf-8") as fh:
                json.dump({"rows": rows, "attrs": ["power"]}, fh)
            with contextlib.redirect_stdout(io.StringIO()) as out:
                code = ldw.main(["curve", p, "--costs", "gold:1,wood:0.5", "--json"])
        self.assertEqual(code, 0)
        fit = json.loads(out.getvalue())
        self.assertAlmostEqual(fit["weights"]["power"], 2.0, places=4)
        self.assertEqual(fit["flagged"], 0)

    def test_economy_flags_leak_and_drain(self):
        t = {"rows": [{"resource": "gold", "kind": "source", "name": "mine", "amount": 5},
                      {"resource": "gold", "kind": "sink", "name": "upkeep", "amount": 2},
                      {"resource": "food", "kind": "start", "amount": 10},
                      {"resource": "food", "kind": "sink", "name": "eat", "amount": 3},
                      {"resource": "food", "kind": "source", "name": "farm", "amount": 1}]}
        e = ldw.economy(t, 10)
        self.assertEqual(e["gold"]["net"], 3)
        self.assertTrue(any(f.startswith("LEAK") for f in e["gold"]["flags"]))
        self.assertTrue(any(f.startswith("DRAIN: runs out by period 6") for f in e["food"]["flags"]))

    def test_craft_flags_uncapped_stack_gather_and_sinks(self):
        t = {"max_power": 4,
             "multipliers": [{"name": "double dice", "factor": 2}, {"name": "bigger die", "factor": 1.5, "max_stacks": 1}],
             "gather": [{"name": "forage"}, {"name": "camp forage", "per_session": 5}, {"name": "market", "per_session": 2}],
             "stock": [{"name": "herbs"}, {"name": "potions", "sinks": ["spoilage"]}]}
        r = ldw.craft(t)
        self.assertIsNone(r["max_power"])
        self.assertIn("UNCAPPED-STACK: double dice", r["flags"])
        self.assertIn("NO-GATHER-CAP: forage", r["flags"])
        self.assertIn("HIGH-CADENCE: camp forage", r["flags"])
        self.assertIn("NO-SINK: herbs", r["flags"])
        self.assertNotIn("NO-SINK: potions", r["flags"])

    def test_craft_capped_power_spike_and_clean(self):
        t = {"max_power": 4, "multipliers": [{"name": "a", "factor": 2, "max_stacks": 3}]}
        self.assertTrue(any(f.startswith("POWER-SPIKE") for f in ldw.craft(t)["flags"]))
        t["max_power"] = 8
        r = ldw.craft(t)
        self.assertEqual(r["max_power"], 8)
        self.assertEqual(r["flags"], [])

    def test_dot_golden_constant_resist(self):
        r = ldw.dot({"resist": 0.5, "damage": 4, "interval": 6})
        self.assertAlmostEqual(r["expected_ticks"], 1.0, places=9)
        self.assertAlmostEqual(r["expected_damage"], 4.0, places=9)
        self.assertAlmostEqual(r["expected_time"], 6.0, places=9)
        self.assertAlmostEqual(r["escape_in_window"], 0.875, places=9)
        self.assertEqual(r["flags"], [])

    def test_dot_penalty_no_exit_and_trapped(self):
        r = ldw.dot({"resist": 0.3, "penalty": 0.1, "damage": 2})
        self.assertIsNone(r["expected_ticks"])
        self.assertTrue(any(f.startswith("NO-EXIT") for f in r["flags"]))
        r = ldw.dot({"resist": 0.3, "penalty": 0.1, "damage": 2, "max_ticks": 3})
        self.assertAlmostEqual(r["expected_ticks"], 0.7 + 0.56 + 0.504, places=9)
        self.assertAlmostEqual(r["escape_in_window"], 0.496, places=9)
        self.assertTrue(any(f.startswith("TRAPPED") for f in r["flags"]))
        self.assertFalse(any(f.startswith("SPIRAL") for f in r["flags"]))

    def test_dot_resist_floor_bounds_the_spiral(self):
        r = ldw.dot({"resist": 0.9, "penalty": 0.05, "damage": 1})
        self.assertTrue(any(f.startswith("NO-EXIT") for f in r["flags"]))
        r = ldw.dot({"resist": 0.5, "penalty": 0.5, "min_resist": 0.5, "damage": 1})
        self.assertAlmostEqual(r["expected_ticks"], 1.0, places=9)
        self.assertEqual(r["flags"], [])

    def test_sim_draw_mean_within_band_of_exact_ev(self):
        rows = [{"outcome": "a", "value": 0, "weight": 1}, {"outcome": "b", "value": 10, "weight": 1}]
        r = ldw.run_sim({"rows": rows, "model": "draw"}, steps=10, runs=4000, seed=7)
        exact = 50.0
        se = r["sd"] / math.sqrt(4000)
        self.assertLess(abs(r["mean"] - exact), 3 * se + 1e-9)
        self.assertEqual(r, ldw.run_sim({"rows": rows, "model": "draw"}, steps=10, runs=4000, seed=7))  # seeded = repeatable

    def test_sim_walk_and_deck(self):
        w = ldw.run_sim({"rows": [{"value": 3}], "model": "walk", "target": 10}, steps=20, runs=50, seed=1)
        self.assertEqual(w["steps_to_target"]["p50"], 4)
        d = ldw.run_sim({"rows": [{"name": "strike", "count": 5, "value": 6}, {"name": "defend", "count": 5, "value": 0}],
                         "model": "deck", "hand": 5}, steps=2, runs=200, seed=1)
        self.assertAlmostEqual(d["mean"], 30.0)  # two hands of five from a ten-card deck = every card once
        self.assertAlmostEqual(d["seen_share"]["strike"], 0.5)



class KbSectionsTest(unittest.TestCase):
    def test_shaping_verb_and_stuck_hints_present(self):
        import pathlib
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        core = (kb / "core-loops-and-goals.md").read_text(encoding="utf-8")
        ux = (kb / "ux-and-the-brain.md").read_text(encoding="utf-8")
        index = (kb / "INDEX.md").read_text(encoding="utf-8")
        self.assertIn("## Shaping verb against a visible target", core)
        self.assertIn("## Staged stuck-hints", ux)
        self.assertIn("## Light-touch onboarding and a daily find", ux)
        self.assertIn("staged stuck-hints", index)
        self.assertIn("shaping verbs", index)

    def test_osrs_harvest_checks_present(self):
        import pathlib
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        more = (kb / "review-rubric-more.md").read_text(encoding="utf-8")
        for rid in ("R-83 Round trip", "R-84 Rounding", "R-85 Shared resource", "R-86 Disasters"):
            self.assertIn("### " + rid, more)
        self.assertIn("R-01 to R-91", (kb / "INDEX.md").read_text(encoding="utf-8"))

    def test_explorer_and_campos_lines_present(self):
        import pathlib
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        lore = (kb / "worldbuilding-and-lore.md").read_text(encoding="utf-8")
        ai = (kb / "game-ai-for-designers.md").read_text(encoding="utf-8")
        self.assertIn("## Adapting a co-made world", lore)
        lines = lore.splitlines()
        for n in range(10, 15):
            self.assertTrue(any(l.startswith(f"{n}. ") for l in lines), n)
        self.assertIn("State explosion", ai)

    def test_rubric_range_matches_last_item(self):
        import pathlib, re
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        more = (kb / "review-rubric-more.md").read_text(encoding="utf-8")
        last = max(int(n) for n in re.findall(r"^### R-([0-9]+)", more, re.M))
        self.assertEqual(last, 91)
        for f in ("INDEX.md", "review-rubric.md"):
            self.assertIn(f"R-53 to R-{last}" if f != "INDEX.md" else f"R-01 to R-{last}", (kb / f).read_text(encoding="utf-8"))

    def test_coop_sessions_kb_and_checks_present(self):
        import pathlib, re
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        coop = (kb / "coop-sessions.md").read_text(encoding="utf-8")
        self.assertTrue(any("harvestwright: five-keeps" in line for line in coop.splitlines()[:40]))
        numbered = [int(n) for n in re.findall(r"^([0-9]+)\. ", coop.split("## How to apply")[0], re.M)]
        self.assertEqual(numbered, list(range(1, 17)))
        for head in ("## Principles", "## How to apply", "## Failure patterns"):
            self.assertIn(head, coop)
        self.assertIn("[coop-sessions.md](coop-sessions.md)", (kb / "INDEX.md").read_text(encoding="utf-8"))
        more = (kb / "review-rubric-more.md").read_text(encoding="utf-8")
        self.assertIn("Items R-53 to R-91", more)
        for rid, cat in (("R-89 Party held or moved without a say", "other"), ("R-90 Downed with one way back or no readout", "clarity")):
            block = more.split("### " + rid)[1].split("### R-")[0]
            self.assertIn("Category: " + cat, block)
            self.assertIn("coop-sessions.md", block)
        for link in re.findall(r"\]\(([a-z-]+\.md)\)", coop):
            self.assertTrue((kb / link).exists(), link)


class DrawOdds(unittest.TestCase):
    def test_golden_ace_in_five(self):
        r = ldw.draw_odds(52, 4, 5)
        self.assertAlmostEqual(r[1], 1 - 1712304 / 2598960, places=12)
        self.assertEqual(r[0], 1.0)
        self.assertAlmostEqual(r[4], 48 / 2598960, places=15)

    def test_whole_deck_and_zero_copies(self):
        self.assertAlmostEqual(ldw.draw_odds(10, 3, 10)[3], 1.0)
        self.assertEqual(ldw.draw_odds(10, 0, 4), [1.0])

    def test_bad_input_fails(self):
        with self.assertRaises(SystemExit):
            ldw.draw_odds(10, 11, 2)


class RampTest(unittest.TestCase):
    # Two invented ramps of common shapes: a spawn interval that shrinks 6% per point to a floor, and a fall
    # speed that adds a little every frame with no cap.
    SHRINK = {"name": "spawn interval", "base": 3, "factor": 0.94, "floor": 0.6, "per": "point"}
    GROW = {"name": "fall speed", "base": 4, "add": 0.009, "per": "frame", "steps": 3600, "step_seconds": 1 / 60}

    def run_cli(self, ramps, *args):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "ramps.json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump({"ramps": ramps}, f)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ldw.main(["ramp", p, *args])
            return buf.getvalue()

    def test_shrinking_ramp_floors_at_27(self):
        r = ldw.ramp(self.SHRINK)
        self.assertEqual(r["floor_at"], 27)  # raw 3 x 0.94^26 is 0.6003, still above the floor
        self.assertAlmostEqual(r["values"]["1"], 2.82)
        self.assertAlmostEqual(r["values"]["26"], 3 * 0.94 ** 26)
        self.assertEqual(r["values"]["100"], 0.6)
        self.assertEqual(r["flags"], ["FLOOR@27"])
        out = self.run_cli([self.SHRINK])
        self.assertIn("FLOOR@27", out)
        self.assertIn("step 1 2.82", out)

    def test_growing_ramp_is_uncapped(self):
        r = ldw.ramp(self.GROW)
        self.assertIn("UNCAPPED", r["flags"])
        self.assertGreater(r["ratio"], 8)
        self.assertAlmostEqual(r["values"]["3600"], 4 + 0.009 * 3600)
        out = self.run_cli([self.GROW])
        self.assertIn("UNCAPPED", out)
        self.assertIn("(60 s)", out)
        capped = ldw.ramp(dict(self.GROW, cap=12))
        self.assertNotIn("UNCAPPED", capped["flags"])
        self.assertIn("CAP@889", capped["flags"])  # 4 + 0.009n reaches 12 at n = 888.9

    def test_flat_early(self):
        self.assertIn("FLAT-EARLY", ldw.ramp({"base": 1, "factor": 0.5, "floor": 0.4})["flags"])
        tiers = ldw.ramp({"name": "tiers", "values": {"0": 10, "2": 10, "4": 10, "6": 14, "8": 18, "10": 20, "12": 20}})
        self.assertEqual(tiers["flags"], ["CAP@10", "FLAT-EARLY"])
        self.assertEqual(tiers["flat_reason"], "no change over the first steps")
        self.assertNotIn("FLAT-EARLY", ldw.ramp(self.SHRINK)["flags"])

    def test_steps_override_and_shrink_without_floor(self):
        r = ldw.ramp(dict(self.SHRINK, floor=None), steps=50)
        self.assertEqual(r["steps"], 50)
        self.assertIn("UNCAPPED", r["flags"])

    def test_json_matches_text(self):
        data = json.loads(self.run_cli([self.SHRINK, self.GROW], "--json"))
        self.assertEqual([d["flags"] for d in data], [["FLOOR@27"], ["UNCAPPED"]])
        self.assertAlmostEqual(data[0]["values"]["1"], 2.82)

    def test_csv_table(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "ramp.csv")
            with open(p, "w", encoding="utf-8") as f:
                f.write("name,step,value\nwaves,0,2\nwaves,1,3\nwaves,2,5\nwaves,3,8\n")
            rows = ldw.ramp_rows(p)
        r = ldw.ramp(rows[0])
        self.assertEqual(r["kind"], "table")
        self.assertEqual(r["flags"], ["UNCAPPED"])

    def test_bad_ramp_fails(self):
        with self.assertRaises(SystemExit):
            ldw.ramp({"base": 1, "factor": 0.5, "add": 1})


class StopTest(unittest.TestCase):
    COIN = [{"value": 0}, {"value": 100}]

    def test_free_waiting_finds_the_top(self):
        r = ldw.stop_check({"steps": 12, "option": self.COIN, "attrition": [{"value": 0}]}, runs=20000, seed=1)
        self.assertEqual(r["best"]["threshold"], 100)
        self.assertAlmostEqual(r["best"]["ev"], 100 * (1 - 0.5 ** 12), delta=0.2)
        self.assertAlmostEqual(r["ev_first"], 50, delta=3 * 50 / math.sqrt(20000))
        self.assertIn("NO-COST", r["flags"])

    def test_lethal_attrition_means_settle_first(self):
        r = ldw.stop_check({"steps": 12, "option": self.COIN, "attrition": [{"value": -100}]}, runs=5000, seed=1)
        self.assertIn("FIRST-IS-BEST", r["flags"])
        self.assertAlmostEqual(r["best"]["ev"], r["ev_first"], delta=3 * 50 / math.sqrt(5000))

    def test_noise_costs_value_and_oracle_bounds(self):
        t = {"steps": 12, "attributes": 5, "option": [{"weight": 2, "value": 100}, {"weight": 3, "value": 50},
             {"weight": 5, "value": 0}], "attrition": [{"weight": 2, "value": 0}, {"weight": 6, "value": -8},
             {"weight": 2, "value": -25}]}
        clear = ldw.stop_check(dict(t), runs=20000, seed=1)
        noisy = ldw.stop_check(dict(t, noisy=True), runs=20000, seed=1)
        self.assertEqual(clear["flags"], ["TENSE"])
        self.assertLess(noisy["best"]["ev"], clear["best"]["ev"])
        self.assertLessEqual(clear["best"]["ev"], clear["ev_oracle"])
        self.assertGreater(clear["best"]["ev"], clear["ev_first"] * 1.05)


FIXTURES = os.path.join(os.path.dirname(__file__), "..", "skills", "ludowright", "evals")


class Director(unittest.TestCase):
    WINDOWED = {"grace": 11, "comps": [{"category": "big_threat", "kind": "onoff", "start_day": 11, "on_days": 4.6,
                                         "off_days": 6, "count": [1, 2], "min_spacing": 1.9}]}

    def test_windowed_respects_grace_spacing_and_rate(self):
        r = ldw.director(self.WINDOWED, days=1000, runs=500, seed=1)
        self.assertGreaterEqual(r["first_threat_min"], 11)
        self.assertGreaterEqual(r["min_spacing_seen"], 1.9 - 1e-9)
        expected = 1.5 / 10.6 * 30
        self.assertAlmostEqual(r["per_30_days"]["big_threat"], expected, delta=0.15 * expected)
        self.assertEqual(r["flags"], ["PACED"])

    def test_weighted_mtb_matches_weight_shares(self):
        w = {"misc": 3.5, "big_threat": 1.4, "arrival": 2.4, "small_threat": 0.6}
        t = {"comps": [{"kind": "mtb", "mtb_days": 1.35, "choices": [{"category": k, "weight": v} for k, v in w.items()]}]}
        r = ldw.director(t, days=120, runs=2000, seed=1)
        tot = sum(r["per_30_days"].values())
        for k, v in w.items():
            self.assertAlmostEqual(r["per_30_days"][k] / tot, v / sum(w.values()), delta=0.03)
        self.assertAlmostEqual(tot, 30 / 1.35, delta=1.0)

    def test_clumped_and_runaway_flags(self):
        t = {"comps": [{"category": "threat", "kind": "mtb", "mtb_days": 0.5}], "budget": [[0, 1], [120, 5]]}
        flags = ldw.director(t, days=120, runs=200, seed=1)["flags"]
        for f in ("CLUMP", "NO-BREATHER", "RUNAWAY"):
            self.assertIn(f, flags)
        t["adapt"] = {"per_day": 0, "max": 10}
        self.assertNotIn("RUNAWAY", ldw.director(t, days=120, runs=50, seed=1)["flags"])

    def test_early_threat_before_grace(self):
        t = dict(self.WINDOWED, grace=20)
        self.assertIn("EARLY-THREAT", ldw.director(t, days=60, runs=50, seed=1)["flags"])

    def test_population_intent_caps_joiners(self):
        t = {"threats": ["raid"], "population": {"start": 3, "intent": [[0, 8], [4, 1], [11, 0], [20, -1]], "fade_days": 8},
             "comps": [{"kind": "mtb", "category": "joiner", "mtb_days": 4, "joins": 1}]}
        r = ldw.director(t, days=120, runs=200, seed=1)
        self.assertLessEqual(r["population"][120]["p90"], 11)
        self.assertNotIn("POP-UNCAPPED", r["flags"])
        t["population"]["intent"] = [[0, 2], [20, 1]]
        r = ldw.director(t, days=120, runs=100, seed=1)
        self.assertIn("POP-UNCAPPED", r["flags"])
        self.assertGreater(r["population"][120]["p50"], 20)


class BacklogTest(unittest.TestCase):
    # harvestwright: sjrussell-longevitygame https://github.com/SJRussell/LongevityGame tier - 2026-12-15
    # Invented schedule: gap 8 - 0.25n (floor 3) plus 0..2, events of 4 or 6, durations +2% a step.
    RAMPED = {"steps": 30, "step_length": 10, "jitter": 2,
              "interval": {"base": 8, "add": -0.25, "floor": 3},
              "duration_scale": {"base": 1, "add": 0.02},
              "events": [{"name": "short", "duration": 4}, {"name": "long", "duration": 6}]}

    def test_saturates_where_duration_overtakes_gap(self):
        # 5 x 1.22 / (8 - 2.75 + 1) = 0.976 at step 11; 5 x 1.24 / (8 - 3 + 1) = 1.033 at step 12.
        r = ldw.backlog(self.RAMPED, runs=200, seed=1)
        self.assertEqual(r["saturated_at"], 12)
        rows = {x["step"]: x for x in r["rows"]}
        self.assertAlmostEqual(rows[0]["utilization"], 5 / 9)
        self.assertAlmostEqual(rows[12]["utilization"], 6.2 / 6)
        self.assertIn("SATURATED@12", r["flags"])
        self.assertIsNotNone(r["no_calm_at"])
        self.assertGreaterEqual(r["no_calm_at"], 12)
        self.assertGreater(rows[30]["queue"], 3 * rows[12]["queue"] + 1)  # the line only grows past saturation
        self.assertGreater(rows[30]["wait"], rows[12]["wait"])

    def test_steady_line_is_paced_with_busy_share_near_utilization(self):
        t = {"steps": 50, "step_length": 20, "first": 0, "interval": 10,
             "events": [{"name": "short", "duration": 4}, {"name": "long", "duration": 6}]}
        r = ldw.backlog(t, runs=100, seed=1)
        self.assertEqual(r["flags"], ["PACED"])
        busy = [x["busy_share"] for x in r["rows"] if x["step"] >= 1]
        self.assertAlmostEqual(sum(busy) / len(busy), 0.5, delta=0.03)
        self.assertTrue(all(x["queue"] == 0 for x in r["rows"]))

    def test_queue_cap_drops_and_bounds_the_line(self):
        t = dict(self.RAMPED, queue_cap=2)
        r = ldw.backlog(t, runs=100, seed=1)
        self.assertIn("DROPS", r["flags"])
        self.assertGreater(r["dropped_share"], 0)
        self.assertTrue(all(x["queue"] <= 2 for x in r["rows"]))

    def test_ramp_rows_tables_and_constants(self):
        self.assertEqual(ldw._ramp_at({"values": {"0": 1, "10": 2}}, 9), 1)
        self.assertEqual(ldw._ramp_at({"values": {"0": 1, "10": 2}}, 10), 2)
        self.assertEqual(ldw._ramp_at(3, 7), 3.0)
        self.assertEqual(ldw._ramp_at(None, 7), 1.0)
        self.assertEqual(ldw._ramp_at({"base": 20, "factor": 0.5, "floor": 6}, 3), 6)

    def test_cli_and_kb(self):
        code, out = run_cli(["backlog", "--runs", "50"], self.RAMPED)
        self.assertEqual(code, 0)
        self.assertIn("SATURATED@12", out)
        import pathlib
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        self.assertIn("## backlog: events that play one at a time", (kb / "balance-tables.md").read_text(encoding="utf-8"))
        self.assertIn("### R-91 Events pile up faster than they end", (kb / "review-rubric-more.md").read_text(encoding="utf-8"))


class Mood(unittest.TestCase):
    def table(self, **ev):
        e = {"name": "nuisance", "effect": -3, "duration_h": 24, "rate_per_day": 8}
        e.update(ev)
        return {"base": 50, "rise_per_hour": 6, "fall_per_hour": 4, "threshold": 35,
                "bands": {"minor": 0, "major": 10, "extreme": 20}, "events": [e]}

    def test_uncapped_nuisance_flags(self):
        r = ldw.mood(self.table(), hours=720, runs=50, seed=1)
        self.assertIn("UNCAPPED", r["flags"])
        self.assertIn("ALWAYS-BREAKS", r["flags"])
        self.assertAlmostEqual(r["p50"], 50 - 3 * 8, delta=2)

    def test_capped_half_multiplier_settles(self):
        r = ldw.mood(self.table(stack_limit=3, stack_mult=0.5), hours=720, runs=50, seed=1)
        self.assertNotIn("UNCAPPED", r["flags"])
        self.assertAlmostEqual(r["p50"], 50 - 3 - 1.5 - 0.75, delta=0.5)
        self.assertEqual(r["flags"], ["NEVER-BREAKS"])

    def test_spike_when_rates_equal_and_high(self):
        t = self.table(stack_limit=1)
        t.update(rise_per_hour=40, fall_per_hour=40)
        self.assertIn("SPIKE", ldw.mood(t, hours=48, runs=5, seed=1)["flags"])

    def test_per_source_limit_caps_copies(self):
        r = ldw.mood(self.table(sources=2, per_source_limit=1), hours=720, runs=50, seed=1)
        self.assertNotIn("UNCAPPED", r["flags"])
        self.assertAlmostEqual(r["p50"], 50 - 3 * 2, delta=0.5)

    def test_nullified_by_trait(self):
        t = self.table(nullified_by=["ascetic"])
        self.assertIn("ALWAYS-BREAKS", ldw.mood(t, hours=240, runs=20, seed=1)["flags"])
        r = ldw.mood(t, hours=240, runs=20, seed=1, traits=["ascetic"])
        self.assertEqual(r["nullified"], ["nuisance"])
        self.assertEqual(r["p50"], 50)


class Grammar(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(FIXTURES, "grammar-fixture.json"), encoding="utf-8") as f:
            self.g = json.load(f)

    def test_flags_count_and_weights(self):
        r = ldw.grammar(self.g, "r_name", samples=2000, seed=1, consts={"flesh": "Machine"})
        self.assertEqual(r["undefined"], ["missing"])
        self.assertEqual(r["dead_under"], ["r_blood"])
        self.assertEqual(r["combinations"], 8 * 8 + 5 + 5 * 3)
        top = r["alternatives"][0]
        self.assertAlmostEqual(top["expected"], 12 / 23, places=6)
        self.assertAlmostEqual(top["observed"], 0.52, delta=0.05)
        self.assertIn("LOW-VARIETY", r["flags"])

    def test_condition_and_priority_fallback(self):
        r = ldw.grammar(self.g, "r_wound", samples=50, seed=1, consts={"flesh": "Machine"})
        self.assertEqual([a["rhs"] for a in r["alternatives"]], ["a dented plate"])
        r = ldw.grammar(self.g, "r_wound", samples=50, seed=1)
        self.assertEqual(r["dead_under"], [])
        self.assertEqual(r["combinations"], 2)

    def test_recursion_and_cli_exit(self):
        g = {"rules": [{"lhs": "r_name", "rhs": "[r_name]a"}, {"lhs": "r_name", "rhs": "b"}]}
        self.assertEqual(ldw.grammar(g, samples=20)["recursive"], ["r_name"])
        with contextlib.redirect_stdout(io.StringIO()):
            code = ldw.main(["grammar", os.path.join(FIXTURES, "grammar-fixture.json"), "--samples", "100"])
        self.assertEqual(code, 1)

    def test_include_and_entity_symbols(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "util.json"), "w", encoding="utf-8") as f:
                json.dump({"lists": {"adj": ["grim", "old"]}, "rules": [{"lhs": "r_adj", "rhs": "[adj]"}]}, f)
            main = {"include": ["util.json"], "entities": {"PAWN": ["nameFull"]},
                    "rules": [{"lhs": "r_name", "rhs": "[PAWN_nameFull] on the [r_adj] road"},
                              {"lhs": "r_name", "rhs": "[PAWN_age] years"}]}
            r = ldw.grammar(main, samples=50, seed=1, consts={"PAWN_nameFull": "Ann"}, base=d)
        self.assertEqual(r["undefined"], ["PAWN_age"])
        self.assertEqual(r["entity_symbols"], ["PAWN_nameFull"])
        self.assertEqual(r["rules"], 3)
        self.assertIn("Ann on the grim road", dict(r["top_repeats"]))


class RimHarvestKb(unittest.TestCase):
    def test_sections_present(self):
        import pathlib
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        tables = (kb / "balance-tables.md").read_text(encoding="utf-8")
        for h in ("## director:", "## mood:", "## grammar:"):
            self.assertIn(h, tables)
        self.assertIn("ldw.py grammar", (kb / "procgen.md").read_text(encoding="utf-8"))
        self.assertIn("ldw.py mood", (kb / "balance-and-economy.md").read_text(encoding="utf-8"))


class TabletopHarvestKb(unittest.TestCase):
    # harvestwright: 1ydy11g https://www.reddit.com/r/aigamedev/comments/1ydy11g/im_a_pathfinder_tabletop_game_master_not_a/ tier - 2026-12-08
    def test_file_links_and_added_items(self):
        import pathlib, re
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        page = (kb / "tabletop-to-digital.md").read_text(encoding="utf-8")
        self.assertIn("harvestwright: 1ydy11g", "\n".join(page.splitlines()[:40]))
        for h in ("## Principles", "## How to apply", "## Failure patterns", "Not known from these posts"):
            self.assertIn(h, page)
        for n in range(1, 9):
            self.assertTrue(any(l.startswith(f"{n}. ") for l in page.splitlines()), n)
        links = re.findall(r"\]\(([^)#]+\.md)\)", page)
        self.assertGreaterEqual(len(links), 6)
        for target in links:
            self.assertTrue((kb / target).is_file(), target)
        self.assertNotIn("—", page)
        self.assertIn("(tabletop-to-digital.md)", (kb / "INDEX.md").read_text(encoding="utf-8"))
        builder = (kb / "ai-as-design-tool.md").read_text(encoding="utf-8").split("## Directing an AI builder")[1].split("\n## ")[0]
        self.assertIn("(tabletop-to-digital.md)", builder)
        for n in range(1, 14):
            self.assertEqual(sum(l.startswith(f"{n}. ") for l in builder.splitlines()), 1, n)
        ai = (kb / "game-ai-for-designers.md").read_text(encoding="utf-8")
        self.assertEqual(sum(l.startswith("42. ") for l in ai.splitlines()), 1)
        self.assertIn("(procgen.md)", [l for l in ai.splitlines() if l.startswith("42. ")][0])


class GrowthTest(unittest.TestCase):
    # Invented bands: 10 cards at start, +5 per stage, end in 25-30, ceiling 40; level-ups add cards each stage.
    BAND = {"per_stage": 5, "end_low": 25, "end_high": 30, "ceiling": 40}

    def table(self, removal=0):
        st = [{"name": i, "adds": {"level-up": 5, "reward": 1}, "removals": {"paid": removal} if removal else {}} for i in range(1, 4)]
        return {"start": 10, "band": self.BAND, "stages": st}

    def test_no_removal_is_no_thin(self):
        r = ldw.growth(self.table())
        self.assertEqual(r["end"], 28)
        self.assertEqual(r["flags"], ["NO-THIN"])
        self.assertEqual(r["stages"][0]["target"], 15)

    def test_one_removal_per_stage_clears(self):
        r = ldw.growth(self.table(removal=1))
        self.assertEqual(r["end"], 25)
        self.assertEqual(r["flags"], ["ON-BAND"])

    def test_bloat_and_off_band(self):
        t = {"start": 10, "band": self.BAND, "stages": [{"adds": {"a": 12}, "removals": {"b": 1}}] * 3}
        self.assertEqual(ldw.growth(t)["flags"], ["BLOAT", "OFF-BAND"])

    def test_starved_and_flooded(self):
        cards = [{"copies": 1, "produce": 2}, {"copies": 6, "consume": 1}]
        r = ldw.growth(dict(self.table(1), resource={"name": "ammo", "hand": 5, "deck": 20, "cards": cards}))
        self.assertAlmostEqual(r["resource"]["ratio"], 2 / 6)
        self.assertIn("STARVED", r["flags"])
        cards = [{"copies": 6, "produce": 1}, {"copies": 1, "consume": 1}]
        self.assertIn("FLOODED", ldw.growth(dict(self.table(1), resource={"cards": cards}))["flags"])

    def test_capped_refill_is_wasted(self):
        # Ammo cap 3, +1 per turn, starts full: with nothing spending it, every refill spills.
        res = {"name": "ammo", "cap": 3, "refill": 1, "turns": 6, "cards": [{"copies": 1, "consume": 0}]}
        r = ldw.growth(dict(self.table(1), resource=res))
        self.assertEqual(r["resource"]["wasted"], 6)
        self.assertIn("WASTED", r["flags"])
        # A spender of about one per turn keeps it under the cap: nothing spills.
        res = dict(res, start=0, hand=1, deck=1, cards=[{"copies": 1, "consume": 1}])
        r = ldw.growth(dict(self.table(1), resource=res))
        self.assertEqual(r["resource"]["wasted"], 0)
        self.assertNotIn("WASTED", r["flags"])


class QuotaTest(unittest.TestCase):
    def test_rent_shaped_quota(self):
        # Invented rent ladder shaped like a slot-roguelite: amounts roughly double then grow by half, windows 5-7 spins.
        # Income 4 x 1.12^n per spin. Payment 2 doubles the required rate (CLIFF) and lands just under (TIGHT).
        pays = [(20, 5), (45, 5), (90, 6), (140, 6), (210, 7)]
        t = {"income": {"base": 4, "factor": 1.12}, "payments": [{"amount": a, "periods": n} for a, n in pays]}
        r = ldw.quota(t)
        exp0 = sum(4 * 1.12 ** k for k in range(5))
        self.assertAlmostEqual(r["payments"][0]["expected"], exp0)
        self.assertAlmostEqual(r["payments"][0]["slack"], exp0 / 20)
        self.assertEqual(r["payments"][0]["flags"], [])
        self.assertEqual(r["payments"][1]["flags"], ["TIGHT", "CLIFF"])  # need 9/spin after 4, slack 0.995
        self.assertEqual([p["flags"] for p in r["payments"][2:]], [[], [], []])
        self.assertEqual(r["payments"][4]["due_at"], 29)

    def test_flat_income_is_tight_early(self):
        t = {"income": {"base": 10, "add": 0}, "payments": [{"amount": a, "periods": 5} for a in (40, 60, 90)]}
        r = ldw.quota(t)
        self.assertEqual(r["payments"][1]["flags"], ["TIGHT"])
        self.assertEqual(r["payments"][0]["flags"], [])

    def test_loose_after_three(self):
        t = {"income": {"base": 10, "add": 0}, "payments": [{"amount": 10, "periods": 5}] * 3}
        self.assertEqual(ldw.quota(t)["payments"][2]["flags"], ["LOOSE"])
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "q.json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump(t, f)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ldw.main(["quota", p])
            self.assertIn("LOOSE", buf.getvalue())


def run_cli(args, table):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "t.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(table, f)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ldw.main([args[0], p] + args[1:])
    return code, buf.getvalue()


class CountersTest(unittest.TestCase):
    # harvestwright: 1y66rh1-play https://github.com/kevintngo/cinderwatch tier - 2026-11-28
    def table(self, own=10, other=6):
        names = ["pike", "sling", "net"]
        return {"options": [{"name": n, "cost": 100} for n in names],
                "threats": [{"name": "t-" + n, "hp": 100, "values": {m: (own if m == n else other) for m in names}} for n in names]}

    def test_each_option_cheapest_once_is_mixed(self):
        r = ldw.counters(self.table())
        self.assertEqual(r["flags"], ["MIXED"])
        self.assertEqual([x["cheapest"] for x in r["threats"]], ["pike", "sling", "net"])
        self.assertAlmostEqual(r["threats"][0]["seconds"]["sling"], 100 / 6)
        self.assertAlmostEqual(r["options"][0]["cheapest_share"], 1 / 3)

    def test_zeroed_row_is_uncountered_and_exits_1(self):
        t = self.table()
        t["threats"][1]["values"] = {"pike": 0, "sling": 0}
        t["threats"][2]["values"] = {"net": 10}
        r = ldw.counters(t)
        self.assertIn("UNCOUNTERED: t-sling", r["flags"])
        self.assertIn("SINGLE-ANSWER: t-net", r["flags"])
        code, out = run_cli(["counters"], t)
        self.assertEqual(code, 1)
        self.assertIn("UNCOUNTERED", out)

    def test_doubled_option_is_dominant_and_weights_count(self):
        t = self.table()
        for th in t["threats"]:
            th["values"]["pike"] *= 2
        r = ldw.counters(t)
        self.assertEqual(r["flags"], ["DOMINANT: pike"])  # 12 against 10: the others stay within a quarter
        self.assertAlmostEqual(r["options"][1]["near_share"], 1 / 3)
        t["options"][2]["cost"] = 400  # four times the price for the same damage: never close
        self.assertEqual(ldw.counters(t)["flags"], ["DOMINANT: pike", "DEAD-OPTION: net"])
        code, out = run_cli(["counters"], t)
        self.assertEqual(code, 0)
        self.assertIn("benefit the columns miss", out)
        t = self.table()
        t["threats"][0]["weight"] = 8
        self.assertEqual(ldw.counters(t)["flags"], ["DOMINANT: pike"])  # 8 of 10 by weight
        self.assertEqual(ldw.counters(t, dominant=0.9)["flags"], ["MIXED"])


class LadderTest(unittest.TestCase):
    # harvestwright: kevintngo-lumenwake https://github.com/kevintngo/lumenwake tier - 2026-11-28
    PAY = [49, 130, 213, 422, 603, 1026, 1317, 1642, 2001, 2394]  # our model of a ten-step descent, pay per step

    def table(self, **kw):
        t = {"rewards": self.PAY, "keep": 0.5, "safe_steps": 1, "survival": {"start": 0.9, "decay": 0.9}}
        t.update(kw)
        return t

    def test_break_even_and_best_stop(self):
        r = ldw.ladder(self.table())
        be = {s["step"]: round(s["break_even"], 3) for s in r["steps"]}
        self.assertEqual([be[k] for k in (1, 2, 3, 5, 7, 10)], [0.0, 0.159, 0.296, 0.403, 0.481, 0.607])
        self.assertEqual(r["steps"][6]["haul_before"], 2443)
        self.assertAlmostEqual(r["steps"][2]["survival"], 0.81)
        self.assertEqual(r["best_stop"], 7)
        self.assertEqual(r["flags"], ["TENSE@8"])
        self.assertAlmostEqual(r["best_value"], max(s["stop_value"] for s in r["steps"]))
        self.assertEqual(ldw.ladder(self.table(keep=0))["best_stop"], 6)

    def test_flags(self):
        self.assertEqual(ldw.ladder(self.table(keep=1))["flags"], ["NO-STAKE"])
        r = ldw.ladder(self.table(survival={"start": 0.99, "decay": 1}))
        self.assertEqual((r["flags"], r["best_stop"]), (["NEVER-STOP"], 10))
        r = ldw.ladder(self.table(survival={"start": 0.1, "decay": 1}))
        self.assertEqual((r["flags"], r["best_stop"]), (["FIRST-IS-BEST"], 1))
        # A tiny fourth reward after a big haul: break-even leaps from 0.5 to 0.95.
        r = ldw.ladder({"rewards": [10, 10, 20, 2], "keep": 0, "survival": [1, 0.9, 0.9, 0.9]})
        self.assertEqual(r["flags"], ["CLIFF@4", "TENSE@4"])
        self.assertEqual(r["best_stop"], 3)
        r = ldw.ladder({"first": 5, "growth": 3, "steps": 3, "keep": 0.25})  # no survival: break-even only
        self.assertEqual([s["reward"] for s in r["steps"]], [5, 15, 45])
        self.assertAlmostEqual(r["steps"][1]["break_even"], 3.75 / 18.75)
        self.assertIsNone(r["best_stop"])
        code, out = run_cli(["ladder"], self.table())
        self.assertEqual(code, 0)
        self.assertIn("best stop after step 7", out)


class InheritTest(unittest.TestCase):
    def test_silver_gold_variants(self):
        t = {"rows": [{"id": "SwordBase", "abstract": True, "damage": 10, "cost": 5, "speed": 1.0},
                      {"id": "SwordSilver", "parent": "SwordBase", "damage": 14},
                      {"id": "SwordGold", "parent": "SwordSilver", "damage": 18, "cost": 9}],
             "used": ["SwordSilver", "SwordGold"]}
        r = ldw.inherit(t)
        gold = [x for x in r["rows"] if x["id"] == "SwordGold"][0]["fields"]
        self.assertEqual(gold, {"damage": 18, "cost": 9, "speed": 1.0})
        self.assertEqual(r["flags"], [])

    def test_all_flags(self):
        t = {"rows": [{"id": "A", "abstract": "true", "hp": 5},
                      {"id": "B", "parent": "A", "hp": 5},
                      {"id": "C", "parent": "Nope"},
                      {"id": "D", "parent": "E"}, {"id": "E", "parent": "D"}],
             "used": ["A", "B"]}
        kinds = sorted({f.split(":")[0] for f in ldw.inherit(t)["flags"]})
        self.assertEqual(kinds, ["ABSTRACT-USED", "CYCLE", "MISSING-PARENT", "OVERRIDE-SAME-AS-PARENT"])


class RunlengthTest(unittest.TestCase):
    def test_25_year_cap(self):
        t = {"cap": 25, "unit": "years", "end_warning": 3, "actions": [
            {"name": "colonize", "cost": 0.5, "count": 30, "seconds": 20},
            {"name": "research", "cost": 1.0, "count": 6, "seconds": 10},
            {"name": "council", "cost": 0.25, "count": 8, "seconds": 30}]}
        r = ldw.runlength(t)
        self.assertAlmostEqual(r["used"], 23.0)
        self.assertAlmostEqual(r["real_minutes"], (600 + 60 + 240) / 60)
        self.assertEqual(r["flags"], [])
        self.assertEqual([x["flags"] for x in r["rows"]][0], ["HOG"])

    def test_no_warning_and_over_cap(self):
        r = ldw.runlength({"cap": 10, "actions": [{"name": "a", "cost": 4, "count": 3}]})
        self.assertIn("OVER-CAP", r["flags"]); self.assertIn("NO-END-WARNING", r["flags"])


class TelegraphTest(unittest.TestCase):
    # harvestwright: kevintngo-procedural-rpg https://github.com/kevintngo/procedural-rpg tier - 2026-11-28
    def table(self):
        return {"speed": 5.4, "attacks": [{"name": "leap", "lead": 1.02, "r": 1.3}, {"name": "slam", "lead": 1.1, "r": 3.3},
                                          {"name": "snap", "lead": 0.55, "r": 2.3}]}

    def test_windows(self):
        r = ldw.telegraph(self.table())
        rows = {x["attack"]: x for x in r["rows"]}
        self.assertEqual(round(rows["leap"]["slack"], 2), 0.53)
        self.assertEqual(round(rows["slam"]["slack"], 2), 0.24)
        self.assertEqual(rows["slam"]["flags"], [])
        self.assertEqual(round(rows["snap"]["slack"], 2), -0.13)
        self.assertEqual(rows["snap"]["flags"], ["NO_WINDOW"])
        self.assertEqual(r["flags"], ["NO_WINDOW x1"])
        self.assertEqual(r["reaction"], 0.25)

    def test_multipliers_start_lane_and_flags(self):
        t = self.table()
        t["multipliers"] = {"rank": {"normal": {}, "boss": {"reach": 1.4}}, "difficulty": {"normal": {}, "hard": {"lead": 0.9}}}
        r = ldw.telegraph(t)
        self.assertEqual(len(r["rows"]), 12)
        row = next(x for x in r["rows"] if x["attack"] == "slam" and x["case"] == "boss hard")
        self.assertEqual((round(row["slack"], 2), row["flags"]), (-0.12, ["NO_WINDOW"]))
        # Standing 1.5 from the centre the snap leaves 0.8 to walk: 0.25 + 0.148 against 0.55.
        t = {"speed": 5.4, "attacks": [{"name": "snap", "lead": 0.55, "r": 2.3, "start": 1.5},
                                       {"name": "lane", "lead": 0.45, "w": 1.08}, {"name": "slow", "lead": 2, "r": 1}]}
        r = ldw.telegraph(t)
        self.assertAlmostEqual(r["rows"][0]["slack"], 0.55 - 0.25 - 0.8 / 5.4)
        self.assertEqual([x["flags"] for x in r["rows"]], [[], ["TIGHT"], ["LOOSE"]])  # lane: half-width 0.54, slack 0.10
        self.assertEqual(ldw.telegraph(t, reaction=0.6)["rows"][1]["flags"], ["NO_WINDOW"])
        code, out = run_cli(["telegraph", "--speed", "10"], t)
        self.assertEqual(code, 0)
        self.assertIn("assumed", out)

    def test_kb_lines_for_the_three_commands(self):
        import pathlib
        kb = pathlib.Path(__file__).resolve().parent.parent / "skills" / "ludowright" / "kb"
        tables = (kb / "balance-tables.md").read_text(encoding="utf-8")
        for head in ("## counters: threats against answers", "## ladder: bank or go deeper", "## telegraph: dodge windows"):
            self.assertIn(head, tables)
        self.assertNotIn("no command yet", (kb / "balance-and-economy.md").read_text(encoding="utf-8"))
        self.assertIn("### R-87 Upcoming threat does not name its counter", (kb / "review-rubric-more.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()


class XpBudgetTest(unittest.TestCase):
    # harvestwright: xp-budget-closure local:design/classes.json tier A 2026-11-28
    STEPS = [100, 200, 250, 300, 350, 400, 400, 500, 700]  # our ten-level curve, 3,200 in all

    def test_list_curve_lands_with_spare(self):
        r = ldw.xp_budget({"steps": self.STEPS, "faucets": [{"name": "quests", "count": 1, "xp": 2670}], "target_levels": [9, 10]})
        b = r["cases"]["typical"]
        self.assertEqual((b["level"], b["over"], b["to_next"]), (9, 170, 530))
        self.assertEqual((r["max_level"], r["spread"], r["flags"]), (10, 0, []))
        r = ldw.xp_budget({"steps": self.STEPS, "faucets": [{"count": 1, "xp": 3300}]})
        self.assertEqual(r["flags"], ["AT-CAP@best", "AT-CAP@typical", "AT-CAP@weak"])

    def test_formula_cases_and_band(self):
        t = {"formula": "50*L*(L-1)", "max_level": 30, "target_levels": [10, 11],
             "faucets": [{"name": "answers", "count": 1, "xp": {"best": 7547, "typical": 6121, "weak": 4694}}]}
        r = ldw.xp_budget(t)
        self.assertEqual([r["cases"][c]["level"] for c in ldw.XP_CASES], [12, 11, 10])
        self.assertEqual((r["spread"], r["flags"]), (2, ["OFF-BAND@best"]))
        code, out = run_cli(["xp-budget"], t)
        self.assertEqual(code, 1)
        self.assertIn("typical: 6121 XP -> L11", out)
        r = ldw.xp_budget({"formula": "50*L*(L-1)", "faucets": [{"count": 10, "xp": 100, "rate": {"best": 1, "typical": 0.5, "weak": 0.2}}]})
        self.assertEqual([r["cases"][c]["total"] for c in ldw.XP_CASES], [1000, 500, 200])
class BeatmapTest(unittest.TestCase):
    # harvestwright: hour-of-play-beat-map local:design/quests.json tier A 2026-11-28
    ROWS = [{"minutes": "0 to 5", "beat": "make a hero", "ids": ["intro"]},
            {"minutes": "5 to 7", "beat": "first fight", "ids": ["q1"]},
            {"minutes": "9 to 21", "beat": "long road", "ids": ["q2", "q9"]}]

    def test_gap_unknown_and_long(self):
        r = ldw.beatmap({"rows": self.ROWS, "content": ["intro", "q1", "q2"]})
        self.assertEqual(r["flags"], ["GAP@7", "UNKNOWN-ID q9", "LONG@3"])
        self.assertEqual(r["total"], 21)
        code, out = run_cli(["beatmap"], {"rows": self.ROWS, "content": ["intro", "q1", "q2"]})
        self.assertEqual(code, 1)
        self.assertIn("9-21 long road [q2, q9] UNKNOWN-ID q9 LONG", out)

    def test_overlap_no_ids_over_hour(self):
        rows = [{"minutes": "0 to 30", "beat": "a", "ids": ["x"], "new": "mount"},
                {"minutes": "25 to 65", "beat": "b", "new": "vista"}]
        r = ldw.beatmap({"rows": rows})
        self.assertEqual(r["flags"], ["OVERLAP@25", "NO-IDS@2", "OVER-HOUR"])
        code, _ = run_cli(["beatmap"], {"rows": rows})
        self.assertEqual(code, 0)
class NamesTest(unittest.TestCase):
    # harvestwright: name-denylist-edit-distance local:design/*.json tier B 2026-11-28
    def test_one_edit(self):
        self.assertTrue(ldw.one_edit("brandor", "brandon"))
        self.assertFalse(ldw.one_edit("tarvel", "travel"))
        self.assertTrue(ldw.one_edit("mirela", "mirella"))
        self.assertFalse(ldw.one_edit("kestra", "kestrela"))

    def test_flags(self):
        t = {"deny": ["Gondrel Vashti", "Orm"], "allow": ["vashty"],
             "names": {"npc": ["Gondrell the Smith", "Vashty", "Orm Tide", "Ormo", "Pell Ash"], "place": ["pell ash"]}}
        r = ldw.names_check(t)
        got = sorted((x["word"], x["hit"], x["flag"]) for x in r["rows"])
        self.assertEqual(got, [("gondrell", "gondrel", "NEAR"), ("pell ash", "Pell Ash", "DUPLICATE")])
        self.assertEqual(r["flags"], ["NEAR x1", "DUPLICATE x1"])
        self.assertEqual(ldw.names_check(t, min_len=3)["flags"], ["EXACT x1", "NEAR x1", "DUPLICATE x1"])

    def test_cli_exit(self):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "n.json"); open(f, "w").write(json.dumps({"names": ["Quillon"]}))
            g = os.path.join(d, "deny.txt"); open(g, "w").write("# denied\nquillan other\n")
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(ldw.main(["names", f, "--deny", g]), 1)
            self.assertIn("NEAR", out.getvalue())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(ldw.main(["names", f]), 0)

import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from yumalab.core import Snapshot, analyze, cosine, gini, hhi, scenario, simulate_consensus
from yumalab.report import render_html

SAMPLE = Path(__file__).parents[1] / "data" / "sample_metagraph.json"
def load(): return Snapshot.from_dict(json.loads(SAMPLE.read_text()))

class TestCore(unittest.TestCase):
    def test_cosine_identical_and_orthogonal(self):
        self.assertAlmostEqual(cosine([1,0],[1,0]), 1.0)
        self.assertAlmostEqual(cosine([1,0],[0,1]), 0.0)
    def test_concentration_bounds(self):
        self.assertAlmostEqual(hhi([100]), 1.0)
        self.assertLess(hhi([25,25,25,25]), 0.3)
        self.assertAlmostEqual(gini([10,10,10]), 0.0)
        self.assertGreater(gini([0,0,100]), 0.5)
    def test_planted_copycat_detected(self):
        a = analyze(load())
        pairs = {(c["validator_a"], c["validator_b"]) for c in a["weight_copying_suspects"]}
        self.assertIn((0,5), pairs)
        top = a["weight_copying_suspects"][0]
        self.assertEqual(top["suspected_copier"], 5)
    def test_consensus_shares_sum_to_one(self):
        s = simulate_consensus(load())
        self.assertAlmostEqual(sum(s["miner_shares"]), 1.0, places=4)
        self.assertEqual(s["top_miner_uid"], 0)  # highest-quality miner in sample
    def test_scenarios_change_outcome(self):
        base = analyze(load())
        whale = analyze(scenario("whale", load()))
        self.assertGreater(whale["stake_hhi"], base["stake_hhi"])
        coll = analyze(scenario("collusion", load()))
        self.assertGreater(coll["consensus"]["miner_shares"][0],
                           base["consensus"]["miner_shares"][0])
        copy = analyze(scenario("copycat", load()))
        self.assertGreaterEqual(len(copy["weight_copying_suspects"]), 5)
    def test_bad_snapshot_rejected(self):
        with self.assertRaises(ValueError):
            Snapshot.from_dict({"miners":[{"uid":0}],
                                "validators":[{"uid":0,"stake":1,"weights":[0.5,0.5]}]})
    def test_html_report_self_contained(self):
        h = render_html(analyze(load()))
        self.assertIn("Weight-copying", h); self.assertNotIn("http://", h); self.assertNotIn("https://", h)

if __name__ == "__main__":
    unittest.main()

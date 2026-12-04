import random
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from inference import percentile,bootstrap_mean_ci,normal_mean_ci,permutation_test,run
from tree_split import best_split,sse

class StatisticalTests(unittest.TestCase):
    def test_percentile(self):
        self.assertEqual(percentile([0,10],.25),2.5)
    def test_constant_intervals(self):
        self.assertEqual(normal_mean_ci([3]*5),(3,3))
        self.assertEqual(bootstrap_mean_ci([3]*5,random.Random(1)),(3,3))
    def test_permutation_identical(self):
        self.assertEqual(permutation_test([1]*4,[1]*4,random.Random(1)),1.)
    def test_permutation_bounds(self):
        p=permutation_test([0]*6,[10]*6,random.Random(1),199)
        self.assertTrue(1/200<=p<=1)
    def test_tree_analytic(self):
        b=best_split([-3,-2,-1,1,2,3],[0,0,0,5,5,5])
        self.assertEqual(b["threshold"],0)
        self.assertEqual(b["sse"],0)
        self.assertEqual(b["gain"],37.5)
    def test_tree_constant_predictor(self):
        self.assertIsNone(best_split([1,1],[2,3]))
    def test_invalid(self):
        with self.assertRaises(ValueError):normal_mean_ci([1])
        with self.assertRaises(ValueError):best_split([1],[1])
    def test_simulation(self):
        with tempfile.TemporaryDirectory() as d:
            a,b=run(d,reps=3)
            self.assertEqual(len(a),8)
            self.assertEqual(len(b),3)
            self.assertTrue(all(0<=r["coverage"]<=1 for r in a))
            self.assertTrue((Path(d)/"interval_coverage.csv").exists())
if __name__=="__main__":unittest.main()

import unittest
from itertools import permutations

import numpy as np
from allocation import panel, rank, LIMITS


class Allocation(unittest.TestCase):
    def test_exact_on_small_instance(self):
        g, _, s = panel(24, 6)
        feasible = [r for r in permutations(range(6), 4)
                    if all(abs(sum(g[list(r[:k])])/2 - sum(~g[list(r[:k])])/4) <= .26
                           for k in (2,4))]
        def obj(ids):
            return sum(s[list(ids[:2])])+sum(s[list(ids)])
        chosen = rank(g, s, (2,4), (2,4), .26)
        self.assertAlmostEqual(obj(chosen), max(map(obj, feasible)))

    def test_free_rank(self):
        g, _, s = panel(11)
        np.testing.assert_array_equal(rank(g, s), np.argsort(-s)[:40])

    def test_joint_capacity(self):
        for seed in range(10):
            g, _, s = panel(seed)
            ids = rank(g, s, constrained=LIMITS)
            self.assertEqual(len(set(ids)), 40)
            for k in LIMITS:
                i = g[ids[:k]].sum()
                self.assertLessEqual(abs(i/80 - (k-i)/120), .0200001)

    def test_infeasible(self):
        g, _, s = panel(18)
        with self.assertRaises(ValueError):
            rank(g, s, (1,), (1,), 0)

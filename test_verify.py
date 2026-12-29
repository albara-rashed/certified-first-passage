import unittest
from itertools import permutations
from verify import load, certificate, lower, chronological, mean, F

class TestBounds(unittest.TestCase):
    def test_primary(self):
        pair = load()[4],load()[3]
        self.assertEqual(mean(pair[0])-mean(pair[1]), F('5.219'))
        w = certificate(pair)
        self.assertEqual((len(w),lower(w)), (9,F('1.9')))
        self.assertEqual(list(chronological(pair))[-1], (25,F('1.3')))

    def test_all_ordered_pairs(self):
        for pair in permutations(load(),2):
            gap = mean(pair[0])-mean(pair[1])
            bounds = [b for _,b in chronological(pair)]
            self.assertEqual(bounds,sorted(bounds))
            self.assertLessEqual(max(bounds),gap)
            self.assertLessEqual(lower(certificate(pair)),gap)

    def test_strict_margin(self):
        trace = list(chronological(([F(3)],[F(1)])))
        self.assertEqual(trace[-1],(38,1))

"""Check the separation of the two McNemar cutoffs from the published counts."""
import json
import unittest
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import comb
from pathlib import Path


def layouts():
    """Choose first-row labels, then all valid second rows. Sort by pair IDs."""
    labels = range(10)
    for first in combinations(labels, 5):
        for second in permutations(set(labels) - set(first)):
            if all(a < b for a, b in zip(first, second)):
                yield tuple(zip(first, second))


@cache
def upper(b, c):
    # For b > c, symmetry splits the mass outside the central interval evenly.
    n = b + c
    central = sum(comb(n, k) for k in range(c + 1, b))
    return Fraction(2**n - central, 2**(n + 1))


class CutoffSpacing(unittest.TestCase):
    def test_all_fixed_total_changes(self):
        data = json.loads((Path(__file__).parent / "data/veritas.json").read_bytes())
        cells = data["cells"]
        groups = {}
        for i, pairs in enumerate(sorted(layouts())):
            first, second = zip(*pairs)
            groups.setdefault(first, []).append((i, second))
        self.assertEqual(sum(map(len, groups.values())), 945)

        checked = unchanged = one = two = both = 0
        largest = (Fraction(0),)
        for group in groups.values():
            for (i, old), (j, new) in permutations(group, 2):
                if sum(a != d for a, d in zip(old, new)) != 2:
                    continue
                b, c = map(sum, zip(*(row[i] for row in cells)))
                for subject, row in zip(data["subjects"], cells, strict=True):
                    shift = row[j][0] - row[i][0]
                    if shift != row[j][1] - row[i][1]:
                        continue
                    self.assertGreater(b, c)
                    p, q = upper(b, c), upper(b + shift, c + shift)
                    lo, hi = sorted((p, q))
                    checked += 1
                    unchanged += p == q
                    one += 20 * lo < 1 <= 20 * hi
                    two += 40 * lo < 1 <= 40 * hi
                    both += 40 * lo < 1 <= 20 * hi
                    largest = max(largest, (hi - lo, i, j, subject, b, c, shift))

        self.assertEqual((checked, unchanged, one, two, both), (39676, 35510, 49, 54, 0))
        self.assertEqual(largest[1:], (777, 828, "economics", 122, 99, -3))
        before = Fraction(sum(comb(221, i) for i in range(122, 222)), 2**221)
        after = Fraction(sum(comb(215, i) for i in range(119, 216)), 2**215)
        self.assertEqual(largest[0], abs(before - after))
        self.assertLess(largest[0], Fraction(1, 40))
        self.assertEqual(f"{float(largest[0]):.8f}", "0.00270117")


if __name__ == "__main__":
    unittest.main()

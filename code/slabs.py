"""Discrete analogue of the 'Some Three-Dimensional Ideas' section: the slab
Delta = {x in [n]^3 : a <= x1+x2+x3 <= b}.  Report whether Delta has a bounded
splitting.  Usage: python slabs.py n a b"""
import sys, itertools
from splitsearch import Sub

n, a, b = (int(x) for x in sys.argv[1:4])
pts = [p for p in itertools.product(range(1, n + 1), repeat=3) if a <= sum(p) <= b]
N = len(pts)
le = lambda p, q: all(x <= y for x, y in zip(p, q))
below = [sum(1 << j for j in range(N) if le(pts[j], pts[i])) for i in range(N)]
above = [sum(1 << j for j in range(N) if le(pts[i], pts[j])) for i in range(N)]
sub = Sub((1 << N) - 1, below, above)
c, tot = sub.count_splittings(cap=1)
print(f"[{n}]^3 slab {a}<=sum<={b}: {N} points, "
      f"{'has a bounded splitting' if c else f'NO bounded splitting ({tot} decreasing subsets)'}")

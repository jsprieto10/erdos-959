"""Integer/rational checks of finite examples in the mixing argument.

Run under standard Python with assertions enabled. No packages or input files.
"""

from fractions import Fraction
from itertools import combinations


def dist2(p, q):
    x, y = p
    a, b = q
    return (x-a)**2 + (y-b)**2


def histogram(points):
    counts = {}
    for p, q in combinations(points, 2):
        d = dist2(p, q)
        assert d > 0
        counts[d] = counts.get(d, 0) + 1
    assert sum(counts.values()) == len(points) * (len(points)-1) // 2
    return counts


def doubling(points):
    # Squared distances avoid irrational boundary errors in the closed balls.
    distances = histogram(points)
    witnessed = {p: set() for p in points}
    for s in distances:
        good = set()
        for x in points:
            large = sum(dist2(x, y) <= 4*s for y in points)
            small = sum(16*dist2(x, y) <= s for y in points)
            if large >= 2*small:
                good.add(x)
                # floor(log2(sqrt(s))) for a positive integer s.
                witnessed[x].add((s.bit_length()-1)//2)
        for x, y in combinations(points, 2):
            if dist2(x, y) == s:
                assert x in good or y in good
    most = max(map(len, witnessed.values()))
    limit = 4*(len(points)-1).bit_length()
    assert most <= limit
    print(f'{len(points)} points: maximum witnessed bins {most}, bound {limit}')


def mixture():
    # Rows (1,P) and (sqrt(5),P) of the finite game, with equal weight.
    points = [(x, y) for x in range(4) for y in range(4)]
    counts = histogram(points)
    assert counts[1] == counts[5] == max(counts.values()) == 24
    rivals = {Fraction(s, t) for s in counts for t in counts} - {1}
    # Ratios are squared. Compare against EVERY column, not merely ones
    # that occur at both chosen normalizations.
    losses = {q: counts.get(q, 0) + counts.get(5*q, 0) for q in rivals}
    gap = counts[1] + counts[5] - max(losses.values())
    assert gap == 18
    print(f'{len(rivals)} squared ratios: minimum mean row advantage {gap}/2')

    # First block multiplied by 25; second by (3+4i)(2+i), then translated.
    # Their relative scale is 1/sqrt(5). Check every new cross distance.
    first = [(25*x, 25*y) for x, y in points]
    second = [(100000+2*x-11*y, 591132+11*x+2*y) for x, y in points]
    full = histogram(first + second)
    cross = {dist2(x, y) for x in first for y in second}
    assert len(cross) == 256 and all(full[s] == 1 for s in cross)
    assert full[625] == 48
    assert sorted(full.values(), reverse=True)[:2] == [48, 30]
    for q, expected in losses.items():
        assert full.get(q*625, 0) == expected
    print('32-point integer realization: 48 versus 30, all 256 cross lengths fresh')
    return first + second


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Do not use -O: this checker relies on assertions.')
    doubling(mixture())
    doubling([(2**i, 0) for i in range(32)])
    doubling([(x, y) for x in range(7) for y in range(7)])

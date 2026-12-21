"""Small examples for the distance-gap note. Standard Python only, no input.

All combinatorial counts use exact integer arithmetic. Floating-point draws
and expected values below are illustrative; the asymptotic proof uses neither.
"""

from itertools import combinations
from math import exp, sin, sinh, sqrt
from random import Random


def shells(points):
    edges = {}
    for i, j in combinations(range(len(points)), 2):
        x, y = points[i]
        a, b = points[j]
        d = (x - a) ** 2 + (y - b) ** 2
        assert d > 0
        edges.setdefault(d, []).append((i, j))
    return edges


def orient(n, edges):
    adj = [set() for _ in range(n)]
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    out = [None] * n
    left = set(range(n))
    while left:
        x = min(left, key=lambda i: (len(adj[i]), i))
        left.remove(x)
        out[x] = sorted(adj[x])
        for y in out[x]:
            adj[y].remove(x)
    assert sum(map(len, out)) == len(edges)
    return out


def margin(groups, target, signs):
    # Each cross-colour pair receives a fresh distance under generic motion.
    retained = {d: sum(signs[i] == signs[j] for i, j in e)
                for d, e in groups.items()}
    winner = retained.pop(target)
    return winner - max(1, max(retained.values()))


def exact_grid():
    points = [(x, y) for x in range(4) for y in range(4)]
    groups = shells(points)
    assert len(groups[1]) == len(groups[5]) == max(map(len, groups.values())) == 24
    best = -1
    for mask in range(1 << 15):  # last sign fixed; global sign flip is redundant
        signs = [bool((mask >> i) & 1) for i in range(16)]
        score = margin(groups, 5, signs)
        if score > best:
            best, witness = score, signs
    # For this finite example find an explicit generic rotation by trying
    # several Pythagorean triples; translations are large compared with the grid.
    for t in range(2, 50):
        a, b, c = t*t - 1, 2*t, t*t + 1
        result = [(c*x, c*y) if s else
                  (a*x - b*y + 12347*c, b*x + a*y + 56789*c)
                  for (x, y), s in zip(points, witness)]
        check = shells(result)
        if all(len(e) == 1 for e in check.values()
               if any(witness[i] != witness[j] for i, j in e)):
            break
    else:
        raise AssertionError('no generic motion in test list')
    counts = sorted(map(len, check.values()), reverse=True)
    assert counts[0] == len(check[5*c*c]) and counts[0] - counts[1] == best
    print('4x4 exact: signed target margin', best, 'top two', counts[:2],
          'rotation parameter', t)
    print('integer witness:', result)


def moment_census(points):
    groups = shells(points)
    n = len(points)
    # Exercise all ordered choices of two different shells. Check both
    # geometric branching estimates used by the forest count.
    for d, edges in groups.items():
        degrees = [0] * n
        for i, j in edges:
            degrees[i] += 1
            degrees[j] += 1
        assert sum(v*v for v in degrees) <= 3*n*n
        for target, target_edges in groups.items():
            if target == d:
                continue
            near = [{i} for i in range(n)]
            for x, y in target_edges:
                near[x].add(y)
                near[y].add(x)
            assert all(sum(degrees[j] for j in row) <= 3*n for row in near)


def trial(side, runs, rng):
    points = [(x, y) for x in range(side) for y in range(side)]
    n = len(points)
    groups = shells(points)
    target = max(groups, key=lambda d: (len(groups[d]), d))
    edges = groups[target]
    D = len(edges)/n
    out = orient(n, edges)
    # For non-extremal grids use the actual maximum outdegree if needed.
    K = max(4*D, max(map(len, out)))
    scale = 1/sqrt(K)
    predicted = 0.0
    for i, j in edges:
        variance_sum = 2 + (len(out[i]) + len(out[j])) / K
        covariance = scale + len(set(out[i]) & set(out[j])) / K
        predicted += exp(-variance_sum / 2) * sinh(covariance)
    signal = unbiased = biased = 0
    for _ in range(runs):
        normals = [rng.gauss(0, 1) for _ in points]
        signs = []
        coins = []
        for i in range(n):
            field = normals[i] + scale * sum(normals[j] for j in out[i])
            u = rng.random()
            signs.append(2*u < 1 + sin(field))
            coins.append(u < 0.5)
        signal += sum(1 if signs[i] == signs[j] else -1 for i, j in edges)
        unbiased += margin(groups, target, coins)
        biased += margin(groups, target, signs)
    print(f'{side}x{side}: target squared={target}, expected signed sum={predicted:.3f}, '
          f'observed={signal/runs:.3f}, mean target margins (iid, biased)='
          f'({unbiased/runs:.3f}, {biased/runs:.3f})')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Do not use -O: this checker relies on assertions.')
    exact_grid()
    for side in (3, 4, 5, 8):
        moment_census([(i, j) for i in range(side) for j in range(side)])
    print('Geometric counting checks passed.')
    generator = Random(959)
    for size in (4, 8, 11):
        trial(size, 2000, generator)

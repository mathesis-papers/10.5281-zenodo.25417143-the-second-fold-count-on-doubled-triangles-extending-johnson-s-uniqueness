"""Exhaustive check of good colorings on doubled triangles of side 1, 2 and 3."""
from collections import Counter, defaultdict
from itertools import combinations


def triangle(n):
    cells = []
    for x in range(n):
        for y in range(n-x):
            mid = ((x+1, y), (x, y+1))
            cells.append(((x, y), *mid))
            if x+y+2 <= n:
                cells.append(((x+1, y+1), *mid))
    assert len(cells) == n*n
    edges, vertices = defaultdict(list), defaultdict(list)
    for sheet in (0, 1):
        for i, cell in enumerate(cells):
            face = sheet*n*n+i
            for x, y in cell:
                shared = x*y*(n-x-y) == 0
                vertices[x, y, None if shared else sheet].append(face)
            for a, b in combinations(sorted(cell), 2):
                shared = a[0] == b[0] == 0 or a[1] == b[1] == 0 or sum(a) == sum(b) == n
                edges[a, b, None if shared else sheet].append(face)
    assert len(edges) == 3*n*n and all(len(e) == 2 for e in edges.values())
    assert len(vertices) == n*n+2
    return cells, vertices, edges


def check(n):
    cells, vertices, edges = triangle(n)
    front = (1 << (n*n))-1
    minima = {front, front << (n*n)}
    corners = [vertices[x, y, None] for x, y in [(0, 0), (n, 0), (0, n)]]
    flips = {mask ^ (1 << a) ^ (1 << b) for mask in minima for a, b in corners}
    strips = [[min((x, y, n-x-y)[j] for x, y in face) for face in cells]
              for j in range(3)]
    predicted = {}
    for indices in strips:
        for colors in range(1 << n):
            top = sum(((colors >> k) & 1) << i for i, k in enumerate(indices))
            mask = top | ((front ^ top) << (n*n))
            extra = sum(2*(n-k) for k in range(1, n)
                        if (colors >> k ^ colors >> (k-1)) & 1)
            assert mask not in predicted or extra == 0
            predicted[mask] = 3*n+extra
    boundary = [set(i for i, k in enumerate(indices) if k == 0) for indices in strips]
    good, tight = {}, {}
    for mask in range(1 << (2*n*n)):
        if any(sum(1 if mask >> i & 1 else -1 for i in v) % 3 for v in vertices.values()):
            continue
        f = sum(((mask >> i) ^ (mask >> j)) & 1 for i, j in edges.values())
        good[mask] = f
        if any(all(len({(mask >> (i+s)) & 1 for i in strip}) == 1
                   for s in (0, n*n)) for strip in boundary):
            tight[mask] = f
    assert tight == predicted
    assert {m for m, f in good.items() if f <= 3*n} == minima
    assert all((f-3*n) % 2 == 0 for f in good.values())
    if n >= 2:
        assert {m for m, f in good.items() if f == 3*n+2} == flips
        assert min(good[m] for m in good.keys()-tight.keys()) == 3*n+4
    print(n, len(good), len(tight), sorted(Counter(good.values()).items()))


for side in (1, 2, 3):
    check(side)

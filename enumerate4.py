"""Finite Bell reduction, m = 4. Python 3.11+, standard library only."""
from itertools import product, permutations, combinations
from math import gcd


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def normalize(row):
    d = gcd(*row)
    if not d:
        return tuple(row)
    if next(x for x in row if x) < 0:
        d = -d
    return tuple(x // d for x in row)


def echelon(rows):
    """Integer row echelon form indexed by pivot column."""
    p = {}
    for row in rows:
        row = normalize(row)
        for i in sorted(p):
            if row[i]:
                t = p[i]
                row = normalize([t[i]*x - row[i]*y for x, y in zip(row, t)])
        if any(row):
            p[next(i for i, x in enumerate(row) if x)] = row
    return p


def kernel(rows, n):
    """Primitive null vector if nullity one, else None."""
    p = echelon(rows)
    if len(p) == n - 1:
        v = [int(i not in p) for i in range(n)]
        for i in sorted(p, reverse=True):
            v = normalize([p[i][i]*x if j != i else -dot(p[i], v)
                           for j, x in enumerate(v)])
        return v


A = list(product([1], *[[-1, 1]]*3))
Q = sorted({q for t in combinations(A, 3) if (q := kernel(t, 4))})
H = [[abs(dot(a, q)) for q in Q] for a in A]
G = [[Q.index(normalize([s*q[i] for s, i in zip(a, p)])) for q in Q]
     for a, p in product(A, permutations(range(4)))]


def vertices():
    """Orbit representatives of nonzero weights with their orbit sizes."""
    for k in range(1, 9):
        supports, seen = set(), set()
        for S in combinations(range(len(Q)), k):
            if S in supports:
                continue
            supports.update(tuple(sorted(g[j] for j in S)) for g in G)
            rows = [[r[j] for j in S] + [-1] for r in H]
            for T in combinations(rows, k):
                w = kernel(T, k+1)
                if not w or min(w) <= 0 or any(dot(r, w) > 0 for r in rows):
                    continue
                orbit = {tuple(sorted((g[j], v) for j, v in zip(S, w[:-1])))
                         for g in G}
                if min(orbit) in seen:
                    continue
                seen.add(min(orbit))
                cols = [tuple(x*v for x in Q[j]) for j, v in zip(S, w[:-1])]
                yield cols, w[-1], len(orbit)


def merge(cols):
    """Unordered partitions with consistent signs up to each block's sign."""
    if not cols:
        yield []
        return
    q = cols[0]
    for parts in merge(cols[1:]):
        yield [q] + parts
        for i, p in enumerate(parts):
            for d in (-1, 1):
                if all(d * dot(a, p) * dot(a, q) >= 0 for a in A):
                    new = tuple(x + d*y for x, y in zip(p, q))
                    yield parts[:i] + [new] + parts[i+1:]


def rank(cols, bound):
    """Span of the tight sign products. Each free Bob sign adds one vector."""
    rows = []
    for a in A:
        v = [dot(a, q) for q in cols]
        assert sum(map(abs, v)) <= bound
        if sum(map(abs, v)) == bound:
            for j, t in enumerate(v):
                if not t:
                    rows.append([x*(k == j) for k in range(len(v)) for x in a])
            rows.append([x*((t > 0) - (t < 0)) for t in v for x in a])
    return len(echelon(rows))


def main():
    orbits, total, partitions, retained = 0, 1, 0, []
    for cols, b, size in vertices():
        orbits += 1
        total += size
        ok = False
        for c in merge(cols):
            partitions += 1
            if rank(c, b) == 4*len(c):
                ok = True
        if ok:
            retained.append(b)
            print("bound", b, "columns", *cols)
    print("rays, nonzero orbits, vertices incl. zero, signed partitions",
          len(Q), orbits, total, partitions)
    assert (len(Q), orbits, total) == (20, 26, 988)
    assert retained == [2, 6, 8, 8, 10, 12]


if __name__ == "__main__":
    main()

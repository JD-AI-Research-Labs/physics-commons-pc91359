"""Exact box checks in the proof of B and E. Standard Python 3.11+."""
from math import isqrt


def root_up(k):
    """Smallest nonnegative integer with square at least k."""
    return 0 if k == 0 else isqrt(k - 1) + 1


def complement(interval, n):
    lo, hi = interval
    return n - hi, n - lo


def upper_B(box, n):
    """Upper bound in units 1/n. Input coordinates A, b, u, v."""
    A, b, u, v = box
    a = complement(A, n)
    x = complement(u, n)
    y = complement(v, n)
    B = complement(b, n)

    def paired(p, z):
        # p = a_i, z = x_i. Use both orderings if the intervals overlap.
        bounds = []
        if p[1] >= b[0]:
            bounds.append(p[1] * z[1] + b[1] * (n - z[0]))
        if b[1] >= p[0]:
            bounds.append(b[1] * y[1] + p[1] * (n - y[0]))
        rms = p[1] * z[1] + b[1] * y[1]
        return root_up(min(rms, max(bounds)))

    return paired(a, x) + paired(A, u) + root_up(B[1] * v[1])


def upper_E(box, n):
    """Upper bound in units 1/n. Input coordinates A, B, u, v."""
    A, B, u, v = box
    if A[0] > B[1]:
        return None  # The entire box is outside A <= B.
    a = complement(A, n)
    b = complement(B, n)
    x = complement(u, n)
    y = complement(v, n)

    # In the retained region a >= b >= B >= A. For 11 the cap alone
    # suffices. For the other three also use the quadratic mean.
    return (root_up(n * a[1])
            + root_up(min(n * a[1], a[1] * x[1] + B[1] * v[1]))
            + root_up(min(n * b[1], A[1] * u[1] + b[1] * y[1]))
            + root_up(min(n * B[1], A[1] * u[1] + B[1] * v[1])))


def verify(initial, n, upper, target):
    """Split the widest interval. A certificate failure raises an error."""
    todo = [initial]
    tested = outside = proved = 0
    while todo:
        box = todo.pop()
        value = upper(box, n)
        if value is None:
            outside += 1
            continue
        tested += 1
        if value <= target * n:
            proved += 1
            continue
        width, i = max((hi - lo, j) for j, (lo, hi) in enumerate(box))
        if width < 2:
            raise ArithmeticError("Unresolved box", box)
        lo, hi = box[i]
        mid = (lo + hi) // 2
        for child in ((lo, mid), (mid, hi)):
            todo.append(box[:i] + (child,) + box[i+1:])
    if tested + outside != 2 * (outside + proved) - 1:
        raise ArithmeticError("Incomplete binary tree")
    return tested, proved, outside


def main():
    print("case: tested boxes, certified leaves, outside leaves")
    n = 1 << 23
    region_B = ((n//100, n//2), (3*n//100, 3*n//4), (0, n), (0, n))
    print("B:", *verify(region_B, n, upper_B, 2))
    n = 1 << 20
    region_E = ((3*n//100, n//2), (3*n//100, n//2), (0, n), (0, n))
    print("E:", *verify(region_E, n, upper_E, 3))


if __name__ == "__main__":
    main()

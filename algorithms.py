"""Q2: Divide and conquer algorithms - closest pair of points and Karatsuba multiplication."""
import math

def dist(p, q): return math.hypot(p[0] - q[0], p[1] - q[1])

def closest_pair(pts):
    P = sorted(pts)                                 
    def rec(lo, hi):
        if hi - lo <= 3:                             # base case: brute force
            best = (float("inf"), None)
            for i in range(lo, hi):
                for j in range(i + 1, hi):
                    d = dist(P[i], P[j])
                    if d < best[0]: best = (d, (P[i], P[j]))
            return best
        mid = (lo + hi) // 2; midx = P[mid][0]
        best = min(rec(lo, mid), rec(mid, hi), key=lambda t: t[0])   
        strip = sorted((p for p in P[lo:hi] if abs(p[0] - midx) < best[0]), key=lambda p: p[1])
        for i in range(len(strip)):              
            for j in range(i + 1, min(i + 8, len(strip))):
                d = dist(strip[i], strip[j])
                if d < best[0]: best = (d, (strip[i], strip[j]))
        return best
    return rec(0, len(P))

def brute_force(pts):
    return min(dist(pts[i], pts[j]) for i in range(len(pts)) for j in range(i + 1, len(pts)))

def karatsuba(x, y):
    n = max(len(str(x)), len(str(y)))
    if n <= 8: return x * y                          # base case
    m = n // 2; p = 10 ** m
    a, b = divmod(x, p); c, d = divmod(y, p)
    z2 = karatsuba(a, c); z0 = karatsuba(b, d)
    z1 = karatsuba(a + b, c + d) - z2 - z0          
    return z2 * p * p + z1 * p + z0

def read_points(path):
    with open(path) as f:
        n = int(f.readline())
        return [tuple(map(int, f.readline().split())) for _ in range(n)]

def read_ints(path):
    with open(path) as f:
        return int(f.readline()), int(f.readline())

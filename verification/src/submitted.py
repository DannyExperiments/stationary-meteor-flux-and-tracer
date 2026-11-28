"""Exact consistency check, not the proof: all 4^6 ring-label histories."""
from fractions import Fraction as F
from itertools import product

n = 4
for seq in product(range(n), repeat=6):
    m = [F(1)] * n
    y = [F(0)] * n
    for i in seq:
        a = m[i]/2
        m[i] = F(0)
        m[(i-1)%n] += a
        m[(i+1)%n] += a
        y[(i-1)%n] -= a
        y[i] += a
        assert all(m[j] == 1+y[(j-1)%n]-y[j] for j in range(n))
    p = [F(1), F(0), F(0), F(0)]
    ss = energy = F(0)
    for i in reversed(seq):
        a = (i-1)%n
        z = (p[i]-p[a])/2
        ss += z
        energy += z*z
        p[i] = p[a] = (p[i]+p[a])/2
        assert sum(p) == 1 and all(x >= 0 for x in p)
        assert energy == (1-sum(x*x for x in p))/2 <= F(1,2)
    assert ss == y[0]
print("Verified 4096 histories with exact rational arithmetic.")

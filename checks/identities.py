"""Exact rational examples for the preprint. Run with Python 3 from any directory."""
from fractions import Fraction as Q
from itertools import product


def logistic_from_odds(z):
    return z / (1 + z)


def odds(p):
    return p / (1 - p)


def check_tie():
    for z in [Q(i, 12) for i in range(5, 37)]:
        p, q = logistic_from_odds(z), logistic_from_odds(z*z)
        h = 4 - 36*p + 25*q
        assert h == -(z-2)**2 * (7*z-1) / ((1+z)*(1+z*z))
        assert h <= 0 and (h == 0) == (z == 2)
        reflected = 4 - 36*(1-p) + 25*(1-q)
        assert (1+h/3) + (1+reflected/3) == 1
        assert 0 <= 1+h/3 <= 1


def check_square():
    scale = Q(1, 128)
    for i in range(-80, 81):
        v = Q(i, 16)
        a, b = Q(1, 4) + scale*v, Q(1, 4) - scale*v
        c = logistic_from_odds(odds(a)*odds(b))
        d = Q(1, 2) - 3*c
        assert 0 < d < 1
        y = logistic_from_odds(2*odds(d))
        assert (3*y-1)/(16*scale**2) == v**2


def check_product_and_penalty():
    for base, bound in [(16, 3), (512, 81)]:
        for v, w in product([Q(0), Q(2, 7), Q(1), Q(bound)], repeat=2):
            a, b = 1+v/base, 1+w/base
            assert base**2 * (a*b-a-b+1) == v*w
    for f in [Q(-1), Q(0), Q(1, 7)]:
        for residuals in product([Q(0), Q(1, 3), Q(-3, 7)], repeat=3):
            r = max(map(abs, residuals))
            proxy = f + 3*residuals[0]
            score = min(proxy+sign*4*x for x in residuals for sign in [-1, 1])
            assert score == proxy-4*r <= f
            assert (score == f) == (r == 0)


def check_doubling():
    for i in range(1, 65):
        z = Q(i, 12)
        p = logistic_from_odds(z)
        d = p*p
        assert d / (1-2*p+2*d) == logistic_from_odds(z*z)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without optimization to enable assertions.")
    for test in [check_tie, check_square, check_product_and_penalty, check_doubling]:
        test()
        print(test.__name__, "passed")

"""Geometry of the four ternary diagrams of the 2022 homework (units 5-8).

All points are given in the pixel coordinates of the homework slides, with y
pointing down. An affine map sends each slide triangle to an equilateral
triangle for drawing. An affine map keeps straight lines straight and keeps
ratios along a line, so tie lines, tie triangles and the position of an alloy
inside a tie triangle are the same in both coordinate systems.

Each three-phase equilibrium is a family of tie triangles. The parameter tau
runs from 0 to 1 along the family, and the vertex curves are quadratic Bezier
curves in tau, so that the vertices alpha(tau), beta(tau), L(tau), ... belong
to one temperature.
"""
import numpy as np

P = np.array


# ---------------------------------------------------------------- helpers
def bez(p0, p1, p2):
    """Quadratic Bezier curve as a function of tau in [0, 1]."""
    p0, p1, p2 = P(p0, float), P(p1, float), P(p2, float)
    return lambda t: (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2


def line(p0, p2):
    p0, p2 = P(p0, float), P(p2, float)
    return lambda t: (1 - t) * p0 + t * p2


def on_edge(a, b, y):
    """Point of the edge a-b at the pixel height y (keeps binary points exact)."""
    a, b = P(a, float), P(b, float)
    t = (y - a[1]) / (b[1] - a[1])
    return a + t * (b - a)


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def root(f, lo=0.0, hi=1.0, n=4000):
    """First sign change of f on [lo, hi], refined by bisection."""
    ts = np.linspace(lo, hi, n)
    vs = [f(t) for t in ts]
    for i in range(n - 1):
        if vs[i] == 0:
            return ts[i]
        if vs[i] * vs[i + 1] < 0:
            a, b = ts[i], ts[i + 1]
            for _ in range(60):
                m = 0.5 * (a + b)
                if f(a) * f(m) <= 0:
                    b = m
                else:
                    a = m
            return 0.5 * (a + b)
    return None


def collinear_tau(x, f, g, lo=0.0, hi=1.0):
    """tau at which x lies on the segment f(tau)-g(tau)."""
    return root(lambda t: cross(f(t) - x, g(t) - x), lo, hi)


def inside(x, pts):
    """True if x lies inside the convex polygon pts."""
    s = [cross(pts[(i + 1) % len(pts)] - pts[i], x - pts[i]) for i in range(len(pts))]
    return all(v > 0 for v in s) or all(v < 0 for v in s)


def inside_interval(x, verts, n=2001):
    """tau interval in which x lies inside the triangle verts(tau)."""
    ts = [t for t in np.linspace(0, 1, n) if inside(x, [v(t) for v in verts])]
    return (min(ts), max(ts)) if ts else None


class Affine:
    """Map from the slide triangle (top-left, top-right, bottom) to an
    equilateral triangle with side `side` cm and the bottom vertex at (side/2, 0)."""

    def __init__(self, tl, tr, bot, side):
        h = side * np.sqrt(3) / 2
        src = np.array([[*tl, 1], [*tr, 1], [*bot, 1]], float)
        dst = np.array([[0, h], [side, h], [side / 2, 0]], float)
        self.M = np.linalg.solve(src, dst)

    def __call__(self, p):
        p = P(p, float)
        return np.array([p[0], p[1], 1.0]) @ self.M


# ------------------------------------------------- Problem 1 (eutectic)
class P1:
    A, B, C = P((862, 343.)), P((238, 343.)), P((533, 800.))
    tl, tr, bot = B, A, C          # B top left, A top right, C bottom
    p1, e1 = P((295, 343.)), P((527, 343.))
    e2 = on_edge(A, C, 590)
    p2 = on_edge(A, C, 690)
    a_end_AC = on_edge(A, C, 460)
    # tau = 0: binary A-C (hotter), tau = 1: binary A-B
    _alpha = bez(a_end_AC, (705, 445), (695, 343))
    _beta = bez(p2, (480, 490), p1)
    L = bez(e2, (544, 474), e1)
    # the powers of tau pair the vertices of one temperature
    alpha = staticmethod(lambda t: P1._alpha(t ** 2))
    beta = staticmethod(lambda t: P1._beta(t ** 2))
    alloys = {"x": P((750, 393.)), "y": P((653, 476.)), "z": P((465, 441.))}


# ------------------------------------------------ Problem 2 (peritectic)
class P2:
    A, B, C = P((862, 270.)), P((238, 270.)), P((520, 738.))
    tl, tr, bot = B, A, C
    p1 = P((295, 270.))
    p2 = on_edge(A, C, 615)
    # tau = 0: binary A-B (hotter), tau = 1: binary A-C
    alpha = bez((695, 270), (705, 350), on_edge(A, C, 385))
    _beta = bez((522, 270), (545, 420), on_edge(A, C, 520))
    L = bez(p1, (377, 468), p2)
    beta = staticmethod(lambda t: P2._beta(t ** 3))
    alloys = {"x": P((750, 320.)), "y": P((653, 404.)), "z": P((465, 368.))}


# ------------------------------------- Problem 4 (ternary eutectic, class I)
class P4:
    A, B, C = P((197, 148.)), P((1535, 148.)), P((850, 1220.))
    tl, tr, bot = A, B, C
    E = P((865, 530.))
    a_c, b_c, g_c = P((480, 280.)), P((1240, 280.)), P((870, 905.))   # corners at T_E
    eAB = P((865, 148.))
    eAC = on_edge(A, C, 668)
    eBC = on_edge(B, C, 650)
    # L + alpha + beta: tau = 0 binary A-B, tau = 1 at T_E
    ab_alpha = bez((430, 148), (445, 230), a_c)
    ab_beta = bez((1325, 148), (1300, 225), b_c)
    ab_L = bez(eAB, (899, 331), E)
    # L + alpha + gamma: tau = 0 binary A-C, tau = 1 at T_E
    ag_alpha = bez(on_edge(A, C, 310), (400, 300), a_c)
    ag_gamma = bez(on_edge(A, C, 1025), (800, 975), g_c)
    ag_L = bez(eAC, (725, 641), E)
    # L + beta + gamma: tau = 0 binary B-C, tau = 1 at T_E
    bg_beta = bez(on_edge(B, C, 315), (1330, 290), b_c)
    bg_gamma = bez(on_edge(B, C, 1035), (920, 975), g_c)
    bg_L = bez(eBC, (1040, 630), E)
    Cp = P((680, 148.))            # C' on A-B
    alloys = {"x": P((688, 190.)), "y": P((712, 338.)), "z": P((730, 487.))}


# ------------------------- Problem 5 (transition reaction L + alpha -> beta + gamma)
class P5:
    A, B, C = P((140, 205.)), P((1525, 205.)), P((837, 1318.))
    tl, tr, bot = A, B, C
    Q = P((975, 635.))                                          # four-phase liquid
    a_c, b_c, g_c = P((535, 368.)), P((887, 340.)), P((765, 955.))
    pAB = P((1115, 205.))
    eAC = on_edge(A, C, 750)
    eBC = on_edge(B, C, 785)
    # L + alpha + beta (peritectic): tau = 0 binary A-B, tau = 1 at T_Q
    ab_alpha = bez((540, 205), (528, 290), a_c)
    ab_beta = bez((980, 205), (920, 245), b_c)
    ab_L = bez(pAB, (1115, 420), Q)
    # L + alpha + gamma (eutectic): tau = 0 binary A-C, tau = 1 at T_Q
    ag_alpha = bez(on_edge(A, C, 390), (400, 392), a_c)
    ag_gamma = bez(on_edge(A, C, 1055), (735, 1020), g_c)
    ag_L = bez(eAC, (710, 658), Q)
    # L + beta + gamma (eutectic): tau = 0 at T_Q, tau = 1 binary B-C
    bg_beta = bez(b_c, (1150, 320), on_edge(B, C, 383))
    bg_gamma = bez(g_c, (850, 1050), on_edge(B, C, 1110))
    bg_L = line(Q, eBC)
    U, V = P((523, 1125.)), P((1230, 85.))
    alloys = {"u": P((672, 913.)), "v": P((750, 793.)), "w": P((835, 684.)),
              "x": P((875, 607.)), "y": P((908, 548.)), "z": P((1012, 400.)),
              "p": P((1077, 300.)), "q": P((1137, 232.))}

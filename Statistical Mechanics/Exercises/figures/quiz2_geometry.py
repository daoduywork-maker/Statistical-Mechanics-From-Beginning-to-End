"""Geometry of the three diagrams of Quiz 2 (phase-diagram course, 2021).

Points are pixel coordinates of the quiz pages (Problem 1 at 110 dpi,
Problem 2 in a 300-dpi crop of the isotherm, Problem 3 converted from the
hand sketch to (wt% C, b), with b the fraction toward Si). The helpers come
from ternary_hw_geometry.py. Each three-phase equilibrium is a family of tie
triangles in the parameter tau (0 to 1), with a linear temperature T(tau) for
the vertical sections. Temperatures are schematic.
"""
import numpy as np
from ternary_hw_geometry import P, bez, line, on_edge


class Affine3:
    """Affine map from three source points to three target points."""

    def __init__(self, src, dst):
        S = np.array([[*p, 1] for p in src], float)
        D = np.array(dst, float)
        self.M = np.linalg.solve(S, D)

    def __call__(self, p):
        p = P(p, float)
        return np.array([p[0], p[1], 1.0]) @ self.M


def tri_map(tl, tr, bot, side):
    h = side * np.sqrt(3) / 2
    return Affine3([tl, tr, bot], [(0, h), (side, h), (side / 2, 0)])


def up_map(bl, br, top, side):
    h = side * np.sqrt(3) / 2
    return Affine3([bl, br, top], [(0, 0), (side, 0), (side / 2, h)])


def powered(f, k):
    return lambda t: f(t ** k)


# ------------------------------------- Problem 1: class II, L + alpha -> beta + gamma
class Q1:
    A, B, C = P((187, 243.)), P((718, 243.)), P((455, 686.))
    tl, tr, bot = A, B, C
    Q = P((510, 415.))
    a_c, b_c, g_c = P((340, 310.)), P((473, 297.)), P((452, 555.))
    pAB = P((565, 243.))
    eAC = on_edge(A, C, 462)
    eBC = on_edge(B, C, 470)
    # L + alpha + beta (peritectic): tau 0 binary A-B, tau 1 at T_Q
    ab_alpha = bez((340, 243), (338, 280), a_c)
    ab_beta = bez((508, 243), (495, 275), b_c)
    ab_L = bez(pAB, (563, 341), Q)
    # L + alpha + gamma (eutectic): tau 0 binary A-C, tau 1 at T_Q
    ag_alpha = bez(on_edge(A, C, 318), (290, 322), a_c)
    ag_gamma = bez(on_edge(A, C, 580), (425, 575), g_c)
    ag_L = bez(eAC, (405, 418), Q)
    # L + beta + gamma (eutectic): tau 0 at T_Q, tau 1 binary B-C
    bg_beta = bez(b_c, (580, 290), on_edge(B, C, 313))
    bg_gamma = bez(g_c, (480, 575), on_edge(B, C, 604))
    bg_L = line(Q, eBC)
    Bp = on_edge(A, C, 432)        # B' on A-C
    alloys = {"u": P((345, 412.)), "v": P((413, 384.)), "w": P((456, 362.)),
              "x": P((479, 352.)), "y": P((515, 336.)), "z": P((571, 312.))}
    # schematic temperatures (arbitrary units) at the ends of each family
    T_pAB, T_eAC, T_eBC, T_Q = 4.4, 3.6, 0.8, 1.9


# ------------------------------------------------ Problem 2: Fe-Mn-Ti at 1000 C
class Q2:
    """Pixel points of the isotherm (300-dpi crop of the quiz page)."""
    Fe, Ti, Mn = P((37, 1468.)), P((1575, 1468.)), P((806, 135.))
    laves = [(453, 1468), (447, 1380), (470, 1250), (540, 1140), (650, 1010), (800, 850),
             (950, 690), (1035, 535), (1118, 680), (1112, 800), (1105, 955), (1070, 950),
             (1000, 945), (920, 965), (840, 1000), (760, 1060), (690, 1140), (625, 1250),
             (590, 1340), (565, 1468)]
    dotted = [(1028, 540), (900, 680), (760, 830), (620, 970), (500, 1085), (445, 1170),
              (425, 1270), (430, 1380), (437, 1468)]
    tife = [(806, 1468), (840, 1400), (900, 1300), (980, 1200), (1050, 1130), (1090, 1085),
            (1092, 1090), (1060, 1140), (990, 1220), (920, 1310), (870, 1400), (840, 1468)]
    beta_ti = [(1371, 1115), (1300, 1165), (1250, 1210), (1215, 1250), (1210, 1290),
               (1225, 1360), (1250, 1420), (1268, 1468), (1575, 1468)]
    timn = [(1172, 770), (1187, 795), (1188, 985), (1182, 985)]
    tri_mn = [(1108, 955), (1185, 985), (1288, 1172)]          # lambda + TiMn + (Ti)
    tri_fe = [(1106, 968), (1091, 1087), (1272, 1180)]          # lambda + TiFe + (Ti)
    tie_lf = [((1020, 952), (1030, 1160)), ((968, 960), (975, 1205)), ((930, 975), (938, 1245)),
              ((700, 1215), (845, 1390)), ((620, 1350), (825, 1430))]
    tie_fb = [((1075, 1100), (1255, 1170)), ((1010, 1200), (1212, 1250)), ((965, 1260), (1210, 1300)),
              ((945, 1295), (1218, 1340)), ((925, 1335), (1230, 1385)), ((880, 1405), (1255, 1440))]
    # schematic liquidus guess (same pixel frame)
    p1 = P((914, 1468.))            # Fe-Ti: L + lambda -> TiFe
    e1 = P((1083, 1468.))           # Fe-Ti: L -> TiFe + (Ti)
    p2 = Mn + 0.55 * (Ti - Mn)      # Mn-Ti: L + lambda -> TiMn
    e2 = Mn + 0.67 * (Ti - Mn)      # Mn-Ti: L -> TiMn + (Ti)
    U1, U2, emax = P((1170, 1180.)), P((1250, 1060.)), P((1215, 1096.))


# ----------------------------------------------- Problem 3: Fe-Fe3C-Si (sketch)
class Q3:
    """(wt% C, b) coordinates; b is the fraction toward Si (no Si scale)."""
    Cmax = 6.67
    H, I, Bp, E, Ce, Cm = (P((c, 0.)) for c in (0.09, 0.17, 0.53, 2.11, 4.28, 6.67))
    K, g_c, a_c = P((4.11, 0.141)), P((1.32, 0.49)), P((0.35, 0.90))
    far = P((3.23, 0.70))           # end of the drawn L -> alpha + Cm curve
    # L + alpha + gamma (peritectic): tau 0 binary (T_B), tau 1 at T_K
    ag_alpha = line(H, a_c)
    ag_gamma = bez(I, (0.70, 0.30), g_c)
    ag_L = bez(Bp, (2.40, 0.05), K)
    # L + gamma + Cm (eutectic): tau 0 at T_K, tau 1 binary eutectic
    gc_gamma = bez(g_c, (1.75, 0.20), E)
    gc_L = line(K, Ce)
    gc_Cm = staticmethod(lambda t: P((6.67, 0.)))
    # L + alpha + Cm (eutectic): tau 0 at the drawn end (hotter), tau 1 at T_K
    ac_alpha = line(P((0.30, 1.0)), a_c)
    ac_L = bez(far, (3.75, 0.36), K)
    ac_Cm = staticmethod(lambda t: P((6.67, 0.)))
    alloy = P((3.4, 0.10))          # Fe-3.4C-2Si, roughly
    b_sec = 0.10
    T_B, T_K, T_Ce, T_far = 1495., 1300., 1148., 1360.

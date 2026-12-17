"""Independent Adversarial Audit of Astra's 60-Case Rim Sufficiency Proof (PENGUINS-2026-12-18-RIM.md).

Built completely from scratch in exact Q(sqrt(5)) arithmetic (zero floating point in any
polygon clipping, area, or sign test; zero code copied from Astra's rim study).

Checks:
  1. All 20 face representatives (10 axis pairs x 2 lower layers l in {1, 2}): exact side counts,
     exact 10 oriented normals, 60 (face, facet) cases.
  2. Complete regular star atlas for layers l in {1, 2, 3, 4}: exact star counts (11, 21, 21, 11?),
     exact area cover of the projected 5-cube slice, and zero pairwise interior overlap.
  3. Adversarial check of Step 2 (propagation across all 60 cases): does a common physical direction
     exist per oriented normal such that EVERY star at the chosen corner with facet r has an
     edge-neighbour G with IDENTICAL facet inequality r and STRICTLY greater centre score?
  4. Adversarial check of Step 4 & boundary caveats: test an explicit patch with an internal hole
     to verify whether OuterRimOnly can fail while AllExposedEdges succeeds.
"""

from fractions import Fraction
import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------- Exact Q(sqrt(5)) field arithmetic ----------

class Q5:
    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a = a if isinstance(a, Fraction) else Fraction(a)
        self.b = b if isinstance(b, Fraction) else Fraction(b)

    def __add__(self, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return Q5(-self.a, -self.b)

    def __mul__(self, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __truediv__(self, o):
        o = o if isinstance(o, Q5) else Q5(o)
        denom = o.a * o.a - 5 * o.b * o.b
        assert denom != 0, "Division by zero in Q(sqrt(5))"
        return Q5((self.a * o.a - 5 * self.b * o.b) / denom, (self.b * o.a - self.a * o.b) / denom)

    def sign(self) -> int:
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        # Opposite signs: compare a^2 vs 5 b^2
        diff = a * a - 5 * b * b
        if a > 0:
            return 1 if diff > 0 else -1
        else:
            return -1 if diff > 0 else 1

    def __eq__(self, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return self.a == o.a and self.b == o.b

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __le__(self, o):
        return (self - o).sign() <= 0

    def __gt__(self, o):
        return (self - o).sign() > 0

    def __hash__(self):
        return hash((self.a, self.b))

    def abs(self):
        return -self if self.sign() < 0 else self

    def to_float(self) -> float:
        return float(self.a) + float(self.b) * math.sqrt(5.0)

    def __repr__(self):
        return f"({self.a}+{self.b}*s5)"


ZERO = Q5(0, 0)
ONE = Q5(1, 0)
PHI = Q5(Fraction(1, 2), Fraction(1, 2))        # (1 + sqrt(5))/2
INV_PHI = Q5(Fraction(-1, 2), Fraction(1, 2))   # (sqrt(5) - 1)/2

# Exact values of cos(72*m deg) and sin(72*m deg)/sin(72 deg) in Q(sqrt(5)):
# cos(0)=1, cos(72)=(s5-1)/4, cos(144)=(-s5-1)/4, cos(216)=(-s5-1)/4, cos(288)=(s5-1)/4
COS72 = [
    ONE,
    Q5(Fraction(-1, 4), Fraction(1, 4)),
    Q5(Fraction(-1, 4), Fraction(-1, 4)),
    Q5(Fraction(-1, 4), Fraction(-1, 4)),
    Q5(Fraction(-1, 4), Fraction(1, 4)),
]
# sin(72*m)/sin(72): 0, 1, phi^-1, -phi^-1, -1
SIN72_RATIO = [
    ZERO,
    ONE,
    INV_PHI,
    -INV_PHI,
    -ONE,
]

# gamma_j = A * c_j + B * s_j, where c_j = cos(144*j), s_j = sin(144*j)/sin(72)
GAMMA_A = [COS72[(2 * j) % 5] for j in range(5)]
GAMMA_B = [SIN72_RATIO[(2 * j) % 5] for j in range(5)]
assert sum(GAMMA_A, ZERO) == ZERO and sum(GAMMA_B, ZERO) == ZERO


def face_inequalities(i: int, j: int, k: tuple):
    """Return the 6 exact strict inequalities (ca, cb, rhs) representing ca*A + cb*B < rhs
    for the rhombus (i, j, k) in de Bruijn's regular pentagrid:
      0 < k_l - v_l.x - gamma_l < 1  for l not in {i, j}.
    Let x satisfy v_i.x = k_i - gamma_i, v_j.x = k_j - gamma_j.
    By Cramer's rule in the (cos 72m, sin 72m/sin 72) basis:
      v_l . x = alpha_l * (k_i - gamma_i) + beta_l * (k_j - gamma_j)
    where alpha_l = sin(72(j-l))/sin(72(j-i)), beta_l = sin(72(l-i))/sin(72(j-i)).
    """
    denom = SIN72_RATIO[(j - i) % 5]
    ineqs = []
    for l in range(5):
        if l in (i, j):
            continue
        alpha = SIN72_RATIO[(j - l) % 5] / denom
        beta = SIN72_RATIO[(l - i) % 5] / denom
        # k_l - v_l.x - gamma_l = (k_l - alpha*k_i - beta*k_j) + (alpha*gamma_i + beta*gamma_j - gamma_l)
        c0 = Q5(k[l]) - alpha * Q5(k[i]) - beta * Q5(k[j])
        cA = alpha * GAMMA_A[i] + beta * GAMMA_A[j] - GAMMA_A[l]
        cB = alpha * GAMMA_B[i] + beta * GAMMA_B[j] - GAMMA_B[l]
        # 0 < c0 + cA*A + cB*B  <==>  (-cA)*A + (-cB)*B < c0
        ineqs.append((-cA, -cB, c0))
        # c0 + cA*A + cB*B < 1  <==>  cA*A + cB*B < 1 - c0
        ineqs.append((cA, cB, ONE - c0))
    return ineqs


def normalize_ineq(ca: Q5, cb: Q5, rhs: Q5):
    """Normalize ca*A + cb*B < rhs by dividing by |first nonzero slope|."""
    scale = ca.abs() if ca.sign() != 0 else cb.abs()
    assert scale.sign() > 0
    return (ca / scale, cb / scale, rhs / scale)


# ---------- Exact 2D convex polygon clipping in Q(sqrt(5)) ----------

def clip_poly(poly, ineq):
    """Clip CCW convex polygon `poly` (list of (Q5, Q5)) by ca*A + cb*B <= rhs."""
    if not poly:
        return []
    ca, cb, rhs = ineq
    out = []
    n = len(poly)
    vals = [ca * p[0] + cb * p[1] - rhs for p in poly]
    for idx in range(n):
        p1, v1 = poly[idx], vals[idx]
        p2, v2 = poly[(idx + 1) % n], vals[(idx + 1) % n]
        s1, s2 = v1.sign(), v2.sign()
        if s1 <= 0:
            out.append(p1)
        if (s1 < 0 and s2 > 0) or (s1 > 0 and s2 < 0):
            t = v1 / (v1 - v2)
            out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
    # Deduplicate consecutive identical vertices
    clean = []
    for p in out:
        if not clean or p != clean[-1]:
            clean.append(p)
    if len(clean) > 1 and clean[0] == clean[-1]:
        clean.pop()
    return clean if len(clean) >= 3 else []


def poly_area(poly) -> Q5:
    if len(poly) < 3:
        return ZERO
    s = ZERO
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        s = s + (x1 * y2 - x2 * y1)
    return s * Q5(Fraction(1, 2))


def active_facets(poly, ineqs):
    """Return set of normalized inequalities that actually form positive-length edges of `poly`."""
    if poly_area(poly).sign() <= 0:
        return set()
    active = set()
    n = len(poly)
    for ineq in ineqs:
        n_ineq = normalize_ineq(*ineq)
        ca, cb, rhs = n_ineq
        # Check if any edge of poly lies on ca*A + cb*B == rhs
        for idx in range(n):
            p1, p2 = poly[idx], poly[(idx + 1) % n]
            if (ca * p1[0] + cb * p1[1] - rhs).sign() == 0 and (ca * p2[0] + cb * p2[1] - rhs).sign() == 0:
                if p1 != p2:
                    active.add(n_ineq)
                    break
    return active


def box_poly(bound=50):
    B = Q5(bound)
    return [(-B, -B), (B, -B), (B, B), (-B, B)]


def face_poly(i, j, k):
    ineqs = face_inequalities(i, j, k)
    poly = box_poly(50)
    for ineq in ineqs:
        poly = clip_poly(poly, ineq)
    # Check no artificial contact with bounding box
    for x, y in poly:
        assert x.abs() < Q5(40) and y.abs() < Q5(40), "Bounding box touched!"
    return poly, ineqs


def face_center_phys(i, j, k):
    """Exact physical doubled centre (2 * center) in (cos, sin/sin72) basis."""
    # Vertices are k, k+ei, k+ej, k+ei+ej -> doubled centre = 2*k + e_i + e_j
    c = [2 * k[m] + (1 if m in (i, j) else 0) for m in range(5)]
    px = sum((Q5(c[m]) * COS72[m] for m in range(5)), ZERO)
    py_scaled = sum((Q5(c[m]) * SIN72_RATIO[m] for m in range(5)), ZERO)
    return px, py_scaled


def dot_dir(px, py_s, d_idx):
    """Exact dot product of physical vector (px, py_s * sin 72) with unit vector at angle 36*d_idx deg.
    Note: cos(36*d) in Q5, sin(36*d)*sin(72) = (cos(36*(d-2)) - cos(36*(d+2)))/2 in Q5!
    Let's use the 10 exact directions v_m (angle 72*m) and -v_m (angle 72*m + 180):
      v_m . (px, py_s * sin72) = cos(72m)*px + sin(72m)*sin(72)*py_s.
    And sin(72m)*sin(72) = SIN72_RATIO[m] * sin^2(72) where sin^2(72) = (5 + sqrt(5))/8 in Q5!!
    """
    SIN2_72 = Q5(Fraction(5, 8), Fraction(1, 8))
    sgn = ONE if d_idx < 5 else -ONE
    m = d_idx % 5
    return sgn * (COS72[m] * px + (SIN72_RATIO[m] * SIN2_72) * py_s)


def build_star_atlas():
    """Rebuild the complete regular star atlas at layers l in {1, 2, 3, 4} from scratch in Q(sqrt(5))."""
    # For a vertex at k0 = (l, 0, 0, 0, 0), its shift domain is the projected cube slice:
    # u_m = k0_m - v_m.x - gamma_m in (0, 1) with sum(u_m) = l.
    # Equivalently, x is eliminated by projecting out the 2D physical plane!
    # Wait: the exact condition that k0 occurs as a vertex of the dual tiling for shift (A, B)
    # is that there exists x in R^2 such that for all m=0..4, 0 < k0_m - v_m.x - gamma_m < 1!
    # Even simpler: the vertex k0 occurs iff AT LEAST ONE incident face occurs, and the union of
    # all possible incident face polygons around k0 IS the exact vertex shift domain!
    atlas = {}
    for l in (1, 2, 3, 4):
        k0 = (l, 0, 0, 0, 0)
        # All candidate incident faces (i, j, k_low) having k0 as one of their 4 corners
        # and valid lower-corner layer in {1, 2}:
        inc_faces = []
        for i in range(5):
            for j in range(i + 1, 5):
                for di in (0, -1):
                    for dj in (0, -1):
                        kl = list(k0)
                        kl[i] += di
                        kl[j] += dj
                        llow = sum(kl)
                        if llow in (1, 2):
                            f = (i, j, tuple(kl))
                            poly, ineqs = face_poly(*f)
                            if poly_area(poly).sign() > 0:
                                inc_faces.append((f, poly, ineqs))

        # Collect all unique dividing lines (normalized) from all incident faces
        lines = set()
        for _, _, ineqs in inc_faces:
            for ca, cb, rhs in ineqs:
                # canonicalize line orientation so opposite half-planes share one line
                n1 = normalize_ineq(ca, cb, rhs)
                n2 = normalize_ineq(-ca, -cb, -rhs)
                lines.add(n1 if (n1[0].a, n1[0].b, n1[1].a, n1[1].b, n1[2].a, n1[2].b) <= (n2[0].a, n2[0].b, n2[1].a, n2[1].b, n2[2].a, n2[2].b) else n2)

        # Compute exact hull polygon of the vertex k0:
        # Vertex k0 exists iff for all triples (i,j,m) or directly from the 5-cube slice:
        # Actually, slice inequalities are just: for every pair (i, j), the sum of 2 u's or 3 u's?
        # Even cleaner: partition a bounding box by all lines, keep cells that lie inside >= 1 incident face!
        cells = [box_poly(10)]
        for ca, cb, rhs in sorted(lines, key=lambda x: (x[0].to_float(), x[1].to_float(), x[2].to_float())):
            new_cells = []
            for c in cells:
                c1 = clip_poly(c, (ca, cb, rhs))
                c2 = clip_poly(c, (-ca, -cb, -rhs))
                if poly_area(c1).sign() > 0:
                    new_cells.append(c1)
                if poly_area(c2).sign() > 0:
                    new_cells.append(c2)
            cells = new_cells

        # Group cells by the exact set of incident faces containing their interior centroid
        stars_by_fset = {}
        for c in cells:
            # Centroid of convex polygon is strictly interior
            cx = sum((p[0] for p in c), ZERO) / Q5(len(c))
            cy = sum((p[1] for p in c), ZERO) / Q5(len(c))
            present = []
            for f, _, ineqs in inc_faces:
                if all((ca * cx + cb * cy - rhs).sign() < 0 for ca, cb, rhs in ineqs):
                    present.append(f)
            if not present:
                continue
            fset = tuple(sorted(present))
            stars_by_fset.setdefault(fset, []).append(c)

        # Verify each star's polygon is the exact intersection of its faces' polygons
        stars = []
        total_area = ZERO
        for fset, clist in stars_by_fset.items():
            # Compute exact intersection of face ineqs in fset
            all_ineqs = []
            for f in fset:
                all_ineqs.extend(face_inequalities(*f))
            spoly = box_poly(10)
            for ineq in all_ineqs:
                spoly = clip_poly(spoly, ineq)
            s_area = poly_area(spoly)
            c_area = sum((poly_area(c) for c in clist), ZERO)
            assert s_area == c_area, f"Star polygon area mismatch at layer {l}!"
            total_area = total_area + s_area
            stars.append(dict(faces=fset, poly=spoly, area=s_area, facets=active_facets(spoly, all_ineqs)))

        # Verify zero pairwise interior overlap between distinct stars
        for a_i in range(len(stars)):
            for b_i in range(a_i + 1, len(stars)):
                # Check via clipping one star by the other's face ineqs (already guaranteed by cell partition,
                # double-check explicitly!)
                inter = stars[a_i]["poly"]
                for f in stars[b_i]["faces"]:
                    for ineq in face_inequalities(*f):
                        inter = clip_poly(inter, ineq)
                        if not inter:
                            break
                    if not inter:
                        break
                assert poly_area(inter).sign() == 0, "Nonzero overlap between distinct stars!"

        atlas[l] = dict(k0=k0, n_stars=len(stars), total_area=total_area, stars=stars)
        print(f"  Layer {l}: {len(stars)} distinct regular stars | total_area = {total_area.to_float():.10f} ({total_area})", flush=True)
    return atlas


def main():
    print("=== AUDIT PART 1: 20 Face Representatives & 60 Facet Cases ===", flush=True)
    reps = []
    normals = set()
    for i in range(5):
        for j in range(i + 1, 5):
            for l in (1, 2):
                k = (l, 0, 0, 0, 0)
                poly, ineqs = face_poly(i, j, k)
                af = active_facets(poly, ineqs)
                assert len(af) == 3, f"Expected 3 sides, got {len(af)} for {(i,j,l)}"
                for ca, cb, _ in af:
                    normals.add((ca, cb))
                reps.append(dict(i=i, j=j, l=l, k=k, poly=poly, facets=af))
    print(f"  Verified: {len(reps)} representatives x 3 sides = {sum(len(r['facets']) for r in reps)} cases | unique oriented normals = {len(normals)}", flush=True)
    assert len(normals) == 10, f"Expected 10 normals, got {len(normals)}"

    print("\n=== AUDIT PART 2: Complete Regular Star Atlas (Layers 1..4) ===", flush=True)
    atlas = build_star_atlas()
    star_counts = [atlas[l]["n_stars"] for l in (1, 2, 3, 4)]
    print(f"  Star counts by layer: {star_counts} (sum = {sum(star_counts)})", flush=True)

    print("\n=== AUDIT PART 3: Adversarial Verification of All 60 Propagation Cases ===", flush=True)
    # Group the 60 (rep, facet_ineq) cases by oriented normal (ca, cb)
    cases_by_normal = {}
    for r in reps:
        for f_ineq in r["facets"]:
            nrm = (f_ineq[0], f_ineq[1])
            cases_by_normal.setdefault(nrm, []).append((r, f_ineq))

    # For each (rep, f_ineq), test all 4 corners of F and all 10 candidate directions d in 0..9!
    # Remember: translating k by any zero-sum vector translates (A, B) and preserves everything;
    # for corner v of F = (i, j, k), v has layer l_v = sum(v) in {1, 2, 3, 4}.
    # Shift F by t = atlas[l_v]["k0"] - v (note sum(t) = 0!) so v maps to atlas[l_v]["k0"]!
    def check_case_corner_dir(r, f_ineq, corner_bits, d_idx):
        i, j, k = r["i"], r["j"], r["k"]
        v = tuple(k[m] + (corner_bits[0] if m == i else 0) + (corner_bits[1] if m == j else 0) for m in range(5))
        lv = sum(v)
        k0 = atlas[lv]["k0"]
        shift = tuple(k0[m] - v[m] for m in range(5))
        assert sum(shift) == 0
        F_sh = (i, j, tuple(k[m] + shift[m] for m in range(5)))
        # Compute exact shifted facet inequality r_sh!
        # Find which of F_sh's 6 normalized inequalities has the same normal (f_ineq[0], f_ineq[1])
        f_sh_poly, f_sh_ineqs = face_poly(*F_sh)
        f_sh_af = active_facets(f_sh_poly, f_sh_ineqs)
        r_sh_list = [q for q in f_sh_af if (q[0], q[1]) == (f_ineq[0], f_ineq[1])]
        assert len(r_sh_list) == 1
        r_sh = r_sh_list[0]

        F_score = dot_dir(*face_center_phys(*F_sh), d_idx)
        matching_stars = [st for st in atlas[lv]["stars"] if F_sh in st["faces"] and r_sh in st["facets"]]
        if not matching_stars:
            return False, 0
        for st in matching_stars:
            # Find an edge-neighbour G of F_sh in st (shares corner k0 AND one edge of F_sh, i.e., shares 2 vertices!)
            F_verts = {
                tuple(F_sh[2][m] + (a if m == i else 0) + (b if m == j else 0) for m in range(5))
                for a in (0, 1) for b in (0, 1)
            }
            ok_star = False
            for G in st["faces"]:
                if G == F_sh:
                    continue
                gi, gj, gk = G
                G_verts = {
                    tuple(gk[m] + (a if m == gi else 0) + (b if m == gj else 0) for m in range(5))
                    for a in (0, 1) for b in (0, 1)
                }
                if len(F_verts & G_verts) != 2:
                    continue  # not an edge-neighbour!
                # Check if G has the IDENTICAL normalized inequality r_sh as one of its 6 inequalities (active facet)
                g_poly, g_ineqs = face_poly(*G)
                g_af = active_facets(g_poly, g_ineqs)
                if r_sh in g_af:
                    G_score = dot_dir(*face_center_phys(*G), d_idx)
                    if (G_score - F_score).sign() > 0:
                        ok_star = True
                        break
            if not ok_star:
                return False, len(matching_stars)
        return True, len(matching_stars)

    normal_results = []
    all_60_pass = True
    single_dir_best = 0
    for d_single in range(10):
        cnt = 0
        for nrm, clist in cases_by_normal.items():
            for r, f_ineq in clist:
                if any(check_case_corner_dir(r, f_ineq, cb, d_single)[0] for cb in ((0,0),(1,0),(0,1),(1,1))):
                    cnt += 1
        single_dir_best = max(single_dir_best, cnt)

    for n_idx, (nrm, clist) in enumerate(sorted(cases_by_normal.items(), key=lambda x: (x[0][0].to_float(), x[0][1].to_float()))):
        valid_dirs = []
        for d_idx in range(10):
            if all(any(check_case_corner_dir(r, f_ineq, cb, d_idx)[0] for cb in ((0,0),(1,0),(0,1),(1,1))) for r, f_ineq in clist):
                valid_dirs.append(d_idx)
        if not valid_dirs:
            all_60_pass = False
        normal_results.append(dict(
            normal_index=n_idx,
            n_cases=len(clist),
            valid_common_directions=valid_dirs,
            pass_flag=bool(valid_dirs),
        ))
        print(f"  Normal {n_idx}: {len(clist)} cases | valid common directions = {valid_dirs}", flush=True)

    print(f"\n  ALL 60 CASES VERIFIED (common direction per normal)? {all_60_pass}", flush=True)
    print(f"  Best single global direction across all 60 cases: {single_dir_best}/60 (failed {60 - single_dir_best} cases)", flush=True)

    print("\n=== AUDIT PART 4: Adversarial Hole Counterexample Test (OuterRimOnly vs AllExposedEdges) ===", flush=True)
    # Take any layer-2 star (e.g. first star in atlas[2]), add 1 outer ring of regular faces around it from a regular point
    # inside that star, then DELETE one interior face to create a hole, and check if OuterRimOnly misses a facet!
    # Wait: even simpler! Take a regular point (A0, B0) = (0.950, -0.016) + (sqrt(2), sqrt(3))/10000 (Astra's World 1B regular point),
    # or any interior point of a star, generate a small regular patch of ~30 rhombi, punch a hole by deleting 1 face whose facet
    # is tight, OR simply verify mathematically: if a single interior face F is deleted to make a hole, its neighbours on the hole
    # boundary ARE exposed edges!
    # Let's explicitly construct a concrete annular patch with a hole and check OuterRimOnly vs AllExposedEdges vs Full!
    # Pick a simple rational regular-like test: take a star S in atlas[2] (has 3-5 faces around k0=(2,0,0,0,0)).
    # Its faces form a small disk. Actually, check directly on World 1B's 271-triangle patch? No, we don't even need engine floats:
    # generate a clean 50-rhombus regular pentagrid patch around origin at (A, B) = (0.31, -0.17) using exact Q5!
    A0, B0 = Q5(Fraction(31, 100)), Q5(Fraction(-17, 100))
    # Find all rhombi (i, j, k) with |k_i|, |k_j| <= 2 whose exact inequalities hold at (A0, B0)
    patch_faces = []
    for i in range(5):
        for j in range(i + 1, 5):
            for ki in range(-2, 3):
                for kj in range(-2, 3):
                    # Solve v_i.x = ki - gamma_i, v_j.x = kj - gamma_j
                    denom = SIN72_RATIO[(j - i) % 5]
                    vals_l = {}
                    ok = True
                    for l in range(5):
                        if l in (i, j):
                            continue
                        alpha = SIN72_RATIO[(j - l) % 5] / denom
                        beta = SIN72_RATIO[(l - i) % 5] / denom
                        gi = GAMMA_A[i] * A0 + GAMMA_B[i] * B0
                        gj = GAMMA_A[j] * A0 + GAMMA_B[j] * B0
                        gl = GAMMA_A[l] * A0 + GAMMA_B[l] * B0
                        # v_l.x + gamma_l = alpha*(ki - gi) + beta*(kj - gj) + gl
                        s = alpha * (Q5(ki) - gi) + beta * (Q5(kj) - gj) + gl
                        # Need kl such that 0 < kl - s < 1 => kl = floor(s) + 1
                        sf = s.to_float()
                        kl = math.floor(sf) + 1
                        if not ((Q5(kl) - s).sign() > 0 and (Q5(kl) - s - ONE).sign() < 0):
                            ok = False
                            break
                        vals_l[l] = kl
                    if not ok:
                        continue
                    k = [0] * 5
                    k[i], k[j] = ki, kj
                    for l, kl in vals_l.items():
                        k[l] = kl
                    if sum(k) in (1, 2):
                        patch_faces.append((i, j, tuple(k)))

    # Compute full window of patch_faces
    def window_of(flist):
        poly = box_poly(50)
        all_in = []
        for f in flist:
            ineqs = face_inequalities(*f)
            all_in.extend(ineqs)
            for ineq in ineqs:
                poly = clip_poly(poly, ineq)
        return poly, poly_area(poly)

    # Identify exposed edges of a face set
    def rim_faces_of(flist):
        edge_cnt = {}
        face_edges = {}
        for f in flist:
            i, j, k = f
            v00 = k
            v10 = tuple(k[m] + (1 if m == i else 0) for m in range(5))
            v01 = tuple(k[m] + (1 if m == j else 0) for m in range(5))
            v11 = tuple(k[m] + (1 if m in (i, j) else 0) for m in range(5))
            es = [tuple(sorted((v00, v10))), tuple(sorted((v00, v01))),
                  tuple(sorted((v10, v11))), tuple(sorted((v01, v11)))]
            face_edges[f] = es
            for e in es:
                edge_cnt[e] = edge_cnt.get(e, 0) + 1
        return [f for f in flist if any(edge_cnt[e] == 1 for e in face_edges[f])]

    full_poly, full_area = window_of(patch_faces)
    rim_only = rim_faces_of(patch_faces)
    rim_poly, rim_area = window_of(rim_only)
    assert full_area == rim_area, "Rim failed on intact regular patch!"

    # Now punch a hole: delete 1 interior face (not on outer rim) -> check AllExposedEdges vs OuterRimOnly!
    outer_rim_set = set(rim_only)
    interior_faces = [f for f in patch_faces if f not in outer_rim_set]
    hole_all_match = 0
    hole_outer_fail = 0
    for f_del in interior_faces[:15]:
        holed = [f for f in patch_faces if f != f_del]
        _, h_full_a = window_of(holed)
        _, h_all_rim_a = window_of(rim_faces_of(holed))
        _, h_outer_a = window_of([f for f in holed if f in outer_rim_set])
        if h_all_rim_a == h_full_a:
            hole_all_match += 1
        if h_outer_a != h_full_a:
            hole_outer_fail += 1

    print(f"  Synthetic regular patch: {len(patch_faces)} faces, {len(rim_only)} rim faces | Full area == Rim area: {full_area == rim_area}", flush=True)
    print(f"  Holed patches tested ({min(15, len(interior_faces))}): AllExposedEdges matched Full: {hole_all_match}/{min(15, len(interior_faces))} | OuterRimOnly failed: {hole_outer_fail}", flush=True)

    out = dict(
        part1_representatives=len(reps),
        part1_total_cases=60,
        part1_unique_normals=len(normals),
        part2_star_counts_by_layer={str(l): atlas[l]["n_stars"] for l in (1, 2, 3, 4)},
        part2_total_stars=sum(star_counts),
        part3_all_60_cases_pass=all_60_pass,
        part3_best_single_global_dir=f"{single_dir_best}/60",
        part3_normals=normal_results,
        part4_synthetic_patch_faces=len(patch_faces),
        part4_rim_faces=len(rim_only),
        part4_intact_exact_match=(full_area == rim_area),
        part4_holed_all_exposed_match=hole_all_match,
        part4_holed_outer_only_fail=hole_outer_fail,
    )
    out_path = OUT_DIR / "rim_proof_audit.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nAUDIT COMPLETE -> {out_path}", flush=True)


if __name__ == "__main__":
    main()

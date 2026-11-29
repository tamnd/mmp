#!/usr/bin/env python3
"""Experiment E3 of spec 13.4: the arithmetic of the counterexamples of Ajit to effective non-vanishing.

The script checks the finite numbers of arXiv:2610.09270 v2 again, with its own code: the intersection numbers, the h^0 values, the fixed points and the singularities of each example. It uses only the Python standard library and exact arithmetic (integers, fractions, and the cyclotomic rings Z[zeta_3] and Z[zeta_5]).

The paper values are copied by hand into this file, with their place in the paper. The script does not read the paper.

Usage, from the root of the content repository:

    python3 -I lab/code/e3_ajit.py lab/specs/e3-ajit-effective-nonvanishing.yaml

It writes lab/runs/<date>-<name>-<hash>/ with record.json, checks.json, certificate.json and summary.md. Use -force to replace a run with the same id.
"""

import hashlib
import itertools
import json
import math
import os
import platform
import re
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction

NAME = "e3-ajit-effective-nonvanishing"

# ---------------------------------------------------------------------------
# The cyclotomic ring Z[zeta_n] for a prime n, as Q[x]/(1 + x + ... + x^(n-1)).


class Cyc:
    """An element of Q(zeta_n), n prime, in the basis 1, zeta, ..., zeta^(n-2)."""

    def __init__(self, n, coeffs):
        self.n = n
        c = [Fraction(0)] * n
        for i, a in enumerate(coeffs):
            c[i % n] += Fraction(a)
        top = c[n - 1]
        self.c = tuple(c[i] - top for i in range(n - 1))

    @staticmethod
    def zeta(n, k=1):
        c = [0] * n
        c[k % n] = 1
        return Cyc(n, c)

    @staticmethod
    def of(n, a):
        return Cyc(n, [a])

    def _lift(self, b):
        return b if isinstance(b, Cyc) else Cyc.of(self.n, b)

    def __add__(self, b):
        b = self._lift(b)
        return Cyc(self.n, [x + y for x, y in zip(self.c, b.c)])

    __radd__ = __add__

    def __neg__(self):
        return Cyc(self.n, [-x for x in self.c])

    def __sub__(self, b):
        return self + (-self._lift(b))

    def __rsub__(self, b):
        return self._lift(b) - self

    def __mul__(self, b):
        b = self._lift(b)
        out = [Fraction(0)] * self.n
        for i, x in enumerate(self.c):
            if x:
                for j, y in enumerate(b.c):
                    if y:
                        out[(i + j) % self.n] += x * y
        return Cyc(self.n, out)

    __rmul__ = __mul__

    def __pow__(self, k):
        r = Cyc.of(self.n, 1)
        for _ in range(k):
            r = r * self
        return r

    def galois(self, k):
        """The image under zeta -> zeta^k."""
        out = [Fraction(0)] * self.n
        for i, x in enumerate(self.c):
            out[(i * k) % self.n] += x
        return Cyc(self.n, out)

    def conj(self):
        return self.galois(self.n - 1)

    def norm(self):
        r = Cyc.of(self.n, 1)
        for k in range(1, self.n):
            r = r * self.galois(k)
        assert r.rational() is not None
        return r.rational()

    def inv(self):
        r = Cyc.of(self.n, 1)
        for k in range(2, self.n):
            r = r * self.galois(k)
        return r * Fraction(1, self.norm())

    def __truediv__(self, b):
        return self * self._lift(b).inv()

    def __rtruediv__(self, b):
        return self._lift(b) * self.inv()

    def rational(self):
        if all(x == 0 for x in self.c[1:]):
            return self.c[0]
        return None

    def __eq__(self, b):
        if isinstance(b, (int, Fraction)):
            b = Cyc.of(self.n, b)
        return isinstance(b, Cyc) and b.n == self.n and b.c == self.c

    def __hash__(self):
        return hash((self.n, self.c))

    def mod_one_minus_zeta(self):
        """The image in Z[zeta]/(1 - zeta) = F_n, where zeta maps to 1."""
        s = sum(self.c)
        assert s.denominator == 1
        return int(s) % self.n

    def __str__(self):
        q = self.rational()
        if q is not None:
            return str(q)
        sym = "ζ" if self.n == 3 else "ξ"
        for k in range(1, self.n):
            z = Cyc.zeta(self.n, k)
            q = (self / z).rational()
            if q is not None:
                p = sym if k == 1 else f"{sym}^{k}"
                return p if q == 1 else (f"-{p}" if q == -1 else f"{q}{p}")
        terms = []
        for i, x in enumerate(self.c):
            if x:
                p = "" if i == 0 else (sym if i == 1 else f"{sym}^{i}")
                terms.append(f"{x}{p}" if p == "" or x not in (1, -1) else ("-" if x == -1 else "") + p)
        return " + ".join(terms).replace("+ -", "- ")

    def coords(self):
        return [str(x) for x in self.c]


def cmat_mul(a, b):
    n = len(a)
    return [[sum((a[i][k] * b[k][j] for k in range(n)), Cyc.of(a[0][0].n, 0)) for j in range(n)] for i in range(n)]


def cdet(m):
    """The determinant by the Leibniz formula (the matrices are at most 6 by 6)."""
    n = len(m)
    total = Cyc.of(m[0][0].n, 0)
    for perm in itertools.permutations(range(n)):
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])
        term = Cyc.of(m[0][0].n, -1 if inv % 2 else 1)
        for i in range(n):
            term = term * m[i][perm[i]]
            if term == 0:
                break
        total = total + term
    return total


def cmatrix(n, rows):
    return [[x if isinstance(x, Cyc) else Cyc.of(n, x) for x in row] for row in rows]


# ---------------------------------------------------------------------------
# Small tools: vectors over F_p, quotient singularities, Hilbert bases.


def fvectors(p, n):
    return list(itertools.product(range(p), repeat=n))


def image_mod(m, p, n):
    """The image of F_p^n under the matrix m over Z[zeta_p] reduced mod (1 - zeta)."""
    r = [[x.mod_one_minus_zeta() for x in row] for row in m]
    return sorted({tuple(sum(r[i][j] * x[j] for j in range(n)) % p for i in range(n)) for x in fvectors(p, n)})


def ages(weights, r):
    return [sum(Fraction((j * a) % r, r) for a in weights) for j in range(1, r)]


def pseudo_reflections(weights, r):
    return [j for j in range(1, r) if sum(1 for a in weights if (j * a) % r) < 2]


def hilbert_basis(weights, r):
    """The minimal generators of the monoid of the invariant monomials of 1/r(weights). By the Noether bound each generator has degree at most r."""
    n = len(weights)
    cands = [a for d in range(1, r + 1) for a in itertools.product(range(d + 1), repeat=n) if sum(a) == d and sum(w * x for w, x in zip(weights, a)) % r == 0]
    cset = set(cands)
    gens = []
    for a in cands:
        dec = False
        for b in cands:
            if sum(b) >= sum(a):
                continue
            c = tuple(x - y for x, y in zip(a, b))
            if min(c) >= 0 and c in cset:
                dec = True
                break
        if not dec:
            gens.append(a)
    return gens


def ext_invariants(exps, r):
    """The dimension of the invariants of the cyclic group on each exterior power, for an action with eigenvalue zeta^e for each e in exps."""
    n = len(exps)
    return [sum(1 for s in itertools.combinations(exps, i) if sum(s) % r == 0) for i in range(n + 1)]


def ext_trace(exps, k, r):
    """The alternating sum of the traces of g^k on the exterior powers: prod (1 - zeta^(k e))."""
    t = Cyc.of(r, 1)
    for e in exps:
        t = t * (1 - Cyc.zeta(r, k * e))
    return t


# ---------------------------------------------------------------------------
# The Fermat cubic over F_p, p = 1 mod 3, with the origin O = [0:-1:1].


def normalize(pt, p):
    for x in pt:
        if x % p:
            inv = pow(x, p - 2, p)
            return tuple(y * inv % p for y in pt)
    raise ValueError("zero vector")


def fermat_points(p):
    pts = set()
    for v in itertools.product(range(p), repeat=3):
        if any(v) and (v[0] ** 3 + v[1] ** 3 + v[2] ** 3) % p == 0:
            pts.add(normalize(v, p))
    return sorted(pts)


def cubic_on_line(p, a, b):
    """The coefficients of f(s a + t b) in s^3, s^2 t, s t^2, t^3 for f = u^3 + v^3 + w^3."""
    c = [0, 0, 0, 0]
    for x, y in zip(a, b):
        c[0] += x ** 3
        c[1] += 3 * x * x * y
        c[2] += 3 * x * y * y
        c[3] += y ** 3
    return [z % p for z in c]


def third_point(p, P, Q):
    """The third point of E on the line through P and Q, or on the tangent line at P when P = Q."""
    if P != Q:
        _, a, b, _ = cubic_on_line(p, P, Q)
        R = tuple((b * x - a * y) % p for x, y in zip(P, Q))
        return normalize(R, p)
    grad = [3 * x * x % p for x in P]
    for Qp in itertools.product(range(p), repeat=3):
        if any(Qp) and sum(g * q for g, q in zip(grad, Qp)) % p == 0 and normalize(Qp, p) != P:
            break
    _, _, c, d = cubic_on_line(p, P, Qp)
    R = tuple((d * x - c * y) % p for x, y in zip(P, Qp))
    return normalize(R, p)


def fermat_check(p):
    """Return the facts of the Fermat cubic E over F_p that Section 4.1 uses."""
    z = next(x for x in range(2, p) if pow(x, 3, p) == 1)
    pts = fermat_points(p)
    O = normalize((0, -1 % p, 1), p)

    def add(P, Q):
        return third_point(p, O, third_point(p, P, Q))

    def rho(P):
        return normalize((z * P[0] % p, P[1], P[2]), p)

    fixed = [P for P in pts if rho(P) == P]
    hom = all(rho(add(P, Q)) == add(rho(P), rho(Q)) for P in pts for Q in pts)
    closed = all(add(P, Q) in fixed for P in fixed for Q in fixed)
    order3 = all(add(add(P, P), P) == O for P in fixed)
    on_u0 = [P for P in pts if P[0] == 0]
    return {
        "p": p, "points": len(pts), "O_on_E": O in pts, "rho_fixes_O": rho(O) == O, "fixed": len(fixed),
        "fixed_is_subgroup_of_order_3": closed and order3 and len(fixed) == 3, "rho_is_group_automorphism": hom,
        "u0_points": len(on_u0), "rho_order_3": all(rho(rho(rho(P))) == P for P in pts),
    }


def genus2_fixed(p):
    """The affine fixed points of sigma(x, y) = (xi x, y) on y^2 = x^5 + 1 over F_p, p = 1 mod 5."""
    xi = next(x for x in range(2, p) if pow(x, 5, p) == 1)
    pts = [(x, y) for x in range(p) for y in range(p) if (y * y - x ** 5 - 1) % p == 0]
    return sorted((x, y if y <= p // 2 else y - p) for x, y in pts if (xi * x) % p == x)


# ---------------------------------------------------------------------------
# The checks.

CHECKS = []


def show(v):
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, (list, tuple)):
        return "(" + ", ".join(show(x) for x in v) + ")"
    return str(v)


def check(example, place, quantity, paper_text, paper, ours, method, scope="full", note=""):
    CHECKS.append({
        "example": example, "place": place, "quantity": quantity, "paper": paper_text, "ours": show(ours),
        "agrees": paper == ours, "method": method, "scope": scope, "note": note,
    })


def run(max_m, cubic_primes, quintic_primes):
    z = Cyc.zeta(3)
    w = 1 - z  # varpi = 1 - rho in End(E) = Z[zeta]
    ms = list(range(1, max_m + 1))

    # -- The terminal 4-fold X = E^4/<rho> (Theorem 1, Sections 3 and 4).
    X = "X = E^4/<ρ> (Theorem 1)"
    facts = [fermat_check(p) for p in cubic_primes]
    check(X, "Section 4.1", "O = [0:-1:1] is on E and ρ fixes it", "yes", True, all(f["O_on_E"] and f["rho_fixes_O"] for f in facts), f"direct substitution, over F_p for p in {cubic_primes}")
    check(X, "Section 4.1", "the number of fixed points of ρ on E", "3", 3, facts[0]["fixed"] if all(f["fixed"] == facts[0]["fixed"] for f in facts) else None, f"count of the points of E(F_p) fixed by ρ, p in {cubic_primes}; all fixed points have u = 0, so they are defined over F_p", scope="part", note="over F_p with p = 1 mod 3 only; over C the 3 points [0:-ζ^k:1] follow by the same argument")
    check(X, "Section 4.1", "ρ is a group automorphism of E, and E^ρ is a subgroup of order 3 (F_3)", "yes", True, all(f["rho_is_group_automorphism"] and f["fixed_is_subgroup_of_order_3"] and f["rho_order_3"] for f in facts), f"the chord and tangent law with origin O, over all pairs of points of E(F_p), p in {cubic_primes}", scope="part", note="over F_p only")
    check(X, "Section 4.1", "u/w is a local parameter at O (the line u = 0 meets E in 3 distinct points)", "ρ acts by ζ on T_O E", True, all(f["u0_points"] == 3 for f in facts), "the zeros of u on E over F_p; ρ^*(u/w) = ζ u/w", scope="part", note="over F_p only")
    F3_4 = fvectors(3, 4)
    check(X, "Section 4.1", "|F| = |F_3^4|", "81", 81, len(F3_4), "count")
    alpha = [(t * t + 2) % 3 for t in range(3)]
    derived = [2, 0, 0]  # at O the frame has the character zeta^-1 = zeta^2; at the two other points the section does not vanish
    check(X, "Section 4.1", "the exponents of α_P(t) at t = 0, 1, 2", "ζ^(t^2+2): 2, 0, 0", derived, alpha, "t^2 + 2 mod 3, against ζ^-1 = ζ^2 at O and 1 elsewhere")
    prod_ok = all(sum((x * x + 2) for x in t) % 3 == (sum(x * x for x in t) + 2) % 3 for t in F3_4)
    twist_ok = all((sum(x * x for x in t) + 2 + 1) % 3 == sum(x * x for x in t) % 3 for t in F3_4)
    check(X, "Section 4.1", "the product character is ζ^(q(t)+2), and ζ^q(t) after the twist by ζ", "yes, for all t in F", True, prod_ok and twist_ok, "all 81 vectors t")
    W = sorted({(a, b, (a + b) % 3, (a - b) % 3) for a in range(3) for b in range(3)})
    q = lambda t: sum(x * x for x in t) % 3  # noqa: E731
    check(X, "Section 4.1", "|W| and q on W", "9 vectors, q = 0", (9, True), (len(W), all(q(t) == 0 for t in W)), "all 9 vectors")
    zeros = [[i for i, x in enumerate(t) if x == 0] for t in W if any(t)]
    check(X, "Section 4.1", "each nonzero vector of W has exactly 1 zero coordinate, and all 4 positions occur", "yes", True, all(len(s) == 1 for s in zeros) and {s[0] for s in zeros} == {0, 1, 2, 3}, "all 8 nonzero vectors")
    iso = max_isotropic(4)
    check(X, "Section 4.2, after (4.5)", "W is a largest subspace of F_3^4 on which q vanishes", "W is as large as possible", 2, iso, "the largest dimension of such a subspace, by a search over all of them, against dim W = 2")
    M = cmatrix(3, [[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, w, 0], [1, -1, 0, w]])
    check(X, "(4.1), (4.2)", "the image of F_3^4 under the matrix (4.1) mod ϖ", "W", W, image_mod(M, 3, 4), "the matrix mod ϖ (ζ = 1 in F_3) on all 81 vectors")
    U = cmatrix(3, [[1, 0, 0, 0], [0, 1, 0, 0], [-1, -1, 1, 0], [-1, 1, 0, 1]])
    D = cmatrix(3, [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, w, 0], [0, 0, 0, w]])
    check(X, "Section 4.1", "the row operations R3 - R1 - R2 and R4 - R1 + R2 turn (4.1) into diag(1, 1, ϖ, ϖ)", "yes", True, cmat_mul(U, M) == D and cdet(U) == 1, "the product of the matrices over Z[ζ], and det of the row operations = 1")
    degphi = cdet(M).norm()
    check(X, "Section 4.1", "deg φ", "9", 9, degphi, "the norm N(det M) from Q(ζ) to Q, with det M = ϖ^2 and N(ϖ) = 3")
    check(X, "(4.3)", "h^0(A, L^m) for m = 1..%d" % max_m, "9m^4", [9 * m ** 4 for m in ms], [degphi * 1 * m ** 4 for m in ms], "(3.2) and (3.3): deg φ times h^0(Θ) = 1 times m^4", scope="part", note="(3.2) and (3.3) are named hypotheses")
    check(X, "Proof of Proposition 4.2", "(1 - ζ)^2", "-3ζ", -3 * z, w ** 2, "Z[ζ]")
    tr1 = 81 / (1 - z) ** 4
    tr2 = 81 / (1 - z ** 2) ** 4
    check(X, "Proof of Proposition 4.2", "Tr(ρ | H^0(A, L^m)) = 81/(1 - ζ)^4", "9ζ", 9 * z, tr1, "Q(ζ), with λ = 1 at the 81 fixed points and dρ = ζ I_4")
    check(X, "Proof of Proposition 4.2", "Tr(ρ^2 | H^0(A, L^m))", "9ζ^2", 9 * z ** 2, tr2, "Q(ζ)")
    h0X = [((9 * m ** 4 + tr1 + tr2) / 3).rational() for m in ms]
    check(X, "Proposition 4.2", "h^0(X, mD) for m = 1..%d" % max_m, "3(m^4 - 1)", [3 * (m ** 4 - 1) for m in ms], h0X, "the average of the traces over the group, in Q(ζ)", scope="part", note="the Lefschetz formula (3.4) is a named hypothesis")
    check(X, "Proposition 4.2", "h^0(X, D)", "0", 0, h0X[0], "m = 1 in the row above")
    L4 = math.factorial(4) * degphi
    check(X, "Proof of Proposition 4.2", "L^4 = 4! h^0(A, L)", "216", 216, L4, "4! times 9")
    check(X, "Theorem 1, Proposition 4.2", "D^4 = L^4/deg π", "72", 72, Fraction(L4, 3), "216/3")
    check(X, "Theorem 1, Proposition 4.2", "D^4 from the leading coefficient 3 of 3(m^4 - 1)", "72", 72, 3 * math.factorial(4), "D^4 m^4/4! = 3 m^4")
    a = ages([1, 1, 1, 1], 3)
    check(X, "Proof of Proposition 4.1", "the ages of ρ and ρ^2 on 1/3(1,1,1,1)", "4/3, 8/3", [Fraction(4, 3), Fraction(8, 3)], a, "Σ {j a_i / r}")
    check(X, "Proof of Proposition 4.1", "1/3(1,1,1,1) has no pseudo-reflection and is terminal (3.5)", "yes", True, not pseudo_reflections([1, 1, 1, 1], 3) and min(a) > 1, "the residues j a_i mod 3, and each age more than 1")
    check(X, "Section 4, before 4.1", "the smallest n for which 1/3(1,...,1) of dimension n is terminal (n = 3 is only canonical)", "4", 4, next(n for n in range(2, 10) if min(ages([1] * n, 3)) > 1), "the ages n/3 and 2n/3", note=f"for n = 3 the ages are {show(ages([1] * 3, 3))}")
    check(X, "Proposition 4.1", "the number of singular points", "3^4 = 81", 81, len(F3_4), "|A^ρ| = |F_3|^4; each fixed point is its own orbit", scope="part", note="that F is the whole fixed locus of ρ and ρ^2 is the paper's argument")
    check(X, "Proof of Proposition 4.1", "the index (3.6) of 1/3(1,1,1,1)", "3", 3, 3 // math.gcd(3, 4), "r/gcd(r, a_1 + ... + a_n)")
    gens = hilbert_basis([1, 1, 1, 1], 3)
    check(X, "Proof of Proposition 4.1", "the embedding dimension of the invariant ring (the minimal monomial generators)", "C(6,3) = 20, all of degree 3", (20, {3}), (len(gens), {sum(g) for g in gens}), "the minimal elements of the monoid {a in N^4 : 3 | Σ a}, to degree 3 (Noether bound)")
    check(X, "Proof of Proposition 4.1", "ρ^*η = ζ^4 η, and the local determinant character", "ζ, of order 3", (z, 3), (z ** 4, next(k for k in range(1, 4) if z ** (4 * k) == 1)), "Z[ζ]")
    hX = ext_invariants([2, 2, 2, 2], 3)  # rho acts on H^1(A, O) by zeta^-1 = zeta^2
    check(X, "Proof of Proposition 4.2", "h^i(X, O_X) for i = 0..4", "1, 0, 0, 4, 0", [1, 0, 0, 4, 0], hX, "the invariants of ζ^(-i) on Λ^i H^1(A, O_A), C(4, i) dimensions")
    chiX = sum((-1) ** i * x for i, x in enumerate(hX))
    check(X, "Proof of Proposition 4.2", "χ(O_X)", "-3", -3, chiX, "the alternating sum of the row above")
    chi0 = ((9 * 0 + tr1 + tr2) / 3).rational()
    check(X, "Proof of Proposition 4.2", "the value of 3(m^4 - 1) at m = 0 is χ(O_X)", "-3", -3, chi0, "(0 + 9ζ + 9ζ^2)/3 from the traces, against the alternating sum of h^i(X, O_X) in the row above", note="two methods: the fixed points and the action on Λ^i H^1")
    check(X, "Proof of Proposition 4.2", "the Lefschetz number of ρ on O_A, by the 81 fixed points and by Λ^i H^1", "the same value", True, ext_trace([2, 2, 2, 2], 1, 3) == 81 / (1 - z) ** 4, "(1 - ζ^2)^4 against 81/(1 - ζ)^4; both are 9ζ", note="a consistency check of (3.4) with the fixed point count; not in the paper")
    check(X, "Section 4.2, (4.5)", "|Tr(ρ | H^0(A, L))|^2 = (dim H^0(A, L))^2, so ρ = ζ id", "9ζ is the largest possible trace", 81, (tr1 * tr1.conj()).rational(), "|9ζ|^2 = 81 = 9^2")
    gen_ok = all(((k + 9 * z + 9 * z ** 2) / 3) == Fraction(k - 9, 3) for k in [9, 27, 81, 243])
    check(X, "Section 4.2, after (4.5)", "the invariant sections of φ^*Θ for deg φ = d", "(d - 9)/3", True, gen_ok, "(d + 9ζ + 9ζ^2)/3 for d = 9, 27, 81, 243")
    check(X, "Section 4.2, after (4.5)", "the trace of -1 on an abelian g-fold with trivial fiber characters", "2^(2g) 2^(-g) = 2^g", [2 ** g for g in range(1, 7)], [Fraction(2 ** (2 * g), 2 ** g) for g in range(1, 7)], "2^(2g)/det(1 - (-1)) = 2^(2g)/2^g, g = 1..6")

    # -- The smooth 4-fold Y (Theorem 2, Section 5.1).
    Y = "Y = Bl_F(A)/<ρ> (Theorem 2)"
    Mdual = [[M[j][i].conj() for j in range(4)] for i in range(4)]
    dual_red = [[x.mod_one_minus_zeta() for x in row] for row in Mdual]
    paper_dual = [[1, 0, 1, 1], [0, 1, 1, -1 % 3], [0, 0, 0, 0], [0, 0, 0, 0]]
    check(Y, "Proof of Lemma 5.1", "the dual isogeny on F: (x1 + x3 + x4, x2 + x3 - x4, 0, 0)", "this map", paper_dual, dual_red, "the conjugate transpose of (4.1) (ρ† = ρ^-1), mod ϖ", scope="part", note="the rule that the dual is the Rosati transpose is the paper's; ϖ† = -ρ^-1 ϖ holds in Z[ζ]: %s" % show((1 - z ** 2) == -(z ** 2) * w))
    ker = sorted(t for t in F3_4 if all(sum(dual_red[i][j] * t[j] for j in range(4)) % 3 == 0 for i in range(4)))
    check(Y, "Proof of Lemma 5.1", "the kernel of the dual isogeny on F", "W", W, ker, "all 81 vectors")
    cover_set, max3, max4 = line_cover_facts()
    check(Y, "Proof of Lemma 5.1", "the y for which the 4 lines a = y1, b = y2, a + b = y3, a - b = y4 cover F_3^2 (a coordinate outside E[ϖ] gives no line)", "exactly W", W, cover_set, "all 4^4 choices of y_i in F_3 or outside")
    check(Y, "Proof of Lemma 5.1", "the most points that 3 lines of different directions cover", "at most 7", True, max3 <= 7, f"all choices; the maximum is {max3}")
    check(Y, "Proof of Lemma 5.1", "the most points that 4 lines of the 4 directions cover when they are not concurrent", "at most 7", True, max4 <= 7, f"all choices; the maximum is {max4}")
    red_ok = all(any(any(v) and [k for k, x in enumerate(v) if x == 0] == [i] for v in [tuple((a - b) % 3 for a, b in zip(u, y)) for u in W]) for y in W for i in range(4))
    check(Y, "Proof of Lemma 5.1", "for each y in W and each i, some v in W has v - y nonzero with its only zero at i", "yes", True, red_ok, "all 9 times 4 cases", scope="part", note="only the combinatorial step of the proof that the base scheme is reduced")
    check(Y, "Proof of Lemma 5.1", "the length of φ^-1(W)", "9·9 = 81", 81, degphi * len(W), "deg φ times |W|")
    check(Y, "(5.1)", "π̃^*K_Y = b^*K_A + (coefficient) E_A, with K_Ã = b^*K_A + 3E_A and the ramification 2E_A", "1", 1, (4 - 1) - (3 - 1), "(n - 1) - (r - 1) for n = 4 and r = 3")
    gy = hilbert_basis([1, 0, 0, 0], 3)
    check(Y, "Section 5.1", "the invariant ring of k[[x1, w2, w3, w4]] for the weights (1, 0, 0, 0) is k[[x1^3, w2, w3, w4]]", "4 generators, so Y is smooth", 4, len(gy), f"the minimal monomial generators: {show(sorted(gy))}")
    E4 = (-1) ** (4 - 1)
    check(Y, "Section 5.1", "E_p^4 for the blowup of a point of a 4-fold", "-1", -1, E4, "(-1)^(n-1)")
    H4 = Fraction(L4 + 81 * E4, 3)
    check(Y, "Section 5.1", "H^4 = (b^*L - E_A)^4/3", "(216 - 81)/3 = 45", 45, H4, "L^4 + 81 (-E_p)^4, the mixed terms 0, divided by 3")
    check(Y, "Section 5.1", "D_Y^4", "72", 72, Fraction(L4, 3), "μ is birational, so D_Y^4 = D^4")
    check(Y, "Section 5.1, Theorem 2", "h^0(Y, mD_Y) for m = 1..%d" % max_m, "3(m^4 - 1)", [3 * (m ** 4 - 1) for m in ms], h0X, "the same invariants as for X", scope="part", note="Rb_*O = O and the descent lemma are named hypotheses")
    C = lambda t: (t, 0, t, t)  # noqa: E731
    check(Y, "Section 5.1", "the Θ-degree of C = {(t, 0, t, t)}", "3", 3, sum(1 for i in range(4) if C(1)[i] != C(0)[i]), "Θ = Σ pr_i^* O(O); the degree is the number of coordinates that are not constant")
    CW = [t for t in range(3) if C(t) in W]
    check(Y, "Section 5.1", "|C ∩ W|", "3", 3, len(CW), "the points (t, 0, t, t) with t in E[ϖ] that are in W; points with t outside E[ϖ] are not in F")
    check(Y, "Section 5.1", "(b_0^*Θ - E_W)·C'", "3 - 3 = 0", 0, 3 - len(CW), "the Θ-degree minus the transverse points")

    # -- Products (Remark 5.2).
    P = "products (Remark 5.2)"
    ok = all(0 * 1 * 1 == 0 and 4 + (nu - 4) == nu for n in range(4, 9) for nu in range(4, n + 1))
    check(P, "Remark 5.2", "h^0(M, D_M) and ν(D_M) for M = Y × P^(ν-4) × P^(n-ν)", "0 and ν", True, ok, "Künneth: 0·h^0(O(1))·h^0(O); ν = 4 + (ν - 4), for 4 <= ν <= n <= 8", scope="part", note="only the arithmetic; Künneth is a named hypothesis")
    prod_ok = all(h * math.comb(m * (r + 1) + r, r) == 0 for r in range(1, 6) for m, h in [(1, h0X[0])]) and all(2 * (r + 1) > 0 for r in range(1, 6))
    check(P, "Remark 5.2", "X × P^r with p_X^*D + (r + 1)p_2^*O(1): h^0 = 0, and D_M - K_M = (D - K_X) + 2(r + 1)H", "0, and ample", True, prod_ok, "h^0(X, D)·C(2r + 1, r) = 0; K = K_X - (r + 1)H; r = 1..5", scope="part", note="only the arithmetic")

    # -- Canonical rings (Remark 5.3).
    R = "canonical rings (Remark 5.3)"
    check(R, "Remark 5.3", "K_W = ϱ^*(K_Y + det E) - 2T = D_W - 2T, K_V = δ^*(K_W + 2T) = δ^*D_W, and deg(mD_W - 2T) on a fiber", "-2", -2, 0 * 1 - 2, "the relative Euler sequence for rank 2 and det E = O(H), K_Y + H = D_Y; the branch divisor 4T = 2(2T)", scope="part", note="only the arithmetic of the classes; the double covers are not checked")

    # -- The Gorenstein 6-fold X_6 (Section 5.2.1).
    S = "X_6 = E^6/<ρ> (Section 5.2.1)"
    a6 = ages([1] * 6, 3)
    check(S, "Section 5.2.1", "the ages of 1/3(1,1,1,1,1,1)", "2 and 4", [2, 4], a6, "Σ {j a_i / r}")
    check(S, "Section 5.2.1", "the determinant character and the index", "trivial, so K_X6 ~ 0", (Cyc.of(3, 1), 1), (z ** 6, 3 // math.gcd(3, 6)), "ζ^6 and r/gcd(r, 6)")
    sq_ok = all((2 * (t * t + 2)) % 3 == (1 - t * t) % 3 for t in range(3))
    check(S, "Section 5.2.1", "α_P^2 = ζ^(1 - t^2)", "yes", True, sq_ok, "2(t^2 + 2) mod 3 for t in F_3")
    F3_6 = fvectors(3, 6)
    q6 = lambda t: (sum(x * x for x in t[:5]) - t[5] * t[5]) % 3  # noqa: E731
    ch6 = all((sum(x * x + 2 for x in t[:5]) + (1 - t[5] * t[5]) + 1) % 3 == q6(t) for t in F3_6)
    check(S, "Section 5.2.1", "the fiber character of Θ_6 after the twist is ζ^q6(t)", "yes", True, ch6, "all 729 vectors t")
    W6 = sorted({(a, b, (a + b) % 3, (a - b) % 3, c, c) for a in range(3) for b in range(3) for c in range(3)})
    check(S, "Section 5.2.1", "|W_6| and q_6 on W_6", "dimension 3, q_6 = 0", (27, True), (len(W6), all(q6(t) == 0 for t in W6)), "all 27 vectors")
    M6 = cmatrix(3, [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [1, 1, w, 0, 0, 0], [1, -1, 0, w, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 1, w]])
    check(S, "Section 5.2.1", "the image of F_3^6 under φ_6 mod ϖ", "W_6", W6, image_mod(M6, 3, 6), "all 729 vectors")
    deg6 = cdet(M6).norm()
    check(S, "Section 5.2.1", "deg φ_6", "27", 27, deg6, "N(det) with det = ϖ^3")
    check(S, "Section 5.2.1", "h^0(E^6, φ_6^*Θ_6^m)", "54m^6", [54 * m ** 6 for m in ms], [deg6 * 2 * m ** 6 for m in ms], "deg φ_6 times h^0(Θ_6) = 1·1·1·1·1·2 = 2, times m^6", scope="part", note="(3.2) and (3.3) are named hypotheses")
    t61 = 3 ** 6 / (1 - z) ** 6
    t62 = 3 ** 6 / (1 - z ** 2) ** 6
    check(S, "Section 5.2.1", "Tr ρ and Tr ρ^2 = 3^6/(1 - ζ)^6", "-27 and -27", (-27, -27), (t61, t62), "Q(ζ)")
    h06 = [((54 * m ** 6 + t61 + t62) / 3).rational() for m in ms]
    check(S, "Section 5.2.1", "h^0(X_6, mD_6) for m = 1..%d" % max_m, "18(m^6 - 1)", [18 * (m ** 6 - 1) for m in ms], h06, "the average of the traces", scope="part", note="(3.4) is a named hypothesis")
    h6 = ext_invariants([2] * 6, 3)
    check(S, "Section 5.2.1", "h^i(X_6, O) for i = 0..6", "1, 0, 0, 20, 0, 0, 1", [1, 0, 0, 20, 0, 0, 1], h6, "the invariants on Λ^i H^1(E^6, O)")
    check(S, "Section 5.2.1", "χ(O_X6)", "-18", -18, sum((-1) ** i * x for i, x in enumerate(h6)), "the alternating sum")
    check(S, "Section 5.2.1", "the Lefschetz number of ρ on O, by the 729 fixed points and by Λ^i H^1", "the same value", True, ext_trace([2] * 6, 1, 3) == t61, "both are -27", note="a consistency check; not in the paper")

    # -- The fibrations Z over Y (Section 5.3).
    Zn = "Z ⊂ P_Y(O(H) ⊕ O^N) (Section 5.3)"
    check(Zn, "Section 5.3", "U^(N+4) = H^4", "45", 45, grothendieck_top(H4), "U^(N+1) = H U^N from the Grothendieck relation with c(E) = 1 + H, so U^(N+4) = H^4 U^N and U^N has degree 1 on a fiber")
    z_ok = all(45 * math.prod(ds) > 0 and N + 4 - len(ds) >= 5 for N in range(2, 9) for c in range(1, N) for ds in itertools.combinations_with_replacement(range(1, N + 1), c) if sum(ds) <= N)
    check(Zn, "Section 5.3", "U_Z^(dim Z) = 45 Π d_α > 0 and dim Z = N + 4 - c >= 5, for all 1 <= c <= N - 1 and Σ d_α <= N", "yes", True, z_ok, "all choices with N <= 8")
    ex_ok = all((n - 3) + 1 - (n - 3) == 1 and (n - 3) + 4 - 1 == n and 1 <= n - 4 for n in range(5, 12))
    check(Zn, "Section 5.3", "N = n - 3, c = 1, d_1 = n - 3: ι = 1 and dim Z = n, for n >= 5", "yes", True, ex_ok, "n = 5..11")

    # -- The order-five quotient X_5 (Section 5.4).
    Fv = "X_5 = J(C)^2/<g> (Section 5.4)"
    xi = Cyc.zeta(5)
    d1g = Cyc.of(5, 1)
    for j in range(1, 5):
        d1g = d1g * (1 - xi ** j)
    check(Fv, "Section 5.4", "deg(1 - g) = Π_(j=1..4)(1 - ξ^j)", "5", 5, d1g, "Q(ξ)")
    fx = [genus2_fixed(p) for p in quintic_primes]
    check(Fv, "Section 5.4", "the affine fixed points of σ on y^2 = x^5 + 1", "(0, 1) and (0, -1)", [(0, -1), (0, 1)], fx[0] if all(f == fx[0] for f in fx) else None, f"over F_p for p in {quintic_primes}", scope="part", note="over F_p only; the point at infinity is not checked")
    chars = [(-1) % 5, (-2) % 5, 0]  # nu_0 = xi, nu_(+-e) = xi^2, and 1 at +-2e; the character is nu^-1
    check(Fv, "Section 5.4", "the exponents of the fiber characters at 0, ±e, ±2e", "ξ^-1, ξ^-2, 1", [4, 3, 0], chars, "ν_x^-1 with ν_0 = ξ and ν_±e = ξ^2")
    tw = [(c + 1) % 5 for c in chars]
    check(Fv, "Section 5.4", "the exponents after the twist by ξ, and β(te) = ξ^(-t^2)", "1, ξ^-1, ξ", ([0, 4, 1], True), (tw, tw == [(-t * t) % 5 for t in (0, 1, 2)] and all((-t * t) % 5 == (-(5 - t) * (5 - t)) % 5 for t in (1, 2))), "-t^2 mod 5 for t = 0, ±1, ±2")
    W5 = sorted({(c, 2 * c % 5) for c in range(5)})
    check(Fv, "Section 5.4", "2^2 = -1 in F_5, and s^2 + t^2 = 0 on W_5 = {(c, 2c)}", "yes", True, (4 % 5 == (-1) % 5) and all((s * s + t * t) % 5 == 0 for s, t in W5), "all 5 vectors")
    M5 = cmatrix(5, [[1, 0], [2, 1 - xi]])
    check(Fv, "Section 5.4", "the image of F_5^2 under φ_5 mod (1 - g)", "W_5", W5, image_mod(M5, 5, 2), "all 25 vectors")
    check(Fv, "Section 5.4", "deg φ_5", "5", 5, cdet(M5).norm(), "N(det) with det = 1 - ξ")
    a5 = ages([1, 2, 1, 2], 5)
    check(Fv, "Section 5.4", "the sums (3.5) for 1/5(1,2,1,2), j = 1..4", "6/5, 12/5, 8/5, 14/5", [Fraction(6, 5), Fraction(12, 5), Fraction(8, 5), Fraction(14, 5)], a5, "Σ {j a_i / r}")
    check(Fv, "Section 5.4", "no g^j is a pseudo-reflection, and 1/5(1,2,1,2) is terminal", "yes", True, not pseudo_reflections([1, 2, 1, 2], 5) and min(a5) > 1, "the residues mod 5")
    check(Fv, "Section 5.4", "the number of singular points |F × F|", "25", 25, 5 * 5, "|F| = deg(1 - g) = 5")
    check(Fv, "Section 5.4", "the determinant character and the index (3.6)", "ξ, so the index is 5", (xi, 5), (xi ** 6, 5 // math.gcd(5, 6)), "ξ^(1+2+1+2) and r/gcd(r, 6)")
    check(Fv, "Section 5.4", "g^*η", "ξ^6 η = ξ η", xi, xi ** 6, "the product of the eigenvalues ξ, ξ^2, ξ, ξ^2")
    dets = [(1 - xi ** j) ** 2 * (1 - xi ** (2 * j)) ** 2 for j in range(1, 5)]
    check(Fv, "Section 5.4", "det(1 - dg^j) for j = 1..4", "5ξ^(3j)", [5 * xi ** (3 * j) for j in range(1, 5)], dets, "Q(ξ)")
    trs = [25 / dj for dj in dets]
    check(Fv, "Section 5.4", "Tr(g^j | H^0(A_5, L_5^m)) for j = 1..4", "5ξ^(2j)", [5 * xi ** (2 * j) for j in range(1, 5)], trs, "25/det(1 - dg^j)")
    check(Fv, "Section 5.4", "h^0(A_5, L_5^m)", "5m^4", [5 * m ** 4 for m in ms], [5 * 1 * m ** 4 for m in ms], "deg φ_5 times h^0(Θ ⊠ Θ) = 1", scope="part", note="(3.2) and (3.3) are named hypotheses")
    h05 = [((5 * m ** 4 + sum(trs, Cyc.of(5, 0))) / 5).rational() for m in ms]
    check(Fv, "Section 5.4", "h^0(X_5, mD_5) for m = 1..%d" % max_m, "m^4 - 1", [m ** 4 - 1 for m in ms], h05, "the average of the traces", scope="part", note="(3.4) is a named hypothesis")
    check(Fv, "Section 5.4", "D_5^4 = L_5^4/5", "4!·5/5 = 24", 24, Fraction(math.factorial(4) * 5, 5), "4! h^0(A_5, L_5)/5")
    h5 = ext_invariants([4, 3, 4, 3], 5)
    check(Fv, "Section 5.4", "h^i(X_5, O) for i = 0..4", "1, 0, 0, 2, 0", [1, 0, 0, 2, 0], h5, "the invariants of ξ^-1, ξ^-2, ξ^-1, ξ^-2 on Λ^i")
    check(Fv, "Section 5.4", "χ(O_X5)", "-1", -1, sum((-1) ** i * x for i, x in enumerate(h5)), "the alternating sum")
    check(Fv, "Section 5.4", "the Lefschetz numbers of g^j on O, by the 25 fixed points and by Λ^i H^1", "the same values", True, all(ext_trace([4, 3, 4, 3], j, 5) == 25 / dets[j - 1] for j in range(1, 5)), "j = 1..4", note="a consistency check; not in the paper")

    cert = {
        "claim": "arXiv:2610.09270v2, Theorem 1",
        "node": "MMRG60YPYS",
        "statement": "MinimalModel.NotEffectiveNonVanishing4",
        "hypotheses": [
            "the holomorphic Lefschetz formula (3.4) for an automorphism of finite order of an abelian 4-fold with isolated fixed points",
            "Riemann-Roch and the vanishing (3.2), and the isogeny formula (3.3), on an abelian 4-fold",
            "Lemma 3.1, the descent of a linearized line bundle (Kempf)",
            "the Reid-Tai criterion (3.5) and the index formula (3.6)",
            "the geometry of Section 4.1: E^ρ = E[ϖ] has 3 points, A^ρ = F_3^4, dρ = ζ I_4 at each fixed point, and the fiber characters of Θ",
        ],
        "ring": "Z[ζ] is Z[x]/(x^2 + x + 1); an element a + bζ is the pair [a, b]",
        "finite_data": {
            "F": "F_3^4, 81 vectors",
            "q": "t1^2 + t2^2 + t3^2 + t4^2 mod 3",
            "W": [list(t) for t in W],
            "zero_coordinate_of_each_nonzero_vector_of_W": {"".join(map(str, t)): [i for i, x in enumerate(t) if x == 0][0] + 1 for t in W if any(t)},
            "M": [[x.coords() for x in row] for row in M],
            "M_mod_varpi": [[x.mod_one_minus_zeta() for x in row] for row in M],
            "row_operations": [[x.coords() for x in row] for row in U],
            "row_operations_times_M": [[x.coords() for x in row] for row in cmat_mul(U, M)],
            "det_M": cdet(M).coords(),
            "norm_det_M": str(degphi),
        },
        "identities": [
            {"lhs": "(1 - ζ)^2", "rhs": "-3ζ", "value": (w ** 2).coords()},
            {"lhs": "(1 - ζ)^4", "rhs": "9ζ^2", "value": (w ** 4).coords()},
            {"lhs": "81 (1 - ζ)^-4", "rhs": "9ζ", "value": tr1.coords()},
            {"lhs": "81 (1 - ζ^2)^-4", "rhs": "9ζ^2", "value": tr2.coords()},
            {"lhs": "9ζ + 9ζ^2", "rhs": "-9", "value": (tr1 + tr2).coords()},
        ],
        "hilbert_function": {"m": ms, "h0_A_Lm": [9 * m ** 4 for m in ms], "h0_X_mD": [int(x) for x in h0X], "formula": "3(m^4 - 1)"},
        "intersection_numbers": {"L^4": int(L4), "deg_pi": 3, "D^4": 72},
        "singularity": {"type": "1/3(1,1,1,1)", "points": 81, "ages": [str(x) for x in a], "pseudo_reflections": [], "terminal": True, "index": 3},
        "lean": "decide for the data over F_3 (W, q, the image of M mod ϖ, the zero coordinates, the ages); ring_nf or decide in Z[x]/(x^2 + x + 1) for the identities and the row operations; norm_num for the Hilbert function and D^4. The hypotheses are named Props (spec 13.5). The statement of AJ3 combines them.",
    }
    return cert


def span(B):
    out = set()
    for cs in itertools.product(range(3), repeat=len(B)):
        out.add(tuple(sum(c * b[i] for c, b in zip(cs, B)) % 3 for i in range(len(B[0]))))
    return out


def max_isotropic(n):
    """The largest dimension of a subspace of F_3^n on which t1^2 + ... + tn^2 vanishes, by growing isotropic subspaces."""
    q = lambda t: sum(x * x for x in t) % 3  # noqa: E731
    vecs = [t for t in fvectors(3, n) if any(t) and q(t) == 0]
    best = 0
    frontier = [()]
    while frontier:
        nxt = []
        seen = set()
        for B in frontier:
            S = span(B) if B else {tuple([0] * n)}
            for v in vecs:
                if v in S:
                    continue
                C = B + (v,)
                SC = span(C)
                if all(q(x) == 0 for x in SC):
                    key = frozenset(SC)
                    if key not in seen:
                        seen.add(key)
                        nxt.append(C)
        if nxt:
            best = len(nxt[0])
        frontier = nxt
    return best


def line_cover_facts():
    pts = [(a, b) for a in range(3) for b in range(3)]
    forms = [lambda a, b: a, lambda a, b: b, lambda a, b: (a + b) % 3, lambda a, b: (a - b) % 3]
    cover = []
    max3 = 0
    max4 = 0
    for y in itertools.product([None, 0, 1, 2], repeat=4):
        covered = {(a, b) for a, b in pts if any(y[i] is not None and forms[i](a, b) == y[i] for i in range(4))}
        defined = [i for i in range(4) if y[i] is not None]
        if len(covered) == 9:
            cover.append(y)
        if len(defined) == 3:
            max3 = max(max3, len(covered))
        if len(defined) == 4:
            concurrent = any(all(forms[i](a, b) == y[i] for i in range(4)) for a, b in pts)
            if not concurrent:
                max4 = max(max4, len(covered))
    return sorted(cover), max3, max4


def grothendieck_top(h4):
    """U^(N+4) for E = O(H) + O^N: the relation U^(N+1) = c1 U^N gives U^(N+k) = H^k U^N, and U^N is 1 on a fiber."""
    # The Segre classes of E with c(E) = 1 + H are H^k. Only k = 4 has a degree on the 4-fold Y.
    seg = [1, 1, 1, 1, 1]  # the coefficient of H^k in s(E)
    return seg[4] * h4


# ---------------------------------------------------------------------------
# The run directory.


def summary(rec, checks, cert):
    lines = [f"# {rec['id']}", "", rec["question"], "", f"Result: {rec['result']}.", ""]
    lines += ["## What the run does", ""]
    lines.append("The run checks the finite numbers of Ajit, arXiv:2610.09270 v2, again with the project's own code. The code is `lab/code/e3_ajit.py`. It uses exact arithmetic only: integers, fractions, and the rings Z[ζ] with ζ^2 + ζ + 1 = 0 and Z[ξ] with ξ^4 + ξ^3 + ξ^2 + ξ + 1 = 0. The paper values are copied by hand into the code, with their place in the paper. The code does not read the paper.")
    lines.append("")
    lines.append("For each example of the paper, the run computes the intersection numbers, the h^0 values, the fixed points and the singularities that the paper states. The h^0 values come from the formula of the paper: the average over the group of the traces of the holomorphic Lefschetz formula (3.4), with h^0 on the abelian variety from (3.2) and (3.3). The run computes each trace in the cyclotomic field and checks that the average is the stated polynomial for m = 1 to %d. It checks the constant term again by the Euler characteristic of the structure sheaf, from the action on the exterior powers of H^1. This second count does not use the fixed points, so it tests the fixed point count and the local weights. A monomial count does not apply here: the examples are quotients of abelian varieties, not weighted hypersurfaces." % rec["inputs"]["max_m"])
    lines.append("")
    lines.append("The data over F_3 and F_5 (the plane W, the quadratic forms, the isogenies modulo ϖ, the line covers of Lemma 5.1) are checked on all vectors. The ages and the terminal condition come from the Reid-Tai sums. The facts on the Fermat cubic are checked over the fields F_p with p = 1 mod 3 of the spec, with the chord and tangent law for the group law. The fixed points on the genus 2 curve are checked over the fields F_p with p = 1 mod 5 of the spec.")
    lines.append("")
    lines.append("A row has the scope part when the run checks only the arithmetic of the step and the rest uses a result that the run takes as given. The note of the row says which part.")
    lines.append("")
    lines += ["## The checks", ""]
    lines.append(f"{len(checks)} checks: {sum(1 for c in checks if c['agrees'])} agree, {sum(1 for c in checks if not c['agrees'])} disagree. {sum(1 for c in checks if c['scope'] == 'part')} rows check a part only.")
    lines.append("")
    lines.append("| example | place | quantity | paper | the run | agrees | scope |")
    lines.append("|---|---|---|---|---|---|---|")
    for c in checks:
        cell = lambda s: str(s).replace("|", "\\|")  # noqa: E731
        lines.append(f"| {cell(c['example'])} | {cell(c['place'])} | {cell(c['quantity'])} | {cell(c['paper'])} | {cell(c['ours'])} | {'yes' if c['agrees'] else 'no'} | {c['scope']} |")
    lines.append("")
    lines.append("checks.json has each row with its method and its note.")
    lines.append("")
    bad = [c for c in checks if not c["agrees"]]
    if bad:
        lines += ["## The disagreements", ""]
        for c in bad:
            lines.append(f"- {c['example']}, {c['place']}: {c['quantity']}. The paper has {c['paper']}. The run has {c['ours']}. Method: {c['method']}.")
        lines.append("")
    lines += ["## The certificate", ""]
    lines.append("certificate.json is the certificate of spec 13.5 for Theorem 1, the witness of S57 (MMRG60YPYS). It gives the finite data over F_3, the matrix (4.1) and its row operations over Z[ζ], the identities in Z[ζ], the Hilbert function for m = 1 to %d, D^4 and the local type. Lean can check each item with `decide` or `norm_num`. The certificate reduces Theorem 1 to these checks and %d named hypotheses: the Lefschetz formula, Riemann-Roch on an abelian variety, the descent lemma, Reid-Tai, and the geometry of Section 4.1. No Lean file checks it yet." % (rec["inputs"]["max_m"], len(cert["hypotheses"])))
    lines.append("")
    lines += ["## What the run does not check", ""]
    for s in NOT_CHECKED:
        lines.append(f"- {s}")
    lines.append("")
    lines += ["## Notes", "", SPEC_NOTES, ""]
    lines += ["## What the run does not do", ""]
    lines.append("- It is a check of numbers, not a proof. Only a certificate that Lean checks makes a theorem (spec 13.5).")
    lines.append("- An agreement does not check the claim. The claim part stays proposed until a Lean check passes, and the letter to the author (spec 14.4) is a draft.")
    lines.append("- It runs in python3 with the standard library only, not in a container with pinned images, and it uses no network. The record gives the sha256 of the spec, the script and each output, so a rerun can be compared with this run.")
    return "\n".join(lines) + "\n"


NOT_CHECKED = [
    "The holomorphic Lefschetz formula (3.4), Riemann-Roch and the vanishing (3.2) and (3.3) on abelian varieties, the descent lemma (Lemma 3.1) and the Reid-Tai criterion (3.5). The run uses them as given.",
    "The geometry behind the fixed point data: that A^ρ is exactly F = E[ϖ]^4 over every field of characteristic not 3, and that dρ = ζ I_4 at each fixed point. The run checks the curve E only over F_7, F_13 and F_19.",
    "The fiber characters of Θ in Section 4.1 depend on the convention for the linearization. The run checks the arithmetic of the characters from the stated convention, not the convention.",
    "The base change over Z[1/3, ζ] in the proof of Proposition 4.2, and all statements in characteristic p.",
    "In Lemma 5.1: the Rosati form of the dual isogeny, the theta function description of H^0(A, L), and the step from the combinatorics to the base scheme. The run checks the combinatorics only.",
    "In Section 5.1: that H is basepoint-free, that Rb_*O = O, and that the curve C'' exists. The run checks the intersection numbers only.",
    "Remark 5.3 (the double covers V and V'), Section 5.5 (Hyry-Smith), Section 5.6 (the questions) and Section 5.7 (the forthcoming work).",
    "In Section 5.4: that 1 - g has the stated eigenvalues on the Jacobian, the point at infinity of C, the tangent weights at the points of F, and the claim on van Geemen-Schütt.",
]

SPEC_NOTES = ""


def main(argv):
    global SPEC_NOTES
    force = "-force" in argv
    args = [a for a in argv if a != "-force"]
    if len(args) != 1:
        print("usage: python3 -I lab/code/e3_ajit.py [-force] lab/specs/e3-ajit-effective-nonvanishing.yaml", file=sys.stderr)
        return 2
    spec_path = args[0]
    data = open(spec_path, "rb").read()
    text = data.decode("utf-8")
    if not re.search(r"^name: " + NAME + r"$", text, re.M):
        print(f"{spec_path}: the spec is not {NAME}", file=sys.stderr)
        return 2

    def ints(key):
        m = re.search(r"^\s+" + key + r":\s*\[([0-9, ]+)\]", text, re.M)
        return [int(x) for x in m.group(1).split(",")]

    max_m = int(re.search(r"^\s+max_m:\s*(\d+)", text, re.M).group(1))
    inputs = {"max_m": max_m, "cubic_primes": ints("cubic_primes"), "quintic_primes": ints("quintic_primes")}
    for p in inputs["cubic_primes"]:
        assert p % 3 == 1, "a prime of the Fermat cubic must be 1 mod 3"
    for p in inputs["quintic_primes"]:
        assert p % 5 == 1, "a prime of the genus 2 curve must be 1 mod 5"
    question = re.search(r"^question: (.*)$", text, re.M).group(1)
    node = re.search(r"^node: (\S+)", text, re.M).group(1)
    SPEC_NOTES = re.search(r"^notes: (.*)$", text, re.M).group(1)
    spec_hash = hashlib.sha256(data).hexdigest()
    script = os.path.relpath(os.path.abspath(__file__), os.getcwd())
    script_hash = hashlib.sha256(open(__file__, "rb").read()).hexdigest()

    start = datetime.now(timezone.utc).replace(microsecond=0)
    t0 = time.monotonic()
    cert = run(max_m, inputs["cubic_primes"], inputs["quintic_primes"])
    wall = round(time.monotonic() - t0, 3)
    bad = [c for c in CHECKS if not c["agrees"]]
    part = sum(1 for c in CHECKS if c["scope"] == "part")
    examples = len({c["example"] for c in CHECKS})
    if bad:
        result = f"mismatch: {len(bad)} of {len(CHECKS)} numbers of the {examples} examples disagree with the paper"
    else:
        result = f"agrees: the {len(CHECKS)} numbers of the {examples} examples that the run computes agree with the paper; {part} of them check only the arithmetic of a step"

    rid = f"{start.strftime('%Y-%m-%d')}-{NAME}-{spec_hash[:8]}"
    runs = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(spec_path))), "runs")
    out = os.path.join(runs, rid)
    if os.path.exists(out) and not force:
        print(f"the run {out} exists; use -force to replace it", file=sys.stderr)
        return 1
    os.makedirs(out, exist_ok=True)
    rec = {
        "id": rid, "name": NAME, "experiment": "E3", "question": question,
        "spec": "lab/specs/" + os.path.basename(spec_path), "spec_sha256": spec_hash, "node": node,
        "tool": "python3", "tool_version": platform.python_version(), "script": script.replace(os.sep, "/"), "script_sha256": script_hash,
        "container": "none", "network": False, "seed": 0, "host": f"{sys.platform}/{platform.machine()}",
        "started": start.strftime("%Y-%m-%dT%H:%M:%SZ"), "wall_seconds": wall, "result": result,
        "mismatches": len(bad), "gaps": 0, "checks": len(CHECKS), "partial": part, "inputs": inputs, "files": {},
    }
    files = {
        "checks.json": (json.dumps(CHECKS, indent=2, ensure_ascii=False) + "\n").encode(),
        "certificate.json": (json.dumps(cert, indent=2, ensure_ascii=False) + "\n").encode(),
    }
    files["summary.md"] = summary(rec, CHECKS, cert).encode()
    for n, b in files.items():
        with open(os.path.join(out, n), "wb") as f:
            f.write(b)
        rec["files"][n] = hashlib.sha256(b).hexdigest()
    with open(os.path.join(out, "record.json"), "w", encoding="utf-8") as f:
        f.write(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    print(f"{rid}: {result}")
    for c in bad:
        print(f"  disagrees: {c['example']}, {c['place']}: {c['quantity']}: paper {c['paper']}, run {c['ours']}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

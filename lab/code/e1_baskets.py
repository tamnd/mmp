#!/usr/bin/env python3
"""Experiment E1 of spec 13.4: baskets and plurigenera of 3-folds of general type.

Part A checks known results of Chen and Chen, arXiv:1302.0374 v4 (Compositio 151, 2015), with the project's own code: the volume and the index delta of each basket of Tables F-0 to F-2, the search of the baskets with delta >= 13, and the bound vol >= 1/1680 with its two extremal baskets.

Part B checks the basket search of Bie, Du and Yu, arXiv:2611.12786 v1 (Section 3), for vol >= 1/420 on smooth 3-folds: the initial baskets, the packing closure for chi = 2 and chi = 3, the final tests and the published volume filters.

The script uses only the Python standard library and exact arithmetic (integers and fractions). The paper values are copied by hand into this file, with their place in the paper. The script does not read the papers. With -bdy it reads the ancillary file arithmetic_bundle.json of arXiv:2611.12786 as JSON data, checks the sha256 of each file in it, and compares the lists of that bundle with its own lists. It never runs code from the bundle.

Usage, from the root of the content repository:

    python3 -I lab/code/e1_baskets.py [-force] [-bdy arithmetic_bundle.json] lab/specs/e1-baskets.yaml

It writes lab/runs/<date>-<name>-<hash>/ with record.json, checks.json, certificate.json and summary.md. Use -force to replace a run with the same id.
"""

import hashlib
import json
import os
import platform
import re
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from functools import lru_cache
from itertools import product

NAME = "e1-baskets"
MAXM = 36

# ---------------------------------------------------------------------------
# Reid's plurigenus formula.
#
# A basket B is a sorted tuple of ((b, r), n): n points of type 1/r(1, -1, b), with 0 < b <= r/2 and gcd(b, r) = 1.
# For m >= 2 (BDY (2.1) and (2.2), CC10I (2.1)):
#   P_m = m(m-1)(2m-1)/12 * V - (2m-1) chi + sum n * l(b, r, m),  l(b, r, m) = sum_{j=1}^{m-1} jb'(r - jb')/(2r), jb' = jb mod r,
#   V = 2 P_2 + 6 chi - sum n * b(r-b)/r.
# Put c(m) = m(m-1)(2m-1)/12. Then P_m = c(m)(2 P_2 + 6 chi) - (2m-1) chi + sum n * g(b, r)[m], with g = l - c(m) b(r-b)/r.
# So P_m is linear in the multiplicities.


def cm(m):
    return Fraction(m * (m - 1) * (2 * m - 1), 12)


@lru_cache(maxsize=None)
def g(b, r):
    out = [Fraction(0), Fraction(0)]
    acc = Fraction(0)
    w = Fraction(b * (r - b), r)
    for m in range(2, MAXM + 1):
        x = ((m - 1) * b) % r
        acc += Fraction(x * (r - x), 2 * r)
        out.append(acc - cm(m) * w)
    return tuple(out)


def volume(B, chi, p2):
    return 2 * p2 + 6 * chi - sum(n * Fraction(b * (r - b), r) for (b, r), n in B)


def rr(B, chi, p2, mmax=MAXM):
    """V and the formal plurigenera P_2..P_mmax (index m of the list; entries 0 and 1 are not used)."""
    v = volume(B, chi, p2)
    P = [None, None]
    for m in range(2, mmax + 1):
        P.append(cm(m) * (2 * p2 + 6 * chi) - (2 * m - 1) * chi + sum(n * g(b, r)[m] for (b, r), n in B))
    return v, P


def rr_direct(B, chi, v, mmax):
    """A second, independent form for the double check: Reid's formula with K^3 = v given, term by term."""
    P = [None, None]
    for m in range(2, mmax + 1):
        lm = Fraction(0)
        for (b, r), n in B:
            for j in range(1, m):
                x = (j * b) % r
                lm += n * Fraction(x * (r - x), 2 * r)
        P.append(Fraction(m * (m - 1) * (2 * m - 1), 12) * v - (2 * m - 1) * chi + lm)
    return P


def key(d):
    return tuple(sorted((br, n) for br, n in d.items() if n))


def as_list(B):
    return [[b, r, n] for (b, r), n in B]


def of_list(L):
    d = {}
    for b, r, n in L:
        d[(b, r)] = d.get((b, r), 0) + n
    return key(d)


def show_basket(B):
    return "{" + ", ".join((f"{n}×" if n > 1 else "") + f"({b},{r})" for (b, r), n in sorted(B, key=lambda e: (Fraction(e[0][0], e[0][1]), e[0][1]), reverse=True)) + "}"


@lru_cache(maxsize=None)
def packing(b, r, c, t):
    """The change of V and of P_2..P_36 under the prime packing (b,r)+(c,t) -> (b+c,r+t) (BDY (3.3)).

    The change of P_m is an integer, and it is 0 for m <= r + t: a packing of level s changes only P_m with m > s. The asserts check both facts for each packing that the run uses."""
    assert abs(b * t - c * r) == 1
    dv = -Fraction(1, r * t * (r + t))
    G1, G2, G3 = g(b, r), g(c, t), g(b + c, r + t)
    d = [0, 0]
    for m in range(2, MAXM + 1):
        x = G3[m] - G1[m] - G2[m]
        assert x.denominator == 1, (b, r, c, t, m, x)
        assert x <= 0 and (m > r + t or x == 0), (b, r, c, t, m, x)
        d.append(int(x))
    # the volume change of the packing agrees with V(B) - V(B')
    assert Fraction(b * (r - b), r) + Fraction(c * (t - c), t) - Fraction((b + c) * (r + t - b - c), r + t) == dv
    return dv, tuple(d)


def children(B, lo=6):
    """All prime packings of B of level r + t >= lo, as (child, level, (dV, dP))."""
    items = [br for br, n in B]
    d = dict(B)
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (b, r), (c, t) = items[i], items[j]
            if abs(b * t - c * r) != 1 or r + t < lo:
                continue
            e = dict(d)
            e[(b, r)] -= 1
            e[(c, t)] -= 1
            nb = (b + c, r + t)
            e[nb] = e.get(nb, 0) + 1
            yield key(e), r + t, packing(b, r, c, t)


# ---------------------------------------------------------------------------
# The initial baskets B^(5) (BDY Section 3, from CC10I (3.6) to (3.8)).


CORE = [(1, 2), (1, 3), (2, 5), (1, 4)]


class Unbounded(Exception):
    """The initial baskets of a chi are infinite: a tail point (1, r) gives V > 0 for every r."""


def solve(A, y):
    n = len(A)
    M = [[Fraction(x) for x in A[i]] + [Fraction(y[i])] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def initial(chi, p2, floor, strict, rcap=None):
    """The initial baskets B^(5) with P_3..P_7 in {0, 1}, P_2 = p2, and V > floor (V >= floor if not strict, and always V > 0).

    B^(5) has n_(1,2), n_(1,3), n_(2,5), n_(1,4), n5 points (1,5) and k points (1,r) with r >= 6. The run does not use the closed formulas of the paper: it solves the four linear equations P_3..P_6 = p_3..p_6 of Reid's formula in the four core counts. The term of (1, r) in P_3..P_6 does not depend on r once r >= 5, and in P_7 once r >= 6, so the core depends only on (n5, k), and the test of P_7 is made once with r = 6. Then the indices r >= 6 are enumerated with the exact bound from V: each point (1, r) adds 1/r - 1 to V.

    The solution is s0 + (n5 + k) a with a = (1, 1, -1, -1) on (1,2), (1,3), (2,5), (1,4); the run computes a and asserts this. So n_(2,5) >= 0 and n_(1,4) >= 0 give n5 + k <= min(s0_(2,5), s0_(1,4)), and the enumeration of (n5, k) is finite and complete.

    With rcap, the index rcap stands for every r >= rcap, and V is the largest V of these baskets. This is used only for the search up to level rcap - 1 (search13 with maxlevel), where a point (1, r) with r >= rcap is not packed and gives the same P_2..P_(rcap-1) for every such r."""
    seeds = []
    tested = 0
    A = [[g(*CORE[i])[m] for i in range(4)] for m in range(3, 7)]
    assert all(g(1, 5)[m] == g(1, 6)[m] for m in range(3, 7))
    a = solve(A, [-g(1, 5)[m] for m in range(3, 7)])
    assert a == [1, 1, -1, -1]
    for p3, p4, p5, p6, p7 in product((0, 1), repeat=5):
        P = {2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7}
        # BDY: P_3 > 0 => P_6 > 0 and P_3 P_4 > 0 => P_7 > 0; in general P_a, P_b > 0 => P_(a+b) > 0, a + b <= 7.
        if any(P[a] > 0 and P[b] > 0 and P[a + b] == 0 for a in range(2, 8) for b in range(a, 8) if a + b <= 7):
            continue
        s0 = solve(A, [p - (cm(m) * (2 * p2 + 6 * chi) - (2 * m - 1) * chi) for m, p in zip(range(3, 7), (p3, p4, p5, p6))])
        tested += 1
        if any(x.denominator != 1 for x in s0) or min(s0[2], s0[3]) < 0:
            continue
        for tot in range(0, int(min(s0[2], s0[3])) + 1):
            sol = [s0[i] + tot * a[i] for i in range(4)]
            if min(sol) < 0:
                continue
            for n5 in range(0, tot + 1):
                k = tot - n5
                core = {CORE[i]: int(sol[i]) for i in range(4)}
                if n5:
                    core[(1, 5)] = n5
                d6 = dict(core)
                if k:
                    d6[(1, 6)] = k
                Pc = rr(key(d6), chi, p2, 7)[1]
                assert [Pc[m] for m in range(3, 7)] == [p3, p4, p5, p6]
                if Pc[7] != p7:
                    continue
                vc = volume(key(core), chi, p2)

                def walk(rest, lo, cur, vpart):
                    if rest == 0:
                        if vpart <= 0 or vpart < floor or (strict and vpart == floor):
                            return
                        dd = dict(core)
                        for r in cur:
                            dd[(1, r)] = dd.get((1, r), 0) + 1
                        B = key(dd)
                        v, Pm = rr(B, chi, p2, 7)
                        assert v == vpart and [Pm[m] for m in range(2, 8)] == [p2, p3, p4, p5, p6, p7]
                        seeds.append({"basket": B, "volume": v, "P3_to_P7": (p3, p4, p5, p6, p7), "n5": n5, "tail": tuple(cur)})
                        return
                    if rcap is None and vpart - rest > 0 and vpart - rest >= floor:
                        # every r >= lo gives V > 0: the initial baskets are infinite
                        raise Unbounded((chi, p2, (p3, p4, p5, p6, p7), n5, k))
                    r = lo
                    while True:
                        best = vpart + rest * (Fraction(1, r) - 1)
                        if best <= 0 or best < floor or (strict and best == floor):
                            return
                        walk(rest - 1, r, cur + [r], vpart + Fraction(1, r) - 1)
                        if r == rcap:
                            return
                        r += 1
                walk(k, 6, [], vc)
    return seeds, tested


def closed_form(chi, p3, p4, p5, p6, sigma5):
    """The closed formulas of BDY Section 3 (from CC10I (3.6) to (3.8)) for P_2 = 0: the counts of B^(5)."""
    n12 = 5 * chi - 4 * p3 + p4
    n13 = 4 * chi + 2 * p3 - 3 * p4 + p5
    n14 = chi + p3 + 2 * p4 - p5 - sigma5
    e5 = 2 * chi - p3 + 2 * p5 - p6 - sigma5
    return {(1, 2): n12 - e5, (1, 3): n13 - e5, (2, 5): e5, (1, 4): n14}


# ---------------------------------------------------------------------------
# Part B: the closure of BDY Proposition 3.2.


def closure(seeds, chi, p2, floor):
    """BDY (3.3): close the seeds under the prime packings with r + t > 5. A child below the floor is not made, and a node with a negative P_m (2 <= m <= 36) has no children. Returns {basket: (V, P)} and the list of the nodes with a negative P_m."""
    seen = {}
    stack = []
    for s in seeds:
        B = s["basket"]
        v, P = rr(B, chi, p2)
        assert all(x.denominator == 1 for x in P[2:])
        if B not in seen:
            seen[B] = (v, tuple([0, 0] + [int(x) for x in P[2:]]))
            stack.append(B)
    negative = []
    while stack:
        B = stack.pop()
        v, P = seen[B]
        if min(P[2:]) < 0:
            negative.append(B)
            continue
        for C, _, (dv, dP) in children(B):
            if C in seen or v + dv < floor:
                continue
            seen[C] = (v + dv, tuple(x + y for x, y in zip(P, dP)))
            stack.append(C)
    return seen, negative


def delta_of(P, top=MAXM):
    return next((m for m in range(2, top + 1) if P[m] >= 2), None)


def hopf_fail(P):
    for a in range(2, MAXM + 1):
        for b in range(a, MAXM + 1 - a):
            if P[a] > 0 and P[b] > 0 and P[a + b] < P[a] + P[b] - 1:
                return (a, b)
    return None


def mr_sum(B):
    return sum(n * (r - Fraction(1, r)) for (b, r), n in B)


def bdy_final(B, v, P, chi):
    """The final tests of BDY Section 3; returns None if B passes, else the first test that fails."""
    if not (Fraction(1, 1680) <= v < Fraction(1, 420)):
        return "volume"
    if any(P[m] >= 2 for m in range(2, 8)):
        return "delta < 8"
    if min(P[2:]) < 0:
        return "negative P_m"
    if mr_sum(B) < 24 * chi:
        return "Miyaoka-Reid"
    if P[12] <= 0:
        return "P_12 = 0"
    if delta_of(P, 18) is None:
        return "delta > 18"
    if any(P[m] <= 0 for m in range(27, 37)):
        return "P_m = 0, 27 <= m <= 36"
    if hopf_fail(P):
        return "Hopf"
    return None


V_DELTA = {2: Fraction(1, 14), 3: Fraction(1, 36), 4: Fraction(1, 90), 5: Fraction(1, 135), 6: Fraction(1, 224), 7: Fraction(1, 336),
           8: Fraction(1, 504), 9: Fraction(1, 675), 10: Fraction(3, 2750), 11: Fraction(1, 1188), 12: Fraction(1, 1560)}


def cor33(m, pm):
    """CC15 Corollary 3.3 (arXiv:1302.0374 v4, BDY (3.4)): the lower bound of V when P_m = pm >= 3."""
    if pm >= 4:
        return min(Fraction(8, m * (m + 2) ** 2), Fraction(7, 2 * m * m * (m + 1)))
    if pm == 3:
        return Fraction(3, 2 * m * m * (m + 1))
    return None


def published_filter(v, P):
    """The published volume filters of BDY Section 3, in their order: CC15 Theorem 4.1 for 8 <= delta <= 12, CC15 Corollary 3.3, and the normality argument of CC10I Lemma 4.11."""
    d = delta_of(P)
    if d is not None and 8 <= d <= 12 and v < V_DELTA[d]:
        return "CC15 Theorem 4.1"
    for m in range(2, MAXM + 1):
        b = cor33(m, P[m])
        if b is not None and v < b:
            return "CC15 Corollary 3.3"
    for m in range(2, MAXM + 1):
        if not P[m]:
            continue
        for n in range(m + 1, MAXM + 1):
            if not P[n]:
                continue
            a, c = m, n
            while c:
                a, c = c, a % c
            l = m * n // a
            if l <= MAXM and P[m] == P[n] == P[l] == 1 and P[a] == 0:
                return "CC10I Lemma 4.11, normality"
    return None


# ---------------------------------------------------------------------------
# Part A: the baskets with delta >= 13 (CC15 Section 4, Tables F-0 to F-2).


def search13(seeds, chi, p2, dmin=13, maxlevel=None):
    """All baskets B with V > 0, P_m >= 0 for 2 <= m <= 36 and P_m <= 1 for 2 <= m < dmin that a sequence of prime packings of level >= 6 makes from a seed.

    A packing of level s changes only P_m with m > s, and a packing of level s uses only points of index < s, so every sequence can be sorted by level. The search makes the packings in the order of their level. At a node made by a packing of level L, the values P_m with m <= L are final, so the node is cut when one of them is >= 2 with m < dmin. A packing lowers V and every P_m, so V <= 0 and a negative P_m also cut the node.

    With maxlevel, the search makes only the packings of level <= maxlevel and tests P_m only for m <= maxlevel; the seeds come from initial with rcap = maxlevel + 1. A basket with delta >= dmin has its B^(maxlevel) among the nodes that are left. If no node is left, the chi has no basket with delta >= dmin."""
    top = MAXM if maxlevel is None else maxlevel
    level = {}
    data = {}
    stack = []
    for s in seeds:
        B = s["basket"]
        v, P = rr(B, chi, p2)
        data[B] = (v, tuple([0, 0] + [int(x) for x in P[2:]]))
        stack.append((B, 6))
    cut = {"volume": 0, "negative": 0, "delta": 0}
    while stack:
        B, L = stack.pop()
        if B in level and level[B] <= L:
            continue
        first = B not in level
        level[B] = L
        v, P = data[B]
        if v <= 0:
            cut["volume"] += first
            continue
        if min(P[2:top + 1]) < 0:
            cut["negative"] += first
            continue
        if any(P[m] >= 2 for m in range(2, min(L, dmin - 1) + 1)):
            cut["delta"] += first
            continue
        for C, s, (dv, dP) in children(B, lo=L):
            if maxlevel is not None and s > maxlevel:
                continue
            if C not in data:
                data[C] = (v + dv, tuple(x + y for x, y in zip(P, dP)))
            if C in level and level[C] <= s:
                continue
            stack.append((C, s))
    out = []
    for B, L in level.items():
        v, P = data[B]
        if v > 0 and min(P[2:top + 1]) >= 0 and all(P[m] <= 1 for m in range(2, dmin)):
            out.append((B, v, P))
    return out, len(level), cut


def a_filter(B, v, P, chi):
    """The tests of Part A after the search, in this order; returns None if B passes."""
    if delta_of(P, 18) is None:
        return "delta > 18"
    if hopf_fail(P):
        return "Hopf"
    if mr_sum(B) < 24 * chi:
        return "Miyaoka-Reid"
    if P[12] <= 0:
        return "P_12 = 0"
    if any(P[m] <= 0 for m in range(27, 37)):
        return "P_m = 0, 27 <= m <= 36"
    return None


# ---------------------------------------------------------------------------
# The paper values.
#
# Tables F-0, F-1 and F-2 of arXiv:1302.0374 v4 (Appendix): (table, type, basket as (b, r, n), chi, K^3, delta), copied from the source.

TABLE_F = [
    ('F-0', '2a', [(1, 2, 4), (4, 9, 1), (2, 5, 1), (5, 13, 1), (1, 3, 3), (1, 4, 2)], 2, '1/1170', 18),
    ('F-0', '41', [(1, 2, 5), (4, 9, 1), (3, 8, 2), (1, 3, 1), (2, 7, 2)], 2, '1/252', 13),
    ('F-1', '2', [(1, 2, 4), (4, 9, 1), (2, 5, 2), (3, 8, 1), (1, 3, 3), (1, 4, 2)], 2, '1/360', 15),
    ('F-1', '3', [(1, 2, 6), (5, 11, 1), (2, 5, 4), (3, 8, 1), (1, 3, 4), (2, 7, 1), (1, 4, 2)], 3, '23/9240', 15),
    ('F-1', '5.1', [(1, 2, 7), (4, 9, 1), (2, 5, 3), (5, 13, 1), (1, 3, 4), (3, 11, 1), (1, 4, 1)], 3, '61/25740', 15),
    ('F-1', '5.2', [(1, 2, 7), (4, 9, 1), (2, 5, 2), (7, 18, 1), (1, 3, 4), (3, 11, 1), (1, 4, 1)], 3, '1/660', 15),
    ('F-1', '5.3', [(1, 2, 7), (4, 9, 1), (2, 5, 1), (9, 23, 1), (1, 3, 4), (3, 11, 1), (1, 4, 1)], 3, '47/45540', 15),
    ('F-1', '5a', [(1, 2, 7), (4, 9, 1), (11, 28, 1), (1, 3, 4), (3, 11, 1), (1, 4, 1)], 3, '1/1386', 15),
    ('F-1', '5b', [(1, 2, 7), (4, 9, 1), (2, 5, 3), (5, 13, 1), (1, 3, 4), (4, 15, 1)], 3, '1/1170', 15),
    ('F-1', '53a', [(1, 2, 3), (4, 9, 1), (2, 5, 2), (5, 13, 1), (1, 3, 3), (1, 5, 1)], 2, '1/1170', 15),
    ('F-2', '1', [(1, 2, 5), (3, 7, 1), (2, 5, 3), (1, 3, 3), (3, 11, 1)], 2, '3/770', 14),
    ('F-2', '4', [(1, 2, 7), (4, 9, 1), (2, 5, 4), (4, 11, 1), (1, 3, 3), (2, 7, 1), (1, 4, 2)], 3, '13/3465', 14),
    ('F-2', '4.5', [(1, 2, 7), (4, 9, 1), (2, 5, 4), (5, 14, 1), (1, 3, 2), (2, 7, 1), (1, 4, 2)], 3, '1/630', 14),
    ('F-2', '5', [(1, 2, 7), (4, 9, 1), (2, 5, 4), (3, 8, 1), (1, 3, 4), (3, 11, 1), (1, 4, 1)], 3, '17/3960', 14),
    ('F-2', '5.4', [(1, 2, 7), (4, 9, 1), (2, 5, 4), (3, 8, 1), (1, 3, 4), (4, 15, 1)], 3, '1/360', 14),
    ('F-2', '6', [(1, 2, 9), (3, 7, 2), (2, 5, 1), (4, 11, 1), (1, 3, 4), (2, 7, 2), (1, 5, 1)], 3, '1/462', 14),
    ('F-2', '7', [(1, 2, 5), (4, 9, 1), (3, 7, 1), (1, 3, 5), (2, 7, 1), (1, 5, 1)], 2, '1/630', 14),
    ('F-2', '7a', [(1, 2, 5), (7, 16, 1), (1, 3, 5), (2, 7, 1), (1, 5, 1)], 2, '1/1680', 14),
    ('F-2', '10', [(1, 2, 8), (4, 9, 1), (3, 7, 1), (3, 8, 2), (1, 3, 5), (2, 7, 1), (1, 4, 1), (1, 5, 1)], 3, '1/630', 14),
    ('F-2', '11', [(1, 2, 9), (3, 7, 2), (3, 8, 1), (4, 11, 1), (1, 3, 3), (3, 10, 1), (1, 4, 1), (1, 5, 1)], 3, '3/3080', 14),
    ('F-2', '12', [(1, 2, 9), (4, 9, 1), (2, 5, 1), (3, 8, 2), (1, 3, 4), (2, 7, 2), (1, 5, 1)], 3, '1/252', 14),
    ('F-2', '12.1', [(1, 2, 9), (4, 9, 1), (5, 13, 1), (3, 8, 1), (1, 3, 4), (2, 7, 2), (1, 5, 1)], 3, '67/32760', 14),
    ('F-2', '12a', [(1, 2, 9), (4, 9, 1), (8, 21, 1), (1, 3, 4), (2, 7, 2), (1, 5, 1)], 3, '1/630', 14),
    ('F-2', '14', [(1, 2, 10), (3, 7, 1), (2, 5, 2), (3, 8, 2), (1, 3, 6), (2, 7, 2), (1, 4, 1), (1, 5, 1)], 4, '1/770', 14),
    ('F-2', '15', [(1, 2, 11), (4, 9, 1), (3, 7, 1), (2, 5, 2), (3, 8, 1), (4, 11, 1), (1, 3, 5), (2, 7, 2), (1, 4, 1), (1, 5, 1)], 4, '71/27720', 14),
    ('F-2', '15.1', [(1, 2, 11), (4, 9, 1), (3, 7, 1), (2, 5, 2), (7, 19, 1), (1, 3, 5), (2, 7, 2), (1, 4, 1), (1, 5, 1)], 4, '47/23940', 14),
    ('F-2', '15.2', [(1, 2, 11), (7, 16, 1), (2, 5, 2), (3, 8, 1), (4, 11, 1), (1, 3, 5), (2, 7, 2), (1, 4, 1), (1, 5, 1)], 4, '29/18480', 14),
    ('F-2', '16', [(1, 2, 11), (4, 9, 1), (3, 7, 1), (2, 5, 2), (3, 8, 2), (1, 3, 6), (2, 7, 1), (3, 11, 1), (1, 5, 1)], 4, '43/13860', 14),
    ('F-2', '16.1', [(1, 2, 11), (4, 9, 1), (3, 7, 1), (2, 5, 1), (5, 13, 1), (3, 8, 1), (1, 3, 6), (2, 7, 1), (3, 11, 1), (1, 5, 1)], 4, '85/72072', 14),
    ('F-2', '16.2', [(1, 2, 11), (7, 16, 1), (2, 5, 2), (3, 8, 2), (1, 3, 6), (2, 7, 1), (3, 11, 1), (1, 5, 1)], 4, '13/6160', 14),
    ('F-2', '16.4', [(1, 2, 11), (7, 16, 1), (2, 5, 2), (3, 8, 2), (1, 3, 6), (5, 18, 1), (1, 5, 1)], 4, '1/720', 14),
    ('F-2', '16.5', [(1, 2, 11), (4, 9, 1), (3, 7, 1), (2, 5, 2), (3, 8, 2), (1, 3, 6), (5, 18, 1), (1, 5, 1)], 4, '1/420', 14),
    ('F-2', '17', [(1, 2, 9), (3, 7, 2), (4, 11, 2), (1, 3, 3), (2, 7, 1), (1, 4, 1), (1, 5, 1)], 3, '3/1540', 14),
    ('F-2', '18', [(1, 2, 9), (3, 7, 2), (3, 8, 1), (4, 11, 1), (1, 3, 4), (3, 11, 1), (1, 5, 1)], 3, '23/9240', 14),
    ('F-2', '18b', [(1, 2, 9), (3, 7, 2), (7, 19, 1), (1, 3, 4), (3, 11, 1), (1, 5, 1)], 3, '83/43890', 14),
    ('F-2', '20', [(1, 2, 7), (4, 9, 2), (2, 5, 1), (3, 8, 1), (1, 3, 6), (2, 7, 1), (1, 4, 1), (1, 5, 1)], 3, '1/504', 14),
    ('F-2', '21', [(1, 2, 6), (4, 9, 1), (3, 8, 1), (1, 3, 3), (3, 10, 1), (1, 5, 1)], 2, '1/360', 14),
    ('F-2', '23', [(1, 2, 8), (4, 9, 1), (3, 7, 1), (2, 5, 1), (4, 11, 1), (1, 3, 4), (3, 10, 1), (1, 4, 1), (1, 5, 1)], 3, '19/13860', 14),
    ('F-2', '25', [(1, 2, 9), (5, 11, 1), (4, 9, 1), (2, 5, 3), (3, 8, 1), (1, 3, 7), (2, 7, 2), (1, 4, 1), (1, 5, 1)], 4, '47/27720', 14),
    ('F-2', '25a', [(1, 2, 9), (9, 20, 1), (2, 5, 3), (3, 8, 1), (1, 3, 7), (2, 7, 2), (1, 4, 1), (1, 5, 1)], 4, '1/840', 14),
    ('F-2', '26', [(1, 2, 10), (4, 9, 2), (2, 5, 3), (4, 11, 1), (1, 3, 6), (2, 7, 2), (1, 4, 1), (1, 5, 1)], 4, '41/13860', 14),
    ('F-2', '27', [(1, 2, 10), (4, 9, 2), (2, 5, 3), (3, 8, 1), (1, 3, 7), (2, 7, 1), (3, 11, 1), (1, 5, 1)], 4, '97/27720', 14),
    ('F-2', '27.3', [(1, 2, 10), (4, 9, 2), (2, 5, 3), (3, 8, 1), (1, 3, 7), (5, 18, 1), (1, 5, 1)], 4, '1/360', 14),
    ('F-2', '28', [(1, 2, 5), (5, 11, 1), (3, 8, 1), (1, 3, 4), (2, 7, 1), (1, 5, 1)], 2, '23/9240', 14),
    ('F-2', '29', [(1, 2, 6), (4, 9, 1), (4, 11, 1), (1, 3, 3), (2, 7, 1), (1, 5, 1)], 2, '13/3465', 14),
    ('F-2', '29.1', [(1, 2, 6), (4, 9, 1), (5, 14, 1), (1, 3, 2), (2, 7, 1), (1, 5, 1)], 2, '1/630', 14),
    ('F-2', '30', [(1, 2, 7), (5, 11, 1), (3, 7, 1), (2, 5, 1), (4, 11, 1), (1, 3, 5), (2, 7, 1), (1, 4, 1), (1, 5, 1)], 3, '1/924', 14),
    ('F-2', '31', [(1, 2, 7), (5, 11, 1), (3, 7, 1), (2, 5, 1), (3, 8, 1), (1, 3, 6), (3, 11, 1), (1, 5, 1)], 3, '1/616', 14),
    ('F-2', '32', [(1, 2, 8), (4, 9, 1), (3, 7, 1), (2, 5, 1), (4, 11, 1), (1, 3, 5), (3, 11, 1), (1, 5, 1)], 3, '2/693', 14),
    ('F-2', '32a', [(1, 2, 8), (7, 16, 1), (2, 5, 1), (4, 11, 1), (1, 3, 5), (3, 11, 1), (1, 5, 1)], 3, '1/528', 14),
    ('F-2', '33', [(1, 2, 5), (3, 7, 2), (3, 8, 1), (1, 3, 1), (3, 10, 1), (2, 7, 1)], 2, '1/840', 14),
    ('F-2', '34', [(1, 2, 7), (4, 9, 1), (3, 7, 1), (2, 5, 2), (3, 8, 1), (1, 3, 3), (2, 7, 3)], 3, '1/360', 14),
    ('F-2', '34a', [(1, 2, 7), (7, 16, 1), (2, 5, 2), (3, 8, 1), (1, 3, 3), (2, 7, 3)], 3, '1/560', 14),
    ('F-2', '35', [(1, 2, 5), (3, 7, 2), (4, 11, 1), (1, 3, 1), (2, 7, 2)], 2, '1/462', 14),
    ('F-2', '36', [(1, 2, 4), (4, 9, 1), (3, 7, 1), (2, 5, 1), (1, 3, 2), (3, 10, 1), (2, 7, 1)], 2, '1/630', 14),
    ('F-2', '36a', [(1, 2, 4), (7, 16, 1), (2, 5, 1), (1, 3, 2), (3, 10, 1), (2, 7, 1)], 2, '1/1680', 14),
    ('F-2', '36b', [(1, 2, 4), (4, 9, 1), (3, 7, 1), (2, 5, 1), (1, 3, 2), (5, 17, 1)], 2, '4/5355', 14),
    ('F-2', '37', [(1, 2, 6), (4, 9, 2), (2, 5, 3), (1, 3, 4), (2, 7, 3)], 3, '1/315', 14),
    ('F-2', '38', [(1, 2, 3), (5, 11, 1), (3, 7, 1), (2, 5, 1), (1, 3, 3), (2, 7, 2)], 2, '1/770', 14),
    ('F-2', '39', [(1, 2, 7), (4, 9, 1), (3, 7, 1), (2, 5, 1), (3, 8, 2), (1, 3, 2), (3, 10, 1), (2, 7, 1), (1, 4, 1)], 3, '1/630', 14),
    ('F-2', '40', [(1, 2, 9), (4, 9, 2), (2, 5, 3), (3, 8, 2), (1, 3, 4), (2, 7, 3), (1, 4, 1)], 4, '1/315', 14),
    ('F-2', '42', [(1, 2, 6), (5, 11, 1), (3, 7, 1), (2, 5, 1), (3, 8, 2), (1, 3, 3), (2, 7, 2), (1, 4, 1)], 3, '1/770', 14),
    ('F-2', '43', [(1, 2, 7), (4, 9, 1), (3, 7, 1), (2, 5, 1), (3, 8, 1), (4, 11, 1), (1, 3, 2), (2, 7, 2), (1, 4, 1)], 3, '71/27720', 14),
    ('F-2', '43.1', [(1, 2, 7), (7, 16, 1), (2, 5, 1), (3, 8, 1), (4, 11, 1), (1, 3, 2), (2, 7, 2), (1, 4, 1)], 3, '29/18480', 14),
    ('F-2', '43c', [(1, 2, 7), (7, 16, 1), (2, 5, 1), (7, 19, 1), (1, 3, 2), (2, 7, 2), (1, 4, 1)], 3, '31/31920', 14),
    ('F-2', '43.2', [(1, 2, 7), (4, 9, 1), (3, 7, 1), (2, 5, 1), (7, 19, 1), (1, 3, 2), (2, 7, 2), (1, 4, 1)], 3, '47/23940', 14),
    ('F-2', '44', [(1, 2, 7), (4, 9, 1), (3, 7, 1), (2, 5, 1), (3, 8, 2), (1, 3, 3), (2, 7, 1), (3, 11, 1)], 3, '43/13860', 14),
    ('F-2', '44.1', [(1, 2, 7), (4, 9, 1), (3, 7, 1), (5, 13, 1), (3, 8, 1), (1, 3, 3), (2, 7, 1), (3, 11, 1)], 3, '85/72072', 14),
    ('F-2', '44.2', [(1, 2, 7), (4, 9, 1), (3, 7, 1), (2, 5, 1), (3, 8, 2), (1, 3, 3), (5, 18, 1)], 3, '1/420', 14),
    ('F-2', '44.3', [(1, 2, 7), (7, 16, 1), (2, 5, 1), (3, 8, 2), (1, 3, 3), (2, 7, 1), (3, 11, 1)], 3, '13/6160', 14),
    ('F-2', '44c', [(1, 2, 7), (7, 16, 1), (2, 5, 1), (3, 8, 2), (1, 3, 3), (5, 18, 1)], 3, '1/720', 14),
    ('F-2', '45', [(1, 2, 3), (4, 9, 2), (3, 8, 1), (1, 3, 3), (2, 7, 1), (1, 4, 1)], 2, '1/504', 14),
    ('F-2', '46', [(1, 2, 6), (4, 9, 2), (2, 5, 2), (3, 8, 1), (1, 3, 3), (3, 10, 1), (2, 7, 1), (1, 4, 1)], 3, '1/504', 14),
    ('F-2', '46b', [(1, 2, 6), (4, 9, 2), (2, 5, 2), (3, 8, 1), (1, 3, 3), (5, 17, 1), (1, 4, 1)], 3, '7/6120', 14),
    ('F-2', '48', [(1, 2, 4), (4, 9, 1), (3, 7, 1), (4, 11, 1), (1, 3, 1), (3, 10, 1), (1, 4, 1)], 2, '19/13860', 14),
    ('F-2', '49', [(1, 2, 5), (5, 11, 1), (4, 9, 1), (2, 5, 2), (3, 8, 1), (1, 3, 4), (2, 7, 2), (1, 4, 1)], 3, '47/27720', 14),
    ('F-2', '49a', [(1, 2, 5), (9, 20, 1), (2, 5, 2), (3, 8, 1), (1, 3, 4), (2, 7, 2), (1, 4, 1)], 3, '1/840', 14),
    ('F-2', '50', [(1, 2, 6), (2, 9, 2), (2, 5, 2), (4, 11, 1), (1, 3, 3), (2, 7, 2), (1, 4, 1)], 3, '41/13860', 14),
    ('F-2', '51', [(1, 2, 6), (4, 9, 2), (2, 5, 2), (3, 8, 1), (1, 3, 4), (2, 7, 1), (3, 11, 1)], 3, '97/27720', 14),
    ('F-2', '51.1', [(1, 2, 6), (4, 9, 2), (2, 5, 1), (5, 13, 1), (1, 3, 4), (2, 7, 1), (3, 11, 1)], 3, '71/45045', 14),
    ('F-2', '52', [(1, 2, 4), (3, 7, 1), (2, 5, 2), (3, 8, 2), (1, 3, 2), (1, 5, 1)], 2, '1/420', 14),
    ('F-2', '53', [(1, 2, 3), (4, 9, 1), (2, 5, 3), (3, 8, 1), (1, 3, 3), (1, 5, 1)], 2, '1/360', 14),
    ('F-2', '54', [(1, 2, 2), (3, 7, 2), (2, 5, 3), (3, 8, 1), (1, 3, 1), (2, 7, 1)], 2, '1/840', 14),
    ('F-2', '56', [(1, 2, 1), (4, 9, 1), (3, 7, 1), (2, 5, 4), (1, 3, 2), (2, 7, 1)], 2, '1/630', 14),
    ('F-2', '58', [(1, 2, 4), (4, 9, 1), (3, 7, 1), (2, 5, 4), (3, 8, 2), (1, 3, 2), (2, 7, 1), (1, 4, 1)], 3, '1/630', 14),
    ('F-2', '59', [(1, 2, 2), (3, 7, 2), (2, 5, 2), (3, 8, 1), (4, 11, 1), (1, 4, 1)], 2, '3/3080', 14),
    ('F-2', '60', [(1, 2, 3), (4, 9, 2), (2, 5, 5), (3, 8, 1), (1, 3, 3), (2, 7, 1), (1, 4, 1)], 3, '1/504', 14),
    ('F-2', '62', [(1, 2, 1), (4, 9, 1), (3, 7, 1), (2, 5, 3), (4, 11, 1), (1, 3, 1), (1, 4, 1)], 2, '19/13860', 14),
]

# Corollary 5.2 (= Theorem 1.6(2)) of arXiv:1302.0374 v4: the two baskets with K^3 = 1/1680.
B7A = of_list([(1, 2, 5), (7, 16, 1), (1, 3, 5), (2, 7, 1), (1, 5, 1)])
B36A = of_list([(1, 2, 4), (7, 16, 1), (2, 5, 1), (1, 3, 2), (3, 10, 1), (2, 7, 1)])

# BDY Section 3 (arXiv:2611.12786 v1): the counts of Lemma 3.1, Proposition 3.2 and the filters after it.
BDY = {
    2: {"seeds": 25, "visited": 3187, "negative": 21, "rows": 232, "filters": [("CC15 Theorem 4.1", 98), ("CC15 Corollary 3.3", 10), ("CC10I Lemma 4.11, normality", 1)], "left": 123, "P3": {0: 118, 1: 5}},
    3: {"seeds": 31, "visited": 68994, "negative": 832, "rows": 2954, "filters": [("CC15 Theorem 4.1", 1532), ("CC15 Corollary 3.3", 473)], "left": 949, "P3": {0: 927, 1: 22}},
}

# ---------------------------------------------------------------------------
# The checks.

CHECKS = []


def show(v):
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, (list, tuple)):
        return "(" + ", ".join(show(x) for x in v) + ")"
    return str(v)


def check(part, place, quantity, paper_text, paper, ours, method, scope="full", note=""):
    CHECKS.append({
        "part": part, "place": place, "quantity": quantity, "paper": paper_text, "ours": show(ours),
        "agrees": paper == ours, "method": method, "scope": scope, "note": note,
    })


def bundle_files(path, names):
    """Read the JSON files `names` of arithmetic_bundle.json as data. The sha256 of each file is checked against the bundle."""
    raw = open(path, "rb").read()
    b = json.loads(raw.decode("utf-8"))
    out = {}
    for e in b["files"]:
        if e["path"] in names:
            data = "".join(e["lines"]).encode("utf-8")
            assert hashlib.sha256(data).hexdigest() == e["sha256"], e["path"]
            out[e["path"]] = json.loads(data.decode("utf-8"))
    assert set(out) == set(names), set(names) - set(out)
    return hashlib.sha256(raw).hexdigest(), len(b["files"]), out


BUNDLE_ENUM = {2: "certificates/chi2/enumeration.json", 3: "certificates/chi3_certificates/enumeration.json"}
BUNDLE_FILTER = {2: "certificates/chi2/published-filter.json", 3: "certificates/chi3_certificates/published-filter.json"}


def part_b(chis, bundle):
    A, Bp = "A", "B"
    out = {}
    floor = Fraction(1, 1680)
    # Lemma 3.1 (BDY1) as stated: (3.1) and (3.2) only, with all multiplicities >= 0.
    for x in chis:
        top = 0
        for p3, p4, p5, p6, p7 in product((0, 1), repeat=5):
            T = p4 + p5 + p6 - p3 - p7
            for n5 in range(0, max(T, 0) + 1):
                if (T - n5) % 2 or T - n5 < 2:
                    continue
                k = (T - n5) // 2
                # V of (3.2) with k - 1 indices at 6 and one index r >= 6: c + 1/r
                c = Fraction(x - 3 * p3 + p5 + 2 * p6 - 13 * (n5 + k), 60) + Fraction(n5, 5) + Fraction(k - 1, 6)
                if c >= 0:
                    top = 10 ** 9
                    continue
                r = max(int(1 / -c), 1)
                while Fraction(1, r) + c <= 0:
                    r -= 1
                while Fraction(1, r + 1) + c > 0:
                    r += 1
                if r >= 6:
                    top = max(top, r)
        check(Bp, "Lemma 3.1 (BDY1)", f"the largest tail index r >= 6 allowed by (3.1) and (3.2), x = {x}", "at most 8", True, top <= 8, f"all (p_3, ..., P_7) in {{0,1}}^5 and all tail shapes with (3.1); for each, the largest r with (3.2) > 0 when the other indices are 6; the largest is {top}")
    for x in chis:
        t0 = time.monotonic()
        seeds, tested = initial(x, 0, floor, False)
        # the closed formulas of the paper against the linear solve
        agree = all(dict(s["basket"]).get(c, 0) == n for s in seeds for c, n in closed_form(x, *s["P3_to_P7"][:4], s["n5"] + len(s["tail"])).items())
        check(Bp, "Section 3, from CC10I (3.6) to (3.8)", f"the counts of (1,2), (1,3), (2,5), (1,4) in each initial basket, x = {x}", "n_(1,2) = n0_(1,2) - e5, n_(1,3) = n0_(1,3) - e5, n_(2,5) = e5, n_(1,4) = n0_(1,4)", True, agree, "the run solves P_3..P_6 of Reid's formula for the four counts; this row compares the solution with the closed formulas")
        w31 = all(s["n5"] + 2 * len(s["tail"]) == s["P3_to_P7"][1] + s["P3_to_P7"][2] + s["P3_to_P7"][3] - s["P3_to_P7"][0] - s["P3_to_P7"][4] for s in seeds)
        check(Bp, "Section 3, (3.1)", f"n_(1,5) + 2 sum_(r>=6) n_(1,r) = p_4 + p_5 + p_6 - p_3 - P_7 on each initial basket, x = {x}", "holds", True, w31, "on the solutions of the linear solve")
        f32 = all(s["volume"] == Fraction(x - 3 * s["P3_to_P7"][0] + s["P3_to_P7"][2] + 2 * s["P3_to_P7"][3] - 13 * (s["n5"] + len(s["tail"])), 60) + Fraction(s["n5"], 5) + sum(Fraction(1, r) for r in s["tail"]) for s in seeds)
        check(Bp, "Section 3, (3.2)", f"V(B^(5)) by (3.2) on each initial basket, x = {x}", "(x - 3p_3 + p_5 + 2p_6 - 13 sigma_5)/60 + sum n0_(1,r)/r", True, f32, "V from (2.2) against (3.2)")
        maxr = max([max(s["tail"]) for s in seeds if s["tail"]] + [5 if any(s["n5"] for s in seeds) else 0])
        check(Bp, "Lemma 3.1", f"the largest tail index of an initial basket with V >= 1/1680, x = {x}", "at most 8", True, maxr <= 8, f"the largest is {maxr}")
        check(Bp, "Section 3, before (3.3)", f"initial baskets, x = {x}", str(BDY[x]["seeds"]), BDY[x]["seeds"], len(seeds), f"(p_3, ..., P_7) in {{0,1}}^5 with the Hopf rule up to degree 7, all n5 + k up to the bound from n_(2,5), n_(1,4) >= 0, and V >= 1/1680; {tested} tuples p solved")
        seen, neg = closure(seeds, x, 0, floor)
        check(Bp, "Proposition 3.2 (BDY2)", f"baskets visited, x = {x}", f"{BDY[x]['visited']:,}", BDY[x]["visited"], len(seen), "the closure (3.3): a child below 1/1680 is not made; each basket is counted once")
        check(Bp, "Proposition 3.2 (BDY2)", f"baskets pruned at a negative P_m, x = {x}", str(BDY[x]["negative"]), BDY[x]["negative"], len(neg), "a node with a negative P_m, 2 <= m <= 36, has no children")
        fate = {}
        rows = []
        for B, (v, P) in seen.items():
            f = bdy_final(B, v, P, x)
            fate[f] = fate.get(f, 0) + 1
            if f is None:
                rows.append((B, v, P))
        rows.sort(key=lambda t: (t[1], as_list(t[0])))
        check(Bp, "Proposition 3.2 (BDY2)", f"baskets that pass the final tests, x = {x}", f"{BDY[x]['rows']:,}", BDY[x]["rows"], len(rows), "the final tests of Section 3, in the order of the code: volume, delta >= 8, P_m >= 0, Miyaoka-Reid, P_12 > 0, delta <= 18, P_m > 0 for 27 <= m <= 36, Hopf")
        ids = {B: f"C{x}-{i:04d}" for i, (B, v, P) in enumerate(rows, 1)}
        hist = {}
        kept = []
        deleted = []
        for B, v, P in rows:
            f = published_filter(v, P)
            if f is None:
                kept.append((B, v, P))
            else:
                hist[f] = hist.get(f, 0) + 1
                deleted.append((ids[B], f))
        for name, n in BDY[x]["filters"]:
            check(Bp, "Section 3, after (3.4)", f"rows removed by {name}, x = {x}", f"{n:,}", n, hist.get(name, 0), "the filters in the order of the paper; a row is counted under the first filter that removes it")
        extra = sorted(set(hist) - {n for n, _ in BDY[x]["filters"]})
        if extra:
            check(Bp, "Section 3, after (3.4)", f"rows removed by a filter that the paper does not use for x = {x}", "none", [], extra, "")
        check(Bp, "Section 3, after (3.4)", f"rows left, x = {x}", f"{BDY[x]['left']:,}", BDY[x]["left"], len(kept), "")
        p3 = {0: sum(1 for B, v, P in kept if P[3] == 0), 1: sum(1 for B, v, P in kept if P[3] == 1)}
        check(Bp, "Section 3, after (3.4)", f"rows left with P_3 = 0 and with P_3 = 1, x = {x}", f"{BDY[x]['P3'][0]} and {BDY[x]['P3'][1]}", (BDY[x]["P3"][0], BDY[x]["P3"][1]), (p3[0], p3[1]), "")
        vmin = min(v for B, v, P in rows)
        at = [ids[B] for B, v, P in rows if v == vmin]
        out[x] = {"seeds": seeds, "seen": seen, "negative": neg, "rows": rows, "ids": ids, "fate": fate, "deleted": deleted, "kept": kept, "hist": hist, "vmin": vmin, "vmin_at": at, "seconds": round(time.monotonic() - t0, 1)}
        if x == 2:
            ok = B7A in ids and B36A in ids
            check(A, "CC15 Corollary 5.2 and Part B", "B_7a and B_36a with chi = 2 are rows of the closure for x = 2", "both baskets have volume 1/1680, P_2 = 0, chi = 2", True, ok, f"B_7a is {ids.get(B7A)} and B_36a is {ids.get(B36A)} of the run")
    if bundle:
        names = list(BUNDLE_ENUM.values()) + list(BUNDLE_FILTER.values())
        sha, nfiles, files = bundle_files(bundle, names)
        out["bundle"] = {"sha256": sha, "files": nfiles}
        for x in chis:
            e = files[BUNDLE_ENUM[x]]
            f = files[BUNDLE_FILTER[x]]
            r = out[x]
            theirs_seeds = {of_list(s["basket"]) for s in e["seeds"]}
            check(Bp, "ancillary file " + BUNDLE_ENUM[x], f"the initial baskets as sets, x = {x}", f"{e['seed_count']} baskets", True, theirs_seeds == {s["basket"] for s in r["seeds"]}, "the seeds of the bundle against the seeds of the run, as sets of baskets")
            check(Bp, "ancillary file " + BUNDLE_ENUM[x], f"seed_count, visited_count, negative_RR_pruned, row_count, x = {x}", "the numbers of the bundle", (e["seed_count"], e["visited_count"], e["negative_RR_pruned"], e["row_count"]), (len(r["seeds"]), len(r["seen"]), len(r["negative"]), len(r["rows"])), "the counts of the bundle against the counts of the run")
            theirs = {}
            for row in e["rows"]:
                theirs[of_list(row["basket"])] = row
            same_set = set(theirs) == {B for B, v, P in r["rows"]}
            check(Bp, "ancillary file " + BUNDLE_ENUM[x], f"the final rows as sets of baskets, x = {x}", f"{len(theirs)} baskets", True, same_set, f"{len(set(theirs) - {B for B, v, P in r['rows']})} baskets only in the bundle, {len({B for B, v, P in r['rows']} - set(theirs))} only in the run")
            same = all(B in theirs and Fraction(theirs[B]["volume"]) == v and theirs[B]["P"][2:] == list(P[2:]) and theirs[B]["delta"] == delta_of(P) and theirs[B]["chi"] == x and theirs[B]["id"] == r["ids"][B] for B, v, P in r["rows"])
            check(Bp, "ancillary file " + BUNDLE_ENUM[x], f"volume, P_2..P_36, delta and id of each final row, x = {x}", "the values of the bundle", True, same, "the rows are sorted by volume, then by the basket as a list, as in the bundle; the ids are compared")
            theirs_del = {(d["id"], d["mechanism"]) for d in f["deleted"]}
            names_map = {"CCIII Theorem 4.1": "CC15 Theorem 4.1", "CCIII Corollary 3.3": "CC15 Corollary 3.3", "CCI Lemma 4.11 / normality": "CC10I Lemma 4.11, normality"}
            ours_del = {(i, [k for k, v2 in names_map.items() if v2 == m][0]) for i, m in r["deleted"]}
            check(Bp, "ancillary file " + BUNDLE_FILTER[x], f"the removed rows with their filter, x = {x}", f"{f['deleted_count']} rows", True, theirs_del == ours_del, "the pairs (id, filter) of the bundle against the run")
            check(Bp, "ancillary file " + BUNDLE_FILTER[x], f"the rows left, x = {x}", f"{f['remaining_count']} rows", True, {of_list(k["basket"]) for k in f["rows"]} == {B for B, v, P in r["kept"]}, "as sets of baskets")
    return out


# Table H of arXiv:1302.0374 v4: the rows with "Item C" (Property C), as (P_12, ..., P_24) and K^3. For 61 and 63 the K^3 is that of B_min.
TABLE_H_C = {
    "59a": ((1, 1, 2, 1, 2, 1, 2, 3, 2, 2, 2, 2, 3), "1/2660"),
    "61": ((1, 1, 1, 2, 1, 1, 2, 2, 3, 2, 2, 2, 3), "1/9240"),
    "62a": ((1, 1, 2, 2, 2, 1, 2, 2, 3, 2, 3, 3, 3), "1/2640"),
    "63": ((1, 1, 3, 1, 2, 1, 3, 2, 3, 3, 2, 2, 4), "1/5544"),
}
# Table H, row 5b: (P_12, ..., P_24), K^3 and the offending relation.
TABLE_H_5B = ((1, 0, 1, 2, 0, 0, 3, 0, 2, 1, 2, 2, 3), "1/1170", "P_8P_8>P_16")
# Row 62a removes a basket with delta = 14 and K^3 = 1/2640 by Item C. Property C depends only on m_0 = delta and K^3, so it also removes each basket with delta = 14 and K^3 <= 1/2640.
ITEM_C_14 = Fraction(1, 2640)
HIGH = 120


def diff(B, C):
    """The points of B not in C and the points of C not in B."""
    db, dc = dict(B), dict(C)
    plus = {p: n - dc.get(p, 0) for p, n in db.items() if n > dc.get(p, 0)}
    minus = {p: n - db.get(p, 0) for p, n in dc.items() if n > db.get(p, 0)}
    return show_basket(key(plus)), show_basket(key(minus))


def why_not(B, v, P, chi):
    """A precise reason for a basket that a_filter removes."""
    f = a_filter(B, v, P, chi)
    if f == "Hopf":
        a, b = hopf_fail(P)
        return f"Hopf with (a, b) = ({a}, {b}): P_{a} = {P[a]}, P_{b} = {P[b]}, P_{a + b} = {P[a + b]} < P_{a} + P_{b} - 1"
    if f == "Miyaoka-Reid":
        return f"Miyaoka-Reid: sum n (r - 1/r) = {mr_sum(B)} < 24 chi = {24 * chi}"
    return f


def part_a(chis, chis12, table_rows):
    A = "A"
    out = {"rows": []}
    # The search with delta >= 13, every chi in chis, P_2 in {0, 1}, no floor on the volume.
    found = {}
    stats = {}
    for chi in chis:
        for p2 in (0, 1):
            t0 = time.monotonic()
            seeds, tested = initial(chi, p2, Fraction(0), True)
            res, nodes, cut = search13(seeds, chi, p2)
            fates = {}
            for B, v, P in res:
                f = a_filter(B, v, P, chi)
                fates[f] = fates.get(f, 0) + 1
                found[(chi, p2, B)] = (v, P, f)
            stats[(chi, p2)] = {"seeds": len(seeds), "nodes": nodes, "cut": cut, "formal": len(res), "fates": fates, "seconds": round(time.monotonic() - t0, 1)}
    out["stats"] = stats
    out["found"] = found
    # The search up to level 12 for the larger chi: a basket with delta >= 13 has its B^(12) among the nodes left.
    s12 = {}
    for chi in chis12:
        for p2 in (0, 1):
            t0 = time.monotonic()
            seeds, tested = initial(chi, p2, Fraction(0), True, rcap=13)
            res, nodes, cut = search13(seeds, chi, p2, maxlevel=12)
            s12[(chi, p2)] = {"seeds": len(seeds), "nodes": nodes, "left": len(res), "seconds": round(time.monotonic() - t0, 1)}
    out["s12"] = s12
    with12 = sorted({chi for (chi, p2), t in s12.items() if t["left"]})
    if chis12:
        check(A, "CC15 Theorem 5.1", f"values of chi in {chis12[0]}..{chis12[-1]} with a basket B^(12) that can come from a basket with delta >= 13", "none: Tables F have chi = 2, 3, 4 only", [], [c for c in with12 if c not in chis], "the search up to level 12: (1, 13) stands for every point (1, r) with r >= 13, P_m <= 1 and P_m >= 0 for 2 <= m <= 12, V > 0 with r = 13; the values of chi of the full search are not counted here", note=f"the full search covers chi = {chis[0]}..{chis[-1]}")
    p2one = sum(1 for (chi, p2, B) in found if p2 == 1) + sum(t["left"] for (chi, p2), t in s12.items() if p2 == 1)
    check(A, "CC15 Theorem 5.1", "formal baskets with delta >= 13 and P_2 = 1", "none (P_2 = 0)", 0, p2one, f"the full search for chi = {chis[0]}..{chis[-1]} and the search up to level 12 for chi = {chis12[0] if chis12 else '-'}..{chis12[-1] if chis12 else '-'}, both with P_2 = 1")
    passing = {(chi, B): (v, P) for (chi, p2, B), (v, P, f) in found.items() if f is None and p2 == 0}
    formal = {(chi, B): (v, P, f) for (chi, p2, B), (v, P, f) in found.items() if p2 == 0}
    # Tables F, row by row: K^3 and delta as printed, in two forms of Reid's formula.
    table = {}
    bad = []
    for t, label, ents, chi, k3, d in table_rows:
        B = of_list(ents)
        v, P = rr(B, chi, 0)
        assert rr_direct(B, chi, v, MAXM) == P
        dd = delta_of(P)
        integral = all(x.denominator == 1 for x in P[2:])
        ok = v == Fraction(k3) and dd == d and integral and min(P[2:]) >= 0
        row = {"table": t, "type": label, "basket": as_list(B), "chi": chi, "K3_paper": k3, "K3_run": str(v), "delta_paper": d, "delta_run": dd, "agrees": ok}
        out["rows"].append(row)
        if ok:
            table[(chi, B)] = (t, label)
            continue
        bad.append((t, label))
        near = [(k, diff(k[1], B)) for k, (v2, P2) in passing.items() if k[0] == chi and v2 == Fraction(k3) and delta_of(P2) == d and k not in table]
        note = f"the row as printed has K^3 = {v} and delta = {dd}"
        if near:
            k, (plus, minus) = min(near, key=lambda x: len(x[1][0]) + len(x[1][1]))
            note += f"; the search finds {show_basket(k[1])} with chi = {chi}, K^3 = {k3} and delta = {d}; it has {plus} where the row has {minus}"
            row["run_basket"] = as_list(k[1])
            table[k] = (t, label + " (as found)")
        check(A, f"CC15 Table {t}, type {label}", f"K^3 and delta of {show_basket(B)} as printed, chi = {chi}, P_2 = 0", f"K^3 = {k3}, delta = {d}", (Fraction(k3), d), (v, dd), "Reid's formula (2.1), (2.2) with P_2 = 0, in two forms; delta is the least m with P_m >= 2", note=note)
    out["bad_rows"] = bad
    nrows = len(table_rows)
    check(A, "CC15 Tables F-0 to F-2", "rows with K^3 and delta as printed", f"{nrows} rows", nrows, nrows - len(bad), "Reid's formula, each row again", note=("rows that disagree: " + ", ".join(f"{t} {l}" for t, l in bad)) if bad else "")
    # The rows against the search.
    only_table = [(k, tl) for k, tl in table.items() if k not in passing]
    for (chi, B), (t, label) in only_table:
        if (chi, B) in formal:
            v, P, f = formal[(chi, B)]
            Pd = rr_direct(B, chi, v, HIGH)
            reason = why_not(B, v, P, chi)
            note = "the search finds the basket, and this test removes it"
            if f == "Hopf" and tuple(int(x) for x in P[12:25]) == TABLE_H_5B[0] and str(v) == TABLE_H_5B[1]:
                note += f"; Table H of CC15 has the same P_12..P_24 and K^3 as type 5b and removes it with {TABLE_H_5B[2]}"
            if f == "Hopf":
                a, b = hopf_fail(P)
                if P[a] == 1 or P[b] == 1:
                    note += "; one of the two plurigenera is 1, so CC15 Property A also removes it"
            if f == "Miyaoka-Reid":
                note += "; CC15 does not use this inequality for Tables F"
            assert Pd[2:MAXM + 1] == list(P[2:MAXM + 1])
        else:
            reason = "not found by the search"
            note = ""
        check(A, f"CC15 Table {t}, type {label}", f"{show_basket(B)}, chi = {chi}, passes the tests of the run", f"listed in Table {t}", True, False, "the search with delta >= 13, then delta <= 18, Hopf, Miyaoka-Reid, P_12 > 0, P_m > 0 for 27 <= m <= 36", note=reason + "; " + note if note else reason)
    only_run = sorted([k for k in passing if k not in table], key=lambda k: (k[0], passing[k][0], as_list(k[1])))
    item_c = {}
    for chi, B in only_run:
        v, P = passing[(chi, B)]
        Pd = rr_direct(B, chi, v, HIGH)
        assert Pd[2:MAXM + 1] == list(P[2:MAXM + 1])
        neg = [m for m in range(2, HIGH + 1) if Pd[m] < 0]
        hop = [(a, b) for a in range(2, HIGH // 2 + 1) for b in range(a, HIGH + 1 - a) if Pd[a] > 0 and Pd[b] > 0 and Pd[a + b] < Pd[a] + Pd[b] - 1]
        p1224 = tuple(int(x) for x in P[12:25])
        rows_h = [h for h, (pv, k3) in TABLE_H_C.items() if pv == p1224]
        dd = delta_of(P)
        near = sorted(((diff(B, k[1]), tl) for k, tl in table.items() if k[0] == chi), key=lambda x: len(x[0][0]) + len(x[0][1]))[:1]
        rel = f"; it is {near[0][1][0]} {near[0][1][1]} with {near[0][0][1]} packed to {near[0][0][0]}" if near else ""
        if dd == 14 and v <= ITEM_C_14:
            item_c[(chi, B)] = rows_h
            if rows_h:
                h = rows_h[0]
                check(A, f"CC15 Table H, type {h}", f"{show_basket(B)}, chi = {chi}: P_12..P_24 and K^3", f"{TABLE_H_C[h][0]}, K^3 = {TABLE_H_C[h][1]}, removed by Item C", (TABLE_H_C[h][0], Fraction(TABLE_H_C[h][1])), (p1224, v), "Reid's formula; the run does not have Property C, so it compares the basket with the row of Table H", note="the search finds the basket and it passes the tests of the run" + rel)
            else:
                check(A, "CC15 Table H, Item C as in type 62a", f"{show_basket(B)}, chi = {chi}: delta = 14 and K^3 <= 1/2640", "Item C removes delta = 14 with K^3 = 1/2640 (type 62a)", True, True, "Property C depends only on m_0 = delta and K^3; this basket has no row of its own in Table H", note=f"K^3 = {v}, P_12..P_24 = {p1224}" + rel)
            continue
        check(A, "CC15 Tables F-0 to F-2", f"the run finds {show_basket(B)}, chi = {chi}, K^3 = {v}, delta = {dd}, and it passes the tests", "not in Tables F or Table H", False, True, "the search with delta >= 13 and the tests of the run", note=f"P_12..P_24 = {p1224}; " + (f"P_m >= 0 for 2 <= m <= {HIGH}" if not neg else f"P_m < 0 for m = {neg[0]}") + "; " + (f"the Hopf inequality holds for a + b <= {HIGH}" if not hop else f"the Hopf inequality fails at {hop[0]}") + f"; sum n (r - 1/r) = {mr_sum(B)} >= {24 * chi}; the values are recomputed with the second form of Reid's formula" + rel + "; the run has no Property C, so it cannot tell if Property C removes it, but Table F-2 keeps rows with delta = 14 and K^3 as small as 1/1680")
    out["only_table"] = only_table
    out["only_run"] = only_run
    out["item_c"] = item_c
    found_rows = len([k for k in table if k in passing])
    check(A, "CC15 Tables F-0 to F-2", "rows that the search finds and that pass the tests of the run", f"{nrows} rows", nrows, found_rows, "the search with delta >= 13, then delta <= 18, Hopf, Miyaoka-Reid, P_12 > 0, P_m > 0 for 27 <= m <= 36; a row that disagrees as printed is counted if the search finds a basket with the same chi, K^3 and delta", note=f"{len(only_table)} rows are removed by a test of the run; the run finds {len(only_run)} baskets that the tables do not list, {len(item_c)} of them with delta = 14 and K^3 <= 1/2640")
    # Theorem 5.1 (1) to (5) and Corollary 5.2 on the baskets that are left: pass the tests and are not removed by Item C.
    S = {k: passing[k] for k in passing if k not in item_c}
    out["left"] = S
    byd = {}
    for (chi, B), (v, P) in S.items():
        byd.setdefault(delta_of(P), []).append((chi, B, v))
    lab = {(chi, of_list(e)): l for t, l, e, chi, k3, d in table_rows}
    named = lambda L: sorted(lab.get((chi, B), show_basket(B)) for chi, B, v in L)  # noqa: E731
    check(A, "CC15 Theorem 5.1", "values of delta of the baskets that are left", "13, 14, 15, 18 (not 16, 17)", [13, 14, 15, 18], sorted(byd), "the baskets that pass the tests of the run and are not removed by Item C")
    check(A, "CC15 Theorem 5.1 (1)", "baskets with delta = 18", "only B_2a, chi = 2, K^3 = 1/1170", (["2a"], [2], [Fraction(1, 1170)]), (named(byd.get(18, [])), sorted({c for c, B, v in byd.get(18, [])}), sorted({v for c, B, v in byd.get(18, [])})), "as above")
    check(A, "CC15 Theorem 5.1 (5)", "baskets with delta = 13", "only B_41, chi = 2, K^3 = 1/252", (["41"], [2], [Fraction(1, 252)]), (named(byd.get(13, [])), sorted({c for c, B, v in byd.get(13, [])}), sorted({v for c, B, v in byd.get(13, [])})), "as above")
    for d, tname, low in ((15, "F-1", Fraction(1, 1386)), (14, "F-2", Fraction(1, 1680))):
        L = byd.get(d, [])
        check(A, f"CC15 Theorem 5.1 ({18 - d})", f"least K^3 with delta = {d}", f"K^3 >= {low}", low, min(v for c, B, v in L) if L else None, "as above")
        inF = sum(1 for chi, B, v in L if table.get((chi, B), ("",))[0] == tname)
        check(A, f"CC15 Theorem 5.1 ({18 - d})", f"baskets with delta = {d} that are in Table {tname}", f"all ({len(L)} baskets left)", len(L), inF, "as above")
    vmin = min(v for v, P in S.values())
    at = sorted((chi, lab.get((chi, B), show_basket(B))) for (chi, B), (v, P) in S.items() if v == vmin)
    check(A, "CC15 Corollary 5.2", "least K^3 with delta >= 13, and where", "1/1680 at B_7a and B_36a, chi = 2, P_2 = 0", (Fraction(1, 1680), [(2, "36a"), (2, "7a")]), (vmin, at), "the baskets that are left; with Theorem 4.1 (K^3 >= 1/1560 for delta <= 12) this gives K^3 >= 1/1680", note="Theorem 4.1 of CC15 and [MA, Theorem 1.4] are not checked")
    return out


# ---------------------------------------------------------------------------
# The run directory.

NOT_CHECKED = [
    "The geometry of both papers. Reid's plurigenus formula, the canonical packing sequence of CC10I (Lemma 2.16 and Lemma 3.6), the Miyaoka-Reid inequality, the Hopf inequalities, P_12 > 0, delta <= 18 and P_m > 0 for m >= 27 are named hypotheses of the run. The run uses them as the papers state them.",
    "Part A: Theorem 4.1 of CC15 (K^3 >= v(delta) for 2 <= delta <= 12) and [MA, Theorem 1.4]. The bound vol >= 1/1680 of Corollary 5.2 follows from the run only together with these results.",
    "Part A: Property C of CC15. The run does not have the function f(m_0). It compares each basket that only Property C removes with Table H (Item C), and it uses the bound of type 62a (delta = 14, K^3 = 1/2640) for the baskets with no row of their own.",
    "Part A: the values of chi above the range of the spec. The full search covers the chi of chi_a_full, the search up to level 12 covers the chi of chi_a_level12, and chi <= -1 has no basket with V > 0. The run has no bound on chi from above, so a larger chi is not covered.",
    "Part B: Proposition 2.1 of BDY (the reduction to p_g = q = P_2 = 0 and chi in {2, 3}) and every section after Section 3. The run checks Section 3 only: Lemma 3.1, Proposition 3.2 and the volume filters after it. The 949 and 123 baskets that are left go to the later sections, which the run does not read.",
    "Part B: the code of the ancillary files. The run reads arithmetic_bundle.json as JSON data and compares its lists with the lists of the run. It does not run arithmetic.py or any other file of the bundle.",
]

SPEC_NOTES = ""


def summary(rec, checks, cert, pa, pb):
    lines = [f"# {rec['id']}", "", rec["question"], "", f"Result: {rec['result']}.", ""]
    lines += ["## What the run does", ""]
    lines.append("The run computes baskets of 3-folds of general type with the project's own code, `lab/code/e1_baskets.py`. It uses exact arithmetic only: integers and fractions. A basket is a set of points of type 1/r(1, -1, b). The volume V and the plurigenera P_m come from Reid's plurigenus formula with chi = chi(O_X), as in (2.1) and (2.2) of Bie, Du and Yu. A packing (b,r)+(c,t) -> (b+c,r+t) with |bt - cr| = 1 lowers V by 1/(rt(r+t)) and changes P_m only for m > r + t. The run asserts these two facts for each packing that it uses.")
    lines.append("")
    lines.append("The initial basket B^(5) has points (1,2), (1,3), (2,5), (1,4) and a tail of points (1,r) with r >= 5. The run does not use the closed formulas of the papers for B^(5). It solves the four equations P_3, ..., P_6 of Reid's formula for the four counts, and then compares the solution with the closed formulas.")
    lines.append("")
    fa, fb = rec["inputs"]["chi_a_full"]
    la, lb = rec["inputs"]["chi_a_level12"]
    lines.append(f"Part A checks known results of Chen and Chen, arXiv:1302.0374 v4 (CC15). It computes K^3 and delta for each row of Tables F-0, F-1 and F-2 again. Then it searches all baskets with delta >= 13 for chi = {fa}..{fb} and P_2 in {{0, 1}}, without a lower bound on the volume. The search makes the packings in the order of their level and cuts a node when a final P_m with m <= 12 is at least 2. It compares the baskets that pass the tests with the tables. For chi = {la}..{lb} it makes the same search only up to level 12, where a point (1, 13) stands for every point (1, r) with r >= 13; if no node is left, that chi has no basket with delta >= 13. For chi <= -1 there is nothing to search: P_2 <= 1 gives V <= 2 + 6 chi < 0.")
    lines.append("")
    lines.append("Part B checks Section 3 of Bie, Du and Yu, arXiv:2611.12786 v1 (BDY), for chi = 2 and chi = 3: Lemma 3.1, the initial baskets, the packing closure of Proposition 3.2 with its final tests, and the published volume filters after it. If the spec has the bundle, the run also reads the ancillary file arithmetic_bundle.json as JSON data and compares the lists of the bundle with its own lists. It runs no code from the bundle.")
    lines.append("")
    lines += ["## The checks", ""]
    lines.append(f"{len(checks)} checks: {sum(1 for c in checks if c['agrees'])} agree, {sum(1 for c in checks if not c['agrees'])} disagree.")
    lines.append("")
    lines.append("| part | place | quantity | paper | the run | agrees |")
    lines.append("|---|---|---|---|---|---|")
    for c in checks:
        cell = lambda s: str(s).replace("|", "\\|")  # noqa: E731
        lines.append(f"| {c['part']} | {cell(c['place'])} | {cell(c['quantity'])} | {cell(c['paper'])} | {cell(c['ours'])} | {'yes' if c['agrees'] else 'no'} |")
    lines.append("")
    lines.append("checks.json has each row with its method and its note.")
    lines.append("")
    bad = [c for c in checks if not c["agrees"]]
    if bad:
        lines += ["## The disagreements", ""]
        for c in bad:
            note = f" {c['note'][0].upper()}{c['note'][1:]}." if c["note"] else ""
            lines.append(f"- Part {c['part']}, {c['place']}: {c['quantity']}. Paper: {c['paper']}. Run: {c['ours']}.{note}")
        lines.append("")
    lines += ["## Part A in numbers", ""]
    lines.append("| chi | P_2 | initial baskets | nodes | cut at V <= 0 | cut at P_m < 0 | cut at delta < 13 | delta >= 13 | pass the tests | seconds |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for (chi, p2), s in sorted(pa["stats"].items()):
        lines.append(f"| {chi} | {p2} | {s['seeds']} | {s['nodes']} | {s['cut']['volume']} | {s['cut']['negative']} | {s['cut']['delta']} | {s['formal']} | {s['fates'].get(None, 0)} | {s['seconds']} |")
    lines.append("")
    lines.append("The search up to level 12:")
    lines.append("")
    lines.append("| chi | initial baskets with P_2 = 0 | nodes | left | initial baskets with P_2 = 1 | nodes | left | seconds |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for chi in sorted({c for c, p2 in pa["s12"]}):
        t0, t1 = pa["s12"][(chi, 0)], pa["s12"][(chi, 1)]
        lines.append(f"| {chi} | {t0['seeds']} | {t0['nodes']} | {t0['left']} | {t1['seeds']} | {t1['nodes']} | {t1['left']} | {round(t0['seconds'] + t1['seconds'], 1)} |")
    lines.append("")
    lines.append("certificate.json gives, for each basket with delta >= 13, the first test that removes it or its volume. " + cert["part_a"]["text"])
    lines.append("")
    lines += ["## Part B in numbers", ""]
    lines.append("| chi | initial | visited | negative P_m | final rows | least V | at | removed by the filters | left | seconds |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for x in rec["inputs"]["chi_b"]:
        r = pb[x]
        lines.append(f"| {x} | {len(r['seeds'])} | {len(r['seen'])} | {len(r['negative'])} | {len(r['rows'])} | {r['vmin']} | {', '.join(r['vmin_at'])} | {sum(r['hist'].values())} | {len(r['kept'])} | {r['seconds']} |")
    lines.append("")
    lines += ["## The certificate", ""]
    lines.append("certificate.json is the basket certificate of spec 13.5. It names the hypotheses, the rules of the search, the initial baskets, the baskets pruned at a negative P_m with the degree m, and each final basket with its volume and the first test or filter that removes it. Lean can check each item with `norm_num` or `decide`: the plurigenera are integers given by a finite sum. The closure itself is not in the certificate: a checker makes it again from the initial baskets and the rules. No Lean file checks it yet.")
    lines.append("")
    lines += ["## What the run does not check", ""]
    for s in NOT_CHECKED:
        lines.append(f"- {s}")
    lines.append("")
    lines += ["## Notes", "", SPEC_NOTES, ""]
    lines += ["## What the run does not do", ""]
    lines.append("- It is a check of numbers, not a proof. Only a certificate that Lean checks makes a theorem (spec 13.5).")
    lines.append("- An agreement does not check the claim. The claim parts stay proposed until a Lean check passes, and the letter to the authors (spec 14.4) is a draft.")
    lines.append("- It runs in python3 with the standard library only, not in a container with pinned images, and it uses no network. The record gives the sha256 of the spec, the script and each output, so a rerun can be compared with this run.")
    return "\n".join(lines) + "\n"


def certificate(pa, pb, chis_a, chis_b):
    hyps = [
        "ReidPlurigenus: for a minimal 3-fold X of general type with basket B, chi = chi(O_X) and m >= 2, P_m(X) and K_X^3 are given by (2.1) and (2.2) of BDY",
        "CanonicalSequence: [CC10I, Lemma 2.16] the basket of X is made from B^(5) by a finite sequence of prime packings of level >= 6, and B^(5) is given by P_2, ..., P_7 and chi ([CC10I, (3.6) to (3.8)])",
        "PruneSafe: [CC10I, Lemma 3.6] a packing does not raise V or any P_m",
        "MiyaokaReid: sum n_(b,r) (r - 1/r) >= 24 chi",
        "Hopf: P_(a+b) >= P_a + P_b - 1 when P_a, P_b > 0",
        "Nonvanishing: P_12 > 0 and P_m > 0 for m >= 27, and delta <= 18 ([CC10I, Theorem 4.10], [CC10II, Theorem 1.1], as cited by BDY)",
        "CC15Thm41: K^3 >= v(delta) for 2 <= delta <= 12, with v(8..12) = 1/504, 1/675, 3/2750, 1/1188, 1/1560 (CC15 Theorem 4.1)",
        "CC15Cor33: (3.4) of BDY, Corollary 3.3 of CC15",
        "CC15ItemC: Property C of CC15 Section 5 as used in Table H type 62a: a basket with delta = 14 and K^3 <= 1/2640 is not geometric",
        "Normality: [CC10I, Lemma 4.11]: P_m = P_n = P_lcm(m,n) = 1 forces P_gcd(m,n) > 0",
    ]
    ca = {"text": "", "rules": "delta >= 13 search: V > 0, P_m >= 0 for 2 <= m <= 36, P_m <= 1 for 2 <= m <= 12, packings in the order of their level; then delta <= 18, Hopf, Miyaoka-Reid, P_12 > 0, P_m > 0 for 27 <= m <= 36; then Item C of CC15 as used in Table H (delta = 14 and K^3 <= 1/2640). The search up to level 12: the same rules with packings of level <= 12 only and (1, 13) for every (1, r) with r >= 13", "chi": chis_a, "baskets": []}
    for (chi, p2, B), (v, P, f) in sorted(pa["found"].items(), key=lambda kv: (kv[0][0], kv[0][1], kv[1][0], as_list(kv[0][2]))):
        if f is None and (chi, B) in pa["item_c"]:
            f = "CC15 Item C (Table H " + (pa["item_c"][(chi, B)] or ["62a, by K^3"])[0] + ")"
        ca["baskets"].append({"chi": chi, "P2": p2, "basket": as_list(B), "volume": str(v), "delta": delta_of(P), "removed_by": f})
    ca["level12"] = [{"chi": chi, "P2": p2, "initial": t["seeds"], "nodes": t["nodes"], "left": t["left"]} for (chi, p2), t in sorted(pa["s12"].items())]
    ca["table_f"] = pa["rows"]
    left = [b for b in ca["baskets"] if b["removed_by"] is None]
    vmin = min(Fraction(b["volume"]) for b in left) if left else None
    ca["text"] = f"{len(ca['baskets'])} baskets have delta >= 13; {len(left)} pass the tests and are not removed by Item C, and the least volume among them is {vmin}."
    cb = {"rules": "BDY (3.3) with floor 1/1680; final tests of Section 3; then CC15 Theorem 4.1, CC15 Corollary 3.3 and CC10I Lemma 4.11", "chi": {}}
    for x in chis_b:
        r = pb[x]
        negs = []
        for B in sorted(r["negative"], key=as_list):
            v, P = r["seen"][B]
            negs.append({"basket": as_list(B), "m": next(m for m in range(2, MAXM + 1) if P[m] < 0)})
        dele = dict(r["deleted"])
        rows = []
        for B, v, P in r["rows"]:
            i = r["ids"][B]
            rows.append({"id": i, "basket": as_list(B), "volume": str(v), "delta": delta_of(P), "removed_by": dele.get(i)})
        cb["chi"][str(x)] = {
            "initial": [{"basket": as_list(s["basket"]), "volume": str(s["volume"]), "P3_to_P7": list(s["P3_to_P7"])} for s in r["seeds"]],
            "visited": len(r["seen"]), "negative": negs, "final_tests": {("pass" if k is None else k): n for k, n in sorted(r["fate"].items(), key=lambda kv: str(kv[0]))},
            "rows": rows,
        }
    return {
        "claim": "arXiv:2611.12786v1, Section 3 (BDY1, BDY2); arXiv:1302.0374v4, Theorem -13 and Corollary V",
        "node": None,
        "hypotheses": hyps,
        "part_a": ca,
        "part_b": cb,
        "lean": "norm_num for V and P_m of each basket (finite sums of rationals); decide for the counts and the tests. The closure is made again by a checker from the initial baskets and the rules. The hypotheses are named Props (spec 13.5).",
    }


def main(argv):
    global SPEC_NOTES
    force = "-force" in argv
    args = [a for a in argv if a != "-force"]
    bundle = None
    if "-bdy" in args:
        i = args.index("-bdy")
        bundle = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1:
        print("usage: python3 -I lab/code/e1_baskets.py [-force] [-bdy arithmetic_bundle.json] lab/specs/e1-baskets.yaml", file=sys.stderr)
        return 2
    spec_path = args[0]
    data = open(spec_path, "rb").read()
    text = data.decode("utf-8")
    if not re.search(r"^name: " + NAME + r"$", text, re.M):
        print(f"{spec_path}: the spec is not {NAME}", file=sys.stderr)
        return 2

    def ints(k):
        m = re.search(r"^\s+" + k + r":\s*\[([0-9, -]+)\]", text, re.M)
        return [int(x) for x in m.group(1).split(",")]

    inputs = {"chi_a_full": ints("chi_a_full"), "chi_a_level12": ints("chi_a_level12"), "chi_b": ints("chi_b")}
    assert len(inputs["chi_a_full"]) == 2 and len(inputs["chi_a_level12"]) == 2
    chis_a = list(range(inputs["chi_a_full"][0], inputs["chi_a_full"][1] + 1))
    chis_12 = list(range(inputs["chi_a_level12"][0], inputs["chi_a_level12"][1] + 1))
    m = re.search(r"^\s+bdy_bundle_sha256:\s*(\S+)", text, re.M)
    want = m.group(1) if m else None
    if bundle:
        got = hashlib.sha256(open(bundle, "rb").read()).hexdigest()
        if want and got != want:
            print(f"{bundle}: the sha256 {got} is not the sha256 {want} of the spec", file=sys.stderr)
            return 2
        inputs["bdy_bundle_sha256"] = got
    question = re.search(r"^question: (.*)$", text, re.M).group(1)
    node = re.search(r"^node: (\S+)", text, re.M).group(1)
    node = None if node == "null" else node
    SPEC_NOTES = re.search(r"^notes: (.*)$", text, re.M).group(1)
    spec_hash = hashlib.sha256(data).hexdigest()
    script = os.path.relpath(os.path.abspath(__file__), os.getcwd())
    script_hash = hashlib.sha256(open(__file__, "rb").read()).hexdigest()

    start = datetime.now(timezone.utc).replace(microsecond=0)
    t0 = time.monotonic()
    pa = part_a(chis_a, chis_12, TABLE_F)
    pb = part_b(inputs["chi_b"], bundle)
    cert = certificate(pa, pb, chis_a, inputs["chi_b"])
    wall = round(time.monotonic() - t0, 3)
    bad = [c for c in CHECKS if not c["agrees"]]
    if bad:
        result = f"mismatch: {len(bad)} of {len(CHECKS)} numbers disagree with the papers"
    else:
        result = f"agrees: the {len(CHECKS)} numbers that the run computes agree with the papers"

    rid = f"{start.strftime('%Y-%m-%d')}-{NAME}-{spec_hash[:8]}"
    runs = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(spec_path))), "runs")
    out = os.path.join(runs, rid)
    if os.path.exists(out) and not force:
        print(f"the run {out} exists; use -force to replace it", file=sys.stderr)
        return 1
    os.makedirs(out, exist_ok=True)
    rec = {
        "id": rid, "name": NAME, "experiment": "E1", "question": question,
        "spec": "lab/specs/" + os.path.basename(spec_path), "spec_sha256": spec_hash, "node": node,
        "tool": "python3", "tool_version": platform.python_version(), "script": script.replace(os.sep, "/"), "script_sha256": script_hash,
        "container": "none", "network": False, "seed": 0, "host": f"{sys.platform}/{platform.machine()}",
        "started": start.strftime("%Y-%m-%dT%H:%M:%SZ"), "wall_seconds": wall, "result": result,
        "mismatches": len(bad), "gaps": 0, "checks": len(CHECKS), "partial": 0, "inputs": inputs, "files": {},
    }
    files = {
        "checks.json": (json.dumps(CHECKS, indent=2, ensure_ascii=False) + "\n").encode(),
        "certificate.json": (json.dumps(cert, ensure_ascii=False, separators=(",", ":")) + "\n").encode(),
    }
    files["summary.md"] = summary(rec, CHECKS, cert, pa, pb).encode()
    for n, b in files.items():
        with open(os.path.join(out, n), "wb") as f:
            f.write(b)
        rec["files"][n] = hashlib.sha256(b).hexdigest()
    with open(os.path.join(out, "record.json"), "w", encoding="utf-8") as f:
        f.write(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    print(f"{rid}: {result}")
    for c in bad:
        print(f"  disagrees: {c['part']}, {c['place']}: {c['quantity']}: paper {c['paper']}, run {c['ours']}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

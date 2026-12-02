# F5 round trip of S56 `FujitaFreeness`

- Lean name: `MinimalModel.FujitaFreeness`, in `MinimalModel/Statements/Effective.lean` of tamnd/mmp-lean. It is S56, Fujita's freeness conjecture.
- Round trip: made on 2026-12-02 at mmp-lean commit d876fa7 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Effective.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` be a normal variety (an integral, separated scheme of finite type over `k` with integrally closed stalks) that is smooth over `k` and projective (proper over `k` with an ample integral divisor), `K` a canonical divisor (`K = div(ω)` for a nonzero rational top form `ω`), `L` an integral divisor that is ample over `Spec k` (Cartier, and ample in the sense of Stacks and EGA: for each point `x` some effective `E ∼ m L` with `m > 0` misses `x` and has an affine complement; over `Spec k` this is ampleness on `X`) and `m` a natural number with `m ≥ dim X + 1`. Then `K + m L` is free: it is Cartier and each point of `X` avoids some effective divisor `K + m L + div(φ)`, so the linear system has no base point.

Literature: the round trip read the statement as Fujita's freeness conjecture (T. Fujita, On polarized manifolds whose adjoint bundles are not semipositive, Adv. Stud. Pure Math. 10 (1987), 167-178; Lazarsfeld, Positivity in Algebraic Geometry II, Section 10.4): for a smooth projective complex variety of dimension `n` and an ample line bundle `L`, `K_X + m L` is globally generated for each `m ≥ n + 1`. It named the known cases: `n = 1` (elementary), `n = 2` (Reider, Ann. of Math. 127 (1988)), `n = 3` (Ein and Lazarsfeld, J. Amer. Math. Soc. 6 (1993), and Fujita), `n = 4` (Kawamata, Math. Ann. 308 (1997)) and `n = 5` (Ye and Zhu, Adv. Math. (2020)), and the effective bounds of Angehrn and Siu, Heier, Helmke, and Ghidelli and Lacini.

Comparison: the smooth projective variety, the canonical divisor, the ample Cartier divisor, the bound `m ≥ dim X + 1` and the conclusion that `K + m L` is free agree with the reading of the docstring. Caveats: (1) the field is any algebraically closed field of characteristic zero in place of `ℂ`, which is equivalent by the Lefschetz principle; (2) the statement quantifies over each canonical divisor, which is harmless, since they are linearly equivalent and freeness depends only on the class; (3) divisors that are Cartier in place of line bundles, which is the same on a smooth `X`; (4) free is "each point avoids an effective member of the linear system", which is global generation of `O(D)`, and the points of the scheme may be taken in place of the closed points, since a base locus is closed; (5) only the freeness half of Fujita's conjectures, as the name says, and not very ampleness for `m ≥ n + 2`.

Verdict: Matches: Fujita's freeness conjecture over an algebraically closed field of characteristic zero, with Cartier divisors in place of line bundles. It is open in dimension at least 6.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `ordAt` uses `Scheme.ord` from a file that it did not read, and it assumed the usual valuation at a point of codimension one, with zeros counted positively; a different sign or a junk value would change `IsDivOn`, `IsCartier`, `IsFree` and the canonical divisor together; `PrimeDivisor` (`coheight x = 1`) is right with the specialisation order on the points, which agrees with `Curve` (`height c = 1`) (see the shared conventions); `NormalVariety.dim` has a default value of zero that a non-empty variety does not reach; `CanonicalDivisor` uses `X.dim` as the degree of the exterior power, which is right since the transcendence degree of `k(X)` is `dim X`; `IsProjective` is partly redundant once an ample `L` is given, and the part that matters, properness, is there.

## The intended statement

The docstring at mmp-lean commit d876fa7. The model that wrote the round trip did not see it.

> S56, Fujita's freeness conjecture. Let `X` be a smooth projective variety, `K` a canonical divisor of `X` and `L` an ample Cartier divisor. Then `K + m L` is free for each `m ≥ dim X + 1`. It is known in dimension at most 5. OpenAI 038 claims the full conjecture (claim C8 of spec 01.3). The class stays `open` until experts accept a proof.

The Lean statement at mmp-lean commit d876fa7:

```lean
def FujitaFreeness [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ X : NormalVariety k, X.IsSmooth → IsProjective X → ∀ (K : CanonicalDivisor X) (L : Divisor ℤ X),
    IsRelAmple L X.str → ∀ m : ℕ, X.dim + 1 ≤ m → IsFree (K.K + (m : ℤ) • L)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Fujita (Adv. Stud. Pure Math. 10 (1987)) and Lazarsfeld, Positivity II, Section 10.4, the form of the conjecture: smooth projective `X`, ample `L` and `m ≥ dim X + 1`.
- [ ] Caveat (1): the field is any algebraically closed field of characteristic zero. Confirm that the source over `ℂ` is equivalent to it.
- [ ] Confirm the known cases that the docstring gives (dimension at most 5) with the papers that the round trip named.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.FujitaFreeness F5=true
```

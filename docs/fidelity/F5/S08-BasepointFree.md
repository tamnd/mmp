# F5 round trip of S08 `BasepointFree`

- Lean name: `MinimalModel.BasepointFree`, in `MinimalModel/Statements/Foundations.lean` of tamnd/mmp-lean. It is S08, the base point free theorem.
- Round trip: made on 2026-12-02 at mmp-lean commit 02061a1 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Foundations.lean`, `Basic.lean`, `Curves.lean` and `Cohomology.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel`: a projective normal variety `X` (proper over `Spec k`, with an integral Cartier divisor that is ample in the sense of EGA: each point `x` has an effective `E` linearly equivalent to a positive multiple of it, with `x` not on `E` and the complement of `E` affine), a canonical divisor `K`, the divisor of a nonzero rational top form, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`, which give the degree of `𝒪(D)` on each curve for an integral Cartier `D` and are linear on `ℝ`-Cartier divisors. Assume that `(X, Δ)` is klt (each coefficient of `Δ` is less than one and each log discrepancy over a divisorial valuation is positive), that `D` is an integral Weil divisor that is Cartier and nef (`D · C ≥ 0` for each curve `C`), and that for a real `a > 0` the divisor `a D - (K + Δ)` is nef and big, where big means `ℝ`-linearly equivalent to a positive combination of ample integral divisors plus an effective divisor. Then there is `b₀` such that `b D` is free for each natural `b ≥ b₀`: `b D` is Cartier and each point `x` has an effective `E` linearly equivalent to `b D` with `x` not on `E`, so `|b D|` has no base point.

Literature: the round trip named the base point free theorem of Kawamata and Shokurov, Kollár and Mori (1998), Theorem 3.3, and Kawamata, Matsuda and Matsuki (1987), Theorem 3-1-1, with a proper klt pair, `Δ` an effective `ℚ`-divisor, `D` a nef Cartier divisor with `a D - (K + Δ)` nef and big for some `a > 0`, and the conclusion that `|b D|` is free for each `b` large enough. It said that the version with an `ℝ`-boundary is standard and follows by a perturbation, and was not sure of a theorem number for it.

Comparison: the klt pair, the nef Cartier divisor `D`, the hypothesis that `a D - (K + Δ)` is nef and big, and the conclusion agree. Caveats: (i) `Δ` has real coefficients and `a` is real, where KM98 takes a `ℚ`-divisor; this is stronger but true, by the perturbation that the docstring names: write `a D - (K + Δ)` as an ample plus an effective `E`, replace `Δ` by `Δ + ε E`, so that the difference is ample, and approximate by a rational boundary and a rational `a`, since klt and ample are open conditions; (ii) nef is measured with the intersection data `I` of the model, which agree with the intersection numbers on every divisor that the statement tests, since each is `ℝ`-Cartier; (iii) `X` is projective, where KM98 allows proper, which is the setting of the program; (iv) `b = 0` gives the free divisor `0`, which is harmless.

Verdict: Faithful with caveats: KM98 Theorem 3.3 for projective `X`, with an `ℝ`-boundary and a real `a`, which follows from the `ℚ` case by a perturbation.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning under the hypotheses of the statement: `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IntersectionData` (`Basic.lean`) is free on divisors that are not `ℝ`-Cartier, and if no such data existed the statement would be empty, but it exists for a projective `X`; `IsDivisorial` (`Basic.lean`) uses the subtraction of natural numbers in `dim X - 1`, which matters only in dimension zero; `IsKlt` (`Basic.lean`) has a redundant bound on the coefficients; in `IsBig` (`Basic.lean`) the effective part is `ℝ`-Cartier, since it is `ℝ`-linearly equivalent to an `ℝ`-Cartier divisor; `LogDiscrepancyIs` (`Basic.lean`) is a relation, with a unique value since the top forms over a divisorial valuation ring are free of rank one.

## The intended statement

The docstring at mmp-lean commit 02061a1. The model that wrote the round trip did not see it.

> S08, the base point free theorem (KM98 Theorem 3.3). Let `(X, Δ)` be a projective klt pair, and let `D` be a nef Cartier divisor such that `a D - (K + Δ)` is nef and big for some real `a > 0`. Then the linear system `|b D|` is free for each large `b`. So `D` is semiample. KM98 takes a boundary with rational coefficients. The case of real coefficients follows from it by a small change of `Δ`.

The Lean statement at mmp-lean commit 02061a1:

```lean
def BasepointFree [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsKlt A.P → ∀ D : Divisor ℤ A.X, IsCartier D → IsNef A.I D.toReal →
    ∀ a : ℝ, 0 < a → IsNef A.I (a • D.toReal - A.P.KΔ) → IsBig (a • D.toReal - A.P.KΔ) →
      ∃ b₀ : ℕ, ∀ b : ℕ, b₀ ≤ b → IsFree ((b : ℤ) • D)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with KM98 Theorem 3.3 that it takes a klt pair with `Δ` a `ℚ`-divisor, a nef Cartier divisor `D` and a real or rational `a > 0` with `a D - (K + Δ)` nef and big, and that it concludes that `|b D|` is free for each `b` large enough.
- [ ] Caveat (i), which the docstring also names: `Δ` has real coefficients and `a` is real. Confirm that the perturbation of the round trip gives this case from KM98 3.3.
- [ ] `IsFree` asks for each point an effective divisor linearly equivalent to `b D` that misses it (`Basic.lean`). Confirm that this is that `|b D|` has no base point.
- [ ] `IsBig` is an `ℝ`-linear equivalence to an ample `ℝ`-divisor plus an effective one. Confirm that this is bigness for the `ℝ`-Cartier divisor `a D - (K + Δ)` (Kodaira's lemma).
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.BasepointFree F5=true
```

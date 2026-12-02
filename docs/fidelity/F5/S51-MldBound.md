# F5 round trip of S51 `MldBound`

- Lean name: `MinimalModel.MldBound`, in `MinimalModel/Statements/Boundedness.lean` of tamnd/mmp-lean. It is S51, Shokurov's conjecture on the upper bound of minimal log discrepancies.
- Round trip: made on 2026-12-02 at mmp-lean commit d876fa7 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Boundedness.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` be a normal variety (an integral, separated scheme of finite type over `k` with integrally closed stalks), `P` a pair on `X` (a canonical divisor `K = div(ω)` of a rational top form and an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, with no bound on the coefficients and no hypothesis that the pair is lc) and `x` a closed point of `X`. Then (a) `mld(x; X, Δ) ≤ dim X` in `WithBot ℝ`, and (b) if `mld(x; X, Δ) = dim X`, then `X` is smooth at `x` (some open neighbourhood of `x` is smooth over `k`) and `x` is not in the support of `Δ` (the union of the closures of the prime divisors with a nonzero coefficient). Here `mld P x` is `⊥` if some divisorial valuation with centre `x` has a negative log discrepancy, and otherwise the real `sInf` of the log discrepancies `a(v) = 1 + ord_v(ω) - Σ rᵢ ord_v(hᵢ)` over the divisorial valuations `v` with centre `x`, where `K + Δ = Σ rᵢ div(hᵢ)` near the centre; the round trip noted that this is the usual `a(E, X, Δ) = 1 + ord_E(K_Y - f*(K + Δ))`.

Literature: the round trip read the statement as Shokurov's conjecture on the upper bound of minimal log discrepancies (V. V. Shokurov, Problems about Fano varieties, in Birational Geometry of Algebraic Varieties: Open Problems, Katata, 1988), stated and proved for toric varieties by Ambro (On minimal log discrepancies, Math. Res. Lett. 6 (1999), 573-580): for a log pair `(X, B)` and a point `x` of codimension `d`, `mld(x; X, B) ≤ d`, with equality if and only if `X` is smooth at `x` and `x ∉ Supp B`. It said that the conjecture is known in dimension at most 2 and for toric varieties, and believed, without checking the attribution, that dimension 3 is settled too.

Comparison: the pair, the bound by the dimension and the conclusion at equality agree with the reading of the docstring. Caveats: (1) only closed points, where the codimension is `dim X`, which is the main case of the conjecture for each point of codimension `d`; (2) only the direction "equality gives smooth and `x ∉ Supp Δ`", since the converse is an elementary theorem; (3) no hypothesis that the pair is lc, which is not needed, since a pair that is not lc at `x` has `mld = ⊥ ≠ dim X`; (4) on a curve the usual mld of a pair that is not lc can be a negative number `1 - d`, where Lean gives `⊥`, and both satisfy the statement in the same way; (5) `sInf` in place of a minimum, which gives the right value, since the set is non-empty for a closed point in dimension at least one (blow up `x`) and bounded below by zero; in dimension zero the set is empty and `sInf ∅ = 0 = dim X`, and `X = Spec k` is smooth with `Δ = 0`, so the statement still holds; (6) `x ∉ Supp Δ` is the same as `Δ = 0` near `x`; (7) the field is algebraically closed of characteristic zero.

Verdict: Matches with minor differences: Shokurov's upper bound of minimal log discrepancies at closed points, with the half "equality forces smoothness and `x` outside the boundary". Leaving out the points that are not closed, the easy converse and the negative values on curves does not weaken the conjecture.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `mld` has the junk value `sInf ∅ = 0` when no divisorial valuation has centre `x`, which for a closed point happens only in dimension zero, where it gives the right value; `LogDiscrepancyIs` is a relation, and it checked that it is single-valued (two representations `Σ rᵢ div(hᵢ)` that agree near the centre give the same `Σ rᵢ ord_v(hᵢ)`, by a `ℚ`-basis of the coefficients and normality, and the centre is unique since `X` is separated) and that a value exists for each valuation with a centre, since `K + Δ` is `ℝ`-Cartier; `FormOrd` needs the forms over the valuation ring to make a free module of rank one, which is true for a divisorial valuation in characteristic zero; `IsDivisorial` truncates `X.dim - 1` in `ℕ`, which matters only in dimension zero, where it gives no valuation; `NormalVariety.dim` has default values that do not matter for a non-empty variety.

## The intended statement

The docstring at mmp-lean commit d876fa7. The model that wrote the round trip did not see it.

> S51, the mld bound (Shokurov; Conjecture 3.18 of spec 03). Let `(X, Δ)` be a pair and `x` a closed point of `X`. Then `mld(x; X, Δ) ≤ dim X`. Equality holds only if `X` is smooth at `x` and `x` is not in the support of `Δ`. This is open in general.

The Lean statement at mmp-lean commit d876fa7:

```lean
def MldBound [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ (X : NormalVariety k) (P : Pair X) (x : X.toScheme), IsClosed ({x} : Set X.toScheme) →
    mld P x ≤ ((X.dim : ℝ) : WithBot ℝ) ∧
      (mld P x = ((X.dim : ℝ) : WithBot ℝ) → X.IsSmoothAt x ∧ x ∉ P.Δ.supp)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Shokurov (Katata, 1988) and Ambro (Math. Res. Lett. 6 (1999)) the form of the conjecture: the bound by the codimension and the converse at equality. The round trip named both; the docstring cites Conjecture 3.18 of spec 03.
- [ ] Caveat (1): the statement is for closed points only. Confirm that the case of a point of codimension `d` that is not closed is not needed, or record the difference.
- [ ] Caveat (2): only the direction "equality gives smooth and `x ∉ Supp Δ`" is stated. Confirm that the converse is a theorem and that leaving it out is harmless.
- [ ] Caveat (4): on a curve a pair that is not lc has `mld = ⊥` in Lean. Confirm that the convention of the source does not change the statement.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.MldBound F5=true
```

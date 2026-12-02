# F5 round trip of S53 `BAB`

- Lean name: `MinimalModel.BAB`, in `MinimalModel/Statements/Boundedness.lean` of tamnd/mmp-lean. It is S53, the boundedness of `ε`-lc Fano varieties (BAB) of Birkar.
- Round trip: made on 2026-12-02 at mmp-lean commit f110bc9 by a fresh model instance, which read only a copy of `Boundedness.lean`, `Enc.lean`, `Cones.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, for each `d` and each `ε > 0` there are finitely many morphisms `πᵢ : Vᵢ → Tᵢ` of normal varieties over `k`, each projective (proper, with a Cartier divisor that is ample on the preimage of each affine open set), such that for each pair model `A` (a projective normal variety `X` with a pair `(X, Δ)` and intersection data) with `dim X = d`, `(X, Δ)` `ε`-lc, and `-(K + Δ)` nef and big, there are an `i`, a closed point `t` of `Tᵢ` and an isomorphism over `k` from `X` to the fibre `Vᵢ ×_{Tᵢ} Spec κ(t)`. `ε`-lc asks the coefficients of `Δ` to be at most `1 - ε` and the log discrepancy of each divisorial valuation to be at least `ε`. Nef asks `D · C ≥ 0` for each curve, a point of height one, with the true degree on Cartier divisors. Big asks `D ∼_ℝ A + E` with `A` ample, a positive combination of ample Cartier divisors, and `E ≥ 0`.

Literature: the round trip read the statement as C. Birkar, Singularities of linear systems and boundedness of Fano varieties, Ann. of Math. 193 (2021), 347-405, Theorem 1.1, with the bounded families of C. Birkar, Anti-pluricanonical systems on Fano varieties, Ann. of Math. 190 (2019), Section 2: finitely many projective morphisms `Vⁱ → Tⁱ` of varieties such that each `X` is isomorphic to a fibre `Vⁱ_t` over a closed point.

Comparison: the `ε`-lc condition and the boundary, nef and big, the dimension, the closed points, the scheme-theoretic fibres and the isomorphism over `k` agree with the reading of the docstring, and the family depends only on `(d, ε)`. Caveats: (1) `Vᵢ` and `Tᵢ` are normal and integral, which is formally stronger than Birkar's varieties, and the same by a stratification of each `Tᵢ` into pieces over which the family is flat with normal integral fibres, as the docstring says; (2) the projective morphisms are those of EGA, with a relatively ample Cartier divisor, in place of quasi-projective ones, which is harmless; (3) `Tᵢ` is separated of finite type, not asked to be quasi-projective; (4) the coefficient clause of `ε`-lc is redundant.

Verdict: Matches with minor differences: normal integral `Vᵢ` and `Tᵢ`, EGA-style projective morphisms, and a base that is not asked to be quasi-projective. None changes the mathematical content.

The round trip also listed definitions that it found suspicious, and said that none is clearly wrong: the intersection numbers are junk on divisors that are not `ℝ`-Cartier, which is harmless since `-(K + Δ)` is `ℝ`-Cartier; the coefficient clause of `IsEpsLc` is redundant; the direction of the order on the points, for heights and coheights, was not confirmed without Mathlib (see the shared conventions); the hypotheses can be met, by `ℙ^d` with `Δ = 0` and `ε ≤ 1`, and are empty for `ε > 1` and `d ≥ 1`, as in the literature. In dimension 0, `X = Spec k` has no divisorial valuation, and `Spec k → Spec k` serves as the family.

## The intended statement

The docstring at mmp-lean commit f110bc9. The model that wrote the round trip did not see it.

> S53, BAB (C. Birkar, Singularities of linear systems and boundedness of Fano varieties, Ann. of Math. 193 (2021), arXiv:1609.05543, Theorem 1.1; Theorem 3.19 of spec 03). Let `d` be a natural number and `ε > 0`. Then the projective varieties `X` such that `(X, B)` is `ε`-lc of dimension `d` for some boundary `B`, and `-(K + B)` is nef and big, form a bounded family.
>
> Bounded is Birkar 2.8: there are finitely many projective morphisms `Vⁱ → Tⁱ` of varieties such that each such `X` is isomorphic to the fibre `Vⁱ_t` over a closed point `t ∈ Tⁱ`. The isomorphism is over `k`.
>
> What the Lean form changes:
> * The varieties `Vⁱ` and `Tⁱ` are normal varieties here. This is no loss. Stratify each `Tⁱ` into finitely many locally closed integral pieces over which `Vⁱ` is flat (generic flatness) and the fibres are normal and integral or not (the set of such fibres is constructible), keep the pieces of the second kind, and normalize them. The fibres over closed points do not change, since `k` is algebraically closed. A flat family with normal integral fibres over a normal base is normal and integral.
> * The boundary `B` is the boundary of a pair of the tree, so `K + B` is `ℝ`-Cartier, as Birkar asks. An `ε`-lc pair has coefficients at most `1 - ε`, so `B` is a boundary.

The Lean statement at mmp-lean commit f110bc9:

```lean
def BAB [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ (d : ℕ) (ε : ℝ), 0 < ε →
    ∃ (N : ℕ) (V T : Fin N → NormalVariety k) (π : ∀ i, (V i).toScheme ⟶ (T i).toScheme),
      (∀ i, π i ≫ (T i).str = (V i).str ∧ IsProjectiveHom (X := V i) (π i)) ∧
      ∀ A : PairModel k, A.X.dim = d → IsEpsLc ε A.P → IsNef A.I (-A.P.KΔ) → IsBig (-A.P.KΔ) →
        ∃ (i : Fin N) (t : (T i).toScheme), IsClosed ({t} : Set (T i).toScheme) ∧
          ∃ e : A.X.toScheme ≅ (π i).fiber t, e.hom ≫ (π i).fiberι t ≫ (V i).str = A.X.str
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Birkar, Ann. of Math. 193 (2021), Theorem 1.1 and with the definition of a bounded family (the docstring cites Birkar 2.8; the round trip cites Section 2 of Ann. of Math. 190 (2019) from memory) that the statement is the one of the source.
- [ ] Caveat (1): confirm the stratification argument of the docstring, that normal integral `Vᵢ` and `Tᵢ` are no loss.
- [ ] Caveat (3): confirm that a base `Tᵢ` separated of finite type in place of quasi-projective gives the same notion of bounded family.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.BAB F5=true
```

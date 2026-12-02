# F5 round trip of `ToricMMP`

- Lean name: `MinimalModel.ToricMMP`, in `MinimalModel/Statements/ToricMMP.lean` of tamnd/mmp-lean. It is S39, the toric minimal model program.
- Round trip: made on 2026-12-02 at mmp-lean commit c37fa4d by a fresh model instance, which read only a copy of `MinimalModel/Statements/Toric.lean`, `ToricFlip.lean`, `ToricMMP.lean` and `MinimalModel/Toric/Fan.lean`, `Wall.lean`, `Cone.lean`, `Divisor.lean`, `Program.lean` with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: For every simplicial projective fan F and every T-divisor D with rational coefficients: (a) there is no infinite chain of steps from ⟨F, D⟩; (b) for every finite chain of m steps from ⟨F, D⟩, the last model either has D_m nef, or is a toric D-Mori fibre space, or admits a further step. A toric Mori fibre space here is a complete quasi-fan T with nonzero common lineality space, F refines T, relative Picard number 1 over T, and -D ample over T.

Literature: The toric MMP for a Q-divisor D (CLS §15.4 and 15.5, Reid 1983, Matsuki, Fujino and Sato). It runs through finitely many divisorial contractions and flips and ends at a minimal model (D nef) or a Mori fibre space.

Comparison: (a) and (b) together give the literature statement. The models stay simplicial and projective, and D stays rational, along the chain. The output is "nef", defined by concavity; this is correct for complete fans. The Mori fibre space is encoded via the pullback quasi-fan, which correctly gives connected fibres and dim Y < dim X; projectivity of the base is not required. It is stated for arbitrary D rather than K_X, which is stronger and still true.

Verdict: Faithful with caveats: the termination form is split into (a) and (b), and the statement is for general D rather than K_X.

The round trip also listed definitions that it found suspicious, and said that none makes one of the four statements false: `Fan.IsNef` (`MinimalModel/Toric/Wall.lean`) asks for a globally concave support function, which is stronger than nef for fans that are not complete, and it is only used with complete fans here; `Fan.WallData` and its `degree` (`MinimalModel/Toric/Wall.lean`) depend on the choice of the relation for cones that are not simplicial, and the degree is a positive multiple of `D · C`; `IsToricStep` (`MinimalModel/Toric/Program.lean`) asks a projective base `G`, so a complete fan that is not projective has no step, and from a fan that is not simplicial the first step may also make the fan simplicial; `IsQuasiFan` (`MinimalModel/Toric/Program.lean`) has no condition of completeness, which `Refines` gives.

## The intended statement

The docstring at mmp-lean commit c37fa4d. The model that wrote the round trip did not see it.

> S39, the toric minimal model program (Reid, Decomposition of toric morphisms, 1983; Fujino and Sato, Introduction to the toric Mori theory, Michigan Math. J. 52 (2004); Matsuki, Introduction to the Mori program, Chapter 14; Cox, Little and Schenck, Toric varieties, Chapter 15). Let `F` be a complete simplicial projective fan and `D` a torus-invariant divisor with rational coefficients. Then each toric `D`-program from `(F, D)` runs and ends:
> 1. no infinite sequence of toric steps starts at `(F, D)`;
> 2. at the last model of each finite sequence of steps, `D` is nef, or the model is a toric Mori fibre space for `D`, or one more step exists.
> So each toric `D`-program ends with a minimal model (`D` nef) or a Mori fibre space. The divisor is arbitrary, as in the toric program of the sources; with `D = K` this is the `K`-program. Each step has a projective base, so each model is projective (`MinimalModel/Toric/NonProjective.lean` shows why the step needs this condition).
>
> The row of spec 06.2.2 also names the toric formula for the mld at a torus-fixed point (the minimum of a linear function on the lattice points of the cone, Ambro). That part needs the toric variety as a scheme, to compare with `mld` of `Basic.lean`, and it is not stated here.

The Lean statement at mmp-lean commit c37fa4d:

```lean
def ToricMMP : Prop :=
  ∀ (n : ℕ) (F : Fan n), F.IsSimplicialFan → F.IsProjectiveFan →
    ∀ D : F.TDivisor ℝ, (∀ ρ, D ρ ∈ Set.range ((↑) : ℚ → ℝ)) →
      (¬ ∃ model : ℕ → ToricModel n, model 0 = ⟨F, D⟩ ∧
          ∀ i, IsToricStep (model i) (model (i + 1))) ∧
      ∀ (m : ℕ) (model : ℕ → ToricModel n), model 0 = ⟨F, D⟩ →
        (∀ i < m, IsToricStep (model i) (model (i + 1))) →
        (model m).F.IsNef (model m).D ∨ IsToricMoriFibreSpace (model m) ∨
          ∃ B, IsToricStep (model m) B
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The statement is in two parts: no infinite sequence of steps, and at the last model of each finite sequence `D` is nef, or the model is a toric Mori fibre space, or one more step exists. Confirm that together they mean that each program ends with a minimal model or a Mori fibre space.
- [ ] The toric Mori fibre space `IsToricMoriFibreSpace`: a quasi-fan `T` with a cone that is not strongly convex, refined by `F`, with relative Picard number one and `-D` ample over `T`. Confirm that this is a `D`-negative contraction of fibre type, and that the base need not be projective.
- [ ] `D` is any divisor with rational coefficients, not `K`. Confirm that the sources cover this, and that with `D = K` this is the `K`-program.
- [ ] The row of spec 06.2.2 also names the toric formula for the mld, which the docstring says is not stated. Confirm that this part is left out on purpose.
- [ ] Check the cited sources: Reid 1983, Fujino and Sato 2004, Matsuki Chapter 14, CLS Chapter 15.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ToricMMP F5=true
```

# F5 round trip of `ToricTermination`

- Lean name: `MinimalModel.Toric.ToricTermination`, in `MinimalModel/Statements/ToricFlip.lean` of tamnd/mmp-lean. It is the termination of the toric program.
- Round trip: made on 2026-12-02 at mmp-lean commit c37fa4d by a fresh model instance, which read only a copy of `MinimalModel/Statements/Toric.lean`, `ToricFlip.lean`, `ToricMMP.lean` and `MinimalModel/Toric/Fan.lean`, `Wall.lean`, `Cone.lean`, `Divisor.lean`, `Program.lean` with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: For every complete fan F and every real T-divisor D, there is no infinite sequence of `IsToricStep`s starting from ⟨F, D⟩. Each step is a D-negative extremal birational contraction to a projective G, followed by B: G itself in the divisorial case, the flip in the small case.

Literature: Termination of the toric D-MMP, that is, termination of divisorial contractions and of toric flips (Reid 1983, Matsuki Ch. 14, Fujino and Sato 2004, CLS §15.5). I am not certain which of these covers arbitrary real D. The standard argument (rays fixed, finitely many simplicial fans, a monotone support function) does work for real D.

Comparison: No projectivity, simplicial or Cartier hypothesis is stated, but the first step forces F projective and D R-Cartier (-D ample over a projective G). A non-projective F makes the statement trivially true. If F is not simplicial, step 0 may be "contraction then Q-factorialization", which is a harmless extra. Mori fibre spaces are correctly excluded, since steps are birational with N unchanged.

Verdict: Faithful with caveats: the hypotheses look more general than they are, and a non-projective start is trivially fine.

The round trip also listed definitions that it found suspicious, and said that none makes one of the four statements false: `Fan.IsNef` (`MinimalModel/Toric/Wall.lean`) asks for a globally concave support function, which is stronger than nef for fans that are not complete, and it is only used with complete fans here; `Fan.WallData` and its `degree` (`MinimalModel/Toric/Wall.lean`) depend on the choice of the relation for cones that are not simplicial, and the degree is a positive multiple of `D · C`; `IsToricStep` (`MinimalModel/Toric/Program.lean`) asks a projective base `G`, so a complete fan that is not projective has no step, and from a fan that is not simplicial the first step may also make the fan simplicial; `IsQuasiFan` (`MinimalModel/Toric/Program.lean`) has no condition of completeness, which `Refines` gives.

## The intended statement

The docstring at mmp-lean commit c37fa4d. The model that wrote the round trip did not see it.

> The termination of the toric program (Fujino and Sato, Introduction to the toric Mori theory, Michigan Math. J. 52 (2004); Matsuki, Introduction to the Mori program, 14-2-7; Cox, Little and Schenck, Section 15.4). Let `F` be a complete fan and `D` a torus-invariant divisor with real coefficients. Then no infinite sequence of toric steps `IsToricStep` starts at `(F, D)`.
>
> The step is the predicate `IsToricStep` of `MinimalModel/Toric/Program.lean`, so the statement covers each sequence of steps, not only the flips of `ToricFlipExists` and the divisorial contractions. It asks neither the simpliciality of `F` nor the rationality of `D`. The first part of `MinimalModel.ToricMMP` (S39) follows from it, since a projective fan is complete.

The Lean statement at mmp-lean commit c37fa4d:

```lean
def ToricTermination : Prop :=
  ∀ (n : ℕ) (F : Fan n), F.IsComplete → ∀ D : F.TDivisor ℝ,
    ¬ ∃ model : ℕ → ToricModel n, model 0 = ⟨F, D⟩ ∧
      ∀ i, IsToricStep (model i) (model (i + 1))
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The statement asks only that `F` is complete. A step needs a projective base, so a fan that is not projective has no step and the statement is trivially true for it. Confirm that this is intended (the docstring says the statement asks neither simpliciality nor rationality).
- [ ] The steps are all the steps `IsToricStep`, flips and divisorial contractions, with any real divisor `D`. The round trip was not sure which source covers real coefficients. Check that Fujino and Sato 2004, Matsuki 14-2-7 or CLS Section 15.4 covers this generality, or record the gap (question Q-12 of the termination scope).
- [ ] From a fan that is not simplicial the first step may also make the fan simplicial. Confirm that this is harmless.
- [ ] Check the cited theorem numbers.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.Toric.ToricTermination F5=true
```

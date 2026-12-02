# F5 round trip of S37 `FanoTypeMDS`

- Lean name: `MinimalModel.FanoTypeMDS`, in `MinimalModel/Statements/Models.lean` of tamnd/mmp-lean. It is S37, the statement that Fano type varieties are Mori dream spaces.
- Round trip: made on 2026-12-02 at mmp-lean commit 29d8c84 by a fresh model instance, which read only a copy of `Models.lean`, `Cones.lean`, `Curves.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, for each pair model `A` (a projective normal variety `X` with a pair `(X, Δ)` and intersection data), if `X` is `ℚ`-factorial, `(X, Δ)` is dlt and `-(K + Δ)` is ample, then `X` is a Mori dream space for the intersection data: (a) `X` is `ℚ`-factorial; (b) a Cartier divisor that is numerically trivial has a positive multiple that is principal, so `Pic(X)_ℚ = N¹(X)_ℚ`; (c) there are finitely many semiample Cartier divisors `Sⱼ` such that an `ℝ`-Cartier divisor is nef exactly when its numerical class is a nonnegative combination of the classes of the `Sⱼ`; (d) there are finitely many projective `ℚ`-factorial `Yᵢ`, with isomorphisms of function fields that match the prime divisors on both sides, each `Yᵢ` with (c), such that the moving cone of `X` is the union of the strict pullbacks of the nef `ℝ`-Cartier classes of the `Yᵢ`. The moving cone is the convex cone, not closed, of the classes of the integral divisors with no stable base component. Intersection numbers are the true ones on the `ℝ`-Cartier divisors.

Literature: the round trip read the statement as BCHM, J. Amer. Math. Soc. 23 (2010), Corollary 1.3.2 (log Fano varieties are Mori dream spaces), in the absolute case `U = Spec ℂ`, with the definition of a Mori dream space of Y. Hu and S. Keel, Mori dream spaces and GIT, Michigan Math. J. 48 (2000), Definition 1.10.

Comparison: the projective `ℚ`-factorial variety, the pair, the ampleness of `-(K + Δ)` and the four parts of the definition of Hu and Keel agree with the reading of the docstring. Caveats: (1) the statement asks dlt where BCHM ask klt; on a `ℚ`-factorial `X`, `(X, Δ - ε ⌊Δ⌋)` is klt and `-(K + Δ) + ε ⌊Δ⌋` is still ample for a small `ε`, so the two are the same; (2) the base is `U = Spec k`, the absolute case, which is the case the definition of Hu and Keel covers; (3) `Pic(X)_ℚ = N¹(X)_ℚ` in place of "`Pic(X)` is finitely generated", the same over an algebraically closed field; (4) the moving cone is not closed, which is harmless for a Mori dream space, where the cone is rational polyhedral; (5) the semiample generators are semiample in the `ℝ`-linear sense, the same for integral Cartier divisors; (6) the field is any algebraically closed field of characteristic zero.

Verdict: Matches with minor differences: the absolute case of BCHM Corollary 1.3.2, with each part of the definition of Hu and Keel present. The differences are standard equivalences or harmless special cases.

The round trip also listed definitions that it found suspicious: `PrimeDivisor` and `Curve` depend on the direction of the order on the points (see the shared conventions); the intersection numbers are junk on divisors that are not `ℝ`-Cartier, and the moving cone uses integral divisors with no Cartier condition, which is harmless only because `X` is `ℚ`-factorial; the moving cone is not closed; `NoStableBaseComponent` allows a multiple for each prime divisor, which is standard; in dimension 0 all the conditions hold for want of prime divisors and curves, which is the trivial case.

## The intended statement

The docstring at mmp-lean commit 29d8c84. The model that wrote the round trip did not see it.

> S37, Fano type varieties are Mori dream spaces (BCHM, arXiv:math/0610203v2, Corollary 1.3.1, the absolute case). Let `X` be a projective `ℚ`-factorial variety with a dlt pair `(X, Δ)` such that `-(K + Δ)` is ample. Then `X` is a Mori dream space in the sense of Hu and Keel, Definition 1.10 (`IsMoriDreamSpace`).
>
> What the Lean form changes:
> * BCHM state the corollary for a projective morphism `π : X → U` to an affine variety `U`. This statement takes `U = Spec k`, as S35 does. Hu and Keel define a Mori dream space for a projective variety, so the absolute case is the one their definition covers.
> * The pair `(X, Δ)` of the tree asks that `K + Δ` is `ℝ`-Cartier, as BCHM do. Since `X` is `ℚ`-factorial, this is no condition.
> * The intersection numbers `A.I` are part of the model; by `dot_cartier` they are the intersection numbers of `X`.

The Lean statement at mmp-lean commit 29d8c84:

```lean
def FanoTypeMDS [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsQFactorial A.X → IsDlt A.P → IsAmple (-A.P.KΔ) → IsMoriDreamSpace A.X A.I
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with BCHM, J. Amer. Math. Soc. 23 (2010), the number of the corollary (the docstring cites Corollary 1.3.1 of arXiv:math/0610203v2, the round trip Corollary 1.3.2 of the journal version) and that it is stated for klt pairs.
- [ ] Caveat (1): confirm that dlt in place of klt is the same statement for a `ℚ`-factorial `X`, as the round trip argued.
- [ ] Caveat (4): confirm that the moving cone of Hu and Keel may be taken not closed in part (d) of Definition 1.10.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.FanoTypeMDS F5=true
```

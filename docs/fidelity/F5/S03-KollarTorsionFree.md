# F5 round trip of S03 `KollarTorsionFree`

- Lean name: `MinimalModel.KollarTorsionFree`, in `MinimalModel/Statements/Foundations.lean` of tamnd/mmp-lean. It is S03, Kollár's injectivity and torsion-freeness theorems, the conjunction of `KollarInjectivity` and `KollarTorsionFreeness`.
- Round trip: made on 2026-12-02 at mmp-lean commit ef4c03f by a fresh model instance, which read only a copy of `Foundations.lean`, `Cohomology.lean`, `Curves.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, the statement is the conjunction of two parts. Part A (`KollarInjectivity`): let `X` be a smooth projective normal variety, `K` a canonical divisor (`K = div(ω)` for a nonzero rational top form `ω`) and `L` a Cartier divisor with a positive multiple `a L` that is free (Cartier and base point free), so `L` is semiample. Let `n > 0` and `φ ≠ 0` a rational function with `n L + div φ ≥ 0`, which is a nonzero section `s` of `𝒪_X(n L)`. Then for each `m > 0` and each `q`, multiplication by `φ`, `H^q(X, 𝒪_X(K + m L)) → H^q(X, 𝒪_X(K + (m + n) L))`, is injective. Part B (`KollarTorsionFreeness`): let `X` be smooth projective, `Y` normal projective and `f : X → Y` a surjective morphism over `k`; let `Δ` be a `ℚ`-divisor with coefficients in `[0, 1)` and simple normal crossing support at each point, and `D` a Cartier divisor with `D ∼_ℚ K + Δ`. Then for each affine open set `W` of `Y`, each nonzero `a ∈ Γ(W, 𝒪_Y)` and each `i`, multiplication by `f^* a` on `H^i(f⁻¹ W, 𝒪_X(D))` is injective, where `f^* a` is asked to be nonzero and regular on `f⁻¹ W`. The sheaf `𝒪_X(D)` is the sheafification of the presheaf of rational functions `φ` with `D + div φ ≥ 0` at each prime divisor that meets the open set, and the cohomology is `Sheaf.H` of Mathlib.

Literature: the round trip read part A as Kollár's injectivity theorem, J. Kollár, Higher direct images of dualizing sheaves I, Ann. of Math. 123 (1986), Theorem 2.2: for `X` smooth projective, `L` semiample and `s ∈ H⁰(L^n)` nonzero, multiplication by `s`, `H^i(ω_X ⊗ L^k) → H^i(ω_X ⊗ L^{k+n})`, is injective for each `i` and each `k > 0`. It read part B as Kollár's torsion-freeness theorem: the case `Δ = 0` is Theorem 2.1(i) of the same paper, and for the version with a boundary it named, from memory and without checking the numbers, Kollár, Shafarevich maps and automorphic forms (1995), Theorem 10.19, and O. Fujino, Fundamental theorems for the log minimal model program, Publ. RIMS 47 (2011), Theorem 6.3(i).

Comparison: smoothness, projectivity, the semiample `L`, the section `s` as `φ ≠ 0` with `n L + div φ ≥ 0`, the twist by an arbitrary canonical divisor and the boundary `Δ` with `D ∼_ℚ K + Δ` agree with the reading of the docstring. The round trip noted that `m > 0` is needed, since the statement fails on `ℙ¹` with `L = 𝒪(1)` for `m = 0`, and that torsion-freeness read on the affine open sets is faithful, since `R^i f_* F(W) = H^i(f⁻¹ W, F)` for an affine `W` and a quasi-coherent sheaf on an integral `Y` is torsion-free when each `Γ(W, ·)` is. Caveats: (1) part B asks `Y` normal, which the source does not, so part B is a slightly weaker special case; (2) the hypotheses `ha` and `hreg` on `f^* a` always hold, since `f` is surjective and `f^* a` is regular on `f⁻¹ W`; (3) the field is any algebraically closed field of characteristic zero in place of `ℂ`.

Verdict: Matches with minor differences: both parts are the standard injectivity and torsion-freeness theorems of Kollár, with part B in the form with a boundary. The only real difference is that part B asks `Y` normal; the rest are harmless choices of the encoding.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `divisorialPresheaf` takes the value `FF X`, not `0`, on the empty open set, so it is not a sheaf, and the sheafification repairs it; `PrimeDivisor` (`coheight = 1`) depends on the order on the points (see the shared conventions); it assumed that `ordAt` is the valuation at a point of codimension one, which matters only for `φ ≠ 0`; it assumed that `Sheaf.H`, an `Ext` group from the constant sheaf `ℤ`, is the usual cohomology; the hypotheses `ha` and `hreg` and the smoothness clause in `IsSncAt` are redundant; `IsProjective` asks ampleness over the empty affine open set of `Spec k` vacuously.

## The intended statement

The docstrings at mmp-lean commit ef4c03f. The model that wrote the round trip did not see them.

> S03, Kollár's injectivity and torsion-freeness theorems (Kollár 1986, Theorems 2.1 and 2.2): the conjunction of `KollarInjectivity` and `KollarTorsionFreeness`. The torsion-freeness is the form of Fujino 3.4(i) with `M = 0`, which the lc program uses.

> Kollár's injectivity theorem (J. Kollár, Higher direct images of dualizing sheaves I, Ann. of Math. 123 (1986), Theorem 2.2, in the form of O. Fujino, A transcendental approach to Kollár's injectivity theorem, arXiv:0704.0073, Theorem 1.1). Let `X` be a smooth projective variety and `L` a semiample Cartier divisor on `X`. Let `s` be a nonzero section of `𝒪_X(n L)` for some `n > 0`. Then for each `q ≥ 0` and each `m ≥ 1` the map `× s : H^q(X, 𝒪_X(K + m L)) → H^q(X, 𝒪_X(K + (m + n) L))` is injective.
>
> The section `s` is a rational function `φ ≠ 0` with `n L + div φ ≥ 0`, and `× s` is multiplication by `φ` (`mulSheafHom`). The target is written `𝒪_X((K + m L) + n L)`. A line bundle on `X` is `𝒪_X(L)` for a Cartier divisor `L`, because `X` is integral, and `L` is semiample when some multiple is free.

> Kollár's torsion-freeness theorem (J. Kollár, Higher direct images of dualizing sheaves I, Ann. of Math. 123 (1986), Theorem 2.1(i); in the form of O. Fujino, Fundamental theorems for the log minimal model program, Publ. RIMS 47 (2011), arXiv:0909.4445, 3.4(i), which cites Kollár, Shafarevich maps and automorphic forms, 10.15; here with `M = 0`). Let `X` be a smooth projective variety, `Δ` an effective `ℚ`-divisor on `X` with simple normal crossing support and `⌊Δ⌋ = 0`, and `f : X → Y` a surjective morphism onto a projective variety. Let `D` be a Cartier divisor with `D ∼_ℚ K + Δ`. Then `R^i f_* 𝒪_X(D)` is torsion-free for each `i ≥ 0`. The case `Δ = 0`, `D = K` is Kollár's theorem that `R^i f_* ω_X` is torsion-free.
>
> Torsion-free is read on the affine open sets `W` of `Y`, where `R^i f_* 𝒪_X(D)` is `H^i(f⁻¹ W, 𝒪_X(D))`, as in `HigherDirectImagesVanish`: multiplication by each nonzero `a ∈ Γ(W, 𝒪_Y)` is injective on it. Multiplication by `a` is multiplication by its pullback `f^* a`, a rational function with `div (f^* a) ≥ 0` on `f⁻¹ W`, so the map goes to `𝒪_X(D + 0)`. The statement takes as hypotheses that `f^* a ≠ 0` and `div (f^* a) ≥ 0` on `f⁻¹ W`. Both always hold, because `f` is dominant and `f^* a` is regular on `f⁻¹ W`.
>
> What the Lean form changes:
> * The variety `Y` is normal. This is no loss: `f` factors through the normalization `ν : Yⁿ → Y`, which is finite, so `R^i f_* = ν_* R^i g_*`, and `ν_*` keeps a sheaf torsion-free.
> * Fujino's 3.4(i) allows `D - (K + Δ) ∼_ℚ f^* M` for a `ℚ`-Cartier divisor `M` on `Y`. This statement takes `M = 0`, because the tree has no pullback of divisors along a morphism that is not birational.

The Lean statements at mmp-lean commit ef4c03f:

```lean
def KollarTorsionFree [IsAlgClosed k] [CharZero k] : Prop :=
  KollarInjectivity k ∧ KollarTorsionFreeness k

def KollarInjectivity [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ X : NormalVariety k, X.IsSmooth → IsProjective X → ∀ (K : CanonicalDivisor X) (L : Divisor ℤ X),
    IsCartier L → (∃ a : ℕ, 0 < a ∧ IsFree ((a : ℤ) • L)) → ∀ n : ℕ, 0 < n →
    ∀ (φ : FF X) (hφ : φ ≠ 0)
      (hs : ∀ P : PrimeDivisor X, P.1 ∈ (⊤ : X.toScheme.Opens) → 0 ≤ ((n : ℤ) • L) P + ordAt φ P),
    ∀ m : ℕ, 0 < m → ∀ q : ℕ,
      Function.Injective (cohomMap (mulSheafHom (D := K.K + (m : ℤ) • L) hφ hs) q)

def KollarTorsionFreeness [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ (X Y : NormalVariety k) (f : X.toScheme ⟶ Y.toScheme), f ≫ Y.str = X.str →
    X.IsSmooth → IsProjective X → IsProjective Y → Function.Surjective f.base →
    ∀ (K : CanonicalDivisor X) (Δ : Divisor ℚ X) (D : Divisor ℤ X), 0 ≤ Δ → (∀ Q, Δ Q < 1) →
      (∀ x : X.toScheme, IsSncAt {Q | Δ Q ≠ 0} x) → IsCartier D →
      QLinEquiv D.toRat (K.K.toRat + Δ) →
    ∀ W : Y.toScheme.Opens, IsAffineOpen W → ∀ hX : genericPoint X.toScheme ∈ f ⁻¹ᵁ W,
    ∀ a : Γ(Y.toScheme, W), a ≠ 0 →
      ∀ (ha : (f.app W ≫ X.toScheme.presheaf.germ (f ⁻¹ᵁ W) _ hX).hom a ≠ 0)
        (hreg : ∀ P : PrimeDivisor X, P.1 ∈ f ⁻¹ᵁ W →
          0 ≤ (0 : Divisor ℤ X) P + ordAt ((f.app W ≫ X.toScheme.presheaf.germ (f ⁻¹ᵁ W) _ hX).hom a) P),
      ∀ i : ℕ, Function.Injective (cohomMap (mulSheafHom (D := D) ha hreg) i)
```

## Checklist for the person who compares

Compare the round trip with the docstrings above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Fujino (Publ. RIMS 47 (2011), arXiv:0909.4445) and Kollár (Shafarevich maps and automorphic forms, 1995) the numbers of the form of part B with a boundary: the docstring cites Fujino 3.4(i) and Kollár 10.15, the round trip named Fujino Theorem 6.3(i) and Kollár Theorem 10.19 without checking them.
- [ ] Caveat (1): part B asks `Y` normal. Confirm the reduction of the docstring through the normalisation of `Y`, and that this special case is the intended one.
- [ ] Confirm that the docstring's choice `M = 0` in Fujino 3.4(i) is acceptable for the lc program, as the docstring says.
- [ ] Confirm that `Sheaf.H` of the sheafification of `divisorialPresheaf` is the coherent cohomology of `𝒪_X(D)`, which the round trip assumed.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.KollarTorsionFree F5=true
```

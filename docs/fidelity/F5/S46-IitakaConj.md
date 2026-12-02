# F5 round trip of S46 `IitakaConj`

- Lean name: `MinimalModel.IitakaConj`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean. It is S46, the Iitaka conjecture `C_{n,m}`.
- Round trip: made on 2026-12-02 at mmp-lean commit ef4c03f by a fresh model instance, which read only a copy of `Abundance.lean`, `BasicRelative.lean`, `Curves.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` and `Y` be smooth projective normal varieties of dimensions `n` and `m`, and `f : X → Y` a morphism over `k` that is a contraction: `f` is projective and each map `Γ(U, 𝒪_Y) → Γ(f⁻¹ U, 𝒪_X)` is an isomorphism, so `𝒪_Y = f_* 𝒪_X`. Then there is a nonempty open set `V` of `Y` such that for each closed point `y ∈ V`, each normal variety `F` with an isomorphism over `k` to the scheme-theoretic fibre `f⁻¹(y)`, and all canonical divisors `K_X`, `K_Y` and `K_F`, `κ(K_F) + κ(K_Y) ≤ κ(K_X)` in `WithBot ℕ`. Here `κ(D)` is `⊥` if `h⁰(⌊m D⌋) = 0` for each `m > 0`, and otherwise the largest `κ` such that `c m^κ ≤ h⁰(⌊m D⌋)` for some `c > 0` and infinitely many `m`.

Literature: the round trip read the statement as Iitaka's subadditivity conjecture `C_{n,m}`, posed by S. Iitaka (Genera and classification of algebraic varieties, Sugaku 24 (1972)) and recorded as Conjecture `C_{n,m}` in K. Ueno, Classification theory of algebraic varieties and compact complex spaces, LNM 439 (1975) (it was not sure of the section): for a surjective morphism `f : X → Y` of smooth complex projective varieties with connected fibres and a general fibre `F`, `κ(X) ≥ κ(F) + κ(Y)`. It named the known cases: `Y` a curve (Kawamata, Compositio Math. 1982), `n ≤ 6` (Birkar, Compositio Math. 2009), `Y` a surface (Cao, Algebraic Geometry 2018), `Y` of general type (Viehweg 1983), `F` of general type (Kollár 1987, Viehweg), `F` with a good minimal model (Kawamata, Crelle 363 (1985)), `Y` an abelian variety (Cao and Păun, Invent. Math. 2017) and `Y` of maximal Albanese dimension (Hacon, Popa and Schnell 2018).

Comparison: the smooth projective `X` and `Y`, the fibre space, the general fibre, the Kodaira dimensions and the inequality agree with the reading of the docstring. The round trip checked that `𝒪_Y = f_* 𝒪_X` with `f` projective makes `f` surjective with connected fibres, and conversely that the source's hypotheses give `f_* 𝒪_X = 𝒪_Y` after Stein factorisation; that "general" is read as the closed points of a dense open set; that the arithmetic of `WithBot ℕ` is the convention `-∞ + a = -∞`; and that the choice of the canonical divisors does not matter. Caveats: (1) a fibre over `V` that is not a normal variety makes its clause empty, which is absorbed by the choice of `V` inside the set where `f` is smooth; (2) the field is any algebraically closed field of characteristic zero in place of `ℂ`; (3) the cases `m > n` are empty.

Verdict: Matches. The statement is Iitaka's conjecture `C_{n,m}` for algebraic fibre spaces of smooth projective varieties, with the Kodaira dimension of the growth of the plurigenera and `-∞` handled correctly.

The round trip also listed definitions that it found suspicious, and said that none is wrong for the target: `NormalVariety.dim` has a default value only for an empty or infinite-dimensional space; `h0` is `finrank`, which is 0 on an infinite-dimensional space, which does not happen on a projective variety; `iitakaDim` is an `sSup` in `ℕ`, which is 0 on an unbounded set, which does not happen on a projective variety; `CanonicalDivisor` is `div(ω)` where `Ω` is free, which holds on smooth varieties, and the statement does not check that a canonical divisor exists (it does); the name `IsContraction` suggests a birational contraction, while it means an algebraic fibre space; `Abundance.lean` imports `LcTrivial.lean`, which was not in its copy, and nothing of the target uses it.

## The intended statement

The docstring at mmp-lean commit ef4c03f. The model that wrote the round trip did not see it.

> S46, the Iitaka conjecture `C_{n,m}` (Iitaka, Genera and classification of algebraic varieties, 1972; the form of spec 03.8). Let `f : X → Y` be an algebraic fibre space of smooth projective varieties, with `dim X = n` and `dim Y = m`: a projective morphism over `k` with `f_* 𝒪_X = 𝒪_Y`. Let `F` be a general fibre. Then `κ(X) ≥ κ(F) + κ(Y)`.
>
> "General fibre" is written with an open set: there is a nonempty open set `V` of `Y` such that the inequality holds for the fibre over each closed point of `V`. The fibre `f⁻¹(y)` is the scheme `f.fiber y` of Mathlib. Over a general closed point it is a smooth projective variety, and the statement takes each `F : NormalVariety k` with an isomorphism to the fibre over `k`. The Kodaira dimensions are those of canonical divisors, and `⊥` is `-∞`, so the inequality holds when `κ(F) = -∞`. It is known for `n ≤ 6` (Birkar 2009) and in other cases, and open in general.

The Lean statement at mmp-lean commit ef4c03f:

```lean
def IitakaConj [IsAlgClosed k] [CharZero k] (n m : ℕ) : Prop :=
  ∀ (X Y : NormalVariety k) (f : X.toScheme ⟶ Y.toScheme), X.IsSmooth → Y.IsSmooth →
    IsProjective X → IsProjective Y → X.dim = n → Y.dim = m → f ≫ Y.str = X.str →
    IsContraction f →
    ∃ V : Y.toScheme.Opens, (V : Set Y.toScheme).Nonempty ∧
      ∀ y ∈ V, IsClosed ({y} : Set Y.toScheme) →
        ∀ (F : NormalVariety k) (e : F.toScheme ≅ f.fiber y), e.hom ≫ f.fiberι y ≫ X.str = F.str →
          ∀ (KX : CanonicalDivisor X) (KY : CanonicalDivisor Y) (KF : CanonicalDivisor F),
            kodairaDim KF + kodairaDim KY ≤ kodairaDim KX
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Iitaka (1972) and Ueno (LNM 439, 1975) the form of `C_{n,m}` and the section of Ueno, which the round trip did not pin.
- [ ] Caveat (1): a fibre that is not a normal variety makes its clause empty. Confirm that the choice of `V` inside the smooth locus of `f` makes this harmless, as the round trip argued.
- [ ] Confirm that the conjecture is open in general and known for `n ≤ 6`, as the docstring says.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.IitakaConj F5=true
```

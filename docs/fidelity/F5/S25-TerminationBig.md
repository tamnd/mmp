# F5 round trip of S25 `TerminationBig`

- Lean name: `MinimalModel.TerminationBig`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean. It is S25, a fresh claim: the termination of klt programs with a big boundary or a big `K + Δ`, in each dimension.
- Round trip: made on 2026-12-02 at mmp-lean commit d278229 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)` of a nonzero top form, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`, which agree with the degree on Cartier divisors and are linear on `ℝ`-Cartier divisors) with `dim X = n` (the Krull dimension), `(X, Δ)` klt (each coefficient of `Δ` below one and each log discrepancy over a divisorial valuation positive), and `Δ` big or `K + Δ` big, where big means `ℝ`-linearly equivalent to a positive combination of ample Cartier divisors plus an effective divisor. Then there is no infinite sequence `A = A₀, A₁, A₂, …` with a step `Aᵢ → Aᵢ₊₁` for each `i`. A step is a birational extremal contraction `f : Xᵢ → Z` to a normal `Z` (it contracts a curve, and the classes of the contracted curves are positive multiples of each other) with `-(K + Δᵢ)` ample over `Z`, and a small contraction `g : Xᵢ₊₁ → Z` with `K + Δᵢ₊₁` ample over `Z`, where `Δᵢ₊₁` is the strict transform of `Δᵢ`; so a divisorial contraction or a flip. The program is any program, not one with scaling, and `X` need not be `ℚ`-factorial.

Literature: the round trip read the statement as the termination conjecture of Shokurov and of Kawamata, Matsuda and Matsuki (Conjecture 5-1-10) for klt pairs with `Δ` big or `K + Δ` big. It named as the nearest proved theorem Birkar, Cascini, Hacon and McKernan, J. Amer. Math. Soc. 23 (2010), Corollary 1.4.2, which gives only the termination of the program with scaling, for `ℚ`-factorial klt pairs with `Δ` big over a base `U`, and said that the full statement is known for `n ≤ 3` and in some cases of dimension 4. It did not know the source of the docstring, Hashizume (arXiv:2609.33679), Theorem 1.1.

Comparison: the klt pair, the hypothesis that `Δ` or `K + Δ` is big and the termination of each sequence of steps agree with the reading of the docstring. Caveats: (1) no scaling: each sequence of extremal steps is covered, which is much stronger than BCHM Corollary 1.4.2 and matches the conjecture; (2) no `ℚ`-factoriality: the literature usually asks it, and the step of the statement is a divisorial contraction followed by a small `g`, so the statement is more general and not obviously equivalent to the `ℚ`-factorial form; (3) the statement is absolute, over `Spec k`, not over a base `U`; (4) the extremality is "the contracted curves have proportional classes", which agrees with the contraction of an extremal ray for a projective contraction with `-(K + Δ)` ample over `Z`; (5) the bigness of a `Δ` that is not `ℝ`-Cartier uses the Weil divisor definition, which is the usual one; (6) `n` is a parameter, and for `n ≤ 1` the statement is trivially true; (7) the intersection data are fixed on `ℝ`-Cartier divisors by their axioms, so they do not change the extremality.

Verdict: Faithful with caveats: the termination conjecture for klt pairs with `Δ` or `K + Δ` big, without `ℚ`-factoriality and over `k` only. It is not BCHM Corollary 1.4.2, which is for the program with scaling only; as stated, the round trip took it for an open conjecture for general `n`, not a theorem.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target except the missing `ℚ`-factoriality, which makes it more general (caveat (2)): `IsKlt` and `LogDiscrepancyIs` would collapse to "coefficients below one" if no log discrepancy could be computed, but the centres and the local presentations exist; `IsDivisorial` is the Abhyankar condition, so divisorial by Zariski; `IsStrictTransform` goes one way, which forces the strict transform since `g` is small; `IsExtremalContraction` asks for a contracted curve, which rules out steps that are isomorphisms and is needed; `IsMMPStep` puts no condition on the intersection data or the canonical form of `B`, which is unique up to isomorphism over `Z`; `NormalVariety.dim` has a default value that does not matter for varieties.

## The intended statement

The docstring at mmp-lean commit d278229. The model that wrote the round trip did not see it.

> S25, a fresh claim (Hashizume, arXiv:2609.33679; claim C2 of spec 01.3). Hashizume's Theorem 1.1, in dimension `n` with no bound on `n`: for each projective klt pair of dimension `n` such that `Δ` is big or `K + Δ` is big, each sequence of steps of the minimal model program is finite. The class is `claimed`: this statement is never a hypothesis of another proof (spec 06.6).

The Lean statement at mmp-lean commit d278229:

```lean
def TerminationBig [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = n → IsKlt A.P → (IsBig A.P.Δ ∨ IsBig A.P.KΔ) →
    ¬ HasInfiniteProgram A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Hashizume (arXiv:2609.33679), Theorem 1.1, that the theorem covers each sequence of steps of the program, not only a program with scaling (caveat (1)). The round trip did not know this paper and took the statement for the open conjecture.
- [ ] Caveat (2): `X` need not be `ℚ`-factorial, and a step may be a divisorial contraction followed by a small `g`. Confirm that the source is in this generality, or record the difference.
- [ ] Caveat (3): the statement is the absolute case over `k`. Confirm that this is the case of the source or a special case of it.
- [ ] Caveat (5): `IsBig A.P.Δ` (`Basic.lean`) is the bigness of a Weil `ℝ`-divisor. Confirm that this is the hypothesis of the source.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.TerminationBig F5=true
```

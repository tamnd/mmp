# Fidelity check F5: the round trips of the statements of milestone S0

Check F5 of the fidelity battery (`docs/spec/06-lean-statements.md`, section 06.3) is a round trip. A model that did not write the statement reads the Lean statement without its docstring and writes what it says in English. Then a person compares that English with the docstring and with KM98 or the source paper. This directory keeps the round trips of the fourteen statements of milestone S0, one file per statement, and a checklist for the person who compares. F5 is no for all fourteen in `records/fidelity.json`. It becomes yes only when a person compares and signs, as the section "How to sign" says.

## How the round trips were made

The first round trip read a copy of `MinimalModel/Statements` of tamnd/mmp-lean with the file headers and the docstrings removed. It read the Lean statement and the definitions that it uses, wrote an informal reading, and compared it with the statement of the literature as the model knows it. That comparison is the opinion of the model, not a check. The round trip was made before tamnd/mmp-lean#101, after the fix of the field in tamnd/mmp-lean#52 (commit efcd48b). The exact commit of mmp-lean was not recorded. Its text was not committed until now. The files keep it as it was, with only the dashes changed for the style rules of this repository.

The round trip found two defects, which tamnd/mmp-lean#101 fixed, and the notes of the nodes record them (tamnd/mmp#67):

1. S10 (`Castelnuovo`): the conclusion did not say that the fibre over the point is the curve `E`. So a morphism that contracts a longer chain of curves to a smooth point also satisfied it, and the statement was weaker than the theorem of Castelnuovo. Now the conclusion has `f.base ⁻¹' {p} = closure {E.1}`.
2. S30 (`KltFlips`), and by the same pattern S15 and S26: the base `Z` was not assumed projective, but the flip had to be projective. That is possibly stronger than BCHM. Now `IsProjective Z` is a hypothesis.

It also left two points for a person:

3. S22 (`TerminationLc4Rational`) and S28 (`ShokurovReduction`): the reading is clear, but the cited sources must be checked to cover this generality (lc pairs, no `ℚ`-factoriality, `ℝ`-coefficients, any sequence of steps of the program).
4. The round trip could not check the order on the points of a scheme, on which `PrimeDivisor` (coheight 1) and `Curve` (height 1) depend. Mathlib at the revision that mmp-lean pins (56a0058) settles it: `Mathlib/AlgebraicGeometry/Scheme.lean` gives each scheme the specialization preorder, with `a ≤ b` if and only if `b ⤳ a`. So closed points are minimal, a prime divisor is a point of codimension 1, and a curve is a point whose closure has dimension 1, as the names say.

The other ten statements read back as intended. The caveats are that they are absolute and not relative, and that S33 (`MinimalModelConj`) does not ask for `ℚ`-factorial dlt pairs, which makes it weaker.

## Changes after the first round trip

The files compare with mmp-lean at commit c20dd75 (`c20dd754005af46e622882f11effb32134c70aae`). Between the first round trip and that commit, two changes touched `MinimalModel/Statements`:

- tamnd/mmp-lean#101 (commit fe9b0d3) changed S10 and S30. Their round trips were redone on 2026-12-01 at commit c20dd75 by a fresh model instance. It had no part in the first round trip, and it read only a copy of `MinimalModel/Statements` with every docstring and every comment removed. Their files keep the first round trip too, as the record of the finding. #101 also changed S15 and S26, which are not in S0.
- tamnd/mmp-lean#50 (commit 0f7bd50) changed `IsIntersectionNumber` in `Basic.lean`, so that the intersection number is `∑ᶠ w, e w * w.degree` with the degree `Place.degree` of a place. If the first round trip was made before this change, it read a sum without degrees. Over an algebraically closed field each place of a curve has degree one, so the meaning does not change. The redone round trips read the new form.

No other statement of S0 changed. All the definitions that the statements use are in `MinimalModel/Statements`.

## The shared conventions

The first round trip read these conventions in `Basic.lean`. They hold for every statement, and the checklist of each statement asks the person to check them once more for it.

- `k` is algebraically closed of characteristic 0 in every statement.
- `NormalVariety`: an integral, separated, normal `k`-scheme of finite type, quasi-compact and locally noetherian. `dim` is the topological Krull dimension.
- `PrimeDivisor` is a point of coheight 1, and `Curve` is a point of height 1. This is right because the order is the specialization preorder, see point 4 above.
- `Pair X`: a canonical divisor `K` (the divisor of a rational top form), an `ℝ`-divisor `Δ ≥ 0`, and `K + Δ` `ℝ`-Cartier.
- `PairModel`: a projective normal variety `X`, a pair on `X`, and intersection data `I`. `I` is fixed on `ℝ`-Cartier divisors by `dot_cartier` and linearity, so a statement over all `I` is harmless. Its values on divisors that are not `ℝ`-Cartier are free, and no statement uses them.
- `IsLc` and `IsKlt`: the coefficients of `Δ` are at most 1 (below 1), and each divisorial valuation of the function field has log discrepancy at least 0 (above 0). Divisorial means discrete, normalised, trivial on `k`, with residue transcendence degree `dim - 1` (the characterisation of Zariski and Abhyankar).
- `mld P x`: bottom if a divisorial valuation centred at `x` has negative log discrepancy, else the real infimum over the divisorial valuations with centre exactly `x`.
- A step of the program (`MMPStepData`): `f : X → Z` is a birational extremal contraction (projective, `f_* 𝒪_X = 𝒪_Z`, all contracted curves numerically proportional) with `-(K + Δ)` `f`-ample. Then `g : X' → Z` is a small contraction with `K' + Δ'` `g`-ample, and `Δ'` is the strict transform of `Δ`. A flip (`IsFlip`) is a step with `f` small. `ℚ`-factoriality is not asked.
- `HasInfiniteFlips` and `HasInfiniteProgram`: an infinite sequence of flips, or of steps of the program, from `A`.
- Positivity: ample is `ℝ`-linearly equivalent to a positive combination of ample Cartier divisors. Big is `ℝ`-linearly equivalent to ample plus effective. Pseudo-effective is `D + εA` big for all `ε > 0`. `ℝ`-effective is `ℝ`-linearly equivalent to an effective `ℝ`-divisor. Semiample is `ℝ`-linearly equivalent to a nonnegative combination of Cartier divisors that each have a basepoint-free multiple. Nef is nonnegative on all curves.
- `ConeDecomposition A`: a countable family of curves `C_i` with `(K + Δ) · C_i < 0`, such that `NE(X) = NE(X)_{K+Δ≥0} + Σ ℝ≥0 [C_i]` (finite sums), each `[C_i]` spans an extremal ray, and for every ample `H` and `ε > 0` only finitely many of the rays have `(K + Δ + εH) · C_i < 0`. `NE(X)` is the closure of the cone of curve classes.

Checklist for the conventions, once per person:

- [ ] Linear equivalence is absolute, not over a base, in every positivity notion and in `IsRAmpleOver`. Confirm that each relative statement still means the relative notion.
- [ ] `IntersectionData` is free on divisors that are not `ℝ`-Cartier. Confirm that no statement uses `dot` on such a divisor in a way that matters.
- [ ] The log discrepancy and the divisorial valuations are the ones of KM98 2.25 and 2.34.
- [ ] Characteristic 0 and algebraically closed is intended for every statement.

## The statements

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S04 `ConeTheoremKlt` | [S04-ConeTheoremKlt.md](S04-ConeTheoremKlt.md) | first | reads as intended | no |
| S10 `Castelnuovo` | [S10-Castelnuovo.md](S10-Castelnuovo.md) | redone 2026-12-01 at c20dd75 | the fibre was not fixed; fixed in #101 | no |
| S11 `SurfaceConeTheorem` | [S11-SurfaceConeTheorem.md](S11-SurfaceConeTheorem.md) | first | reads as intended | no |
| S12 `SurfaceMMP` | [S12-SurfaceMMP.md](S12-SurfaceMMP.md) | first | reads as intended | no |
| S20 `Termination` | [S20-Termination.md](S20-Termination.md) | first | reads as intended; absolute | no |
| S22 `TerminationLc4Rational` | [S22-TerminationLc4Rational.md](S22-TerminationLc4Rational.md) | first | check that the source covers this generality | no |
| S28 `ShokurovReduction` | [S28-ShokurovReduction.md](S28-ShokurovReduction.md) | first | check that the source covers this generality | no |
| S30 `KltFlips` | [S30-KltFlips.md](S30-KltFlips.md) | redone 2026-12-01 at c20dd75 | the base was not projective; fixed in #101 | no |
| S32 `FiniteGenerationCanonical` | [S32-FiniteGenerationCanonical.md](S32-FiniteGenerationCanonical.md) | first | reads as intended | no |
| S33 `MinimalModelConj` | [S33-MinimalModelConj.md](S33-MinimalModelConj.md) | first | reads as intended; no `ℚ`-factorial dlt | no |
| S40 `Abundance` | [S40-Abundance.md](S40-Abundance.md) | first | reads as intended | no |
| S41 `NonVanishing` | [S41-NonVanishing.md](S41-NonVanishing.md) | first | reads as intended | no |
| S49 `ACCMld` | [S49-ACCMld.md](S49-ACCMld.md) | first | reads as intended | no |
| S50 `LSCMld` | [S50-LSCMld.md](S50-LSCMld.md) | first | reads as intended | no |

## The toric statements of milestones S2 and S4

The round trips of the four toric statements were made on 2026-12-02 at mmp-lean commit c37fa4d (`c37fa4dd19c559f73ed5cc3268566093fd2e4cdc`) by a fresh model instance. It read only a copy of `MinimalModel/Statements/Toric.lean`, `ToricFlip.lean` and `ToricMMP.lean` and of the files `Fan.lean`, `Wall.lean`, `Cone.lean`, `Divisor.lean` and `Program.lean` of `MinimalModel/Toric`, which hold all the definitions that the statements use, with every docstring and every comment removed. The conventions of `Basic.lean` above do not apply to these statements: they speak of fans, not of schemes. For these four, step 1 of "How to sign" reads the statement at commit c37fa4d, and for `ToricFlipExists` at commit 68c34a8.

The round trip found one point: the conclusion of `ToricFlipExists` at c37fa4d asked for a toric step that keeps the rays, but it did not say that the step contracts the extremal ray `R` of the hypotheses, while the docstring says "the flip of `R`". tamnd/mmp-lean#168 changed the statement: the base `G` of the step is named, and a cone of `G` contains the two maximal cones of a wall exactly when the class of the wall curve is in `R`. The round trip of `ToricFlipExists` was made again for the new statement, at commit 68c34a8, and found it faithful with caveats.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| `ToricConeTheorem` | [Toric-ConeTheorem.md](Toric-ConeTheorem.md) | 2026-12-02 at c37fa4d | faithful with caveats: the nef criterion form, simplicial | no |
| `ToricFlipExists` | [Toric-FlipExists.md](Toric-FlipExists.md) | redone 2026-12-02 at 68c34a8 | the step was not tied to `R`; fixed in tamnd/mmp-lean#168 | no |
| `ToricTermination` | [Toric-Termination.md](Toric-Termination.md) | 2026-12-02 at c37fa4d | faithful with caveats: real coefficients, see Q-12 | no |
| S39 `ToricMMP` | [S39-ToricMMP.md](S39-ToricMMP.md) | 2026-12-02 at c37fa4d | faithful with caveats: any rational `D`, not only `K` | no |

## The statements S38, S47 and S58 of milestone S4

The round trips of S38, S47 and S58 were made on 2026-12-02 at mmp-lean commit 26f7b2e (`26f7b2e1fcb12004128ea91594fde91eb06a6225`), one fresh model instance for each statement. Each instance read only a copy of the files of `MinimalModel/Statements` that its statement uses, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three, except that S58 is over a perfect field of characteristic `p` and not over an algebraically closed field of characteristic zero. For these three, step 1 of "How to sign" reads the statement at commit 26f7b2e.

All three read back as faithful with caveats. None found a defect that needs a change of the statement. The points for a person:

1. S38 (`StrongSarkisov`): the round trip named Corti's program of untwistings, not He's Conjecture 3.2. Part (a) asks for an untwisting of each map that is not a square isomorphism, so it contains the Noether-Fano inequality: when `c ≥ 1/μ` and `K + μ⁻¹H` is nef, the map must be a square isomorphism.
2. S47 (`BSemiampleness`): the base `X` need not be projective, and the statement uses Shokurov's moduli divisor `N`, where BFMT Theorem 1.5 is for the Hodge-theoretic moduli part (their Remark 6.30).
3. S58 (`CharP3foldLcMMP`): the statement asks only that some program ends, and for `p = 5` the lc case may follow only from Hacon and Witaszek with HNT.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S38 `StrongSarkisov` | [S38-StrongSarkisov.md](S38-StrongSarkisov.md) | 2026-12-02 at 26f7b2e | faithful with caveats: no degree, the Noether-Fano step in (a) | no |
| S47 `BSemiampleness` | [S47-BSemiampleness.md](S47-BSemiampleness.md) | 2026-12-02 at 26f7b2e | faithful with caveats: the base need not be projective | no |
| S58 `CharP3foldLcMMP` | [S58-CharP3foldLcMMP.md](S58-CharP3foldLcMMP.md) | 2026-12-02 at 26f7b2e | faithful with caveats: some program ends; `p = 5` | no |

## The statements S02, S06 and S07 of milestone S1

The round trips of S02, S06 and S07 were made on 2026-12-02 at mmp-lean commit 7673b88 (`7673b88dd74875f27c4829d1da63d24d4f20ec96`), one fresh model instance for each statement. Each instance read only a copy of `Foundations.lean`, `Basic.lean`, `Curves.lean` and `Cohomology.lean` of `MinimalModel/Statements`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit 7673b88.

All three read back as faithful with caveats. None found a defect that needs a change of the statement. The points for a person:

1. S02 (`KawamataViehweg`): `π` is projective and not only proper, and `π`-big is an `ℝ`-linear equivalence on `X`, not over the base, which is stronger for a base that is not affine; the statement is local on the base.
2. S06 (`ContractionTheorem`): `Δ` has real coefficients, the face `{0}` is allowed, and the uniqueness asks for an isomorphism `e` with `f ≫ e = f'`, not for a unique one.
3. S07 (`RationalityTheorem`): `H` is ample, as the docstring says, and the bound is on the denominator of `r / a`. All three round trips recalled KM98 3.5 as a bound on the denominator of `r`, which the form of the statement implies. A person must check which form KM98 3.5 has, and whether the form of the statement follows from the proof.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S02 `KawamataViehweg` | [S02-KawamataViehweg.md](S02-KawamataViehweg.md) | 2026-12-02 at 7673b88 | faithful with caveats: `π` projective; `π`-big on `X` | no |
| S06 `ContractionTheorem` | [S06-ContractionTheorem.md](S06-ContractionTheorem.md) | 2026-12-02 at 7673b88 | faithful with caveats: `ℝ`-boundaries; the face `{0}` | no |
| S07 `RationalityTheorem` | [S07-RationalityTheorem.md](S07-RationalityTheorem.md) | 2026-12-02 at 7673b88 | faithful with caveats: `H` ample; the bound on `r / a` | no |

## The statements S08, S13 and S15 of milestone S1

The round trips of S08, S13 and S15 were made on 2026-12-02 at mmp-lean commit 02061a1 (`02061a1a9f686b63eab2eeac518f63734ec0588f`), one fresh model instance for each statement. The instance for S08 read only a copy of `Foundations.lean`, `Basic.lean`, `Curves.lean` and `Cohomology.lean` of `MinimalModel/Statements`, and the instances for S13 and S15 read only a copy of `LowDim.lean` and `Basic.lean`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit 02061a1.

All three read back as faithful with caveats. None found a defect that needs a change of the statement. The points for a person:

1. S08 (`BasepointFree`): `Δ` has real coefficients and `a` is real, where KM98 Theorem 3.3 takes a `ℚ`-divisor; the docstring and the round trip both derive this case by a perturbation of `Δ`.
2. S13 (`LcSurfaceMMP`): the statement is the absolute case, and a step contracts curves with proportional classes, not necessarily an extremal ray of the closed cone, which makes termination slightly stronger.
3. S15 (`ThreefoldFlips`): `X` and `Z` are projective, and the conclusion does not ask that the flip be `ℚ`-factorial or klt, which follows from the uniqueness of the flip.

The question on S07 above stays open: a person must check whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`, and whether the form of the statement follows from the proof.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S08 `BasepointFree` | [S08-BasepointFree.md](S08-BasepointFree.md) | 2026-12-02 at 02061a1 | faithful with caveats: `ℝ`-boundary and real `a` | no |
| S13 `LcSurfaceMMP` | [S13-LcSurfaceMMP.md](S13-LcSurfaceMMP.md) | 2026-12-02 at 02061a1 | faithful with caveats: absolute case; proportional curves | no |
| S15 `ThreefoldFlips` | [S15-ThreefoldFlips.md](S15-ThreefoldFlips.md) | 2026-12-02 at 02061a1 | faithful with caveats: `X`, `Z` projective; properties of the flip | no |

## The statements S16, S18 and S19 of milestone S1

The round trips of S16, S18 and S19 were made on 2026-12-02 at mmp-lean commit 9dff84e (`9dff84eb105b8f0d330c57e9cde72f4d7bebd74d`), one fresh model instance for each statement. The instances for S16 and S18 read only a copy of `LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, and the instance for S19 read only a copy of `Termination.lean` and `Basic.lean`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit 9dff84e.

All three read back as faithful with caveats. The points for a person:

1. S16 (`ThreefoldTermination`): the models are projective over `k`, and the statement is the lc form with an `ℝ`-boundary and without `ℚ`-factoriality, stronger than Kawamata (1992) or KM98 Theorem 6.17; a person must name the source of this form.
2. S18 (`ThreefoldLcMMP`): the statement combines several theorems (Fujino's lc program without `ℚ`-factoriality, 3-fold lc flips, termination), and asks for the termination of each program, not only a program with scaling.
3. S19 (`SpecialTermination`): the round trip found a possible gap. The hypothesis `T(m)` is about extremal flips of projective lc varieties over `k`, while the known proof applies termination to the maps that the steps induce on the strata of `⌊Δ⌋`, which are over a base and need not be extremal. So the statement may be formally stronger than the published theorem. A person must check this, with the form `T(m)` for each `m < n` that the docstring leaves to the `reader` role, before F5. Outcome: this was checked against Lazić, Moraga and Tsakanikas (arXiv:2007.06458), Theorems 1.1 and 5.1 and Lemma 2.14, and the gap is not real. The proof applies the termination hypothesis to a program of a dlt blowup of a stratum, with extremal steps, projective over the same base, and Lemma 2.14 turns the dlt or klt hypothesis in each dimension below `n` into the lc one. S19 is the case `Z = Spec k` of the relative statement. The statement and the docstring stay as they are. Fujino's book chapter (Theorem 4.2.1) is still for a person to read.

The question on S07 above stays open: a person must check whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`, and whether the form of the statement follows from the proof.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S16 `ThreefoldTermination` | [S16-ThreefoldTermination.md](S16-ThreefoldTermination.md) | 2026-12-02 at 9dff84e | faithful with caveats: projective models; lc without `ℚ`-factoriality | no |
| S18 `ThreefoldLcMMP` | [S18-ThreefoldLcMMP.md](S18-ThreefoldLcMMP.md) | 2026-12-02 at 9dff84e | faithful with caveats: several theorems; each program terminates | no |
| S19 `SpecialTermination` | [S19-SpecialTermination.md](S19-SpecialTermination.md) | 2026-12-02 at 9dff84e | faithful with caveats: the hypothesis `T(m)` on extremal absolute flips may not be the one the proof uses | no |

## The statements S21, S23 and S24 of milestone S1

The round trips of S21, S23 and S24 were made on 2026-12-02 at mmp-lean commit 74dfc68 (`74dfc68191c70d10fe6126aa9ebf46dff64681e1`), one fresh model instance for each statement. Each instance read only a copy of `Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit 74dfc68.

All three read back as faithful with caveats. None found a defect that needs a change of the statement. The points for a person:

1. S21 (`TerminationPseffLc4`): the round trip named Moraga (arXiv:1802.10202) and read the statement as the absolute case with extremal flips. A person must check the exact hypotheses of the source, in particular whether it needs `ℚ`-factoriality.
2. S23 (`TerminationScalingBig`): the round trip named BCHM Corollary 1.4.2, as the docstring does. The statement is the termination half only: it does not say that the flips exist.
3. S24 (`TerminationBigLe5`): the round trip did not find one source. The case of dimension 4 with `Δ` big has no hypothesis that `K + Δ` is pseudo-effective, and a person must check that Corollary 3.2 of Han, Liu and Zhuang covers it. The statement is not restricted to `ℚ`-factorial varieties.

The question on S07 above stays open: a person must check whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`, and whether the form of the statement follows from the proof.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S21 `TerminationPseffLc4` | [S21-TerminationPseffLc4.md](S21-TerminationPseffLc4.md) | 2026-12-02 at 74dfc68 | faithful with caveats: absolute case; extremal flips | no |
| S23 `TerminationScalingBig` | [S23-TerminationScalingBig.md](S23-TerminationScalingBig.md) | 2026-12-02 at 74dfc68 | faithful with caveats: absolute case; termination only, not the existence of flips | no |
| S24 `TerminationBigLe5` | [S24-TerminationBigLe5.md](S24-TerminationBigLe5.md) | 2026-12-02 at 74dfc68 | faithful with caveats: the source of the case of dimension 4 with `Δ` big; no `ℚ`-factoriality | no |

## The statements S25, S26 and S35 of milestone S1

The round trips of S25, S26 and S35 were made on 2026-12-02 at mmp-lean commit d278229 (`d278229c7cc0e4635f46d0b6ac3a53fd33e52470`), one fresh model instance for each statement. The instances for S25 and S26 read only a copy of `Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, and the instance for S35 read only a copy of `Models.lean` and `Basic.lean`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit d278229.

All three read back as faithful with caveats. None found a defect that needs a change of the statement. The points for a person:

1. S25 (`TerminationBig`): the round trip did not know Hashizume (arXiv:2609.33679), the source of the docstring, and read the statement as the termination conjecture for klt pairs with `Δ` or `K + Δ` big, open for general `n`. A person must check that Theorem 1.1 of the source covers each sequence of steps, not only a program with scaling, and varieties that are not `ℚ`-factorial.
2. S26 (`LcFlips`): the round trip named Birkar (2012) and Hacon and Xu (2013), as the docstring does. The statement is the case with `X` and `Z` projective, with `ℝ`-boundaries.
3. S35 (`MoriFibreSpaceOutput`): the round trip named BCHM Corollary 1.3.3, where the docstring cites Corollary 1.3.2; a person must check the number. The statement asks for some finite program, not the program with scaling, and the end model need not be `ℚ`-factorial or klt.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S25 `TerminationBig` | [S25-TerminationBig.md](S25-TerminationBig.md) | 2026-12-02 at d278229 | faithful with caveats: any program, not only with scaling; no `ℚ`-factoriality; the source was not known to the round trip | no |
| S26 `LcFlips` | [S26-LcFlips.md](S26-LcFlips.md) | 2026-12-02 at d278229 | faithful with caveats: `X`, `Z` projective; `ℝ`-boundary | no |
| S35 `MoriFibreSpaceOutput` | [S35-MoriFibreSpaceOutput.md](S35-MoriFibreSpaceOutput.md) | 2026-12-02 at d278229 | faithful with caveats: some program, not with scaling; the number of the corollary | no |

## The statements S42, S44 and S48 of milestone S1

The round trips of S42, S44 and S48 were made on 2026-12-02 at mmp-lean commit 907aee7 (`907aee7d42a3e838a4587fa1e058fc9d8f263528`), one fresh model instance for each statement. The instances for S42 and S44 read only a copy of `Abundance.lean` and `Basic.lean` of `MinimalModel/Statements`, and the instance for S48 read only a copy of `Boundedness.lean` and `Basic.lean`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit 907aee7.

All three read back as faithful with caveats. None found a defect that needs a change of the statement. The points for a person:

1. S42 (`AbundanceBig`): the round trip named KM98 Theorem 3.3 and BCHM, as the docstring does, and read the statement as the absolute case with `ℝ`-boundary of the big case of abundance. It was not sure of the number of the base point free theorem for `ℝ`-divisors in BCHM; a person must check it.
2. S44 (`LiuXuReduction`): the round trip did not know Liu and Xu (arXiv:2505.05250), the source of the docstring. A person must check the theorem and whether it needs hypotheses in dimension below `d`, which the statement does not have.
3. S48 (`ACCLct`): the round trip named Hacon, McKernan and Xu, Ann. of Math. 180 (2014), Theorem 1.1, and found the statement equivalent to it: the differences are the coefficient conditions at zero coefficients, `0 ∈ J` and the junk value `lct(X, Δ; 0) = 0`.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S42 `AbundanceBig` | [S42-AbundanceBig.md](S42-AbundanceBig.md) | 2026-12-02 at 907aee7 | faithful with caveats: absolute case; `ℝ`-boundary; the number of the theorem of BCHM | no |
| S44 `LiuXuReduction` | [S44-LiuXuReduction.md](S44-LiuXuReduction.md) | 2026-12-02 at 907aee7 | faithful with caveats: the source was not known to the round trip; hypotheses in lower dimension | no |
| S48 `ACCLct` | [S48-ACCLct.md](S48-ACCLct.md) | 2026-12-02 at 907aee7 | faithful with caveats: equivalent to HMX Theorem 1.1 up to conventions | no |

## The statements S51, S52, S56 and S57 of milestone S1

The round trips of S51, S52, S56 and S57 were made on 2026-12-02 at mmp-lean commit d876fa7 (`d876fa75e81f32eb48bb8fe8fe8c068bde424bc9`), one fresh model instance for each statement. The instance for S51 read only a copy of `Boundedness.lean` and `Basic.lean` of `MinimalModel/Statements`, the instance for S52 read only a copy of `Boundedness.lean`, `Enc.lean` and `Basic.lean`, and the instances for S56 and S57 read only a copy of `Effective.lean` and `Basic.lean`, with every docstring and every comment removed. The instance for S52 also read the paper of Han and Liu on arXiv to check the numbers of the definition and the conjecture. The conventions of `Basic.lean` above apply to all four. For these four, step 1 of "How to sign" reads the statement at commit d876fa7.

All four read back as matching, with minor differences. None found a defect that needs a change of the statement. The points for a person:

1. S51 (`MldBound`): the round trip named Shokurov (Katata, 1988) and Ambro (Math. Res. Lett. 6 (1999)). The statement is for closed points only and states only the direction "equality gives smooth and `x ∉ Supp Δ`"; a person must check that this is the conjecture that spec 03 means.
2. S52 (`HanLiuEncACC`): the round trip named Han and Liu, Conjecture 1.9(2') and Theorem 1.2, as the docstring does. It could not settle whether the mld of the conjecture runs over the exceptional divisors only, as `globalMld` does, or over all the divisors over `X`; a person must check this in the paper.
3. S56 (`FujitaFreeness`): the round trip named Fujita (Adv. Stud. Pure Math. 10 (1987)) and found the statement equal to the conjecture, over an algebraically closed field of characteristic zero in place of `ℂ`.
4. S57 (`NotEffectiveNonVanishing4`): the round trip named Kawamata's effective non-vanishing conjecture (Asian J. Math. 4 (2000), Conjecture 2.1) and read the statement as its negation in dimension 4. It did not know the source of the docstring, Ajit (arXiv:2610.09270 v2), and a person must check its counterexample.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S51 `MldBound` | [S51-MldBound.md](S51-MldBound.md) | 2026-12-02 at d876fa7 | matches with minor differences: closed points; one direction at equality | no |
| S52 `HanLiuEncACC` | [S52-HanLiuEncACC.md](S52-HanLiuEncACC.md) | 2026-12-02 at d876fa7 | matches with minor differences: the global mld over the exceptional divisors only | no |
| S56 `FujitaFreeness` | [S56-FujitaFreeness.md](S56-FujitaFreeness.md) | 2026-12-02 at d876fa7 | matches: Fujita's freeness conjecture | no |
| S57 `NotEffectiveNonVanishing4` | [S57-NotEffectiveNonVanishing4.md](S57-NotEffectiveNonVanishing4.md) | 2026-12-02 at d876fa7 | matches with minor differences: the source was not known to the round trip | no |

## The statements S14, S17, S43 and S45 of milestone S1

The round trips of S14, S17, S43 and S45 were made on 2026-12-02 at mmp-lean commit fbe2dda (`fbe2ddaf5f32069c403a78fae861e28ed81ca5b9`), one fresh model instance for each statement. The instances for S14 and S17 read only a copy of `LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, and the instances for S43 and S45 read only a copy of `Abundance.lean`, `BasicRelative.lean` and `Basic.lean`, with every docstring and every comment removed. The instance for S45 also read the paper of Lazić and Peternell on arXiv to quote the conjecture. The conventions of `Basic.lean` above apply to all four. For these four, step 1 of "How to sign" reads the statement at commit fbe2dda.

All four read back as matching, with minor differences. None found a defect that needs a change of the statement. The points for a person:

1. S14 (`SurfaceAbundance`): the round trip named Fujino (Publ. RIMS 48 (2012)) and found the statement to be its absolute case with the lc branch only. It named Theorem 1.1, where the docstring cites Theorem 8.1; a person must check the number.
2. S17 (`ThreefoldAbundance`): the round trip named Keel, Matsuki and McKernan (Duke Math. J. 75 (1994)), as the docstring does, and checked that the `ℝ`-semiampleness of the conclusion is the semiampleness of the source for a rational boundary. It flagged the order on the points of the scheme, which the conventions above settle.
3. S43 (`AbundanceNuZero`): the round trip read `numericalDim` as Nakayama's `κ_σ`, as the docstring does, and found the statement equivalent to the theorem that a numerically trivial lc divisor is `∼_ℝ 0`. It named Gongyo, J. Algebraic Geom. 22 (2013), Theorem 1.2, for real coefficients, where the docstring cites Gongyo, Math. Res. Lett. 18 (2011), Lemma 6.2; a person must check which paper covers real coefficients.
4. S45 (`GeneralizedAbundance`): the round trip quoted the Generalised Abundance Conjecture of Lazić and Peternell from arXiv:1808.00438 and found the statement equal to it in dimension `n`.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S14 `SurfaceAbundance` | [S14-SurfaceAbundance.md](S14-SurfaceAbundance.md) | 2026-12-02 at fbe2dda | matches with minor differences: absolute case; lc branch only; the number of the theorem of Fujino | no |
| S17 `ThreefoldAbundance` | [S17-ThreefoldAbundance.md](S17-ThreefoldAbundance.md) | 2026-12-02 at fbe2dda | matches with minor differences: `ℝ`-semiample for a rational boundary | no |
| S43 `AbundanceNuZero` | [S43-AbundanceNuZero.md](S43-AbundanceNuZero.md) | 2026-12-02 at fbe2dda | matches with minor differences: `κ_σ` for `ν`; semiample for `∼_ℝ 0` | no |
| S45 `GeneralizedAbundance` | [S45-GeneralizedAbundance.md](S45-GeneralizedAbundance.md) | 2026-12-02 at fbe2dda | matches with minor differences: the conjecture of Lazić and Peternell in dimension `n` | no |

## The statements S03, S29 and S46 of milestone S1

The round trips of S03, S29 and S46 were made on 2026-12-02 at mmp-lean commit ef4c03f (`ef4c03fd573ab2b6bad97255e49b7b7dbb406e91`), one fresh model instance for each statement. The instance for S03 read only a copy of `Foundations.lean`, `Cohomology.lean`, `Curves.lean` and `Basic.lean` of `MinimalModel/Statements`, the instance for S29 a copy of `Termination.lean`, `Boundedness.lean`, `Enc.lean`, `Cones.lean`, `BasicRelative.lean`, `Curves.lean` and `Basic.lean`, and the instance for S46 a copy of `Abundance.lean`, `BasicRelative.lean`, `Curves.lean` and `Basic.lean`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit ef4c03f.

All three read back as matching, S03 and S29 with minor differences. None found a defect that needs a change of the statement. The points for a person:

1. S03 (`KollarTorsionFree`): the round trip read both parts as the theorems of Kollár (Ann. of Math. 123 (1986), Theorems 2.2 and 2.1(i)). For the form of the torsion-freeness with a boundary it named Fujino, Publ. RIMS 47 (2011), Theorem 6.3(i), and Kollár, Shafarevich maps, Theorem 10.19, where the docstring cites Fujino 3.4(i) and Kollár 10.15; a person must check the numbers. Part B asks `Y` normal, which the source does not.
2. S29 (`HanLiuReduction`): the round trip read the statement as Han and Liu, arXiv:2209.13122, Theorem 1.1, restricted to projective varieties and extremal flips, and argued that the proof of the source gives this form. It could not confirm by reading alone that `LogDiscrepancyIs` gives one value for each valuation.
3. S46 (`IitakaConj`): the round trip read the statement as Iitaka's conjecture `C_{n,m}` and found that a fibre that is not a normal variety only makes its clause empty, which the choice of `V` absorbs. It did not pin the section of Ueno, LNM 439.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S03 `KollarTorsionFree` | [S03-KollarTorsionFree.md](S03-KollarTorsionFree.md) | 2026-12-02 at ef4c03f | matches with minor differences: `Y` normal in part B; the numbers of the form with a boundary | no |
| S29 `HanLiuReduction` | [S29-HanLiuReduction.md](S29-HanLiuReduction.md) | 2026-12-02 at ef4c03f | matches with minor differences: projective varieties and extremal flips | no |
| S46 `IitakaConj` | [S46-IitakaConj.md](S46-IitakaConj.md) | 2026-12-02 at ef4c03f | matches | no |

## The statements S31, S34 and S37 of milestone S1

The round trips of S31, S34 and S37 were made on 2026-12-02 at mmp-lean commit 29d8c84 (`29d8c841ff74b9fb8c6284a0666a6bc00a96b197`), one fresh model instance for each statement. The instance for S31 read only a copy of `Models.lean`, `BasicRelative.lean`, `Curves.lean` and `Basic.lean` of `MinimalModel/Statements`, the instance for S34 a copy of the same files and `LinearSystems.lean`, and the instance for S37 a copy of `Models.lean`, `Cones.lean`, `Curves.lean` and `Basic.lean`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit 29d8c84.

S31 and S37 read back as matching with minor differences. S34 does not match: the round trip found a defect that needs a change of the statement. The points for a person:

1. S31 (`BCHM`): the round trip read the statement as BCHM, J. Amer. Math. Soc. 23 (2010), Theorem 1.2, and checked that the comparison of the discrepancies in the models is not vacuous. It cites Definition 3.6.7 for the models, where the docstring cites 3.6.6; a person must check the number.
2. S34 (`FinitenessOfModels`): the general ample divisor `A` is read with `IsVeryGeneral` on `RRSpace D`, the global sections of `𝒪_X(D)` on `X`. When this space has countably infinite dimension, as it has when `U` is affine of positive dimension and `π(X)` is not a point, each set of sections is very general, the empty set too, so the statement says nothing there. The Lean lemmas `isVeryGeneral_empty_of_basis` and `isVeryGeneral_of_basis` of `MinimalModel/Fidelity/BCHMModels.lean` prove this. The checks F2, F3 and F4 of S34 are recorded as no for this reason. A person must decide the fix, which this change does not make: restrict S34 to a projective `U`, or replace `IsVeryGeneral` on `RRSpace D` by a condition with content when the dimension is countably infinite, for example very general in a finite dimensional subspace that generates `𝒪_X(D)` over `U`.
3. S37 (`FanoTypeMDS`): the round trip read the statement as BCHM Corollary 1.3.2, the absolute case, with the Mori dream spaces of Hu and Keel, Michigan Math. J. 48 (2000), Definition 1.10. It argued that dlt in place of klt is the same on a `ℚ`-factorial `X`. The docstring cites Corollary 1.3.1 of arXiv:math/0610203v2; a person must check the number.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective. S34 adds the question of point 2: which fix of the very general condition to make.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S31 `BCHM` | [S31-BCHM.md](S31-BCHM.md) | 2026-12-02 at 29d8c84 | matches with minor differences: the global `∼_ℝ`; the number of the definition of the models | no |
| S34 `FinitenessOfModels` | [S34-FinitenessOfModels.md](S34-FinitenessOfModels.md) | 2026-12-02 at 29d8c84 | does not match: `IsVeryGeneral` on `RRSpace D` is vacuous in countably infinite dimension | no |
| S37 `FanoTypeMDS` | [S37-FanoTypeMDS.md](S37-FanoTypeMDS.md) | 2026-12-02 at 29d8c84 | matches with minor differences: dlt in place of klt; the absolute case | no |

## The statements S53, S54 and S55 of milestone S1

The round trips of S53, S54 and S55 were made on 2026-12-02 at mmp-lean commit f110bc9 (`f110bc925f0ada14e8652622db8935ff79bda9a0`), one fresh model instance for each statement. Each instance read only a copy of `Boundedness.lean`, `Enc.lean`, `Cones.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed. The conventions of `Basic.lean` above apply to all three. For these three, step 1 of "How to sign" reads the statement at commit f110bc9.

All three read back as matching with minor differences. The points for a person:

1. S53 (`BAB`): the round trip read the statement as Birkar, Ann. of Math. 193 (2021), Theorem 1.1, with normal integral `Vᵢ` and `Tᵢ`, which the docstring argues is no loss. It cites Section 2 of Birkar, Ann. of Math. 190 (2019) for bounded families, from memory, where the docstring cites Birkar 2.8; a person must check the reference.
2. S54 (`IndexConj`): the round trip read the statement as the klt form of the index conjecture with a finite set of rational coefficients, Y. Xu, arXiv:1905.00297, Conjectures 1.4 and 1.5, with `∼_ℝ 0` in place of `≡ 0`, which are the same for klt pairs.
3. S55 (`ConeConj`): the round trip read the statement as Totaro, Duke Math. J. 154 (2010), Conjecture 2.1, where the docstring cites Conjecture 1.1 of arXiv:0901.3361; a person must check the number. The statement adds `ℚ`-factoriality and leaves out the finiteness clauses, as the docstring says.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective; on S34, which fix of the very general condition to make; on S31, whether the models are those of BCHM Definition 3.6.6, as the docstring cites, or 3.6.7, as the round trip cites; on S37, whether the corollary is BCHM Corollary 1.3.1, as the docstring cites, or 1.3.2, as the round trip cites. S53 and S55 add the numbers of their references, points 1 and 3 above.

| Statement | File | Round trip | Finding of the round trip | F5 |
| --- | --- | --- | --- | --- |
| S53 `BAB` | [S53-BAB.md](S53-BAB.md) | 2026-12-02 at f110bc9 | matches with minor differences: normal integral `Vᵢ` and `Tᵢ`; EGA-style projective morphisms | no |
| S54 `IndexConj` | [S54-IndexConj.md](S54-IndexConj.md) | 2026-12-02 at f110bc9 | matches with minor differences: the klt form with finite rational coefficients; `∼_ℝ` in place of `≡` | no |
| S55 `ConeConj` | [S55-ConeConj.md](S55-ConeConj.md) | 2026-12-02 at f110bc9 | matches with minor differences: `ℚ`-factoriality added; finiteness clauses left out; the absolute case | no |

## The check F2 of S18, S21 and S44, and the open check F2 of S19 and S52

This batch adds no round trip: the round trips of S18, S19, S21, S44 and S52 are the ones above, and F5 stays no. It completes the check F2 of S18, S21 and S44 with the lemmas of `MinimalModel/Fidelity/LowDimInstances.lean` of mmp-lean: the toric pair `(ℙ³, H₀ + … + H₃)` for S18, which is a minimal model with no step; the toric pair `(ℙ⁴, H₀ + … + H₄)` for S21, which has `K + Δ ∼_ℝ 0` and no flip; and dimension `0` for S44, on the point. The instance of S44 tests the statement only in dimension `0`. The file `MinimalModel/Surface/Sections.lean` of tamnd/mmp-lean#198 proves that `h⁰` does not change under linear equivalence; once it is in `main`, an instance of S44 on a curve, such as `(ℙ¹, [0] + [∞])`, may be short.

Check F2 stays no for two statements:

1. S52 (`HanLiuEncACC`): an instance needs an exceptionally non-canonical pair of dimension 4, such as the germ `1/5 (1, 1, 1, 1)`, with its log discrepancies. This is more than 1500 lines of Lean.
2. S19 (`SpecialTermination`): a positive instance is impossible by the shape of the statement. Its hypothesis is an infinite sequence of steps from a `ℚ`-factorial dlt pair, and the termination of flips says that no such sequence exists; an instance of all the hypotheses would refute termination in that dimension. S19 is a step of a proof by contradiction. A person must decide whether check F2 should read "not applicable" for statements of this kind, in place of no.

The questions above stay open: on S07, whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`; on S21, whether the source needs `ℚ`-factoriality; on S24, whether Corollary 3.2 of Han, Liu and Zhuang covers the case (c) of dimension 4 with `Δ` big and no hypothesis that `K + Δ` is pseudo-effective; on S34, which fix of the very general condition to make; on S31, whether the models are those of BCHM Definition 3.6.6, as the docstring cites, or 3.6.7, as the round trip cites; on S37, whether the corollary is BCHM Corollary 1.3.1, as the docstring cites, or 1.3.2, as the round trip cites; on S53 and S55, the numbers of their references. S19 adds the question of point 2: whether check F2 is not applicable to it.

## The check F4 of S01, S05 and S09, and the check F3 of S46 and S02

This batch adds no round trip. The round trips of S01, S02, S05, S09 and S46 are the ones above, and F5 stays no.

The check F4 of S01 (`KleimanCriterion`), S05 (`ConeTheoremLc`) and S09 (`LengthOfExtremalRays`) is in the section "The statements S01, S05 and S09 of milestone S1" of `docs/fidelity/F4.md` of mmp-lean (tamnd/mmp-lean#218). The model is `(ℙ², 0)`. For S01, both sides of the equivalence are false for the divisor `0` of `ℙ²` (`projectivePlane_kleiman_zero`), and both sides are true for the line `L` (`projectivePlane_kleiman_line`). So the statement has content on each side. For S05, the pair `(𝔸¹, [0])` is lc and not klt, so S05 says more than S04. For S09, the ray of a line of `ℙ²` is a `K`-negative extremal ray, and its generator is not zero.

The check F3 of S46 and S02 uses a false variant on the point:

1. S46 (`IitakaConj`): the variant with `<` in place of `≤` is false for `n = m = 0` on the identity of the point (`not_iitakaConjStrict`, in `MinimalModel/Fidelity/IitakaStrict.lean` of mmp-lean, tamnd/mmp-lean#219).
2. S02 (`KawamataViehweg`): the variant that asks the vanishing of `H^i` for each `i ≥ 0`, and not only for `i > 0`, is false on the point (`not_kawamataViehwegAllDegrees`, in `MinimalModel/Fidelity/KawamataViehwegDegreeZero.lean` of mmp-lean, tamnd/mmp-lean#224). The function `1` gives a nonzero element of `H⁰` (`nontrivial_H_zero_divisorialSheaf`).

Check F3 stays no for three statements. A variant that follows from the instance of check F2, for example a swap of two quantifiers, does not show that the statement has content. So such a variant does not count for check F3.

1. S03 (`KollarTorsionFree`): the variant that asks a surjective map is false on `ℙ¹`. Its proof needs `H⁰` of the sheafification on `ℙ¹`. The estimate is 500 to 800 lines of Lean, and this batch does not do it.
2. S37 (`FanoTypeMDS`): a false variant needs a projective variety that is not a Mori dream space, or that is not `ℚ`-factorial. No such variety is in Lean.
3. S55 (`ConeConj`): a false variant needs a klt Calabi-Yau pair with an infinite group of automorphisms or with a nef cone that is not polyhedral, for example a K3 surface or `ℙ²` blown up at nine points. No such pair is in Lean.

## How to sign

1. Read the file of the statement: the round trip, the docstring and the Lean statement at commit c20dd75. Read KM98 or the source paper where the checklist names it.
2. Check each item of its checklist and of the checklist of the conventions above. Write the answer next to each item.
3. If the round trip and the docstring mean the same statement, record F5 with your name and the date of the comparison, in a checkout of tamnd/mmp, with mmp-agent that has tamnd/mmp-agent#25 or later:

   ```
   mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.Castelnuovo F5=true
   ```

   The command refuses `F5=true` without `-comparer`, and `mmp check` refuses an F5 that is yes without a name and a date. Then run `mmp check -content .` and `mmp trust`, and open a pull request with the record and the ticked checklist.
4. If they differ, open an issue in tamnd/mmp-lean with the item and the statement. F5 stays no.

A change of the statement after this round trip needs a new round trip before F5 can be yes. Compare the commit of mmp-lean in the file with `git log MinimalModel/Statements` in mmp-lean.

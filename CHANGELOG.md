# Changelog

Each release has a section. The newest release is first.

## Unreleased

### Changed

- `records/fidelity.json` has entries for the statements S08 (`MinimalModel.BasepointFree`), S13 (`MinimalModel.LcSurfaceMMP`) and S15 (`MinimalModel.ThreefoldFlips`) of milestone S1, which had none. F1 is yes for all three. F2 is yes for all three, with the models of `MinimalModel/Fidelity/BasepointLowDim.lean` of tamnd/mmp-lean (tamnd/mmp-lean#179): for S08 the pair `(ℙ², 0)` with `D = L` a line and `a = 1`, where `a D - K = 4 L` is nef and big and each multiple `b L` is free (`projectivePlanePairModel_basepointFree`); for S13 the pair `(ℙ², 0)`, from which no step starts, so each program ends at once with the Mori fibre space `ℙ² → Spec k` (`projectivePlanePairModel_lcSurfaceMMP`); for S15 the flop `(X, ¾ D₂ + ¾ D₄)` of the small resolution of the quadric cone, which has dimension three, is `ℚ`-factorial since each divisor of `X` is Cartier, and meets the hypotheses and the conclusion (`flopPairModelA_threefoldFlips`). F3 is yes for all three: the variant of S08 without the hypothesis that `D` is nef is false on `ℙ²` with `D = -L` (`not_basepointFreeNoNef`), the variant of S13 without the Mori fibre spaces in the conclusion is false on `(ℙ², 0)` (`not_lcSurfaceMMPNoMFS`), and the variant of S15 without the condition that `K_B + Δ_B` is ample over `Z` holds with `B = A` (`threefoldFlipsNoAmple`). F4 is yes for all three, with the attacks of `docs/fidelity/F4.md` of tamnd/mmp-lean#179; the attack on the `ℚ`-factoriality in S15 is blocked by an argument and not in Lean. The F5 round trips are in `docs/fidelity/F5/` (`S08-BasepointFree.md`, `S13-LcSurfaceMMP.md`, `S15-ThreefoldFlips.md`), and F5 stays no until a person signs.
- `records/fidelity.json` has entries for the statements S02 (`MinimalModel.KawamataViehweg`), S06 (`MinimalModel.ContractionTheorem`) and S07 (`MinimalModel.RationalityTheorem`) of milestone S1, which had none. F1 is yes for all three. F2 is yes for all three, with the models of `MinimalModel/Fidelity/FoundationsF2.lean` of tamnd/mmp-lean (tamnd/mmp-lean#178): for S02 the point `Spec k` with `Δ = 0`, the identity as `π` and `N = M = 0` meets the hypotheses (`pointPair_kawamataViehweg_hypotheses`); for S06 the structure morphism `ℙ² → Spec k` is the contraction of the face `NE(ℙ²)`, which is `K`-negative (`projectivePlanePairModel_contractionTheorem`); for S07 the nef threshold of `K_{ℙ²}` with respect to a line is `1/3`, with the denominator `3 = 1 · (dim ℙ² + 1)` (`projectivePlanePairModel_rationalityTheorem`). F3 is yes for S06 (the variant in which the contraction contracts each curve is false on `ℙ²` with the face `{0}`, `not_contractionTheoremAll`) and S07 (the variant with the bound `a · dim X` is false on `ℙ²`, `not_rationalityTheoremDim`), and no for S02, whose wrong variants need the cohomology of a line bundle on `ℙ¹`. F4 is yes for all three, with the attacks of `docs/fidelity/F4.md` of tamnd/mmp-lean#178. The F5 round trips are in `docs/fidelity/F5/` (`S02-KawamataViehweg.md`, `S06-ContractionTheorem.md`, `S07-RationalityTheorem.md`); all three read back as faithful with caveats, and F5 stays no until a person signs. For S07 the person must check whether KM98 Theorem 3.5 bounds the denominator of `r` or of `r / a`.
- `audit/axiom-mmp/heavy.txt` lists three more modules of AxiomMath/Stacks that the OOM killer stopped in segments 10 and 11 of the audit build: `RelativeProjLeftGradedTensorGlueChart`, `DeRham.KatzOdaCechProjection` and `DeRham.KatzOdaCechMulData`. The next segments build each of them alone before the full build. Segments 6 to 11 recorded a largest lean process of 8.7 to 12.1 GB and a largest sum of 17.8 to 21.4 GB.
- `records/fidelity.json` has entries for the statements S38 (`MinimalModel.StrongSarkisov`), S47 (`MinimalModel.BSemiampleness`) and S58 (`MinimalModel.CharP3foldLcMMP`) of milestone S4, which had none. F1 is yes for all three. F4 is yes for all three, with the attacks of `docs/fidelity/F4.md` of tamnd/mmp-lean (tamnd/mmp-lean#173). F3 is yes for S38 (the identity has no untwisting) and S58 (the variant without completeness holds), and no for S47. F2 is yes for S47, with the identity of `ℙ²` as an lc-trivial fibration (`bSemiampleness_hypotheses`, tamnd/mmp-lean#173, merge commit 7d46dea). F2 is no for S38, which needs a terminal Mori fibre space with a Sarkisov polarization in Lean, and for S58, which needs a model of dimension three in characteristic `p`. The F5 round trips are in `docs/fidelity/F5/` (`S38-StrongSarkisov.md`, `S47-BSemiampleness.md`, `S58-CharP3foldLcMMP.md`); all three read back as faithful with caveats, and F5 stays no until a person signs.
- F4 of S20 (`MinimalModel.Termination`) is yes in `records/fidelity.json`. Attack (2), that no step exists so `HasInfiniteFlips` is empty for a trivial reason, was open until the library had an instance of `IsFlip`. tamnd/mmp-lean#166 gives one: the flop of the small resolution of the projective quadric cone, with the pair `(X, ¾ D₂ + ¾ D₄)`, is a flip (`isFlip_flopPairModelA` in `MinimalModel/Fidelity/FlopStep.lean`), and the row of S20 in `docs/fidelity/F4.md` of mmp-lean now says passes. So the seven statements of spec 15 planned at S0 (S04, S10, S11, S12, S20, S22 and S33) have F1 to F4; F5 and F6 need people.
- S24 now matches Han, Liu and Zhuang (tamnd/mmp-lean#161). It said that every MMP terminates for klt pairs of dimension at most 5 with `Δ` big or `K + Δ` big, but the paper proves this in dimension 5 only when `K + Δ` is big, or `K + Δ` is pseudo-effective and `Δ` is big (Theorem 1.1, Corollary 3.2). The row S24 of spec 06, the statement and notes of the node `termination-big-le5` and the notes of `papers/HLZ25.yaml` now give the hypotheses of Corollary 3.2: `K + Δ` big, or `K + Δ` pseudo-effective and `Δ` big, or dimension 4 and `Δ` big. The row S25 of spec 06 now says what Hashizume claims, and spec 00, 01 and 03 give the dimensions that Han, Liu and Zhuang prove. The eval item `eval/statements/S023.yaml` is pinned to an older commit of mmp-lean and does not change.
- The paper record `papers/HLZ25.yaml` has the title of arXiv:2509.01501v1 (1 September 2025), "Effective termination of general type MMPs in dimension at most five". Before, it had a description in place of the title. The record now lists Theorem 1.1 for S24 and Corollary 3.12, the strong Sarkisov program in dimension 5, for S38, both as claims, and the node `termination-big-le5` cites Theorem 1.1. The notes say that in dimension 5 S24 also covers a big `Δ` with `K + Δ` not pseudo-effective, which Theorem 1.1 and Corollary 3.2 do not.
- `records/lean.json` is the record of the build of mmp-lean main at commit b1ea6fe (the artifact lean-record of the build run 46773320932), with tamnd/mmp-lean#138 to #147: the strong Sarkisov program S38 with the Sarkisov degree of He, the minimal model program for compact Kähler threefolds S59 and the plan of its check F2, the F2 instances of experiment E9, the normal semigroup algebras k[S_σ] of S6 and their localization at a face, and the complex torus ℂⁿ/ℤ[i]ⁿ. It has 4146 declarations, none with `sorry`. `records/replay.json` is the replay record of the trust run 46773351762 of the same commit, in which leanchecker --fresh, lean4lean and nanoda accepted the commit and `lake comparator --paranoid` matched each proof to its pinned statement. `records/trust.json` is written again from both, so Q0 to Q4 are yes at b1ea6fe.
- S38 and S59 are stated in mmp-lean. `MinimalModel.StrongSarkisov` (tamnd/mmp-lean#141) is He's Conjecture 3.2, the termination of the untwisting links that the Sarkisov degree chooses, with the degree in `MinimalModel/Statements/SarkisovDegree.lean`. `MinimalModel.KahlerThreefoldMMP` (tamnd/mmp-lean#142) is Höring-Peternell 2016, Theorem 1.1, in `MinimalModel/Statements/KahlerMMP.lean`. The notes of the nodes `strong-sarkisov` and `kahler-mmp-statement` say where the statements and their checks are and what each changes from its source, and `formalization.yaml` lists the two statements. The S38 node's statement now gives He's conjecture, because the Sarkisov degree may not strictly decrease. It is a theorem for n at most 4 (He); for n = 5 it is a claim of Han, Liu and Zhuang (arXiv:2509.01501, Corollary 3.12, a preprint), from their termination of 4-fold flips with big boundary and He's Corollary 3.5; for all n it is a claim of Hashizume. The records are not refreshed here, so the site shows the two nodes as stated only after the next refresh.
- The two S4 top theorems have pinned statements (tamnd/mmp-lean#135, `MinimalModel/Statements/ToricFlip.lean`): `MinimalModel.Toric.ToricFlipExists`, proved by `MinimalModel.Toric.toricFlipExists`, and `MinimalModel.Toric.ToricTermination`, proved by `MinimalModel.Toric.toricTermination`. The nodes `toric-flip` and `toric-termination` link them as statement and proof, so lake comparator checks both proofs (row Q4). Spec 14.2, the row S4 of spec 15 and `formalization.yaml` name the new theorems, and the trust report reads them with tamnd/mmp-agent#28. Q5 of both rows is not run, because `records/fidelity.json` has no entry for the pinned statements yet.
- `records/lean.json` is the record of the build of mmp-lean main at commit 2723389 (the artifact lean-record of the build run 46734848175), with tamnd/mmp-lean#124 to #137: the separation lemma of S6, the flop space and its divisors, canonical divisor and curve, the pinned statements of S4, and the ℚ-factorial and terminal complex spaces, plurisubharmonic functions, the positivity of line bundles, and the divisorial contractions, flips and programs of route R9. It has 3925 declarations, none with `sorry`. `records/replay.json` is the replay record of the trust run 46735805557 of the same commit, in which leanchecker --fresh, lean4lean and nanoda accepted the commit and `lake comparator --paranoid` matched each proof to its pinned statement. `records/trust.json` is written again from both, so Q0 to Q4 are yes at 2723389, and Q2 covers 6 proved nodes.
- The lab has experiment E9, the toric MMP with scaling (tamnd/mmp-agent#27), with the specs `lab/specs/e9-toric-mmp-3.yaml` and `lab/specs/e9-toric-mmp-4.yaml` and their first runs in `lab/runs/`. In dimension 3, 10000 runs with 22816 divisorial contractions and 9738 flips agree with Reid's toric Mori theory: each model is a simplicial fan, each 3-fold flip has type (2,2), and each run ends at a Mori fibre space after at most 14 steps. In dimension 4, 10000 runs with 28008 divisorial contractions and 31295 flips agree, with at most 23 steps. In 9 models of dimension 3 and 3 of dimension 4 two classes reach the same threshold, so the run does not check an ample divisor on them. The steps have no Lean check yet (S39), and the run does not compare with Yasuda 2603.13703.
- The map has the nodes of the two S4 top theorems of spec 14.2 that it did not have: `toric-flip`, the existence of toric flips (`MinimalModel.Toric.Fan.IsExtremalRay.flipExists`), and `toric-termination`, the termination of the toric program for each sequence of toric steps (`MinimalModel.Toric.not_exists_infinite_toricStep`). Each links its theorem as statement and proof, because neither has a pinned statement, and cites Reid 1983, Matsuki 2002, Fujino-Sato 2004 and Cox-Little-Schenck with the theorem numbers of the docstrings of mmp-lean. `records/lean.json` has both, with the standard axioms only and no `sorry`, so both are proved. The node of S39 (`toric-mmp`) uses them, and the route R3 links the five of its first nodes that are in the map. `records/trust.json` is written again: the rows of the two theorems have their nodes and the status proved, and Q2 covers 6 proved nodes. Row Q5 of the three S4 top theorems is still not run, and `formalization.yaml` lists the two theorems.
- The notes of the node of S38 (`StrongSarkisov`) say what its vocabulary lacks: the links and chains of S36 are in mmp-lean, and the Sarkisov degree is not. Stating S38 is Lean work, and the experiment E9 has no code in mmp yet, so both S4 items stay open.
- `records/replay.json` is the replay record of the trust run of mmp-lean e84c969 (tamnd/mmp-lean run 46690862307), the commit of `records/lean.json`: leanchecker --fresh, lean4lean and nanoda accepted the commit and `lake comparator --paranoid` matched each proof to its pinned statement. `records/trust.json` is written again from it, so rows Q3 and Q4 are yes at e84c969.
- `records/lean.json` is the record of the build of mmp-lean main at commit e84c969 (the artifact lean-record of the build run 46685017668), with tamnd/mmp-lean#117 to #123: the flop base Z, the flopping contraction `f : X → Z` and the swap of Z, the chart tools of 3-dimensional toric spaces and the charts of the flop space, Gordan's lemma for the cones of a fan (S6, step A1), the dimension of a germ of a complex space, and the checks AJ1 and AJ2 of the Ajit statements. It has 3572 declarations, none with `sorry`. The status of the nodes does not change: 70 nodes, 4 proved, 1 defined, 38 stated, 13 open, 6 claimed, 8 unstated. `records/trust.json` stays at c20dd75 until the trust run of e84c969.
- Rows Q3 and Q4 of the trust report are yes again: `records/replay.json` is the replay record of the trust run of mmp-lean c20dd75 (tamnd/mmp-lean run 46667799706), in which leanchecker --fresh, lean4lean and nanoda accepted the commit and `lake comparator --paranoid` matched each proof to its pinned statement. `records/trust.json` is written again from it.
- Audit step A3 is in progress. The workflow `audit-kernels` replays each module of the build of A1 of AxiomMath/MMP and AxiomMath/Stacks with `replayFromImports` of `leanchecker` (`audit/axiom-mmp/A3/replay.lean`), exports the seven theorems of A2 and all that they use with `leanexport`, and checks the export with the Lean kernel in an empty environment, lean4lean and nanoda. It has not run, because the build of A1 is not finished. `audit/axiom-mmp/A3-kernels.md` records the tools, what each check covers, and what is left.
- `docs/fidelity/F5/` keeps the round trips of check F5 for the fourteen statements of milestone S0, one file per statement, with the docstring and the Lean statement at mmp-lean commit c20dd75 and a checklist for the person who compares. The round trips of S10 (`Castelnuovo`) and S30 (`KltFlips`) were redone on 2026-12-01 at c20dd75, because tamnd/mmp-lean#101 changed them; the first round trip is kept as the record of the defects that #101 fixed. The order on the points of a scheme, which the round trip left open, is the specialization preorder of Mathlib, so `PrimeDivisor` and `Curve` mean what they say. F5 stays no for all fourteen: a person signs with `mmp fidelity set -comparer "NAME|YYYY-MM-DD"` (tamnd/mmp-agent#25), as `docs/fidelity/F5/README.md` says.
- The audit build records the memory of each segment: a sampler reads the resident memory of the lean processes every 15 seconds, because `/usr/bin/time` writes nothing when the timeout stops a segment, and so segments 1 to 4 of the second chain have no memory record. The record of A1 hashes the parts `.olean.server` and `.olean.private` of each module as well as the `.olean`, because AxiomMath/MMP uses the module system and the proofs are in the private part. `audit/axiom-mmp/heavy.txt` has two more modules that the OOM killer stopped in segments 3 and 4.
- Spec 14.2 and the row S4 of spec 15 name the top theorems of milestone S4 by their names in mmp-lean: `MinimalModel.Toric.Fan.IsExtremalRay.flipExists` (the existence of toric flips), `MinimalModel.Toric.not_exists_infinite_toricStep` (the termination of the toric program) and `MinimalModel.toricMMP` (S39, which proves the pinned statement `ToricMMP`). The names `MinimalModel.Toric.flipExists`, `MinimalModel.Toric.terminationOfFlips` and `MinimalModel.Toric.mmp` do not exist in mmp-lean. `records/trust.json` is written again with mmp of tamnd/mmp-agent main, with the same names, so the rows of the three theorems read their proofs in `records/lean.json`: Q2 is yes for each, and the row of `MinimalModel.toricMMP` has the node of S39.
- `records/trust.json` is the trust report of mmp-lean at commit c20dd75, the commit of `records/lean.json`, with a checkout of mmp-lean at that commit. `records/replay.json` is the newest replay record, of the scheduled trust run 46347221374 at commit 4c70d47. No trust run of c20dd75 exists yet, so the rows Q3 (the other kernels) and Q4 (lake comparator) are not run. They come back with the next trust run of a commit of `records/lean.json`. Q2 now covers 4 proved nodes, all with the standard axioms only.
- `records/lean.json` is the record of the build of mmp-lean main at commit c20dd75 (the artifact lean-record of the build run 46664263586), 39 commits after v0.0.20. It has 3357 declarations, none with `sorry`.
- The node of S39 (`toric-mmp`) links the proof `MinimalModel.toricMMP`, which lake comparator checks against the pinned statement `ToricMMP`, so its status is proved. Its notes name the first part `MinimalModel.Toric.toricMMP_not_exists_infinite` and the existence of toric flips `MinimalModel.Toric.Fan.IsExtremalRay.flipExists`. The toric formula for the mld at a torus-fixed point is still not stated.
- The notes of the nodes of S10 (`Castelnuovo`) and S30 (`KltFlips`) have a re-check of 2026-12-01 against the statements of tamnd/mmp-lean#101: F2 and F3 of S10 and F3 of S30 still hold at commit c20dd75. F2 of S30 stays open, because the library has no flip of a variety yet.
- `formalization.yaml` lists the three proved top theorems `MinimalModel.Toric.toricConeTheorem`, `MinimalModel.toricMMP` and `MinimalModel.shokurovLemma`.
- The fidelity record has F4 for S33 (`MinimalModelConj`) (tamnd/mmp-lean#111, #114, #115): the attack `B = A` is blocked in dimension two by the pair `(F₁, E + D_a + F + C₂)`, which is lc with `K + Δ ~ E` pseudo-effective and `(K + Δ) · E = -1`, so it is not a minimal model of itself. The other two attacks are blocked by arguments that are not formalized, as for S12. Of the fourteen S0 statements, only S20 (`Termination`) has no F4 now; the toric flip of `docs/fidelity/F4.md` in mmp-lean is in progress. The notes of the node of S33 give the pair. `pass` stays false.
- The fidelity record has entries for S28, S30, S32, S40, S41, S49 and S50 of milestone S0 (`ShokurovReduction`, `KltFlips`, `FiniteGenerationCanonical`, `Abundance`, `NonVanishing`, `ACCMld`, `LSCMld`), with F1 to F4, except F2 for S30 (tamnd/mmp-lean#102, #108, #109, #110, #112). F1: the check `Fidelity/Axioms.lean` of mmp-lean now covers all fourteen statements of S0. F2 and F3 are instances and wrong variants in dimensions zero and one, on `ℙ¹`, `ℙ²` and `𝔸¹`. F4 for S28, S30 and S32 has attacks that are blocked by arguments that are not formalized, as for S12. F2 for S30 needs a flip, and the toric flip of S20 is in progress. The notes of the seven nodes give the checks. `pass` stays false for all seven, because F5 is not done.
- The fidelity record has F4 for S22 (`TerminationLc4Rational`) (tamnd/mmp-lean#106): the library has a step of a program, the blow-down of the curve `E` of the Hirzebruch surface `F₁` to `P²`, from `(F₁, E/2)` to `(P², 0)`, with `(K + E/2) · E = -3/2`. So the attack that no step exists is blocked. The step is on a surface, and `IsMMPStep` does not fix the dimension. F4 stays open for S20 (`Termination`), because this step is a divisorial contraction, not a flip; `docs/fidelity/F4.md` in mmp-lean has the plan for a flip. The notes of the node of S22 give the step. `pass` stays false.
- The fidelity record has F2 for S22 (`TerminationLc4Rational`), with the instance on the projective space P⁴ (tamnd/mmp-lean#95): `(P⁴, 0)` is a projective lc pair of dimension 4 with rational boundary, and no step of a program starts at it, so it has no infinite program. The notes of the node of S22 give the instance. `pass` stays false, because F4 to F7 are not done, and the status stays claimed.
- The audit build builds `StacksFrontier.AlgebraicGeometry.ProjectiveBundle.Completion.VectorBundle` of AxiomMath/MMP alone, before the full build (`audit/axiom-mmp/heavy.txt`). The OOM killer stopped it in segment 39, when it used 6.4 GB next to other modules. The chain stopped at its limit of 40 runs, at job 29649 of 29721.
- The audit build frees the swap file and the Mathlib downloads before it saves the partial build, and it deletes the older caches only when the new cache exists. Segment 40 (run 46511496241) ran out of disk while it wrote the archive of the cache, the action only warned, and the next step deleted the cache of segment 39. So the partial build of the 40 runs is lost, and the chain starts again from segment 1.
- The fidelity record has F2 for S09 (`LengthOfExtremalRays`), with the instance on the projective plane (tamnd/mmp-lean#97): `(P², 0)` is klt, the ray of a line `L` is its only `K`-negative extremal ray, `L` is rational, and `-K · L = 3 ≤ 4`. It has F3 for S01 (`KleimanCriterion`) (tamnd/mmp-lean#98): with `0 ≤` in place of `0 <` the statement is false on `P²` with `D = 0`, and without `z ≠ 0` it is false on a point. The notes of the nodes of S09 and S01 give the checks. `pass` stays false for both.
- The fidelity record has F2 for S57 (`NotEffectiveNonVanishing4`), as a sanity instance (tamnd/mmp-lean#100): on `(P⁴, 0)` the divisor `D = mH` with `m ≥ 0` meets the hypotheses of the inner conjecture and has a nonzero section, so S57 is not true for a vacuous reason. The witness of the negation is not checked, and `pass` stays false. The notes of the node of S52 (`HanLiuEncACC`) say why its F2 is deferred, and that `IsEnc` matches the column `enc_hl` of the lab, not `enc`.
- The notes of the nodes of S10, S15, S26 and S30 record the changes of their statements in tamnd/mmp-lean#101, found by an independent round trip of the S0 statements (check F5): the conclusion of S10 (`Castelnuovo`) says that the fibre over the point is the curve `E`, and S15, S26 and S30 (`ThreefoldFlips`, `LcFlips`, `KltFlips`) assume that the base `Z` is projective. F5 is not recorded yet: a person must still compare the round trip with the docstrings.
- The fidelity record has F4 (the triviality attacks) for S04, S10, S11 and S12 of milestone S0 (tamnd/mmp-lean#102): no attack gives a trivial proof. For S04, S10 and S11, Lean lemmas block each attack. For S12, two attacks are blocked by arguments that are not formalized. F4 stays open for S20 and S22, because the library has no step of a program, so the attack that no step exists is not blocked, and for S33, because the library has no model with `K + Δ` pseudo-effective and not nef. `docs/fidelity/F4.md` in mmp-lean also has the attacks on S28, S30, S32, S40, S41, S49 and S50, which have no fidelity record yet.

### Added

- `records/fidelity.json` has entries for the toric statements of milestone S4: `MinimalModel.Toric.ToricFlipExists`, `MinimalModel.Toric.ToricTermination` and `MinimalModel.ToricMMP` (S39), and F4 for `MinimalModel.Toric.ToricConeTheorem`. F2 and F3 of `ToricTermination` and `ToricMMP` are the model `(F₁, D_E)` of the blow-up of `ℙ²` at a point and its exceptional curve in `MinimalModel/Fidelity/ToricStep.lean` (tamnd/mmp-lean#159 and #160). F4 is the new section "The toric statements of milestone S4" of `docs/fidelity/F4.md` of mmp-lean: `ToricConeTheorem` passes, and the three others pass (argued). F5 and F6 stay no for all four. `docs/fidelity/F5/` has their round trips, made at mmp-lean commit c37fa4d, with a checklist for the person who compares. The round trip found that the conclusion of `ToricFlipExists` did not tie the toric step to the extremal ray `R`, so the statement was weaker than its docstring ("the flip of `R`"). tamnd/mmp-lean#168 ties the step to `R`, and the round trip of the new statement, at mmp-lean commit 68c34a8, finds it faithful with caveats. F2 and F3 of `ToricFlipExists` stay no: a toric threefold with a flip, as a `Fan 3` in Lean, does not fit in one pull request of 800 lines (a follow-up in `docs/fidelity/F4.md` of mmp-lean estimates 1500 lines or more).
- The map has the node of the abstract Shokurov lemma (`shokurov-abstract`, route item O-R4-1 of spec 04.5, a top theorem of spec 14.2), with the pinned statement `MinimalModel.ShokurovLemma` and the proof `MinimalModel.shokurovLemma`, so its status is proved. The Shokurov reduction S28 uses it, and the route R4 links it.

## v0.0.20 - 2026-11-30

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.20 at commit 964c9fc.
- The fidelity record has F2 for S10 (`Castelnuovo`), with the instance on the Hirzebruch surface F₁ (tamnd/mmp-lean#78): `(F₁, 0)` is a smooth projective surface, and its exceptional curve `E` has `E² = -1` and `K · E = -1`. The notes of the node of S10 give the instance. `pass` stays false, because F4 and F5 are not done.

## v0.0.19 - 2026-11-30

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.19 at commit fc2bc6e.

### Added

- The map has six definition nodes for the Kähler vocabulary of route R9, as a plan for S59: reduced complex spaces (`complex-space-def`), divisors and the canonical divisor of a normal complex space (`analytic-divisor-def`), Kähler forms on complex spaces (`kahler-form-def`), Kähler pairs and their singularities (`kahler-pair-def`, a first node of spec 04.10), classes, nef and pseudo-effective classes and curves on compact Kähler spaces (`kahler-positivity-def`), and the steps of the program for Kähler threefolds (`kahler-mmp-step-def`). None of them is in mmp-lean.
- The paper records HP16 (Höring-Peternell, Invent. Math. 203, row T11-08), HP15 (Höring-Peternell, Mori fibre spaces for Kähler threefolds, new id T11-14) and CHP16 (Campana-Höring-Peternell, Ann. Sci. ENS 49, new id T11-15). Spec 07 must add the rows T11-14 and T11-15.

### Changed

- The node of S59 (`kahler-mmp-statement`) uses the new definition nodes, cites HP16 and HP15, and its notes give the precise statement of the sources and the reason why it is not in mmp-lean: Mathlib has no singular complex spaces. The route R9 links its first node `kahler-pair-def`.
- The fidelity record has F2 for S11 and S12, with the instance on the projective plane (tamnd/mmp-lean#68). The notes of the nodes of S10, S11 and S12 give the state of F2.

## v0.0.18 - 2026-11-30

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.18 at commit fc3c89a.

### Added

- The fidelity record of S60, with F1, F2 and F3 done.

### Changed

- The notes of the map nodes of S58 and S60 say that the two statements are in mmp-lean, and give the release of each.
- The notes of the map nodes of S04, S33 and S60 give the F2 instances on the projective line (tamnd/mmp-lean#60).

## v0.0.17 - 2026-11-30

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.17 at commit 554b54c.

### Added

- The reader role wrote the claim records of spec 01.3 in `claims/`. Each record has the title, the full author names, the current version and the first posting date from arXiv or from the public repository. Each record has the status `reading` and a first plan in its notes, except the withdrawn Landi record. The plans give 25 parts with the status `proposed`, from the sections that the reader read. Nothing is checked. The record of arXiv:2611.12744 now has the node S47, as its notes said.
- `audit/axiom-mmp/A5-reading/` has the draft A5 reports of the auditor role for the first 16 items of spec 04.3: variety, normal, prime divisor, Q-divisor, K_X, discrepancy, lc, nef on curves, the cone of curves, extremal ray, contraction, flip, divisorial contraction, Mori fibre space, `Program` and `IsMaximal`. Each report quotes the Lean text at commit 1f9ade3670, states the textbook definition, lists the differences and proposes a verdict. No reader has signed a report. Two readers must sign each one (F6). `audit/axiom-mmp/definitions.yaml` is a partial definition index of these items, made by hand until A4 makes it from the build. `audit/axiom-mmp/findings/1.yaml` is a draft finding on Q-factoriality in `Program`, with no severity. `records/audit.json` has A5 in progress.

## v0.0.16 - 2026-11-29

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.16 at commit 817054a.

## v0.0.15 - 2026-11-29

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.15 at commit 06ee84f.

### Added

- `docs/reviews/04.12-target-t.md`, the S3 review of Target T and its backups (04.12, Q-16). It finds that Target T, Han-Liu Conjecture 1.9(2') for toric enc 4-fold pairs with torus invariant boundary, follows at once from Ambro's toric ACC for mlds (2006), so it is not open. It proposes to change the target, with the toric case of Han-Liu Conjecture 1.8 as the first choice, if an expert confirms that it is open, and O-R6-2 as the first backup. Q-16 stays open until the owner and one expert have read the review.
- The audit build first builds each module of `audit/axiom-mmp/heavy.txt` alone in its memory-limited scope, then the rest in parallel. Segments 6 and 9 lost the same four modules to the OOM killer when they were built next to others, so their dependents never built.
- Four paper records for the sources of the S3 statements of mmp-lean: `Kol86` (Kollár, Higher direct images of dualizing sheaves I, row T2-03) for S03, `Bir21` (Birkar, arXiv:1609.05543, row T10-04) for S53, `Tot10` (Totaro, arXiv:0901.3361, row T10-11) for S55, and `HK00` (Hu and Keel, arXiv:math/0004017, row T7-09) for the definition of a Mori dream space in S37. The nodes of S03, S53, S55 and S37 cite them. Birkar Theorem 1.1 (BAB), Totaro Conjecture 1.1 (the cone conjecture) and Hu-Keel Definition 1.10 are checked against the arXiv copies. Kollár's paper is not on arXiv, so Theorem 2.1(i) (torsion-freeness) and Theorem 2.2 (injectivity) are checked only against papers that cite them: Fujino, arXiv:0704.0073, for Theorem 2.2, and Pareschi and Popa, arXiv:math/0608127, for Theorem 2.1(i). The records say so.
- The lab spec `e2-simplicial-mld-4` runs E2 in dimension 4 to index 6 over all simplicial toric germs, cyclic or not, isolated or not, with the family `simplicial` of mmp-agent in dimension 4 (mmp-agent #17). Its run is in `lab/runs`: 81 germs (3, 7, 16, 18 and 37 for the indices 2 to 6), with no mismatch. The isolated cyclic germs agree with the family `cyclic` of dimension 4, and the germs with a zero coordinate are the 3-fold germs of `e2-simplicial-mld-3` times a line. The run took 0.005 s. This is the measurement of Q-22, and spec 13.6.1 gives the plan for index 12: index 12 takes 0.03 s, so it runs on any machine. Spec 13.6 and the row of Q-22 have the measured times.
- `records/fidelity.json` has entries for eight more statements, from the theorems of `MinimalModel/Fidelity` in mmp-lean (#21, #22, #25). F2 holds for `KleimanCriterion` and `MinimalModelConj` (in dimension 0, the point is its own minimal model). F3 holds for `LengthOfExtremalRays`, `HanLiuEncACC`, `NotEffectiveNonVanishing4`, `Castelnuovo`, `SurfaceConeTheorem`, `SurfaceMMP` and `MinimalModelConj`: each variant without one hypothesis or one conclusion is proved trivially in Lean, so each clause of the statement does some work. F2 for S10, S11 and S12 needs a smooth projective surface with its intersection data in Lean, and it stays open. No statement passes yet, because F4 and F5 need the agents `refuter` and `explainer`.
- The workflow `audit-build` does steps A1, A2 and A4 of the audit of AxiomMath/MMP (spec 04.3) on the standard runners of GitHub. It builds the pinned commit in runs of at most 290 minutes, keeps the partial build in the cache between the runs, and starts each next run itself. The last run records the manifest, the hash of every `.olean`, the time and the memory, and runs `audit/axiom-mmp/A2.lean` (`#print axioms` on the seven theorems) and `audit/axiom-mmp/A4.lean`. A4 writes the definition index: each definition, structure, class and instance of AxiomMath/MMP and AxiomMath/Stacks in the closure of the seven statements, without the proofs, with its file, line and depth.
- The first run of the eval sets: `records/eval/2026-11-26-baseline-faithful.json`, from `mmp agent eval` of mmp-agent with the runner `constant:faithful`, which needs no model. It scores 50/100 on the statements and 30/60 on the audit at a cost of $0, the floor for a model run. `eval/README.md` lists the runs. The workflow `eval` of mmp-lean elaborated 357 of the 360 Lean texts of the sets. The tasks T004, T040 and T167 did not elaborate, and they are replaced by the next tasks of the order that pass the rules of the README.
- The runs of the lab specs `e2-cyclic-quotient-mld-3` and `e2-simplicial-mld-3` are made again with mmp-agent v0.0.4-5, where the family cyclic counts only the primitive points of the box (mmp-agent #16). The count `enc` of the family cyclic goes up from 25 to 88 germs to index 40, where 1/7(1, 1, 1), for example, has one divisor of log discrepancy at most 1 and not two. The two families now agree germ for germ on this count, so the note on the old count is gone from the summary of the simplicial run. The other outputs of the simplicial run are the same.
- The eval sets of spec 10.9 are in `eval/`: 200 Lean tasks with known answers (`eval/tasks`, 170 from Mathlib v4.35.0 and 30 from mmp-lean), 50 informal statements with the reviewed Lean statement and a planted wrong one (`eval/statements`), and 60 definitions with their reference, 30 with a planted difference (`eval/audit`). `eval/README.md` gives the format. `scripts/eval.py` checks the format, elaborates the Lean texts in mmp-lean (workflow `eval` there), and scores the answers of a runner with the pass rate and the cost. The lint workflow runs the format check.
- `records/fidelity.json` has an entry for `MinimalModel.Toric.ToricConeTheorem`, the statement of the S2 top theorem. F1 comes from `records/lean.json`. F2 and F3 are theorems of `MinimalModel/Fidelity/ToricCone.lean` (mmp-lean #23): on ℙ², the nef divisor `-K` has a nonnegative wall degree, `K` is not nef, and the variants with the degree at most 0 or more than 0 are false. The statement does not pass yet. F4 and F5 need the agents `refuter` and `explainer`, and F6 needs two reviewers.
- The lab spec `e2-simplicial-mld-3` runs E2 in dimension 3 over all simplicial toric germs to index 1200, cyclic or not, isolated or not, and its run is in `lab/runs`. The run of `e2-cyclic-quotient-mld-3` stays.
- The node finiteness-of-models (MM8GY5VB02) records the Lean statement S34 `FinitenessOfModels` of mmp-lean, BCHM Theorem E with a general ample divisor written out through linear systems and very general members over an uncountable field. Its statement and the S34 row of spec 06 and of the site now speak of weak log canonical models over $\mathcal{L}_A(V)$, as Theorem E does, and the vocabulary of the row is partial (linear systems).

### Changed

- Spec 11.2, 11.4, 00 and Q-20: Volumes 1, 5 and 6 are measured again from the outlines of P7 and P8 in mmp-handbook (#43 there). The new estimates are 220, 210 and 200 pages, down from 320, 340 and 300. Volumes 0 to 17 now total about 5,890 pages, and the whole handbook about 9,940.
- `records/replay.json` and `records/trust.json` are of the trust run of mmp-lean v0.0.4 at commit 600aa92.

### Fixed

- Spec 14.2 and 15 name the toric cone theorem `MinimalModel.Toric.toricConeTheorem`, the proof of the pinned statement `ToricConeTheorem`. The name `MinimalModel.Toric.coneTheorem` does not exist in mmp-lean. `records/trust.json` is written again from the same records with mmp-agent #13, and the trust report now finds the theorem: proved, with Q0 to Q4 yes.

## v0.0.4 - 2026-11-26

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.4 at commit 600aa92.

### Added

- `scripts/trust.sh` runs the workflow trust of mmp-lean at the release tag of `records/lean.json`, copies its replay record to `records/replay.json`, and writes `records/trust.json` with `mmp trust`. The node of the toric cone theorem names the pinned statement `MinimalModel.Toric.ToricConeTheorem` and its proof `MinimalModel.Toric.toricConeTheorem`.

### Fixed

- S52 and S29 now speak of the global mlds of enc pairs with coefficients in a finite set, as Han-Liu Conjecture 1.9(2') and Theorem 1.1 do. They spoke of germs before. Spec 04, 13 and 14 follow.
- The sources of S14, S29, S31, S43 and S45 are checked against the arXiv copies. S43 cites Gongyo, arXiv:1101.1394, Theorem 6.1 and Lemma 6.2, not Theorem 1.2. S45 cites the Generalised Abundance Conjecture of Lazić and Peternell, which the arXiv copy does not number, and asks for a rational boundary, a nef Cartier L and a semiample Q-divisor. The source of S34 is BCHM Theorem E, and its note says why no form without a general ample divisor is a result of BCHM.

## v0.0.3 - 2026-11-26

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.3 at commit 591c8a5.

### Added

- The map has the first three nodes of route R3: toric-fan (MMH8EFW2JT), toric-wall-relation (MMFAWNT87R) and toric-cone-theorem (MM6EHAYFKV), the combinatorial form of the toric cone theorem. S39, the toric MMP, uses the cone theorem.

## v0.0.2 - 2026-11-26

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.2 at commit 4d7b358.

### Fixed

- Spec 01.1 and 01.4 give the lc abundance of BWX for $p>42$ as a claim, as its claim record C9 does. Spec 01.1 gives the LSC of mlds in dimension at most 3 as proved (Ambro). Spec 13.3 uses the node MMXCD16PTN of S52 in its example, in place of a name that is not in the map.

### Added

- `records/fidelity.json` has its first four entries, written with `mmp fidelity set`. Each check marked true is a theorem of mmp-lean at commit 039551d. F1 comes from `records/lean.json`.
  - S04 `ConeTheoremKlt`: F2 by `pointModel_coneDecomposition`, the point is a projective klt pair and its cone of curves is decomposed. F3 by `affineLinePair_one_not_isKlt`, the pair (𝔸¹, [0]) is not klt.
  - S05 `ConeTheoremLc`: F2 by `pointPair_isLc` and `pointModel_coneDecomposition`. F3 by `affineLinePair_two_not_isLc`, the pair (𝔸¹, 2[0]) is not lc.
  - S20 `Termination`: F2 by `pointModel_terminates` and `pointVariety_dim`, the point is an lc pair of dimension 0 with no infinite sequence of flips. F3 by `exists_finite_program`, which shows that "some program is finite" is trivial, and by `affineLinePair_two_not_isLc`.
  - S22 `TerminationLc4Rational`: F3 by `exists_finite_program` and `affineLinePair_two_not_isLc`. F2 is not passed. The point has dimension 0, so it is not an instance of a statement about 4-folds.
- The klt, lc, terminal, canonical and dlt instances on the point (`pointPair_isKlt`, `pointPair_isLc`, `pointPair_isTerminal`, `pointPair_isCanonical`, `pointPair_isDlt`) check definitions. The record has entries for statements only, so they are named here and not in the record. F2 of the pair (𝔸¹, 0) is not proved and is not marked.
- `records/trust.json` is made again. Row Q5 says that 4 statements have an entry in `records/fidelity.json`. None passes, because F4 and F5 are not run.

### Fixed

- `records/trust.json` is made again from the current records. Its rows Q0 and Q1 read `records/lean.json` of mmp-lean v0.0.1, and the notes no longer say that the file is missing.

## v0.0.1 - 2026-11-26

### Changed

- `records/lean.json` is the record of the build of mmp-lean v0.0.1 at commit 6e779d0.

### Added

- The spec of the project, files 00 to 16, in `docs/spec/`.
- The map: 60 nodes for the statements S01 to S60 of spec 06.2, in `blueprint/nodes/`. No node has a Lean statement yet.
- The routes R1 to R9 of spec 04 in `blueprint/routes.yaml`, and the milestones S0 to S9 of spec 15 in `blueprint/milestones.yaml`.
- 21 paper records in `papers/`, from the data of spec 07. The read tags [S] and [U] of the spec are kept. No person has read a source for the records yet.
- `records/lean.json`, the record of the first build of mmp-lean at commit a577b5a. The 14 statements of S0 are in Lean: 7 are `stated`, 6 are `open`, and S22 is `claimed`.
- 16 claim records for the fresh claims of spec 01.3, in `claims/`. One claim (arXiv:2611.30971) has the status withdrawn.
- The audit of AxiomMath/MMP at commit 1f9ade3670 in `audit/axiom-mmp/`: the inventory of step A1 (in progress, the build is not done) and the plan of step A2 (not started).
- `records/audit.json` with the state of the steps A1 to A8. The other records are reset to the S0 state.
- The lab spec of experiment E2 in dimension 3, and its first run to index 40, in `lab/`.
- The pages of the site: home, program, statements, map, audit, trust, routes, papers, learn, handbook, code and about.
- `scripts/release.sh`, which releases one version of mmp, mmp-agent, mmp-lean and mmp-handbook in sync. The handbook release pins the release commits of mmp and mmp-lean, and its tag builds the PDF and EPUB books.
- The deploy workflow for mmp.tamnd.com, and the files README, CITATION, CONTRIBUTING and SECURITY.

### Fixed

- The record of the first E2 run has the commit of mmp-agent that made it, and the host `darwin/arm64` in place of the name of the machine. The outputs and their hashes are the same.
- The page `/audit/` has no hand-written state of the steps. The tables of the page show the state from `records/audit.json`.

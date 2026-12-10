# The rows of tiers T1 to T6 that are left

This list is written by `scripts/tiers.py write` from `records/tiers.json`, with formalization.yaml of mmp-lean at commit 4e394d5 and `records/lean.json` at commit a0c6224. Do not edit it by hand. Milestone S8 (spec 15) asks that tiers T1 to T6 be at least 90 percent `proved`, `proved-mod` or `proved-ext`. A row is left when its status is none of these three. A row whose column Use is `read` asks for no Lean statement; it is counted apart and not listed.

A row of definitions only is `defined`. Spec 15 counts only `proved`, `proved-mod` and `proved-ext`, so these rows are listed, although they need no Lean proof. The next step is the step that the status and the column Use give: state it, prove it, bridge it, or make the example. After it come the named hypotheses and the rows that the row waits on.

| Tier | Rows | Read | Done | Left | proved | proved-ext | proved-mod | defined | stated | open | claimed | unstated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | 16 | 0 | 0 of 16 | 16 | 0 | 0 | 0 | 13 | 1 | 1 | 0 | 1 |
| T2 | 13 | 2 | 0 of 11 | 11 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 4 |
| T3 | 12 | 0 | 2 of 12 | 10 | 0 | 0 | 2 | 0 | 9 | 0 | 1 | 0 |
| T4 | 13 | 2 | 0 of 11 | 11 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 8 |
| T5 | 12 | 1 | 5 of 11 | 6 | 5 | 0 | 0 | 2 | 0 | 1 | 0 | 3 |
| T6 | 8 | 0 | 0 of 8 | 8 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 3 |

## T1

| Row | Work | Use | Status | Next step |
|---|---|---|---|---|
| T1-01 | schemes, morphisms of finite type, separated and proper morphisms | reuse | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-02 | normal schemes, Serre's criterion $R_1 + S_2$, discrete valuations at codimension one points | prove | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-03 | Weil divisors, principal divisors, linear equivalence; $\mathbb{Q}$- and $\mathbb{R}$-divisors | port | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-04 | Cartier divisors, $\mathbb{Q}$-Cartier and $\mathbb{R}$-Cartier divisors, $\mathbb{Q}$-factoriality | port | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-05 | the canonical divisor of a normal variety; reflexive sheaves $\mathcal{O}_X(D)$ | bridge | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-06 | line bundles, the Picard group, pullback of Cartier divisors | prove | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-07 | intersection numbers by Euler characteristics (Snapper; Kleiman 1966) | port | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-08 | $N^1(X)$, $N_1(X)$, the theorem of the base | state | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-09 | the closed cone of curves $\overline{NE}(X)$ | bridge | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-10 | ample, very ample, nef; Kleiman's criterion; Nakai-Moishezon | prove | `stated` | prove it; KleimanCriterion is the named hypothesis H5 of S5, used by T3-04 |
| T1-11 | big and pseudo-effective divisors, Kodaira's lemma, the volume | prove | `unstated` | state it: the volume vol has no Lean definition |
| T1-12 | section rings, Iitaka dimension, Iitaka fibration | prove | `open` | none planned: an open conjecture; IitakaConj is S46; the definition iitakaDim builds |
| T1-13 | Nakayama's $\sigma$-decomposition and $\kappa_\sigma$ (Nakayama, MSJ Memoirs 14, 2004) | state | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-14 | coherent cohomology, Serre vanishing, Serre duality | state | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-15 | blow-ups and birational maps of varieties | prove | `defined` | none in Lean: the row gives definitions only, and they build |
| T1-16 | resolution of singularities in char 0 (Hironaka 1964; Kollár, Annals Studies 166) | state | `defined` | none in Lean: the row gives definitions only, and they build |

Done: none. To read: none.

## T2

| Row | Work | Use | Status | Next step |
|---|---|---|---|---|
| T2-01 | Kodaira vanishing | bridge | `unstated` | state it: Kodaira vanishing has no Lean statement of its own; S02 KawamataViehweg (row T2-02) contains it as a special case |
| T2-02 | Kawamata-Viehweg vanishing (Kawamata 1982; Viehweg 1982) | bridge | `stated` | bridge it to AxiomMath/MMP (proved-ext), or prove it; AxiomMath/MMP has it for smooth varieties with an snc boundary |
| T2-03 | Kollár injectivity and torsion freeness (Ann. of Math. 123, 1986) | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved |
| T2-04 | the non-vanishing theorem of Shokurov (1985) | state | `unstated` | state it: the non-vanishing theorem of Shokurov has no Lean statement; NonVanishing is the non-vanishing conjecture, another statement |
| T2-05 | the basepoint free theorem (Kawamata, Shokurov) | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved; the proof of KM98 uses the non-vanishing theorem (T2-04, not stated) and Kawamata-Viehweg vanishing (T2-02) |
| T2-06 | the rationality theorem | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved; the proof of KM98 uses T2-02 and T2-04 |
| T2-07 | the cone theorem for klt pairs (Mori 1982; Kawamata 1984) | bridge | `stated` | bridge it to AxiomMath/MMP (proved-ext), or prove it; AxiomMath/MMP has the relative cone theorem for klt pairs; the proof of KM98 uses T2-05 and T2-06 |
| T2-08 | the contraction theorem | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved; the proof of KM98 uses T2-05 and T2-07 |
| T2-09 | bend and break; lengths of extremal rays (Mori 1982; Kawamata 1991) | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved; the proof uses bend and break, which has no Lean statement |
| T2-11 | Fujino, "Fundamental theorems for the log minimal model program", arXiv:0909.4445 | state | `unstated` | state it: the contraction and vanishing theorems for lc pairs of Fujino have no Lean statement; only the cone theorem S05 ConeTheoremLc is stated |
| T2-13 | Nadel vanishing and multiplier ideals (Lazarsfeld II, Chapter 9) | state | `unstated` | state it: Nadel vanishing and multiplier ideals have no Lean definition or statement |

Done: none. To read: T2-10, T2-12.

## T3

| Row | Work | Use | Status | Next step |
|---|---|---|---|---|
| T3-01 | the intersection form on a smooth projective surface, Riemann-Roch, the adjunction formula | prove | `stated` | prove it; SurfaceRiemannRoch and SurfaceIntersectionForm are the named hypotheses H2 and H3 of S5, used by T3-02 and T3-04 |
| T3-03 | Castelnuovo's contraction criterion | prove | `stated` | prove it; the plan of S5 proves Surface.castelnuovo mod H1 RegularSurfacePoints, H2 SurfaceRiemannRoch, H3 SurfaceIntersectionForm, H4 FreeContraction and H5 KleimanCriterion |
| T3-05 | minimal models of smooth surfaces, ruled surfaces, $\mathbb{P}^2$ | prove | `stated` | prove it; the plan of S5 proves Surface.minimalModel mod H1 to H5, after T3-03 and T3-04 |
| T3-06 | Zariski decomposition (Zariski 1962; Fujita) | prove | `stated` | prove it; the negative definite part uses T3-02 |
| T3-07 | Artin's contractibility criterion; rational and elliptic surface singularities | prove | `stated` | prove it |
| T3-08 | Fujino, "Minimal model theory for log surfaces", Publ. RIMS 48 (2012) | prove | `stated` | prove it; the proof of Fujino uses T3-03 and T3-04 |
| T3-09 | abundance for surfaces (Enriques-Kodaira classification; Fujino for lc) | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved |
| T3-10 | Tanaka, the MMP for excellent surfaces in all characteristics (2014 to 2018) | prove | `stated` | prove it |
| T3-11 | Enokizono and Moriyama, arXiv:2609.12478 | state | `claimed` | check the claim (route R1) |
| T3-12 | Alexeev and Liu, arXiv:1612.09116, 1803.09582 | ex | `stated` | prove it |

Done: T3-02 (`proved-mod`), T3-04 (`proved-mod`). To read: none.

## T4

| Row | Work | Use | Status | Next step |
|---|---|---|---|---|
| T4-01 | discrepancy and log discrepancy over divisorial valuations (KM98 2.3) | prove | `defined` | none in Lean: the row gives definitions only, and they build |
| T4-02 | terminal, canonical, klt, plt, dlt, lc (KM98 2.3, Kollár 2013 Chapter 2) | bridge | `defined` | none in Lean: the row gives definitions only, and they build |
| T4-03 | the test on one log resolution (KM98 2.32) | prove | `unstated` | state it: the test on one log resolution (KM98 2.32), isKlt_iff_of_logResolution, has no Lean statement |
| T4-04 | cones over curves and quotient singularities; the Reid-Tai criterion | prove | `unstated` | state it: cones over curves, quotient singularities and the Reid-Tai criterion have no Lean definition or statement; MinimalModel/Fidelity/Ajit.lean only computes the age of one cyclic quotient singularity |
| T4-05 | Mori's classification of terminal 3-fold singularities; Reid's basket | ex | `unstated` | make the example or the computation (spec 13): Mori's classification of terminal 3-fold singularities and Reid's basket have no Lean object, and experiment E1 of spec 13 has no run |
| T4-06 | inversion of adjunction (Kawakita, Invent. Math. 167, 2007) | state | `unstated` | state it: inversion of adjunction (Kawakita) has no Lean statement |
| T4-07 | minimal log discrepancies (Shokurov; Ambro 1999); log canonical thresholds | prove | `defined` | none in Lean: the row gives definitions only, and they build |
| T4-08 | Ein, Mustaţă and Yasuda, Invent. Math. 153 (2003), math/0209392 | state | `unstated` | state it: the theorems of Ein, Mustata and Yasuda on smooth and lci varieties have no Lean statement; LSCMld (S50) is the general conjecture |
| T4-09 | Kawakita, arXiv:2312.13599, 2412.03006 | state | `unstated` | state it: the ACC for mld of Kawakita on smooth 3-folds and on a fixed 3-fold has no Lean statement |
| T4-10 | Han, Liu and Luo, arXiv:2202.05287; Liu and Luo, arXiv:2207.04610 | state | `unstated` | state it: the ACC for 3-fold mld near 1 and the accumulation point 5/6 of Han, Liu and Luo have no Lean statement |
| T4-11 | Nakamura and Shibata, Duke 175 (2026), arXiv:2404.06164; arXiv:2608.28038 | ex | `unstated` | make the example or the computation (spec 13): the counterexamples of Nakamura and Shibata (PIA, LSC in families, the index conjecture outside klt) have no Lean object |

Done: none. To read: T4-12, T4-13.

## T5

| Row | Work | Use | Status | Next step |
|---|---|---|---|---|
| T5-02 | fans, simplicial and complete fans, projectivity by support functions | port | `defined` | none in Lean: the row gives definitions only, and they build |
| T5-07 | toric discrepancies and mld by the Newton polytope; Borisov's toric ACC for mld | prove | `unstated` | state it: Borisov's toric ACC for mld has no Lean statement, and the formula of the toric mld by the Newton polytope is only proved as an upper bound |
| T5-08 | Ambro, LSC of mld for toric varieties (1999) | prove | `unstated` | state it: Ambro's lower semicontinuity of mld for toric varieties has no Lean statement |
| T5-09 | the secondary fan and Mori dream spaces (Cox-Little-Schenck Chapter 15; Hu-Keel, math/0004017) | prove | `unstated` | state it: the secondary fan has no Lean definition, and S37 FanoTypeMDS has no toric case |
| T5-10 | the scheme of a fan, and the dictionary from fans to `Scheme` | port | `defined` | none in Lean: the row gives definitions only, and they build |
| T5-11 | Han and Liu, arXiv:2209.13122, Geom. Topol. 29 (2025), Conj. 1.9(2') | state | `open` | none planned: an open conjecture; HanLiuEncACC is S52, Target T of route R3; milestone S8 asks only for partial results on it |

Done: T5-01 (`proved`), T5-03 (`proved`), T5-04 (`proved`), T5-05 (`proved`), T5-06 (`proved`). To read: T5-12.

## T6

| Row | Work | Use | Status | Next step |
|---|---|---|---|---|
| T6-01 | Mori, "Flip theorem and the existence of minimal models for 3-folds", JAMS 1 (1988) | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved |
| T6-02 | Shokurov, "3-fold log flips", Izv. 40 (1992) | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved |
| T6-03 | Kawamata, "Termination of log flips for algebraic 3-folds" (1992); Shokurov 1996 | bridge | `stated` | bridge it to AxiomMath/MMP (proved-ext), or prove it; AxiomMath/MMP has the 3-fold program |
| T6-04 | Miyaoka 1988; Kawamata, Invent. Math. 108 (1992); Keel, Matsuki and McKernan, Duke 75 (1994) | state | `stated` | prove it; spec 07 plans only the statement, a named hypothesis until it is proved |
| T6-05 | the lc 3-fold program as AxiomMath/MMP states it (`projectiveLowerLogMMP_three`) | bridge | `stated` | bridge it to AxiomMath/MMP (proved-ext), or prove it; AxiomMath/MMP has projectiveLowerLogMMP_three |
| T6-06 | Chen and Chen, arXiv:1302.0374, Compositio 151 (2014); Zhu, arXiv:0710.4409 | ex | `unstated` | make the example or the computation (spec 13): the bound vol >= 1/1680 and the case chi = 1 of Chen and Chen have no Lean statement, and experiment E1 of spec 13 has no run |
| T6-07 | Brown, Kasprzyk and Reid, the graded ring database (39,550 baskets) | ex | `unstated` | make the example or the computation (spec 13): the graded ring database of Brown, Kasprzyk and Reid is not in the repositories, and experiment E1 of spec 13 has no run |
| T6-08 | Yasuda, arXiv:2603.13703 | ex | `unstated` | make the example or the computation (spec 13): the algorithm of Yasuda for the 3-fold MMP over computable fields has no Lean object |

Done: none. To read: none.

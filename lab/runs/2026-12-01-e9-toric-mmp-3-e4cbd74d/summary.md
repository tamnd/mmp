# 2026-12-01-e9-toric-mmp-3-e4cbd74d

For 10000 random projective simplicial toric 3-folds, does the toric MMP with scaling of an ample divisor end at a Mori fibre space, with each step a divisorial contraction or a flip of type (2,2) whose next model is a projective simplicial fan, and how many steps, flips and ends of each kind are there?

Result: agrees: in 10000 runs of the toric MMP with scaling in dimension 3, with 22816 divisorial contractions and 9738 flips, each step has the shape of Reid's toric Mori theory, each model is a simplicial fan, all but 9 with a checked ample divisor, and each run ends at a Mori fibre space after at most 14 steps.

## What the run does

The run draws 10000 random projective simplicial toric 3-folds, run i from the PCG generator of (seed 1, i). A fan is the normal fan of the polytope P = {m : <m, v_j> >= -h_j}, for k random primitive vectors v_j with coordinates in [-3, 3], k from 4 to 10, and random heights h_j from 1 to 1000. When the fan is complete and simplicial, H = sum h_j D_j is ample on it; otherwise the run draws again (17162 fans drawn for 10000 runs). The vectors that are not normals of facets of P are not rays and are dropped.

Each fan runs the K-MMP with scaling of H. A class of curves is a relation sum b_j v_j = 0 among the rays, with D_j . b = b_j, so K . b = -sum b_j and H . b = sum h_j b_j, and the cone of curves is spanned by the relations of the walls. The threshold t is the largest (-K . b) / (H . b) over the walls with K . b < 0, so K + tH is nef, and the step contracts the class that reaches it. When several classes reach it, a second random divisor A picks the class with the largest (A . b) / (H . b), which is an extremal ray of the face. With alpha the rays where the relation is negative and beta those where it is positive: alpha empty is a Mori fibre space with fibres of dimension |beta| - 1, and the run ends; |alpha| = 1 is a divisorial contraction, which removes the ray of alpha; |alpha| >= 2 is a flip of type (|alpha|, |beta|). The step replaces the cones (alpha + beta + gamma) - rho, rho in beta, of each wall of the ray by the cones (alpha + beta + gamma) - rho, rho in alpha (Reid 1983).

## The checks

Each run checks at each model and step:

- the fan is complete and simplicial: each cone has independent rays, each wall lies in two maximal cones on opposite sides of it, and fixed points off the walls lie in one maximal cone;
- the first fan has H positive on each wall curve, so H is ample (Cox, Little and Schenck, Theorem 6.4.9), and K + tH is nef at each threshold, so the thresholds do not increase;
- each wall of the contracted ray lies in the cones (alpha + beta + gamma) - rho, rho in beta, all of which are cones of the fan; when K + tH is zero on no wall of another class, it is the pullback of an ample divisor of the base, so the base is projective, and the step records base_witness;
- after a divisorial contraction no cone has the ray of alpha, and the Picard number drops by one; after a flip it stays, and the new walls inside the flipped cones have the class -R, on which K is positive;
- K + tH is nef on the next model, and (1 + e) K + tH, with e the smallest of 1 and the halves of (K + tH) . b / -K . b over the walls with K . b < 0, is positive on each of its wall curves, so the next model is projective; models.ample in runs.json is this divisor. When K + tH is zero only on R this divisor must be ample, and the run fails if it is not. When K + tH is zero on other classes too, as at a tie or after a flip at the same threshold, whose flipped class -R stays in the face, the divisor need not be ample, and a model where it is not lists no ample divisor;
- in dimension 3 each flip has the type (2,2);
- each run ends at a Mori fibre space: K of a complete toric variety is not pseudo-effective, so it is never nef, and toric flips terminate, so a run has fewer than 200 steps.

Runs that fail a check: 0 of 10000. Steps with K + tH zero only on the walls of R, so with the base checked projective: 32543 of 32554. Steps and ends with K + tH zero on other classes too: 11. Models with no checked ample divisor: 9.

The cases by hand:

| fan | by hand | the run |
|---|---|---|
| P^3 | Mori fibre space, fibre 3, base 0 | the same |
| P(1,1,1,2) | Mori fibre space, fibre 3, base 0 | the same |
| P^1 x P^1 x P^1 | Mori fibre space, fibre 1, base 2 | the same |
| Bl_p P^3, H near the exceptional divisor | divisorial (1,3); Mori fibre space, fibre 3, base 0 | the same |
| Bl_p P^3, H near the P^1-bundle | Mori fibre space, fibre 1, base 2 | the same |
| a flip, then a divisorial contraction | flip (2,2); divisorial (1,3); Mori fibre space, fibre 2, base 1 | the same |

## The counts

10000 runs, 32554 steps: 22816 divisorial contractions and 9738 flips.

| steps | runs |
|---|---|
| 0 | 636 |
| 1 | 1519 |
| 2 | 1867 |
| 3 | 1913 |
| 4 | 1554 |
| 5 | 1067 |
| 6 | 691 |
| 7 | 399 |
| 8 | 206 |
| 9 | 91 |
| 10 | 36 |
| 11 | 14 |
| 12 | 2 |
| 13 | 3 |
| 14 | 2 |

| flips | runs |
|---|---|
| 0 | 4152 |
| 1 | 3314 |
| 2 | 1588 |
| 3 | 650 |
| 4 | 212 |
| 5 | 65 |
| 6 | 11 |
| 7 | 5 |
| 8 | 3 |

| step (|alpha|,|beta|) | count |
|---|---|
| divisorial (1,2) | 983 |
| divisorial (1,3) | 21833 |
| flip (2,2) | 9738 |

| end | runs |
|---|---|
| fibre 1, base 2 | 243 |
| fibre 2, base 1 | 713 |
| fibre 3, base 0 | 9044 |

| Picard number of the first model | runs |
|---|---|
| 1 | 531 |
| 2 | 1836 |
| 3 | 3098 |
| 4 | 2671 |
| 5 | 1445 |
| 6 | 374 |
| 7 | 45 |

runs.json lists the runs 0 to 49, one on each line, with the rays, the heights, each model with its cones and its ample divisor, each step with its relation, alpha, beta and the cones of its base, and the end. stats.json has the counts.

## Notes

E9 in Go, with no container and no network. A fan is the normal fan of a random polytope with at most 10 facets and normals in [-3, 3]^3, so H, the sum of the heights times the divisors, is ample. runs.json lists the first 50 runs in full, as the lists of fans of spec 13.5, and stats.json counts all of them. The run takes about a second. The dimension 4 is the same spec with dimension 4. The steps have no Lean check yet (S39), and the run does not compare with Yasuda 2603.13703 (13.4).

## What the run does not do

- It is a computation, not a proof. Only a certificate that Lean checks makes a theorem (spec 13.5).
- It does not run the fans through the Lean toric code. Spec 13.4 asks for that when the toric cone, contraction and flip theorems are proved, so that each run becomes an F2 instance of S39 `ToricMMP` (milestone S4). The models and steps of runs.json are the data for that check: the rays, the cones, an ample divisor of each model and the base of each step, in the terms of `MinimalModel.Toric.IsToricStep`. It is still to do.
- It does not compare the runs with the 3-fold MMP algorithm of Yasuda (2603.13703), which spec 13.4 asks for where both apply [U].
- It draws random fans only, not the fans of the toric lists of spec 13.2 (Kasprzyk, Kreuzer-Skarke, the smooth toric Fano varieties). The family lists needs those data in the content repository, with their licences checked.
- It runs the K-MMP with scaling of one ample divisor of the heights, not every toric MMP of the fan.
- It runs in the mmp binary, not in a container with pinned images, and it uses no network and no other tool. The record gives the commit of mmp and the seed, so the outputs are reproducible.

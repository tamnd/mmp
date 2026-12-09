# 2026-11-29-e1-baskets-d1e24aff

Does an independent basket search with exact arithmetic give the baskets of Chen and Chen with delta >= 13 and vol >= 1/1680 (arXiv:1302.0374 v4), and the counts of Section 3 of Bie, Du and Yu for 1/1680 <= vol < 1/420 (arXiv:2611.12786 v1)?

Result: mismatch: 12 of 64 numbers disagree with the papers.

## What the run does

The run computes baskets of 3-folds of general type with the project's own code, `lab/code/e1_baskets.py`. It uses exact arithmetic only: integers and fractions. A basket is a set of points of type 1/r(1, -1, b). The volume V and the plurigenera P_m come from Reid's plurigenus formula with chi = chi(O_X), as in (2.1) and (2.2) of Bie, Du and Yu. A packing (b,r)+(c,t) -> (b+c,r+t) with |bt - cr| = 1 lowers V by 1/(rt(r+t)) and changes P_m only for m > r + t. The run asserts these two facts for each packing that it uses.

The initial basket B^(5) has points (1,2), (1,3), (2,5), (1,4) and a tail of points (1,r) with r >= 5. The run does not use the closed formulas of the papers for B^(5). It solves the four equations P_3, ..., P_6 of Reid's formula for the four counts, and then compares the solution with the closed formulas.

Part A checks known results of Chen and Chen, arXiv:1302.0374 v4 (CC15). It computes K^3 and delta for each row of Tables F-0, F-1 and F-2 again. Then it searches all baskets with delta >= 13 for chi = 0..9 and P_2 in {0, 1}, without a lower bound on the volume. The search makes the packings in the order of their level and cuts a node when a final P_m with m <= 12 is at least 2. It compares the baskets that pass the tests with the tables. For chi = 8..60 it makes the same search only up to level 12, where a point (1, 13) stands for every point (1, r) with r >= 13; if no node is left, that chi has no basket with delta >= 13. For chi <= -1 there is nothing to search: P_2 <= 1 gives V <= 2 + 6 chi < 0.

Part B checks Section 3 of Bie, Du and Yu, arXiv:2611.12786 v1 (BDY), for chi = 2 and chi = 3: Lemma 3.1, the initial baskets, the packing closure of Proposition 3.2 with its final tests, and the published volume filters after it. If the spec has the bundle, the run also reads the ancillary file arithmetic_bundle.json as JSON data and compares the lists of the bundle with its own lists. It runs no code from the bundle.

## The checks

64 checks: 52 agree, 12 disagree.

| part | place | quantity | paper | the run | agrees |
|---|---|---|---|---|---|
| A | CC15 Theorem 5.1 | values of chi in 8..60 with a basket B^(12) that can come from a basket with delta >= 13 | none: Tables F have chi = 2, 3, 4 only | () | yes |
| A | CC15 Theorem 5.1 | formal baskets with delta >= 13 and P_2 = 1 | none (P_2 = 0) | 0 | yes |
| A | CC15 Table F-2, type 14 | K^3 and delta of {10×(1,2), (3,7), 2×(2,5), 2×(3,8), 6×(1,3), 2×(2,7), (1,4), (1,5)} as printed, chi = 4, P_2 = 0 | K^3 = 1/770, delta = 14 | (191/70, 3) | no |
| A | CC15 Table F-2, type 50 | K^3 and delta of {6×(1,2), 2×(2,5), (4,11), 3×(1,3), 2×(2,7), (1,4), 2×(2,9)} as printed, chi = 3, P_2 = 0 | K^3 = 41/13860, delta = 14 | (18521/13860, 3) | no |
| A | CC15 Tables F-0 to F-2 | rows with K^3 and delta as printed | 88 rows | 86 | no |
| A | CC15 Table F-1, type 2 | {4×(1,2), (4,9), 2×(2,5), (3,8), 3×(1,3), 2×(1,4)}, chi = 2, passes the tests of the run | listed in Table F-1 | no | no |
| A | CC15 Table F-1, type 5b | {7×(1,2), (4,9), 3×(2,5), (5,13), 4×(1,3), (4,15)}, chi = 3, passes the tests of the run | listed in Table F-1 | no | no |
| A | CC15 Table F-2, type 1 | {5×(1,2), (3,7), 3×(2,5), 3×(1,3), (3,11)}, chi = 2, passes the tests of the run | listed in Table F-2 | no | no |
| A | CC15 Table F-2, type 4 | {7×(1,2), (4,9), 4×(2,5), (4,11), 3×(1,3), (2,7), 2×(1,4)}, chi = 3, passes the tests of the run | listed in Table F-2 | no | no |
| A | CC15 Table F-2, type 5 | {7×(1,2), (4,9), 4×(2,5), (3,8), 4×(1,3), (3,11), (1,4)}, chi = 3, passes the tests of the run | listed in Table F-2 | no | no |
| A | CC15 Table F-2, type 25a | {9×(1,2), (9,20), 3×(2,5), (3,8), 7×(1,3), 2×(2,7), (1,4), (1,5)}, chi = 4, passes the tests of the run | listed in Table F-2 | no | no |
| A | CC15 Table H, type 59a | {2×(1,2), 2×(3,7), 2×(2,5), (7,19), (1,4)}, chi = 2: P_12..P_24 and K^3 | (1, 1, 2, 1, 2, 1, 2, 3, 2, 2, 2, 2, 3), K^3 = 1/2660, removed by Item C | ((1, 1, 2, 1, 2, 1, 2, 3, 2, 2, 2, 2, 3), 1/2660) | yes |
| A | CC15 Table H, type 62a | {(1,2), (7,16), 3×(2,5), (4,11), (1,3), (1,4)}, chi = 2: P_12..P_24 and K^3 | (1, 1, 2, 2, 2, 1, 2, 2, 3, 2, 3, 3, 3), K^3 = 1/2640, removed by Item C | ((1, 1, 2, 2, 2, 1, 2, 2, 3, 2, 3, 3, 3), 1/2640) | yes |
| A | CC15 Table H, Item C as in type 62a | {4×(1,2), (7,16), (4,11), (1,3), (3,10), (1,4)}, chi = 2: delta = 14 and K^3 <= 1/2640 | Item C removes delta = 14 with K^3 = 1/2640 (type 62a) | yes | yes |
| A | CC15 Tables F-0 to F-2 | the run finds {6×(1,2), 2×(4,9), 2×(2,5), (3,8), 4×(1,3), (5,18)}, chi = 3, K^3 = 1/360, delta = 14, and it passes the tests | not in Tables F or Table H | yes | no |
| A | CC15 Tables F-0 to F-2 | rows that the search finds and that pass the tests of the run | 88 rows | 82 | no |
| A | CC15 Theorem 5.1 | values of delta of the baskets that are left | 13, 14, 15, 18 (not 16, 17) | (13, 14, 15, 18) | yes |
| A | CC15 Theorem 5.1 (1) | baskets with delta = 18 | only B_2a, chi = 2, K^3 = 1/1170 | ((2a), (2), (1/1170)) | yes |
| A | CC15 Theorem 5.1 (5) | baskets with delta = 13 | only B_41, chi = 2, K^3 = 1/252 | ((41), (2), (1/252)) | yes |
| A | CC15 Theorem 5.1 (3) | least K^3 with delta = 15 | K^3 >= 1/1386 | 1/1386 | yes |
| A | CC15 Theorem 5.1 (3) | baskets with delta = 15 that are in Table F-1 | all (6 baskets left) | 6 | yes |
| A | CC15 Theorem 5.1 (4) | least K^3 with delta = 14 | K^3 >= 1/1680 | 1/1680 | yes |
| A | CC15 Theorem 5.1 (4) | baskets with delta = 14 that are in Table F-2 | all (75 baskets left) | 74 | no |
| A | CC15 Corollary 5.2 | least K^3 with delta >= 13, and where | 1/1680 at B_7a and B_36a, chi = 2, P_2 = 0 | (1/1680, ((2, 36a), (2, 7a))) | yes |
| B | Lemma 3.1 (BDY1) | the largest tail index r >= 6 allowed by (3.1) and (3.2), x = 2 | at most 8 | yes | yes |
| B | Lemma 3.1 (BDY1) | the largest tail index r >= 6 allowed by (3.1) and (3.2), x = 3 | at most 8 | yes | yes |
| B | Section 3, from CC10I (3.6) to (3.8) | the counts of (1,2), (1,3), (2,5), (1,4) in each initial basket, x = 2 | n_(1,2) = n0_(1,2) - e5, n_(1,3) = n0_(1,3) - e5, n_(2,5) = e5, n_(1,4) = n0_(1,4) | yes | yes |
| B | Section 3, (3.1) | n_(1,5) + 2 sum_(r>=6) n_(1,r) = p_4 + p_5 + p_6 - p_3 - P_7 on each initial basket, x = 2 | holds | yes | yes |
| B | Section 3, (3.2) | V(B^(5)) by (3.2) on each initial basket, x = 2 | (x - 3p_3 + p_5 + 2p_6 - 13 sigma_5)/60 + sum n0_(1,r)/r | yes | yes |
| B | Lemma 3.1 | the largest tail index of an initial basket with V >= 1/1680, x = 2 | at most 8 | yes | yes |
| B | Section 3, before (3.3) | initial baskets, x = 2 | 25 | 25 | yes |
| B | Proposition 3.2 (BDY2) | baskets visited, x = 2 | 3,187 | 3187 | yes |
| B | Proposition 3.2 (BDY2) | baskets pruned at a negative P_m, x = 2 | 21 | 21 | yes |
| B | Proposition 3.2 (BDY2) | baskets that pass the final tests, x = 2 | 232 | 232 | yes |
| B | Section 3, after (3.4) | rows removed by CC15 Theorem 4.1, x = 2 | 98 | 98 | yes |
| B | Section 3, after (3.4) | rows removed by CC15 Corollary 3.3, x = 2 | 10 | 10 | yes |
| B | Section 3, after (3.4) | rows removed by CC10I Lemma 4.11, normality, x = 2 | 1 | 1 | yes |
| B | Section 3, after (3.4) | rows left, x = 2 | 123 | 123 | yes |
| B | Section 3, after (3.4) | rows left with P_3 = 0 and with P_3 = 1, x = 2 | 118 and 5 | (118, 5) | yes |
| A | CC15 Corollary 5.2 and Part B | B_7a and B_36a with chi = 2 are rows of the closure for x = 2 | both baskets have volume 1/1680, P_2 = 0, chi = 2 | yes | yes |
| B | Section 3, from CC10I (3.6) to (3.8) | the counts of (1,2), (1,3), (2,5), (1,4) in each initial basket, x = 3 | n_(1,2) = n0_(1,2) - e5, n_(1,3) = n0_(1,3) - e5, n_(2,5) = e5, n_(1,4) = n0_(1,4) | yes | yes |
| B | Section 3, (3.1) | n_(1,5) + 2 sum_(r>=6) n_(1,r) = p_4 + p_5 + p_6 - p_3 - P_7 on each initial basket, x = 3 | holds | yes | yes |
| B | Section 3, (3.2) | V(B^(5)) by (3.2) on each initial basket, x = 3 | (x - 3p_3 + p_5 + 2p_6 - 13 sigma_5)/60 + sum n0_(1,r)/r | yes | yes |
| B | Lemma 3.1 | the largest tail index of an initial basket with V >= 1/1680, x = 3 | at most 8 | yes | yes |
| B | Section 3, before (3.3) | initial baskets, x = 3 | 31 | 31 | yes |
| B | Proposition 3.2 (BDY2) | baskets visited, x = 3 | 68,994 | 68994 | yes |
| B | Proposition 3.2 (BDY2) | baskets pruned at a negative P_m, x = 3 | 832 | 832 | yes |
| B | Proposition 3.2 (BDY2) | baskets that pass the final tests, x = 3 | 2,954 | 2954 | yes |
| B | Section 3, after (3.4) | rows removed by CC15 Theorem 4.1, x = 3 | 1,532 | 1532 | yes |
| B | Section 3, after (3.4) | rows removed by CC15 Corollary 3.3, x = 3 | 473 | 473 | yes |
| B | Section 3, after (3.4) | rows left, x = 3 | 949 | 949 | yes |
| B | Section 3, after (3.4) | rows left with P_3 = 0 and with P_3 = 1, x = 3 | 927 and 22 | (927, 22) | yes |
| B | ancillary file certificates/chi2/enumeration.json | the initial baskets as sets, x = 2 | 25 baskets | yes | yes |
| B | ancillary file certificates/chi2/enumeration.json | seed_count, visited_count, negative_RR_pruned, row_count, x = 2 | the numbers of the bundle | (25, 3187, 21, 232) | yes |
| B | ancillary file certificates/chi2/enumeration.json | the final rows as sets of baskets, x = 2 | 232 baskets | yes | yes |
| B | ancillary file certificates/chi2/enumeration.json | volume, P_2..P_36, delta and id of each final row, x = 2 | the values of the bundle | yes | yes |
| B | ancillary file certificates/chi2/published-filter.json | the removed rows with their filter, x = 2 | 109 rows | yes | yes |
| B | ancillary file certificates/chi2/published-filter.json | the rows left, x = 2 | 123 rows | yes | yes |
| B | ancillary file certificates/chi3_certificates/enumeration.json | the initial baskets as sets, x = 3 | 31 baskets | yes | yes |
| B | ancillary file certificates/chi3_certificates/enumeration.json | seed_count, visited_count, negative_RR_pruned, row_count, x = 3 | the numbers of the bundle | (31, 68994, 832, 2954) | yes |
| B | ancillary file certificates/chi3_certificates/enumeration.json | the final rows as sets of baskets, x = 3 | 2954 baskets | yes | yes |
| B | ancillary file certificates/chi3_certificates/enumeration.json | volume, P_2..P_36, delta and id of each final row, x = 3 | the values of the bundle | yes | yes |
| B | ancillary file certificates/chi3_certificates/published-filter.json | the removed rows with their filter, x = 3 | 2005 rows | yes | yes |
| B | ancillary file certificates/chi3_certificates/published-filter.json | the rows left, x = 3 | 949 rows | yes | yes |

checks.json has each row with its method and its note.

## The disagreements

- Part A, CC15 Table F-2, type 14: K^3 and delta of {10×(1,2), (3,7), 2×(2,5), 2×(3,8), 6×(1,3), 2×(2,7), (1,4), (1,5)} as printed, chi = 4, P_2 = 0. Paper: K^3 = 1/770, delta = 14. Run: (191/70, 3). The row as printed has K^3 = 191/70 and delta = 3; the search finds {10×(1,2), (5,11), (3,7), 2×(2,5), 2×(3,8), 6×(1,3), 2×(2,7), (1,4), (1,5)} with chi = 4, K^3 = 1/770 and delta = 14; it has {(5,11)} where the row has {}.
- Part A, CC15 Table F-2, type 50: K^3 and delta of {6×(1,2), 2×(2,5), (4,11), 3×(1,3), 2×(2,7), (1,4), 2×(2,9)} as printed, chi = 3, P_2 = 0. Paper: K^3 = 41/13860, delta = 14. Run: (18521/13860, 3). The row as printed has K^3 = 18521/13860 and delta = 3; the search finds {6×(1,2), 2×(4,9), 2×(2,5), (4,11), 3×(1,3), 2×(2,7), (1,4)} with chi = 3, K^3 = 41/13860 and delta = 14; it has {2×(4,9)} where the row has {2×(2,9)}.
- Part A, CC15 Tables F-0 to F-2: rows with K^3 and delta as printed. Paper: 88 rows. Run: 86. Rows that disagree: F-2 14, F-2 50.
- Part A, CC15 Table F-1, type 2: {4×(1,2), (4,9), 2×(2,5), (3,8), 3×(1,3), 2×(1,4)}, chi = 2, passes the tests of the run. Paper: listed in Table F-1. Run: no. Miyaoka-Reid: sum n (r - 1/r) = 17231/360 < 24 chi = 48; the search finds the basket, and this test removes it; CC15 does not use this inequality for Tables F.
- Part A, CC15 Table F-1, type 5b: {7×(1,2), (4,9), 3×(2,5), (5,13), 4×(1,3), (4,15)}, chi = 3, passes the tests of the run. Paper: listed in Table F-1. Run: no. Hopf with (a, b) = (8, 8): P_8 = 1, P_8 = 1, P_16 = 0 < P_8 + P_8 - 1; the search finds the basket, and this test removes it; Table H of CC15 has the same P_12..P_24 and K^3 as type 5b and removes it with P_8P_8>P_16; one of the two plurigenera is 1, so CC15 Property A also removes it.
- Part A, CC15 Table F-2, type 1: {5×(1,2), (3,7), 3×(2,5), 3×(1,3), (3,11)}, chi = 2, passes the tests of the run. Paper: listed in Table F-2. Run: no. Miyaoka-Reid: sum n (r - 1/r) = 36703/770 < 24 chi = 48; the search finds the basket, and this test removes it; CC15 does not use this inequality for Tables F.
- Part A, CC15 Table F-2, type 4: {7×(1,2), (4,9), 4×(2,5), (4,11), 3×(1,3), (2,7), 2×(1,4)}, chi = 3, passes the tests of the run. Paper: listed in Table F-2. Run: no. Miyaoka-Reid: sum n (r - 1/r) = 248978/3465 < 24 chi = 72; the search finds the basket, and this test removes it; CC15 does not use this inequality for Tables F.
- Part A, CC15 Table F-2, type 5: {7×(1,2), (4,9), 4×(2,5), (3,8), 4×(1,3), (3,11), (1,4)}, chi = 3, passes the tests of the run. Paper: listed in Table F-2. Run: no. Miyaoka-Reid: sum n (r - 1/r) = 284287/3960 < 24 chi = 72; the search finds the basket, and this test removes it; CC15 does not use this inequality for Tables F.
- Part A, CC15 Table F-2, type 25a: {9×(1,2), (9,20), 3×(2,5), (3,8), 7×(1,3), 2×(2,7), (1,4), (1,5)}, chi = 4, passes the tests of the run. Paper: listed in Table F-2. Run: no. Hopf with (a, b) = (6, 20): P_6 = 1, P_20 = 5, P_26 = 4 < P_6 + P_20 - 1; the search finds the basket, and this test removes it; one of the two plurigenera is 1, so CC15 Property A also removes it.
- Part A, CC15 Tables F-0 to F-2: the run finds {6×(1,2), 2×(4,9), 2×(2,5), (3,8), 4×(1,3), (5,18)}, chi = 3, K^3 = 1/360, delta = 14, and it passes the tests. Paper: not in Tables F or Table H. Run: yes. P_12..P_24 = (1, 1, 3, 3, 3, 3, 6, 2, 5, 5, 6, 6, 9); P_m >= 0 for 2 <= m <= 120; the Hopf inequality holds for a + b <= 120; sum n (r - 1/r) = 26231/360 >= 72; the values are recomputed with the second form of Reid's formula; it is F-2 51 with {(2,7), (3,11)} packed to {(5,18)}; the run has no Property C, so it cannot tell if Property C removes it, but Table F-2 keeps rows with delta = 14 and K^3 as small as 1/1680.
- Part A, CC15 Tables F-0 to F-2: rows that the search finds and that pass the tests of the run. Paper: 88 rows. Run: 82. 6 rows are removed by a test of the run; the run finds 4 baskets that the tables do not list, 3 of them with delta = 14 and K^3 <= 1/2640.
- Part A, CC15 Theorem 5.1 (4): baskets with delta = 14 that are in Table F-2. Paper: all (75 baskets left). Run: 74.

## Part A in numbers

| chi | P_2 | initial baskets | nodes | cut at V <= 0 | cut at P_m < 0 | cut at delta < 13 | delta >= 13 | pass the tests | seconds |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 1 | 0 | 7 | 46 | 11 | 0 | 16 | 3 | 0 | 0.0 |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 2 | 0 | 25 | 699 | 229 | 7 | 271 | 37 | 26 | 0.0 |
| 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 3 | 0 | 31 | 2279 | 659 | 73 | 1024 | 95 | 46 | 0.0 |
| 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 4 | 0 | 36 | 4495 | 913 | 391 | 2308 | 83 | 14 | 0.1 |
| 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 5 | 0 | 43 | 6740 | 689 | 933 | 3905 | 20 | 0 | 0.1 |
| 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 6 | 0 | 54 | 9141 | 409 | 1517 | 5635 | 0 | 0 | 0.1 |
| 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 7 | 0 | 72 | 11852 | 268 | 2012 | 7553 | 0 | 0 | 0.1 |
| 7 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 8 | 0 | 105 | 15208 | 377 | 2402 | 9850 | 0 | 0 | 0.2 |
| 8 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| 9 | 0 | 190 | 19807 | 849 | 2747 | 12832 | 0 | 0 | 0.3 |
| 9 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |

The search up to level 12:

| chi | initial baskets with P_2 = 0 | nodes | left | initial baskets with P_2 = 1 | nodes | left | seconds |
|---|---|---|---|---|---|---|---|
| 8 | 60 | 14044 | 0 | 0 | 0 | 0 | 0.2 |
| 9 | 60 | 17389 | 0 | 0 | 0 | 0 | 0.2 |
| 10 | 60 | 21067 | 0 | 0 | 0 | 0 | 0.2 |
| 11 | 60 | 25088 | 0 | 0 | 0 | 0 | 0.3 |
| 12 | 60 | 29463 | 0 | 0 | 0 | 0 | 0.3 |
| 13 | 60 | 34208 | 0 | 0 | 0 | 0 | 0.4 |
| 14 | 60 | 39322 | 0 | 0 | 0 | 0 | 0.4 |
| 15 | 60 | 44811 | 0 | 0 | 0 | 0 | 0.5 |
| 16 | 60 | 50679 | 0 | 0 | 0 | 0 | 0.5 |
| 17 | 60 | 56929 | 0 | 0 | 0 | 0 | 0.6 |
| 18 | 60 | 63561 | 0 | 0 | 0 | 0 | 0.7 |
| 19 | 60 | 70575 | 0 | 0 | 0 | 0 | 0.8 |
| 20 | 60 | 77971 | 0 | 0 | 0 | 0 | 0.8 |
| 21 | 60 | 85749 | 0 | 0 | 0 | 0 | 0.9 |
| 22 | 60 | 93909 | 0 | 0 | 0 | 0 | 1.1 |
| 23 | 60 | 102451 | 0 | 0 | 0 | 0 | 1.3 |
| 24 | 60 | 111375 | 0 | 0 | 0 | 0 | 1.4 |
| 25 | 60 | 120681 | 0 | 0 | 0 | 0 | 1.5 |
| 26 | 60 | 130369 | 0 | 0 | 0 | 0 | 1.6 |
| 27 | 60 | 140439 | 0 | 0 | 0 | 0 | 1.7 |
| 28 | 60 | 150891 | 0 | 0 | 0 | 0 | 1.8 |
| 29 | 60 | 161725 | 0 | 0 | 0 | 0 | 2.0 |
| 30 | 60 | 172941 | 0 | 0 | 0 | 0 | 2.0 |
| 31 | 60 | 184539 | 0 | 0 | 0 | 0 | 2.2 |
| 32 | 60 | 196519 | 0 | 0 | 0 | 0 | 2.6 |
| 33 | 60 | 208881 | 0 | 0 | 0 | 0 | 2.6 |
| 34 | 60 | 221625 | 0 | 0 | 0 | 0 | 2.6 |
| 35 | 60 | 234751 | 0 | 0 | 0 | 0 | 2.7 |
| 36 | 60 | 248259 | 0 | 0 | 0 | 0 | 2.8 |
| 37 | 60 | 262149 | 0 | 0 | 0 | 0 | 3.0 |
| 38 | 60 | 276421 | 0 | 0 | 0 | 0 | 3.2 |
| 39 | 60 | 291075 | 0 | 0 | 0 | 0 | 3.3 |
| 40 | 60 | 306111 | 0 | 0 | 0 | 0 | 3.3 |
| 41 | 60 | 321529 | 0 | 0 | 0 | 0 | 3.6 |
| 42 | 60 | 337329 | 0 | 0 | 0 | 0 | 3.8 |
| 43 | 60 | 353511 | 0 | 0 | 0 | 0 | 4.0 |
| 44 | 60 | 370075 | 0 | 0 | 0 | 0 | 4.2 |
| 45 | 60 | 387021 | 0 | 0 | 0 | 0 | 4.5 |
| 46 | 60 | 404349 | 0 | 0 | 0 | 0 | 4.7 |
| 47 | 60 | 422059 | 0 | 0 | 0 | 0 | 5.0 |
| 48 | 60 | 440151 | 0 | 0 | 0 | 0 | 8.2 |
| 49 | 60 | 458625 | 0 | 0 | 0 | 0 | 5.6 |
| 50 | 60 | 477481 | 0 | 0 | 0 | 0 | 5.8 |
| 51 | 60 | 496719 | 0 | 0 | 0 | 0 | 6.2 |
| 52 | 60 | 516339 | 0 | 0 | 0 | 0 | 6.1 |
| 53 | 60 | 536341 | 0 | 0 | 0 | 0 | 7.1 |
| 54 | 60 | 556725 | 0 | 0 | 0 | 0 | 6.6 |
| 55 | 60 | 577491 | 0 | 0 | 0 | 0 | 7.0 |
| 56 | 60 | 598639 | 0 | 0 | 0 | 0 | 7.2 |
| 57 | 60 | 620169 | 0 | 0 | 0 | 0 | 7.1 |
| 58 | 60 | 642081 | 0 | 0 | 0 | 0 | 7.2 |
| 59 | 60 | 664375 | 0 | 0 | 0 | 0 | 7.8 |
| 60 | 60 | 687051 | 0 | 0 | 0 | 0 | 8.0 |

certificate.json gives, for each basket with delta >= 13, the first test that removes it or its volume. 238 baskets have delta >= 13; 83 pass the tests and are not removed by Item C, and the least volume among them is 1/1680.

## Part B in numbers

| chi | initial | visited | negative P_m | final rows | least V | at | removed by the filters | left | seconds |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 25 | 3187 | 21 | 232 | 1/1680 | C2-0001, C2-0002, C2-0003, C2-0004, C2-0005 | 109 | 123 | 0.1 |
| 3 | 31 | 68994 | 832 | 2954 | 1/1680 | C3-0001, C3-0002 | 2005 | 949 | 1.1 |

## The certificate

certificate.json is the basket certificate of spec 13.5. It names the hypotheses, the rules of the search, the initial baskets, the baskets pruned at a negative P_m with the degree m, and each final basket with its volume and the first test or filter that removes it. Lean can check each item with `norm_num` or `decide`: the plurigenera are integers given by a finite sum. The closure itself is not in the certificate: a checker makes it again from the initial baskets and the rules. No Lean file checks it yet.

## What the run does not check

- The geometry of both papers. Reid's plurigenus formula, the canonical packing sequence of CC10I (Lemma 2.16 and Lemma 3.6), the Miyaoka-Reid inequality, the Hopf inequalities, P_12 > 0, delta <= 18 and P_m > 0 for m >= 27 are named hypotheses of the run. The run uses them as the papers state them.
- Part A: Theorem 4.1 of CC15 (K^3 >= v(delta) for 2 <= delta <= 12) and [MA, Theorem 1.4]. The bound vol >= 1/1680 of Corollary 5.2 follows from the run only together with these results.
- Part A: Property C of CC15. The run does not have the function f(m_0). It compares each basket that only Property C removes with Table H (Item C), and it uses the bound of type 62a (delta = 14, K^3 = 1/2640) for the baskets with no row of their own.
- Part A: the values of chi above the range of the spec. The full search covers the chi of chi_a_full, the search up to level 12 covers the chi of chi_a_level12, and chi <= -1 has no basket with V > 0. The run has no bound on chi from above, so a larger chi is not covered.
- Part B: Proposition 2.1 of BDY (the reduction to p_g = q = P_2 = 0 and chi in {2, 3}) and every section after Section 3. The run checks Section 3 only: Lemma 3.1, Proposition 3.2 and the volume filters after it. The 949 and 123 baskets that are left go to the later sections, which the run does not read.
- Part B: the code of the ancillary files. The run reads arithmetic_bundle.json as JSON data and compares its lists with the lists of the run. It does not run arithmetic.py or any other file of the bundle.

## Notes

E1 runs in python3 with the standard library only, with no container and no network. Run it from the root of the repository with python3 -I lab/code/e1_baskets.py -bdy arithmetic_bundle.json lab/specs/e1-baskets.yaml, where arithmetic_bundle.json is the ancillary file of arXiv:2611.12786 v1. The run reads that file as JSON data only and runs no code from it. Without -bdy the run makes the same lists and does not compare them with the bundle. Part A also checks arXiv:1302.0374 v4 (CC15). The values of Tables F and H of CC15 are copied from the source into the code. chi_a_full and chi_a_level12 are ranges of chi (first and last). mmp lab runs only E2, so mmp lab list shows this spec as one that it cannot run. The run checks numbers. It does not check the claim, and the claim parts stay proposed until a Lean check passes (spec 13.5).

## What the run does not do

- It is a check of numbers, not a proof. Only a certificate that Lean checks makes a theorem (spec 13.5).
- An agreement does not check the claim. The claim parts stay proposed until a Lean check passes, and the letter to the authors (spec 14.4) is a draft.
- It runs in python3 with the standard library only, not in a container with pinned images, and it uses no network. The record gives the sha256 of the spec, the script and each output, so a rerun can be compared with this run.

# 2026-11-29-e3-ajit-effective-nonvanishing-0874a482

Do the intersection numbers, the h^0 values, the fixed points and the singularities that Ajit states for the counterexamples to effective non-vanishing (arXiv:2610.09270 v2) agree with an independent computation?

Result: agrees: the 91 numbers of the 7 examples that the run computes agree with the paper; 17 of them check only the arithmetic of a step.

## What the run does

The run checks the finite numbers of Ajit, arXiv:2610.09270 v2, again with the project's own code. The code is `lab/code/e3_ajit.py`. It uses exact arithmetic only: integers, fractions, and the rings Z[ζ] with ζ^2 + ζ + 1 = 0 and Z[ξ] with ξ^4 + ξ^3 + ξ^2 + ξ + 1 = 0. The paper values are copied by hand into the code, with their place in the paper. The code does not read the paper.

For each example of the paper, the run computes the intersection numbers, the h^0 values, the fixed points and the singularities that the paper states. The h^0 values come from the formula of the paper: the average over the group of the traces of the holomorphic Lefschetz formula (3.4), with h^0 on the abelian variety from (3.2) and (3.3). The run computes each trace in the cyclotomic field and checks that the average is the stated polynomial for m = 1 to 8. It checks the constant term again by the Euler characteristic of the structure sheaf, from the action on the exterior powers of H^1. This second count does not use the fixed points, so it tests the fixed point count and the local weights. A monomial count does not apply here: the examples are quotients of abelian varieties, not weighted hypersurfaces.

The data over F_3 and F_5 (the plane W, the quadratic forms, the isogenies modulo ϖ, the line covers of Lemma 5.1) are checked on all vectors. The ages and the terminal condition come from the Reid-Tai sums. The facts on the Fermat cubic are checked over the fields F_p with p = 1 mod 3 of the spec, with the chord and tangent law for the group law. The fixed points on the genus 2 curve are checked over the fields F_p with p = 1 mod 5 of the spec.

A row has the scope part when the run checks only the arithmetic of the step and the rest uses a result that the run takes as given. The note of the row says which part.

## The checks

91 checks: 91 agree, 0 disagree. 17 rows check a part only.

| example | place | quantity | paper | the run | agrees | scope |
|---|---|---|---|---|---|---|
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | O = [0:-1:1] is on E and ρ fixes it | yes | yes | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | the number of fixed points of ρ on E | 3 | 3 | yes | part |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | ρ is a group automorphism of E, and E^ρ is a subgroup of order 3 (F_3) | yes | yes | yes | part |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | u/w is a local parameter at O (the line u = 0 meets E in 3 distinct points) | ρ acts by ζ on T_O E | yes | yes | part |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | \|F\| = \|F_3^4\| | 81 | 81 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | the exponents of α_P(t) at t = 0, 1, 2 | ζ^(t^2+2): 2, 0, 0 | (2, 0, 0) | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | the product character is ζ^(q(t)+2), and ζ^q(t) after the twist by ζ | yes, for all t in F | yes | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | \|W\| and q on W | 9 vectors, q = 0 | (9, yes) | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | each nonzero vector of W has exactly 1 zero coordinate, and all 4 positions occur | yes | yes | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.2, after (4.5) | W is a largest subspace of F_3^4 on which q vanishes | W is as large as possible | 2 | yes | full |
| X = E^4/<ρ> (Theorem 1) | (4.1), (4.2) | the image of F_3^4 under the matrix (4.1) mod ϖ | W | ((0, 0, 0, 0), (0, 1, 1, 2), (0, 2, 2, 1), (1, 0, 1, 1), (1, 1, 2, 0), (1, 2, 0, 2), (2, 0, 2, 2), (2, 1, 0, 1), (2, 2, 1, 0)) | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | the row operations R3 - R1 - R2 and R4 - R1 + R2 turn (4.1) into diag(1, 1, ϖ, ϖ) | yes | yes | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.1 | deg φ | 9 | 9 | yes | full |
| X = E^4/<ρ> (Theorem 1) | (4.3) | h^0(A, L^m) for m = 1..8 | 9m^4 | (9, 144, 729, 2304, 5625, 11664, 21609, 36864) | yes | part |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | (1 - ζ)^2 | -3ζ | -3ζ | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | Tr(ρ \| H^0(A, L^m)) = 81/(1 - ζ)^4 | 9ζ | 9ζ | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | Tr(ρ^2 \| H^0(A, L^m)) | 9ζ^2 | 9ζ^2 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proposition 4.2 | h^0(X, mD) for m = 1..8 | 3(m^4 - 1) | (0, 45, 240, 765, 1872, 3885, 7200, 12285) | yes | part |
| X = E^4/<ρ> (Theorem 1) | Proposition 4.2 | h^0(X, D) | 0 | 0 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | L^4 = 4! h^0(A, L) | 216 | 216 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Theorem 1, Proposition 4.2 | D^4 = L^4/deg π | 72 | 72 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Theorem 1, Proposition 4.2 | D^4 from the leading coefficient 3 of 3(m^4 - 1) | 72 | 72 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.1 | the ages of ρ and ρ^2 on 1/3(1,1,1,1) | 4/3, 8/3 | (4/3, 8/3) | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.1 | 1/3(1,1,1,1) has no pseudo-reflection and is terminal (3.5) | yes | yes | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4, before 4.1 | the smallest n for which 1/3(1,...,1) of dimension n is terminal (n = 3 is only canonical) | 4 | 4 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proposition 4.1 | the number of singular points | 3^4 = 81 | 81 | yes | part |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.1 | the index (3.6) of 1/3(1,1,1,1) | 3 | 3 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.1 | the embedding dimension of the invariant ring (the minimal monomial generators) | C(6,3) = 20, all of degree 3 | (20, {3}) | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.1 | ρ^*η = ζ^4 η, and the local determinant character | ζ, of order 3 | (ζ, 3) | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | h^i(X, O_X) for i = 0..4 | 1, 0, 0, 4, 0 | (1, 0, 0, 4, 0) | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | χ(O_X) | -3 | -3 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | the value of 3(m^4 - 1) at m = 0 is χ(O_X) | -3 | -3 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Proof of Proposition 4.2 | the Lefschetz number of ρ on O_A, by the 81 fixed points and by Λ^i H^1 | the same value | yes | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.2, (4.5) | \|Tr(ρ \| H^0(A, L))\|^2 = (dim H^0(A, L))^2, so ρ = ζ id | 9ζ is the largest possible trace | 81 | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.2, after (4.5) | the invariant sections of φ^*Θ for deg φ = d | (d - 9)/3 | yes | yes | full |
| X = E^4/<ρ> (Theorem 1) | Section 4.2, after (4.5) | the trace of -1 on an abelian g-fold with trivial fiber characters | 2^(2g) 2^(-g) = 2^g | (2, 4, 8, 16, 32, 64) | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Proof of Lemma 5.1 | the dual isogeny on F: (x1 + x3 + x4, x2 + x3 - x4, 0, 0) | this map | ((1, 0, 1, 1), (0, 1, 1, 2), (0, 0, 0, 0), (0, 0, 0, 0)) | yes | part |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Proof of Lemma 5.1 | the kernel of the dual isogeny on F | W | ((0, 0, 0, 0), (0, 1, 1, 2), (0, 2, 2, 1), (1, 0, 1, 1), (1, 1, 2, 0), (1, 2, 0, 2), (2, 0, 2, 2), (2, 1, 0, 1), (2, 2, 1, 0)) | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Proof of Lemma 5.1 | the y for which the 4 lines a = y1, b = y2, a + b = y3, a - b = y4 cover F_3^2 (a coordinate outside E[ϖ] gives no line) | exactly W | ((0, 0, 0, 0), (0, 1, 1, 2), (0, 2, 2, 1), (1, 0, 1, 1), (1, 1, 2, 0), (1, 2, 0, 2), (2, 0, 2, 2), (2, 1, 0, 1), (2, 2, 1, 0)) | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Proof of Lemma 5.1 | the most points that 3 lines of different directions cover | at most 7 | yes | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Proof of Lemma 5.1 | the most points that 4 lines of the 4 directions cover when they are not concurrent | at most 7 | yes | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Proof of Lemma 5.1 | for each y in W and each i, some v in W has v - y nonzero with its only zero at i | yes | yes | yes | part |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Proof of Lemma 5.1 | the length of φ^-1(W) | 9·9 = 81 | 81 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | (5.1) | π̃^*K_Y = b^*K_A + (coefficient) E_A, with K_Ã = b^*K_A + 3E_A and the ramification 2E_A | 1 | 1 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1 | the invariant ring of k[[x1, w2, w3, w4]] for the weights (1, 0, 0, 0) is k[[x1^3, w2, w3, w4]] | 4 generators, so Y is smooth | 4 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1 | E_p^4 for the blowup of a point of a 4-fold | -1 | -1 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1 | H^4 = (b^*L - E_A)^4/3 | (216 - 81)/3 = 45 | 45 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1 | D_Y^4 | 72 | 72 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1, Theorem 2 | h^0(Y, mD_Y) for m = 1..8 | 3(m^4 - 1) | (0, 45, 240, 765, 1872, 3885, 7200, 12285) | yes | part |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1 | the Θ-degree of C = {(t, 0, t, t)} | 3 | 3 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1 | \|C ∩ W\| | 3 | 3 | yes | full |
| Y = Bl_F(A)/<ρ> (Theorem 2) | Section 5.1 | (b_0^*Θ - E_W)·C' | 3 - 3 = 0 | 0 | yes | full |
| products (Remark 5.2) | Remark 5.2 | h^0(M, D_M) and ν(D_M) for M = Y × P^(ν-4) × P^(n-ν) | 0 and ν | yes | yes | part |
| products (Remark 5.2) | Remark 5.2 | X × P^r with p_X^*D + (r + 1)p_2^*O(1): h^0 = 0, and D_M - K_M = (D - K_X) + 2(r + 1)H | 0, and ample | yes | yes | part |
| canonical rings (Remark 5.3) | Remark 5.3 | K_W = ϱ^*(K_Y + det E) - 2T = D_W - 2T, K_V = δ^*(K_W + 2T) = δ^*D_W, and deg(mD_W - 2T) on a fiber | -2 | -2 | yes | part |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | the ages of 1/3(1,1,1,1,1,1) | 2 and 4 | (2, 4) | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | the determinant character and the index | trivial, so K_X6 ~ 0 | (1, 1) | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | α_P^2 = ζ^(1 - t^2) | yes | yes | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | the fiber character of Θ_6 after the twist is ζ^q6(t) | yes | yes | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | \|W_6\| and q_6 on W_6 | dimension 3, q_6 = 0 | (27, yes) | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | the image of F_3^6 under φ_6 mod ϖ | W_6 | ((0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 1, 1), (0, 0, 0, 0, 2, 2), (0, 1, 1, 2, 0, 0), (0, 1, 1, 2, 1, 1), (0, 1, 1, 2, 2, 2), (0, 2, 2, 1, 0, 0), (0, 2, 2, 1, 1, 1), (0, 2, 2, 1, 2, 2), (1, 0, 1, 1, 0, 0), (1, 0, 1, 1, 1, 1), (1, 0, 1, 1, 2, 2), (1, 1, 2, 0, 0, 0), (1, 1, 2, 0, 1, 1), (1, 1, 2, 0, 2, 2), (1, 2, 0, 2, 0, 0), (1, 2, 0, 2, 1, 1), (1, 2, 0, 2, 2, 2), (2, 0, 2, 2, 0, 0), (2, 0, 2, 2, 1, 1), (2, 0, 2, 2, 2, 2), (2, 1, 0, 1, 0, 0), (2, 1, 0, 1, 1, 1), (2, 1, 0, 1, 2, 2), (2, 2, 1, 0, 0, 0), (2, 2, 1, 0, 1, 1), (2, 2, 1, 0, 2, 2)) | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | deg φ_6 | 27 | 27 | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | h^0(E^6, φ_6^*Θ_6^m) | 54m^6 | (54, 3456, 39366, 221184, 843750, 2519424, 6353046, 14155776) | yes | part |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | Tr ρ and Tr ρ^2 = 3^6/(1 - ζ)^6 | -27 and -27 | (-27, -27) | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | h^0(X_6, mD_6) for m = 1..8 | 18(m^6 - 1) | (0, 1134, 13104, 73710, 281232, 839790, 2117664, 4718574) | yes | part |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | h^i(X_6, O) for i = 0..6 | 1, 0, 0, 20, 0, 0, 1 | (1, 0, 0, 20, 0, 0, 1) | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | χ(O_X6) | -18 | -18 | yes | full |
| X_6 = E^6/<ρ> (Section 5.2.1) | Section 5.2.1 | the Lefschetz number of ρ on O, by the 729 fixed points and by Λ^i H^1 | the same value | yes | yes | full |
| Z ⊂ P_Y(O(H) ⊕ O^N) (Section 5.3) | Section 5.3 | U^(N+4) = H^4 | 45 | 45 | yes | full |
| Z ⊂ P_Y(O(H) ⊕ O^N) (Section 5.3) | Section 5.3 | U_Z^(dim Z) = 45 Π d_α > 0 and dim Z = N + 4 - c >= 5, for all 1 <= c <= N - 1 and Σ d_α <= N | yes | yes | yes | full |
| Z ⊂ P_Y(O(H) ⊕ O^N) (Section 5.3) | Section 5.3 | N = n - 3, c = 1, d_1 = n - 3: ι = 1 and dim Z = n, for n >= 5 | yes | yes | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | deg(1 - g) = Π_(j=1..4)(1 - ξ^j) | 5 | 5 | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the affine fixed points of σ on y^2 = x^5 + 1 | (0, 1) and (0, -1) | ((0, -1), (0, 1)) | yes | part |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the exponents of the fiber characters at 0, ±e, ±2e | ξ^-1, ξ^-2, 1 | (4, 3, 0) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the exponents after the twist by ξ, and β(te) = ξ^(-t^2) | 1, ξ^-1, ξ | ((0, 4, 1), yes) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | 2^2 = -1 in F_5, and s^2 + t^2 = 0 on W_5 = {(c, 2c)} | yes | yes | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the image of F_5^2 under φ_5 mod (1 - g) | W_5 | ((0, 0), (1, 2), (2, 4), (3, 1), (4, 3)) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | deg φ_5 | 5 | 5 | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the sums (3.5) for 1/5(1,2,1,2), j = 1..4 | 6/5, 12/5, 8/5, 14/5 | (6/5, 12/5, 8/5, 14/5) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | no g^j is a pseudo-reflection, and 1/5(1,2,1,2) is terminal | yes | yes | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the number of singular points \|F × F\| | 25 | 25 | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the determinant character and the index (3.6) | ξ, so the index is 5 | (ξ, 5) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | g^*η | ξ^6 η = ξ η | ξ | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | det(1 - dg^j) for j = 1..4 | 5ξ^(3j) | (5ξ^3, 5ξ, 5ξ^4, 5ξ^2) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | Tr(g^j \| H^0(A_5, L_5^m)) for j = 1..4 | 5ξ^(2j) | (5ξ^2, 5ξ^4, 5ξ, 5ξ^3) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | h^0(A_5, L_5^m) | 5m^4 | (5, 80, 405, 1280, 3125, 6480, 12005, 20480) | yes | part |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | h^0(X_5, mD_5) for m = 1..8 | m^4 - 1 | (0, 15, 80, 255, 624, 1295, 2400, 4095) | yes | part |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | D_5^4 = L_5^4/5 | 4!·5/5 = 24 | 24 | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | h^i(X_5, O) for i = 0..4 | 1, 0, 0, 2, 0 | (1, 0, 0, 2, 0) | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | χ(O_X5) | -1 | -1 | yes | full |
| X_5 = J(C)^2/<g> (Section 5.4) | Section 5.4 | the Lefschetz numbers of g^j on O, by the 25 fixed points and by Λ^i H^1 | the same values | yes | yes | full |

checks.json has each row with its method and its note.

## The certificate

certificate.json is the certificate of spec 13.5 for Theorem 1, the witness of S57 (MMRG60YPYS). It gives the finite data over F_3, the matrix (4.1) and its row operations over Z[ζ], the identities in Z[ζ], the Hilbert function for m = 1 to 8, D^4 and the local type. Lean can check each item with `decide` or `norm_num`. The certificate reduces Theorem 1 to these checks and 5 named hypotheses: the Lefschetz formula, Riemann-Roch on an abelian variety, the descent lemma, Reid-Tai, and the geometry of Section 4.1. No Lean file checks it yet.

## What the run does not check

- The holomorphic Lefschetz formula (3.4), Riemann-Roch and the vanishing (3.2) and (3.3) on abelian varieties, the descent lemma (Lemma 3.1) and the Reid-Tai criterion (3.5). The run uses them as given.
- The geometry behind the fixed point data: that A^ρ is exactly F = E[ϖ]^4 over every field of characteristic not 3, and that dρ = ζ I_4 at each fixed point. The run checks the curve E only over F_7, F_13 and F_19.
- The fiber characters of Θ in Section 4.1 depend on the convention for the linearization. The run checks the arithmetic of the characters from the stated convention, not the convention.
- The base change over Z[1/3, ζ] in the proof of Proposition 4.2, and all statements in characteristic p.
- In Lemma 5.1: the Rosati form of the dual isogeny, the theta function description of H^0(A, L), and the step from the combinatorics to the base scheme. The run checks the combinatorics only.
- In Section 5.1: that H is basepoint-free, that Rb_*O = O, and that the curve C'' exists. The run checks the intersection numbers only.
- Remark 5.3 (the double covers V and V'), Section 5.5 (Hyry-Smith), Section 5.6 (the questions) and Section 5.7 (the forthcoming work).
- In Section 5.4: that 1 - g has the stated eigenvalues on the Jacobian, the point at infinity of C, the tangent weights at the points of F, and the claim on van Geemen-Schütt.

## Notes

E3 runs in python3 with the standard library only, with no container and no network. Run it from the root of the repository with python3 -I lab/code/e3_ajit.py lab/specs/e3-ajit-effective-nonvanishing.yaml. The paper values are copied by hand into the code. The code does not read the paper source. mmp lab runs only E2, so mmp lab list shows this spec as one that it cannot run. The run checks numbers. It does not check the claim, and the claim parts stay proposed until a Lean check passes (spec 13.5).

## What the run does not do

- It is a check of numbers, not a proof. Only a certificate that Lean checks makes a theorem (spec 13.5).
- An agreement does not check the claim. The claim part stays proposed until a Lean check passes, and the letter to the author (spec 14.4) is a draft.
- It runs in python3 with the standard library only, not in a container with pinned images, and it uses no network. The record gives the sha256 of the spec, the script and each output, so a rerun can be compared with this run.

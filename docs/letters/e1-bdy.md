# Letter to the authors of arXiv:2611.12786 (E1, trust row Q10)

Subject: a computer check of Section 3 of arXiv:2611.12786 v1

Dear Pinxian Bie, Peien Du and Zhengjie Yu,

We work on mmp, an open project that states results of the minimal model program in Lean 4. Your paper is the source of claim C12 of the project, the bound $\mathrm{vol} \ge 1/420$ for smooth projective 3-folds of general type. We write to tell you what we checked and what we found.

We made the basket search of Section 3 again, with our own Python code and exact arithmetic. The code does not use your ancillary code. It solves Reid's formula for the initial baskets $B^{(5)}$ and does not use the closed formulas, and then it compares its solutions with them. We read the file arithmetic_bundle.json as JSON data only, to compare our lists with yours. We did not run arithmetic.py or any other file of the bundle.

For $\chi = 2$ and $\chi = 3$ our numbers are the same as yours. Lemma 3.1 holds: the largest tail index is at most 8. There are 25 and 31 initial baskets. The closure (3.3) visits 3,187 and 68,994 baskets, 21 and 832 of them are pruned at a negative plurigenus, and 232 and 2,954 baskets pass the final tests. After the published filters 123 and 949 baskets are left, with the same deletions by [CC15, Theorem 4.1], [CC15, Corollary 3.3] and the normality lemma. Our lists agree with the lists of the bundle basket by basket, with the same volumes, plurigenera, values of $\delta$ and row ids. We found no difference.

The check is not a proof. It takes Reid's plurigenus formula, the packing sequence and the pruning rules of [CC10I], the Miyaoka-Reid and Hopf inequalities, and the results of [CC15] and [CC10II] that Section 3 cites as given. It checks Section 3 only. It does not check Proposition 2.1 or the sections after Section 3, where the 123 and 949 baskets that are left are removed. No Lean proof checks the result yet. In our project the claim stays proposed until a Lean check passes.

We wait 30 days, or until you answer, before we publish the page on this result. We have two questions:

1. Do you see an error in our description of Section 3, or in the list of the parts that we did not check?
2. May we name you on the page as the authors who saw this check? If you do not agree, the page gives only a neutral statement of what we found.

The run is in the repository tamnd/mmp, in the directory `lab/runs/2026-11-29-e1-baskets-d1e24aff`. Its file `summary.md` lists each number, the place in the paper and the parts that are not checked.

With best regards,

[sender name], for the maintainers of mmp

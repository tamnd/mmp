# Letter to the author of arXiv:2610.09270 (E3, trust row Q10)

Subject: a computer check of the numbers in arXiv:2610.09270 v2

Dear Rahul Ajit,

We work on mmp, an open project that states results of the minimal model program in Lean 4. Your paper is the source of one statement in the project. We write to tell you what we checked and what we found.

The statement is `MinimalModel.NotEffectiveNonVanishing4`, in the file `MinimalModel/Statements/Effective.lean` of tamnd/mmp-lean. It is the negation of the Ambro-Kawamata effective non-vanishing conjecture in dimension 4. The witness is your example $X = E^4/\langle\rho\rangle$. Our form of the conjecture takes $X$ projective.

We computed the numbers of your examples in v2 again, with our own Python code and exact arithmetic. The code does not use your source files. The check covers Sections 4.1, 4.2, 5.1, 5.2, 5.2.1, 5.3 and 5.4. It covers 91 numbers: the data over $\mathbb{F}_3$ and $\mathbb{F}_5$, the matrix (4.1) and the isogenies of Sections 5.2.1 and 5.4, the traces, the values of $h^0$ for $m = 1$ to $8$, the intersection numbers $D^4 = 72$, $H^4 = 45$ and $D_5^4 = 24$, the ages, the indices and the values of $h^i(\mathcal{O})$. All 91 numbers agree with the paper. We found no difference.

The check is not a proof. It takes the Lefschetz formula (3.4), the formulas (3.2) and (3.3), Lemma 3.1 and the Reid-Tai criterion (3.5) as given. It checks the facts on the Fermat cubic in Section 4.1 only over some finite fields. It checks only the combinatorics of Lemma 5.1, and it does not check Remark 5.3 or Sections 5.5 to 5.7. No Lean proof checks the result yet. In our project the statement stays claimed until a referee accepts the paper.

We wait 30 days, or until you answer, before we publish the page on this result. We have two questions:

1. Do you see an error in our description of your examples, or in the list of the parts that we did not check?
2. May we name you on the page as the author who saw this check? If you do not agree, the page gives only a neutral statement of what we found.

The run is in the repository tamnd/mmp, in the directory `lab/runs/2026-11-29-e3-ajit-effective-nonvanishing-0874a482`. Its file `summary.md` lists each number, the place in the paper and the parts that are not checked.

With best regards,

[sender name], for the maintainers of mmp

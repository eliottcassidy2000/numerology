# 23: a fixed read cost and two synchronized square-sum ports

* **Noisy read cost.** In the balanced eight-lane zero test with two wrong answers, the exact fixed budget is 23 reads. Each pair of lanes needs total query multiplicity at least five; one lane with two reads and seven with three attains (2+7\cdot3=23). [Exact read-budget argument](https://github.com/eliottcassidy2000/math/blob/db1659eada2a125e613011124f244906c76f5f58/research/erdos-gilbreath-balanced-even-lane-noisy-reread-formula.md).
* **Independent archive occurrence.** In the square-sum graph, the two marked edges 23–2 and 23–13 each enter a pentagon for the first time at cutoff 58, both through the same new edge 23–58. Their triangle behavior separates: 23–13 can never enter a triangle, but 23–2 first does at 98. [Exact pentagon and triangle cutoffs](https://github.com/eliottcassidy2000/math/blob/e838f3cb01452c8c7096c9d4c11fdb0f91770310/research/riemann-square-sum-two-ports-at23-first-pentagons.md).

Here 23 is a number of queries in one result and a named graph vertex in the other. No equivalence is claimed.

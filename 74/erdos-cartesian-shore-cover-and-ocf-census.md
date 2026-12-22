# 74: live cover successes versus odd-cycle conflict checks

- [Weil's Cartesian shore law](https://github.com/eliottcassidy2000/math/blob/b25d6bba86b43da3a1eac661bcbc65c4eea144f3/research/weil-cartesian-shore-multicover-online-offline-all-erasure-budgets.md): at q=8,d=r=2,e=6,k=20, the live multicover needs 74 successful reads rather than 20 offline.
- [March S67k conflict-graph census](https://github.com/eliottcassidy2000/math/commit/bf51ab7e2f657e18423980d4aa6b769415222470): 74 tournament isomorphism classes across n=3,4,5,6 (2+4+12+56) were checked against H(T)=I_CG(T)(2); [literal output](https://github.com/eliottcassidy2000/math/blob/bf51ab7e2f657e18423980d4aa6b769415222470/05-knowledge/results/conflict_graph_indpoly.out).

A live reader cost and a finite census population are distinct. The first charges activation in a product incidence family; the second counts directed-cycle conflicts.

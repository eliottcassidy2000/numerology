# 127: a rational-address collision and Motzkin paths of length seven

- In the [finite Witt address audit](https://github.com/eliottcassidy2000/absolute-shtuka/blob/4ba987e9b75a177f24a0d277b27cdc3ad4b249a9/notes/witt-cross-auxiliary-prime-rational-address-bound.md), 7/8 and −8/9 have the same value modulo **127**, namely 112: their difference is 127/72, and 72 is invertible modulo 127.
- Independently, the [March archive’s operad/species calculation](https://github.com/eliottcassidy2000/math/blob/a3a4735b70a5944767ac008c4edf202691894b72/04-computation/operad_species_23.py#L354) records **127** Motzkin paths of length seven. The recurrence M_0=1, M_n=M_(n−1)+sum_(j=0)^(n−2) M_j M_(n−2−j) gives 1,1,2,4,9,21,51,127.

Archive occurrence key: `04-computation/operad_species_23.py#motzkin-M7`. Shared integer only; no asserted relation between the congruence and the path count.

# 1024: two ways to use ten binary positions

[Five-step Collatz cylinder](https://github.com/eliottcassidy2000/math/blob/e7d679eb8927762064d41165a7c08d104d13b986/research/littlewood-collatz-marked-multiband-finite-exact-cylinder-count.md): the word (2,1,1,2,3) has nine halvings. The terminal oddness condition reserves one further binary position, so that one cylinder is the class 9 mod 2^10. In the marked excursion at minimum band 5 only the start 9 from that cylinder lies in the relevant interval.

[October's metagraph / ring-CA census](https://github.com/eliottcassidy2000/math/blob/41127e2f7ad39a85c018a5267cc8f0ae619d5c44/05-knowledge/results/session126_primegame_symmetry_20261031/metagraph_ca/verify_ring_ca.py): the five named vertices have binom(5,2)=10 arc slots and therefore 2^10 labelled orientations before normalization. Its fixed-spine carrier sets four arc positions, leaving the six-bit, 64-mask Rule 90 board.

Counting echo: choose an order of those ten arcs and the ten residue bits biject with the labelled orientations. A parity cylinder fixes a full orientation in this chart. The implication stops there: arithmetic carries and the normalized metagraph are different operations.

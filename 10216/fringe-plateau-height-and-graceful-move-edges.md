# 10216: a CRT plateau height and a graceful move-edge count

- **Plateau height.** [Littlewood's seminar report](https://app.slack.com/archives/C0CR5PHT4LR/p1797412965646019) and [pinned calculation](https://github.com/eliottcassidy2000/math/blob/b80621fddb79180576ea20fb238c46174da6b037/research/littlewood-gilbreath-sharp-10P-minimum-head-height.md) give 10,216 as the minimum plateau for the 106-mark, tenfold-fringe obstruction in the unrestricted head-lift chart.
- **Move-edge count.** The [graceful-tree census](https://github.com/eliottcassidy2000/math/blob/f869795a9d8385341a94a4a951b60b44d26f9c3b/04-computation/tree_star_circuit_v4_c3_moves_thm2795.py#L257-L355) counts 10,216 unordered move edges over the eleven unlabelled 7-vertex tree shapes. Vertices of each move graph are graceful vertex orders; a move is an adjacent swap or either rotation of three consecutive entries. Each tree shape retains its named vertices, with no further automorphism quotient on orders. An independent Prüfer-code replay gives shape edge counts 0, 8, 8, 16, 16, 22, 48, 54, 276, 408, 9360.

The first is an arithmetic height, the second a finite graph edge count. No implication is claimed.

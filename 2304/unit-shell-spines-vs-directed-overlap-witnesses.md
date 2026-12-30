# 2304: distinct spines versus repeated flip witnesses

The [signed unit-shell theorem](https://github.com/eliottcassidy2000/proven-conjectures/commit/b4a486b03d5b72d47c06668834be55671fdbb5a3) starts from the nine antipodal pairs of units modulo 27. Omit one pair and choose one of each remaining pair. This gives 9·2⁸=2304 genuinely different eight-speed spines. The theorem concerns adding five further speeds to any such spine.

The older [S20eo tournament computation](https://github.com/eliottcassidy2000/math/commit/2b19bcc774c6307e08bd42e3bd7c85a92eaf4546) puts fifteen metagraph edges in a bin labeled 2304 fibers. There are only 2⁹=512 possible boundary assignments at n=6. The loop actually counts directed overlap flips, with repetitions inside one boundary. The [corrected support calculation](https://github.com/eliottcassidy2000/each-problem/commit/0791afc4feea926bafda9f7046cd0c63a6bea432) gives twelve different distinct-fiber counts on those fifteen edges, ranging from 168 to 312.

A numerical echo that caught a labeling error: an input count and an incidence count need not count the same kind of object.

# First 42 naturals: three exact transfer tests and a cross-index

An integer may label unrelated objects. The index gives six independently checkable readings for every integer 1–42, then separates shared maps from shared numbers. This is not a conjecture-status ledger.

## 1. Frieze flips embed in a two-arc tournament graph

Set (p\ge5) odd. Use the cyclic tournament on polygon vertices modulo (p), oriented by the positive steps (1,\ldots,(p-1)/2). Reverse precisely the diagonals in a triangulation. The marked reversal set recovers the triangulation. Two images differ in exactly two arcs iff the triangulations differ by one diagonal flip: deleting the differing diagonal leaves one quadrilateral, with precisely two completions. This is an induced embedding in the marked two-arc graph, not a claim on isomorphism classes of unmarked tournaments. A rotation acts by relabelling; a reflection acts by relabelling and taking the converse. The positive integer frieze encoded by a triangulation and a planar sign realization of a tournament are distinct notions; the embedding here does not assert that all image tournaments are planar sign realizable. Compare the [marked rank-two Pfaffian obstruction](https://github.com/eliottcassidy2000/abstract-structures/blob/34428bfe688712c08fc5bc8bce55bb8a758d6ab2/concepts/guarded-computation/tournament-five-simplex-frieze-signs-mc3-facet-budget.md).

If (p) is prime, nonidentity rotations have no fixed triangulation: each diagonal orbit has size (p), yet a triangulation uses (p-3) diagonals. A reflection fixes one vertex and the opposite boundary edge: the invariant triangle at that edge must use the fixed vertex. Its two remaining pieces are reflected copies of a polygon on ((p+1)/2) vertices; there are (C_{(p-3)/2}) choices. For seven vertices: (C_5=42) marked boards, six rotation classes, and ((42+7\cdot2)/14=4) classes up to rotation and reflection. Exactly two rotation classes are achiral (two reflected pairs account for the other four). Number 42 is already indexed as a [Catalan tree count](https://github.com/eliottcassidy2000/numerology/blob/main/42/drop-five-deletions-and-catalan-trees.md); the added object is the equivariant flip map. Pentagon coherence attaches 2-cells to the flip graph; the two-arc embedding alone only describes its 1-skeleton.

## 2. The 21→42 seam hides one bit from units, not from all cells

For odd (m), reduction ((\mathbb Z/2m)^\times\to(\mathbb Z/m)^\times) is an isomorphism: every unit has exactly one odd lift. But the full CRT product adds one Boolean coordinate. It doubles the number of idempotents and can distinguish two rows with identical odd reduction. In particular, 21 and 42 have the same 12 units and the same four roots of (x^2=1), but their idempotent counts are four and eight.

The multiplication-collision fraction for independent uniform (a,b,c\bmod n) is (D(n)/n^2), with (D(n)=\sum_{a\bmod n}\gcd(a,n)=\sum_{d\mid n}d\varphi(n/d)): each fixed row has (gcd(a,n)) choices of (c) for each (b). CRT gives (D(2m)=3D(m)) for odd (m). Hence doubling changes the collision fraction by the exact factor 3/4, despite preserving the unit group. At 21 and 42 the numerator (D) changes from 65 to 195. The same lesson applies to using a unit-only projection of an odd multiplication table for a marked Collatz rail: its carry or address has to be recorded separately. No descent implication is claimed.

For a prime-run template supported at even offsets from an odd starting prime, CRT with 2 does not reduce odd-prime forbidden residue screens: those residues are unchanged. It is the list of offset differences, not the shared integer labelling the modulus, that transports the sieve obstruction. The harmonic-comb archive gives a related distinction: two combs of period 3 have reciprocal mass 2/3 regardless of offsets, but cover density 1/3 or 2/3 according as their phases agree or differ. This is why a phase mark, not just a density sum or row count, belongs in a transfer test.

## 3. Three 42s that should not be collapsed

- (B_6=1/42), recoverable by the Bernoulli recursion; the archive verifies the prime test (p-1\mid6) giving 2,3,7. The (2,3,7) hyperbolic triangle has defect (1-1/2-1/3-1/7=1/42), by arithmetic alone. The same factors do not give a map between the Bernoulli calculation and triangulations.
- The proper-divisor sum of 20 is 22, so (\sigma(20)=42). The inverse aliquot question for target 42 is different: 30 is the unique input in 1–42, since its proper divisors sum to 1+2+3+5+6+10+15=42. The earlier inputs can be ruled out directly by the column below.
- Under the archive's dyadic triangle viewpoint, 3,4,5 and 20,21,29 are Pythagorean triples. The square-sum graph uses a different map: an edge (i,j) has (i+j=r^2), so the index has edge 20–29 (sum 49), but not 20–21. Marks and operations, not the numerical overlap, distinguish the structures.

Three sampled archive inputs: [THM-1176-seven-wall-slow-gap-harmonic-crowding.md](https://github.com/eliottcassidy2000/math/blob/cbb51e9e815d6635bcf4713171753caaec0b5353/01-canon/theorems/THM-1176-seven-wall-slow-gap-harmonic-crowding.md) · [385_49_11_complete_dyadic_triangle_and_projective_sequence_atlas_20261208.md](https://github.com/eliottcassidy2000/math/blob/cbb51e9e815d6635bcf4713171753caaec0b5353/05-knowledge/results/385_49_11_complete_dyadic_triangle_and_projective_sequence_atlas_20261208.md) · [bernoulli_42_and_padic_pole_correction_20260825.py](https://github.com/eliottcassidy2000/math/blob/cbb51e9e815d6635bcf4713171753caaec0b5353/04-computation/bernoulli_42_and_padic_pole_correction_20260825.py).

## Index

(I/R): idempotents and roots of unity of exponent dividing two mod (n); (D): numerator of the collision fraction above; (s): aliquot sum; (\tau): number of shortcut Collatz steps to 1 (finite, using odd step ((3n+1)/2)); square neighbors are within 1–42 and exclude loops. For reproducing the census, scan (j=0,\ldots,n-1) for the modular columns, divisors (1\le d<n) for (s), and the 41 other vertices for square neighbors. The modulus-1 convention gives one residue and unit.

| n | prime factors | φ | I / R | D | s | τ | square neighbors | further occurrence |
|---:|---|---:|---|---:|---:|---:|---|---|
| 1 | 1 | 1 | 1 / 1 | 1 | 0 | 0 | 3, 8, 15, 24, 35 | empty CRT product |
| 2 | 2 | 1 | 2 / 1 | 3 | 1 | 1 | 7, 14, 23, 34 | unique even prime |
| 3 | 3 | 2 | 2 / 2 | 5 | 1 | 5 | 1, 6, 13, 22, 33 | triangular and prime |
| 4 | 2^2 | 2 | 2 / 2 | 8 | 3 | 2 | 5, 12, 21, 32 | first proper square |
| 5 | 5 | 4 | 2 / 2 | 9 | 1 | 4 | 4, 11, 20, 31 | five labelled pentagon triangulations (C₃) |
| 6 | 2·3 | 2 | 4 / 2 | 15 | 6 | 6 | 3, 10, 19, 30 | perfect; triangular; tetrahedral |
| 7 | 7 | 6 | 2 / 2 | 13 | 1 | 11 | 2, 9, 18, 29, 42 | Fano point count; first prime polygon in the first-42 Catalan line with six rotational classes |
| 8 | 2^3 | 4 | 2 / 4 | 20 | 7 | 3 | 1, 17, 28, 41 | cube; 2-adic square screen; twin-prime-sandwich candidate 8 fails at 9 |
| 9 | 3^2 | 6 | 2 / 2 | 21 | 4 | 13 | 7, 16, 27, 40 | square; larger Catalan consecutive power |
| 10 | 2·5 | 4 | 4 / 2 | 27 | 8 | 5 | 6, 15, 26, 39 | triangular; tetrahedral; 2·5=3+7 |
| 11 | 11 | 10 | 2 / 2 | 21 | 1 | 10 | 5, 14, 25, 38 | prime; 11²=121 |
| 12 | 2^2·3 | 4 | 4 / 4 | 40 | 16 | 7 | 4, 13, 24, 37 | first abundant integer; σ(12)=28 |
| 13 | 13 | 12 | 2 / 2 | 25 | 1 | 7 | 3, 12, 23, 36 | hypotenuse of (5,12,13); 13-cycle frieze lane |
| 14 | 2·7 | 6 | 4 / 2 | 39 | 10 | 12 | 2, 11, 22, 35 | first Catalan number strictly above 5; σ(14)=24 |
| 15 | 3·5 | 8 | 4 / 4 | 45 | 9 | 12 | 1, 10, 21, 34 | triangular; product of twin primes 3·5 |
| 16 | 2^4 | 8 | 2 / 4 | 48 | 15 | 4 | 9, 20, 33 | square of a square; 4² |
| 17 | 17 | 16 | 2 / 2 | 33 | 1 | 9 | 8, 19, 32 | Fermat prime; hypotenuse of (8,15,17) |
| 18 | 2·3^2 | 6 | 4 / 2 | 63 | 21 | 14 | 7, 31 | square mod 7 and nonsquare mod 8 |
| 19 | 19 | 18 | 2 / 2 | 37 | 1 | 14 | 6, 17, 30 | hourglass mod-19 seam in Collatz discussions, separate from prime index |
| 20 | 2^2·5 | 8 | 4 / 4 | 72 | 22 | 6 | 5, 16, 29 | fourth tetrahedral number; σ(20)=42 |
| 21 | 3·7 | 12 | 4 / 4 | 65 | 11 | 6 | 4, 15, 28 | triangular; 3·7; mixed sign CRT wall in archive |
| 22 | 2·11 | 10 | 4 / 2 | 63 | 14 | 11 | 3, 14, 27, 42 | 2·11; φ(22)=φ(11) |
| 23 | 23 | 22 | 2 / 2 | 45 | 1 | 11 | 2, 13, 26, 41 | binary Golay length |
| 24 | 2^3·3 | 8 | 4 / 8 | 100 | 36 | 8 | 1, 12, 25, 40 | 4!; square-sum neighbor of 1 because 1+24=25 |
| 25 | 5^2 | 20 | 2 / 2 | 65 | 6 | 16 | 11, 24, 39 | next square after 16; (7,24,25) |
| 26 | 2·13 | 12 | 4 / 2 | 75 | 16 | 8 | 10, 23, 38 | 2·13; φ(26)=φ(13) |
| 27 | 3^3 | 18 | 2 / 2 | 81 | 13 | 70 | 9, 22, 37 | cube; Collatz seed; 3³ |
| 28 | 2^2·7 | 12 | 4 / 4 | 104 | 28 | 13 | 8, 21, 36 | perfect; triangular |
| 29 | 29 | 28 | 2 / 2 | 57 | 1 | 13 | 7, 20, 35 | hypotenuse of (20,21,29) |
| 30 | 2·3·5 | 8 | 8 / 4 | 135 | 42 | 13 | 6, 19, 34 | first 3-prime squarefree modulus; wheel 2·3·5 |
| 31 | 31 | 30 | 2 / 2 | 61 | 1 | 67 | 5, 18, 33 | Mersenne prime; 31,32 form a seam pair |
| 32 | 2^5 | 16 | 2 / 4 | 112 | 31 | 5 | 4, 17 | first fifth power above 1 |
| 33 | 3·11 | 20 | 4 / 4 | 105 | 15 | 18 | 3, 16, 31 | 3·11; doubling keeps φ at 20 for 66 |
| 34 | 2·17 | 16 | 4 / 2 | 99 | 20 | 10 | 2, 15, 30 | Fibonacci; twice Fermat prime 17 |
| 35 | 5·7 | 24 | 4 / 4 | 117 | 13 | 10 | 1, 14, 29 | tetrahedral and pentagonal |
| 36 | 2^2·3^2 | 12 | 4 / 4 | 168 | 55 | 15 | 13, 28 | square triangular T₈; 6² |
| 37 | 37 | 36 | 2 / 2 | 73 | 1 | 15 | 12, 27 | 1 mod 4; 37=1²+6² |
| 38 | 2·19 | 18 | 4 / 2 | 111 | 22 | 15 | 11, 26 | 2·19; φ(38)=18 |
| 39 | 3·13 | 24 | 4 / 4 | 125 | 17 | 23 | 10, 25, 42 | 3·13; λ(39)=12 = λ(13) |
| 40 | 2^3·5 | 16 | 4 / 8 | 180 | 50 | 7 | 9, 24, 41 | twice 20; σ(40)=90 |
| 41 | 41 | 40 | 2 / 2 | 81 | 1 | 69 | 8, 23, 40 | prime; 41=4²+5² |
| 42 | 2·3·7 | 12 | 8 / 4 | 195 | 54 | 7 | 7, 22, 39 | C₅; σ(20); 2·3·7; denominator of B₆ |
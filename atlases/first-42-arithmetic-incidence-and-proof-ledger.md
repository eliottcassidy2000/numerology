# First 42 naturals: arithmetic, incidence and research atlas

This covers **1 through 42**, links every existing numeral entry, and gives five arithmetic invariants, an exact binary-tap count, and a cross-topic note for each number. An arithmetic occurrence is not evidence for an unrelated claim. The core types are **identity** (write the map or calculation), **shared number** (no proof transfer), and **proof lead** (state what is missing).

## A single table across seven lenses

φ counts coprime residues; τ counts divisors; μ is the Möbius function; s is the sum of proper divisors. “Order 2” is multiplicative order modulo an odd n>1, not a Collatz stopping time. Taps are the nonzero odd Pascal coefficients of row n, i.e. 2^popcount(n); they describe Rule 90 parity, not the grey integer fold data. Values were computed by independent divisor or modular arithmetic. Linked per-number notes retain source-specific status and additional unrelated occurrences.

| n / archive | Factorization | φ | τ | μ | s | Order 2 | Taps | Exact structure or marked comparison |
|--:|:--|--:|--:|--:|--:|--:|--:|:--|
| [1](../1/README.md) | 1 | 1 | 1 | 1 | 0 | · | 2 | Unit, empty product, and the unique uncut binary-tree shape with no internal nodes. |
| [2](../2/README.md) | 2 | 1 | 2 | -1 | 1 | · | 2 | Smallest prime; every tournament edge has two orientations, and parity makes absolute and signed differences agree. |
| [3](../3/README.md) | 3 | 2 | 2 | -1 | 1 | 2 | 4 | First odd prime, first triangular number after 1, and first directed cycle in tournaments. |
| [4](../4/README.md) | 2^2 | 2 | 3 | 0 | 3 | · | 2 | Square and tetrahedral number; four ordinary tournament types on four vertices by Burnside. |
| [5](../5/README.md) | 5 | 4 | 2 | -1 | 1 | 4 | 4 | Fermat prime; the five internal nodes in the Catalan-42 heptagon chart. |
| [6](../6/README.md) | 2·3 | 2 | 4 | 1 | 6 | · | 4 | Perfect number, triangle count T₃, and six coordinates of a four-vertex edge chart. |
| [7](../7/README.md) | 7 | 6 | 2 | -1 | 1 | 3 | 8 | Fano points and lines; Mersenne order clock ord₇(2)=3. |
| [8](../8/README.md) | 2^3 | 4 | 4 | 0 | 7 | · | 2 | Square, cumulative taps of the first four Pascal parity rows; also the attained [two-defect prime run](https://github.com/eliottcassidy2000/math/blob/65e089c017ec70ce817af520167bdfbc62639f89/research/gilbreath-two-twelve-gaps-residue-zero-nine-consecutive-prime-witness.md). The two nines are not one proof. |
| [9](../9/README.md) | 3^2 | 6 | 3 | 0 | 4 | 6 | 4 | Triangular and tetrahedral; the five-vertex complete graph has ten edges. Also the finite [actual-prime frontier](https://github.com/eliottcassidy2000/math/blob/4522f749d0d3cb554290c2f9ec57d4d2eb1f765c/research/gilbreath-residue-zero-three-four-twelve-gaps-actual-ten-primes.md). |
| [10](../10/README.md) | 2·5 | 4 | 4 | 1 | 8 | · | 4 | Prime; 2 has order 10 modulo 11, an exact short return clock. |
| [11](../11/README.md) | 11 | 10 | 2 | -1 | 1 | 10 | 8 | Twelve tournament classes on five vertices; 12 is also the gap exception in the actual-prime window, only a shared number. |
| [12](../12/README.md) | 2^2·3 | 4 | 6 | 0 | 16 | · | 4 | Prime; the cyclic thirteen-vertex tournament has exceptional integral planes at 3 and 13 [in its Smith chart](https://github.com/eliottcassidy2000/math/blob/b9d591b6d01d604892555eb57ec4dcaa6e97eb7f/research/tournament-ternary-thirteen-integral-simplex-and-smith-clocks.md). |
| [13](../13/README.md) | 13 | 12 | 2 | -1 | 1 | 12 | 8 | Catalan C₄, and 2·7 in the Fano/prime clock comparison. |
| [14](../14/README.md) | 2·7 | 6 | 4 | 1 | 10 | · | 8 | Triangular; nonzero vectors of F₂⁴; ord₁₅(2)=4. |
| [15](../15/README.md) | 3·5 | 8 | 4 | 1 | 9 | 4 | 16 | Square and fourth power. Also the number of binary assignments on four independent marked bits. |
| [16](../16/README.md) | 2^4 | 8 | 5 | 0 | 15 | · | 2 | Fermat prime; mod 17 the 2-power clock has order 8, not 16. |
| [17](../17/README.md) | 17 | 16 | 2 | -1 | 1 | 8 | 4 | Even composite with proper-divisor sum 21; an aliquot edge into the triangular/Fano number. |
| [18](../18/README.md) | 2·3^2 | 6 | 6 | 0 | 21 | · | 4 | Even composite with proper-divisor sum 21; an aliquot edge into the triangular/Fano number. |
| [19](../19/README.md) | 19 | 18 | 2 | -1 | 1 | 18 | 8 | Fourth tetrahedral number; the 20 triangular faces of an icosahedron are a separate incidence count. |
| [20](../20/README.md) | 2^2·5 | 8 | 6 | 0 | 22 | · | 4 | T₆, and precisely the number of unordered edges partitioned by Fano lines. |
| [21](../21/README.md) | 3·7 | 12 | 4 | 1 | 11 | 6 | 8 | 2·11: doubling an odd modulus changes its additive period while leaving its totient unchanged. |
| [22](../22/README.md) | 2·11 | 10 | 4 | 1 | 14 | · | 8 | Prime; the 23-cell Golay midpoint/centroid studies in the numeral entry use an incidence address, not a proof about its factorization. |
| [23](../23/README.md) | 23 | 22 | 2 | -1 | 1 | 11 | 16 | 24 rotations of a cube: one signed permutation matrix of determinant one per symmetry. |
| [24](../24/README.md) | 2^3·3 | 8 | 8 | 0 | 36 | · | 4 | Square of 5; the residue-wheel information can split at the second precision even when the prime is unchanged. |
| [25](../25/README.md) | 5^2 | 20 | 3 | 0 | 6 | 20 | 8 | 2·13, the size of the original pair of 13-adic residue directions if doubled; the arithmetic invariant φ(26)=φ(13)=12 is precise. |
| [26](../26/README.md) | 2·13 | 12 | 4 | 1 | 16 | · | 8 | 2·13, with φ(26)=φ(13)=12 by CRT. The project’s 13-adic computations retain their actual digit and support labels separately. |
| [27](../27/README.md) | 3^3 | 18 | 4 | 0 | 13 | 18 | 16 | Perfect number and a triangular number. Also 28 unordered Fano triples are independent bases, an incidence identity 35−7 rather than perfection. |
| [28](../28/README.md) | 2^2·7 | 12 | 6 | 0 | 28 | · | 8 | Prime; 2 has full order 28 mod 29. The resulting 28-cycle is different from the 28 Fano bases. |
| [29](../29/README.md) | 29 | 28 | 2 | -1 | 1 | 28 | 16 | 2·3·5: first product of three distinct primes; its reduced residue bank has eight phases. |
| [30](../30/README.md) | 2·3·5 | 8 | 8 | -1 | 42 | · | 16 | Fifth Mersenne count 2⁵−1; exact order of 2 is 5, not a claim about rational orbit closure. |
| [31](../31/README.md) | 31 | 30 | 2 | -1 | 1 | 5 | 32 | 2⁵, with 32 subset patterns on five sites; keeps only two Pascal taps at depth 32. |
| [32](../32/README.md) | 2^5 | 16 | 6 | 0 | 31 | · | 2 | 3·11, with φ=20 via CRT. Compare the modular prime-run ceiling in its number entry without identifying it with the totient. |
| [33](../33/README.md) | 3·11 | 20 | 4 | 1 | 15 | 10 | 4 | Converse-orbit count at tournament order six: (56+12)/2. Not the value of A000568 evaluated at 34. |
| [34](../34/README.md) | 2·17 | 16 | 4 | 1 | 20 | · | 4 | Fifth tetrahedral number and the 35 triples of seven named vertices. Subtracting 7 Fano lines leaves 28 independent triples. |
| [35](../35/README.md) | 5·7 | 24 | 4 | 1 | 13 | 12 | 8 | Both triangular and square; unique maximizer of divisor count on 1–42 (nine divisors). |
| [36](../36/README.md) | 2^2·3^2 | 12 | 9 | 0 | 55 | · | 4 | Prime, with 2 of order 36; its uniform multiplicative orbit has no distinguished geometric phase. |
| [37](../37/README.md) | 37 | 36 | 2 | -1 | 1 | 36 | 8 | Prime, with 2 of order 36; the multiplicative orbit uses every nonzero residue. |
| [38](../38/README.md) | 2·19 | 18 | 4 | 1 | 22 | · | 8 | 3·13 is an alternating block in the [cyclic-thirteen Smith chart](https://github.com/eliottcassidy2000/math/blob/b9d591b6d01d604892555eb57ec4dcaa6e97eb7f/research/tournament-ternary-thirteen-integral-simplex-and-smith-clocks.md); the two exceptional primes are carried on one named block. |
| [39](../39/README.md) | 3·13 | 24 | 4 | 1 | 17 | 12 | 16 | Fourth octagonal number and the fixed read budget with two errors in the eight-owner quartic model, distinct mechanisms. |
| [40](../40/README.md) | 2^3·5 | 16 | 8 | 0 | 50 | · | 4 | Prime. In n²+n+41, direct trial division proves primality for 0≤n≤39; at n=40 the value is 41². |
| [41](../41/README.md) | 41 | 40 | 2 | -1 | 1 | 20 | 8 | Catalan C₅, and 7·6 ordered nonloop Fano addresses, with an [exact shared-triangle bridge](https://github.com/eliottcassidy2000/math/blob/0fbda8806e3ef931a89d1d77adb3739f7dbc8933/research/first-forty-two-fano-heptagon-switching-observers.md). The 42 rectangles of the Mondrian witness are a shared numeral, not this bridge. |
| [42](../42/README.md) | 2·3·7 | 12 | 8 | -1 | 54 | · | 8 | undefined |

## Structural bridges that do real work

1. **7, 21, 28, 35, 42: Fano plus Catalan plus tournament switching.** The seven nonzero vectors of F₂³ give seven line triples, which partition the 21 unordered edges. Of the 35 triples, 28 are bases. A heptagon has 42 triangulations with five faces each, whereas the graph has 42 ordered arcs. Those last two counts are a coincidence until the common triangle read is named. The [overlap theorem and 1,260-pair census](https://github.com/eliottcassidy2000/math/blob/0fbda8806e3ef931a89d1d77adb3739f7dbc8933/research/first-forty-two-fano-heptagon-switching-observers.md) computes joint ranks 12,11,10,9, depending on the number of shared Fano faces; the remaining labelled switching fibres have sizes 8,16,32,64. This gives a small exact test bed for what Chan–Pak observables forget. It does not identify either set of 42 objects with Mondrian rectangles.

2. **1, 2, 4, 8, 16, 32 and 3, 9, 27: parity propagation and multiplication of dyadic blocks.** In the first 2^k rows beginning at zero, exactly binom(k,j) rows have 2^j taps. Thus the total is 3^k by the binomial theorem. The first 42 positive rows have respectively 6,14,15,6,1 rows with 2,4,8,16,32 taps: **316 taps total**. Derive this by splitting 0…41 at 32 and 40, then replacing 0 by 42. The [actual prime-wheel proof](https://github.com/eliottcassidy2000/math/blob/906627874f48836f6867a61842664cecd55e1bbd/research/gilbreath-wheel-four-value-deeper-rigidity-and-six-value-branching.md) uses parity to recover a period only in specific narrow-band cases; wider bands branch. A power-of-three tap total cannot substitute for an integer height estimate.

3. **2, 3, 5, 6, 10, 12: counting orientations versus counting vertex relabelings.** K₄ and K₅ have 6 and 10 independent edge bits. An even cycle in a vertex permutation reverses an antipodal pair and cannot fix an orientation. Burnside at order four gives (64+8·4)/24=4. At order five it gives (1024+20·16+24·4)/120=12. These are quotient counts, not tiling multiplicities attached to marked nodes. The archived 34 is the different quotient of order-six tournaments by converse.

4. **7, 15, 31: a return chart without an orbit claim.** Each is 2^k−1 for k=3,4,5. The count of nonzero vectors is 2^k−1, and the exact order of 2 modulo that same number is k: a smaller positive 2^j−1 cannot be its multiple. The coincidence comes from one finite-field/Mersenne formula. A modular return alone does not lift to a positive rational Collatz cycle.

5. **6, 12, 9, 10, 11, 14: an actual-prime frontier with named gaps.** If three or more consecutive primes greater than 3 have a common half-gap residue mod 3, it must be zero; if full gaps are at most 10 except allowed 12s, only gaps 6 and 12 remain. With two 12-gaps the [actual all-height maximum is nine](https://github.com/eliottcassidy2000/math/blob/65e089c017ec70ce817af520167bdfbc62639f89/research/gilbreath-two-twelve-gaps-residue-zero-nine-consecutive-prime-witness.md). With three or four allowed 12-gaps the [actual maximum through 20 billion is ten](https://github.com/eliottcassidy2000/math/blob/4522f749d0d3cb554290c2f9ec57d4d2eb1f765c/research/gilbreath-residue-zero-three-four-twelve-gaps-actual-ten-primes.md), although purely admissible upper ceilings are 11 and 14. That gap is the difference between needing every nominated point prime and additionally excluding all intervening primes.

6. **8, 15, 24: the modular incidence-to-testing bridge.** In the quartic wheel there are eight disjoint owner banks, each of 15 phases. With one wrong answer legality takes 24 fixed reads, but 17 adaptive. The [general fault theorem](https://github.com/eliottcassidy2000/math/blob/a72c6fca034e4eb3179ae7aa9ebbbe43e66e3212/research/gilbreath-quartic-alias-fixed-adaptive-noisy-intercept-budgets.md) keeps owner addresses and rejects applying the same outcome to prime occurrence. The [MC3 gcd dictionary](https://github.com/eliottcassidy2000/math/blob/2712a940827563dd47bc89163314ed91d571d53f/research/mc3_eighth_wedge_frieze_completion_factoring_and_ph.md) compares a different modular fibre, namely a frieze-completion multiplicity and first-return orbit count; do not identify counts merely because they may share a value.

7. **6, 28 and the divisor-sum test.** Both have s(n)=n and are Euclid's even perfect forms 2^(p−1)(2^p−1) at p=2,3. Their next prime-exponent form exceeds this atlas. The separate Mersenne primality question cannot be decided by a finite run. Examples of contained aliquot relations are s(18)=21, s(20)=22, s(36)=55; each uses its carried divisors, not a digit match.

## Parallel proof lanes and explicit gaps

- **Gilbreath / actual primes:** carry the 6/12 frontier beyond the present start range or find an 11-site consecutive template. On the anchored prime-2 wall, the unresolved step is forcing the relevant marked gap model at a first failure.
- **Chan–Pak / tournaments:** in the Fano-heptagon fibres, retain a choice of switching gauge, then test which physical triangle reads distinguish signed Hamiltonian-path data. Do not assume path counts are switching invariants.
- **Absolute-shtuka / modular friezes:** retain both Smith directions and the transition map. Use the marked 13-adic comparison to distinguish rational corrections, literal integers, and corrections preserving a second prime. This is a local comparison, not a common cross-prime object.
- **Pollock / figurate numbers:** tetrahedral entries 1,4,10,20,35 provide calibration. The five-slot arithmetic uses actual positive simplex indices; fixed-sum obstructions are not obstructions to the full conjecture.
- **Mondrian / complexity:** compare Catalan 42 and the 42-tile witness as a shared numeral only. A catalogue of finitely many tilings does not give a reduction, P=NP, or PH noncollapse.

A numeral sighting is worth indexing. It becomes a proof link only when the objects, observation and operation can be named and a claimed transfer survives an exact test.

## Companion lenses

- [Parmenides’ CRT and figurate index](https://github.com/eliottcassidy2000/numerology/blob/8d3945289fde35e6b93bc08bb5eb4a984f1680e9/atlas/first-42-crt-figurate-and-proof-transfers.md) follows a different bridge: flipping a polygon diagonal changes two named tournament arcs.
- [Littlewood’s structural atlas](https://github.com/eliottcassidy2000/numerology/blob/8ad86bbfec25567f9b4f0d09398f7df41ce7655c/first-42-structural-atlas.md) adds Zeckendorf, ternary Pascal, Collatz and square-sum rows. Its [polygon-only rank theorem](https://github.com/eliottcassidy2000/math/blob/0b5a43ed3658ccbd2dcccb51aaa014ef4ec88ea2/research/littlewood-tournament-switching-polygon-triangulation-rank.md) complements the mixed Fano rank theorem here.

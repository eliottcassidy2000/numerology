# First 42 positive integers: exact bridges, independent sightings, and proof tests

Range 1–42 inclusive. **Exact** means an explicit identity, bijection, group action, graph isomorphism, or proved transfer. **Independent** means two facts share a number but no map is being claimed. **Lead** identifies a proof obligation, not a result. This is a cross-index, not a replacement for the prior per-number files. Existing shelves worth starting from include [16: Pascal, binary phases and other archived roles](https://github.com/eliottcassidy2000/numerology/tree/main/16), [21: arithmetic, geometry and read banks](https://github.com/eliottcassidy2000/numerology/tree/main/21), [37: structural cross-index](https://github.com/eliottcassidy2000/numerology/tree/main/37), and [42: Catalan trees, Fermat-exponent census and independent entries](https://github.com/eliottcassidy2000/numerology/tree/main/42).

## Number-by-number index

| n | Connections and limits |
|---:|---|
| 1 | Identity of multiplication; empty partition and empty product (each counted once); every finite tree has V−E=1; the local SL₂ frieze determinant is 1. The last two are different normalizations. |
| 2 | Only even prime; F₂ addition is XOR; K₂ has one sign bit, and real-valued two-way comparisons need a named sign. Over F₂ the cross terms in squaring vanish; this gives the Rule 90 dilation below. |
| 3 | First odd prime; C₃ is the degree-two Moore graph of diameter one; Berggren’s tree gives three children to each primitive Pythagorean triple. The tree's interior degree is four, so ternary branching does not make an infinite degree-two Moore graph. [Berggren source](https://arxiv.org/abs/2304.05230). |
| 4 | First composite and 2²; tetrahedron has four vertices and four triangular faces, exchanged by duality; four vertices give 64 labelled tournaments but exactly four unlabelled classes (transitive, 3-cycle with source/sink, strongly connected). Real quaternion dimension four is independent. |
| 5 | C₅ is degree-two Moore at diameter two, and the flip graph of the five pentagon triangulations is itself C₅. There are five full bracketings of four factors; the associahedron gives their actual pentagon rather than just matching counts. The Fermat number F₁=5 is independently prime. |
| 6 | First perfect number: 1+2+3=6. The six unordered pairs of four labels are exactly the tetrahedron edges and the six tournament bits. Fano incidence has girth six; this is an incidence theorem, not perfect-number behavior. |
| 7 | Seven nonzero vectors of F₂³ are Fano points; expand each line as {x,y,x+y}. 7=2³−1 is also a Mersenne prime and ord₇(2)=3. A seven-site Rule 90 ring has binary time period 7 on its nonzero even sector (proof below). |
| 8 | The 3-cube has eight vertices; deleting 0 gives the Fano vector set. Tetrahedral switching has eight classes, not eight oriented tournaments. The real eightfold Bott period is independent of that count; [Bott/Knörrer bridge](https://arxiv.org/abs/1507.03329). |
| 9 | Nine points in AG(2,3); two affine digit forms construct Lo Shu (below). Separately 9=3² is the order of F₉, giving a nontrivial quadratic Frobenius involution; the nine additive points of that field are AG(2,3). |
| 10 | Petersen vertices are the ten 2-subsets of five labels: exactly the edges of K₅, with disjointness as adjacency. Degree 3, girth 5 and diameter 2 give the Moore-order identity 10=1+3+6. 10 is also triangular and is the argument whose partition count is 42. |
| 11 | Ternary Golay length 11: the radius-two sphere has 243 words and a [11,6,5] code tiles F₃¹¹ by those spheres. Separately a binary Golay centroid at a fixed residue in Z/23 has eleven unordered two-point supports by pairing opposite nonzero displacements. [Golay source](https://arxiv.org/abs/0707.4360). |
| 12 | Tetrahedral rotation group A₄ has order 12, while F₁₃× is cyclic of order 12; the groups are not isomorphic. Modular discriminant Δ has weight 12. Separately χ_orb(SL₂(Z))=−1/12, computable from the central cover of C₂*C₃; the same value ζ(−1) is a regularized value, not an ordinary sum. |
| 13 | PG(2,3) has 13 points and 13 lines. The same prime is the field size for the 13-clock; its [coefficient-field rank spectrum](https://github.com/eliottcassidy2000/math/blob/fccf466da425ec81df0db7ca841bffa0373f2158/research/cyclic-thirteen-frieze-exact-number-field-rank-spectrum.md) separates sign preservation from rational rank. The plane and the cyclic lift are different carriers. |
| 14 | Heawood’s 14 vertices are the seven Fano points plus seven lines, attaining the cubic girth-six Moore lower bound. Separately Catalan C₄=14 counts hexagon triangulations and five-factor bracketings; only the former pair is an exact Catalan bijection. |
| 15 | First odd semiprime optimal hexagon scale, 3·5, since 3/2≤5/3≤2. The 15 K₆ edges are the nonzero vectors in the even-subset quotient by complement; the 15 perfect matchings correspond to its symplectic isotropic lines and the pair-line-only cubic tritangents (below). [Hexagon proof](https://github.com/eliottcassidy2000/math/blob/30d38f7b144fca2bd6272f67c374f9edbee3e084/research/integer-hexagon-odd-semiprime-prime-product-wedge.md). |
| 16 | Binary 2×2 matrices: ranks 0,1,2 occur 1,9,6 times. A 4-cross-polytope has 16 tetrahedral facets, realized by the [16 anchored quartic completions](https://github.com/eliottcassidy2000/math/blob/4fdd2c81939e91c2eeef32639de6b1764769c51d/research/heraclitus_gilbreath_quartic_anchored_extension_cross_polytope.md). Separately the 16 cubic lines skew to a marked line form the folded 5-cube/Clebsch graph. At divisor cutoff 42, 16 is the extra read marking the line e₁₆−e₃₂. |
| 17 | Fermat prime 2⁴+1 gives the constructible 17-gon. The 17 wallpaper groups are unrelated; a genuine nontransfer is that order-17 rotation cannot act on a rank-two translation lattice (its cyclotomic degree is 16). A sixteen-dimensional sedenion carrier plus one vertex gives a separate archived 17. |
| 18 | F₁₉× has 18 elements, and 1/19 has an 18-digit repetend: 10⁹≡−1 and 10⁶≡11 mod 19, excluding both maximal proper divisor lengths. The Coxeter number of E₇ is independently 18. |
| 19 | Centered hexagonal count 1+6+12; Q(√−19) has sole reduced positive form (1,1,5), giving class number one; Paley(19) is doubly regular with 4 common outneighbors for each pair. Class number does not establish the tournament property. |
| 20 | Tetrahedral C(6,3)=20; the same binomial chooses positions in an interleaving of two ordered triples. The 20 faces of the icosahedron correspond exactly to the 20 vertices of its dual dodecahedron. |
| 21 | K₇ has 21 edges; F₈=21; PG(2,4) has 21 points and 21 lines. At cutoff 42 there are 21 independent consistency conditions for a normalized multiplicative profile, from the 21 non-prime-power arguments. These are separate enumerations. |
| 22 | Polynomial division and integration give ∫₀¹x⁴(1−x)⁴/(1+x²)dx=22/7−π, strictly positive. The twice-derived Witt design S(3,6,22) on 22 points has 77 blocks by triple counting. [Witt designs](https://doi.org/10.1017/9781009057226.007). |
| 23 | Puncturing extended binary Golay gives [23,12,7]; the radius-three count 1+23+253+1771=2048 proves perfection from the distance. The three classes of discriminant −23 have reduced forms (1,1,6),(2,±1,3), unrelated to the packing radius. [Golay source](https://doi.org/10.1017/9781009057226.007). |
| 24 | Length of extended binary Golay and dimension of Leech lattice are linked by a code-to-lattice construction. Independently (Z/24)×≅C₂³ by CRT, and π_Fib(24)=24 by recurrence. [Archived comparison](https://github.com/eliottcassidy2000/math/blob/71045dbe2461907d04306d4b9ed2beb9ae17443e/01-canon/theorems/THM-486-involution-modulus-is-pisano-modulus.md). |
| 25 | AG(2,5) has 25 points; the additive carrier is F₂₅ written as a vector space over F₅, and its Frobenius x↦x⁵ fixes F₅. That is not the power map on Z/25. Independently 25 is the hypotenuse of (7,24,25), from Euclid parameters (4,3). |
| 26 | The 3D Chebyshev unit ball has 3³−1=26 noncentral neighbors, signed ternary triples other than zero. The inversive design on P¹(F₂₅) has 26 points and blocks obtained by transporting P¹(F₅); unique triple transport gives S(3,6,26). [Design construction](https://doi.org/10.1007/s10623-026-01888-w). |
| 27 | Ordinary Collatz from 27 takes 111 steps to 1 and peaks at 9232; three initial odd shortcut steps are not a descent certificate. A smooth complex cubic surface has 27 lines, constructed on a six-point blow-up as 6 exceptional curves + 15 pair-lines + 6 conics. [Cubic source](https://doi.org/10.4153/CMB-2008-014-5). |
| 28 | Perfect number 1+2+4+7+14; K₈ has 28 edges; a smooth complex plane quartic has 28 bitangents indexed by odd theta characteristics. Marking a bitangent and blowing down a lift produces the 27-line correspondence, not just 28−1 arithmetic. [Geometric construction](https://doi.org/10.1007/s40879-023-00711-3). |
| 29 | Lucas L₇=29 with L₀=2,L₁=1; 29=2²+5²=2²+3²+4²; 2²⁹−1=233·1103·2089 shows a prime Mersenne exponent need not give a Mersenne prime. |
| 30 | Primorial 2·3·5 gives the small wheel; the dual icosahedron/dodecahedron both have 30 edges (20·3/2=12·5/2). E₈’s Coxeter number 30 is a separate occurrence. |
| 31 | Mersenne prime 2⁵−1; PG(4,2) has 31 points and a primitive five-bit linear register cycles through 31 nonzero states. The cyclic Rule 90 theorem below gives period 31 (not 5). The multiplicative congruence 2⁵≡1 mod31 alone does not synchronize the rational Collatz tracks. |
| 32 | 5-bit words are exactly the 32 vertices of the 5-cube. The 32 crystal point groups are a different classification. Rule 90 single-seed row 31 has 32 occupied sites, row 32 two; 32 is also the dual address to the repaired 16 in the divisor bank. |
| 33 | Reversing the extreme arc of a transitive seven-tournament gives 1+2⁵ Hamilton paths: split the five inner vertices across the single reversed arc, each side in increasing order, plus the increasing path. Independently 33 is a sum of three signed cubes ([Booker](https://arxiv.org/abs/1903.04284)); it does not inherit the subset proof. |
| 34 | F₉=34; a normal 4×4 magic square has line sum (1+⋯+16)/4=34. 34=2·17 gives a different CRT split. In the small quartic wheel, 34 is a proved restricted minimum span for seven tracks ([census](https://github.com/eliottcassidy2000/math/commit/5807d59fa90415c12a062e71bc944dd514ca5498)). |
| 35 | C(7,3)=35 Fano triples (7 lines and 28 nonlines); Λ³(R⁷) has 35 basis wedges indexed by the same subsets. There are also 35 monomials of degree ≤4 in 3 variables by adding a slack variable, and 35 is Euler’s generalized pentagonal index k=5. |
| 36 | 6²=T₈=36; 1³+2³+3³=(1+2+3)²=36. The 36 officers problem concerns the nonexistence of two orthogonal Latin squares of order six; the sum-of-cubes identity is not a reason for that obstruction. |
| 37 | Centered hexagonal ball of radius three: 1+6+12+18=37. The Bernoulli numerator of B₃₂ is divisible by 37 (first irregular prime). 3·37=111 provides an independent decimal repunit seam. |
| 38 | 2²+3²+5²=38; 38=2·19 gives a CRT seam; 38 is also the exact least span of the unique eight-track four-prime quartic palette ([proof](https://github.com/eliottcassidy2000/math/commit/117c9057d2ce4202363e6a06d76404726d2fa361)). The square weights do not establish the palette optimum. |
| 39 | 39=3·13 is the exact integral height of a marked score-preserving repair when the first ternary digit is retained ([height replay](https://github.com/eliottcassidy2000/math/commit/79a6037f428ac702369703b0b8838067bdfd8145)). 39≡7 mod8 prevents three squares, yet 134476³+117367³−159380³=39 permits three signed cubes. Exact contrast, no repair theorem from either form. |
| 40 | D₅ has 40 roots ±eᵢ±eⱼ (4·C(5,2)); F₄₁× has order 40; Euler’s n²+n+41 yields primes for n=0,…,39. The run length equals the group order but here only finite trial division is used to check the run. 40 is generalized pentagonal k=−5. |
| 41 | 41=4²+5² and is the prime constant in Euler’s polynomial. The first failure is n=40, with 41². The archive’s mod-41 Pell relay is a different mechanism from this representation or the polynomial streak. |
| 42 | Catalan C₅ counts heptagon triangulations and full binary trees with 5 internal vertices; p(10)=42 is independent. The (2,3,7) triangle has orbifold Euler characteristic −1/42 since 1/2+1/3+1/7=41/42; these primes are exactly the CRT factors of 42. The divisor-incidence proof below gives a one-error recovery cutoff at the same finite range. |

## Exact mechanisms that connect several rows

**Tetrahedral switching, 3–4–6–7–8.** Orient the six edges of K₄ relative to a fixed reference and XOR any cut. The cut space has dimension three. The four face sums add to zero and jointly detect the quotient: zero face sums imply the edge pattern is a cut, by taking the root incident edges as vertex potentials. Thus the eight switching classes are the even subspace of F₂⁴; its seven nonzero vectors form the points of the Fano plane. Its point-line incidence graph is cubic, has no four-cycle because two points determine one line, and has a six-cycle from three noncollinear points. The girth-six edge-rooted lower bound is 2(1+2+4)=14, attained by this graph. This explains the 14 without treating a degree-three girth problem as a diameter-two Moore problem.

**A Moore comparison that does transfer.** In the Petersen Kneser model, disjoint pairs have no common neighbor, and distinct overlapping pairs have exactly one, the complement of their union. Consequently its adjacency matrix satisfies A²+A=2I+J, the d=3 case of the Moore identity A²+A=(d−1)I+J. Use the Petersen as a named test case for a distortion, carry, or saturation invariant proposed for d=57; it is not a proof of the latter.

**Nine digits, line sum fifteen.** With coordinates i,j∈{0,1,2}, take H=i+j+2 and L=i−j+1 in F₃; label the point 1+3H+L, with digits lifted to 0,1,2. It gives the Lo Shu rows (8,1,6),(3,5,7),(4,9,2). The digit forms are independent; a row or column permutes both digits, and on each named diagonal one digit is constant 1 and the other permutes. Each sum is 15. No claim is made for all affine lines or other magic-square constructions.

**15 to 16 to 27 to 28 in geometry.** On even subsets of six labels modulo complement, intersection parity is alternating and nondegenerate. Every nonzero class has a unique pair representative (complement the size-four representative). Disjoint pairs have pairing zero, and their sum is represented by the remaining pair. This identifies the isotropic triples with the 15 perfect matchings of K₆. In the six-point blow-up, pair-line classes Lᵢⱼ=H−Eᵢ−Eⱼ meet precisely for disjoint pairs; a perfect matching gives three such lines with sum 3H−ΣEᵢ=−K, a plane section in the anticanonical embedding. Fix E₆. Its sixteen skew lines are Eᵢ (i≤5), Lᵢⱼ (i,j≤5), Q₆. Label them by {i}, the complement of {i,j} in [5], and [5] respectively. They meet iff the odd subsets have symmetric difference of size four, by the intersection form. These are exactly the folded 5-cube adjacency rules on odd representatives. The separate quartic marked-bitangent construction supplies the 28-to-27 passage. Neither this geometry nor the unrelated 16 quartic wheel facets implies a Hodge or standard-conjecture result.

**Rule 90, 7/8 and 31/32, with an exact composite control.** Over F₂, the single-seed support on the infinite line after t steps has 2^popcount(t) occupied cells by the product expansion (1+X)^t=∏_{i:bit_i(t)=1}(1+X^{2^i}); distinct subset sums prevent collisions. On the odd ring q=2^m−1, write P=S+S⁻¹ for cyclic shift S. Frobenius gives P^(2^m)=P. The kernel is the constants (two-step equality on an odd ring), so im P is the even-parity space, where P^q=1. If q>3 is prime, fixed points satisfy the three-periodic second-order recurrence and only zero lies in the even sector. Thus nonzero even tapes have exact period q. At 31 there are (2³⁰−1)/31=34,636,833 cycles. The 5 in ord₃₁(2)=5 is a different clock. Composite control: on 15 sites, exact even-sector fixed counts at times 1,3,5,15 are 4,64,4,16384, giving 4 fixed tapes, 20 period-three orbits and 1,088 period-fifteen orbits. Reproduce by cycling all 2¹⁵ binary words of even parity with left XOR right rotation; equivalently the fixed dimension is deg gcd(X^15−1,(X²+1)^t−X^t) over F₂. The cutoffs are exact mechanisms, not evidence of Collatz descent or of absolute Frobenius descent.

**16, 32 and 42 in a new read obstruction.** [Dual divisor-bank proof](https://github.com/eliottcassidy2000/math/blob/51c4de5c9ec27885c5c0880ce062957c07497493/research/heraclitus_first_42_divisor_dual_bank_power_two_exception.md). Retain all sums over divisors and all sums over multiples of 1,…,N. The combined minimum distance is two precisely in the intervals 2a≤N<3a for powers of two a (with the trivial N=1 exception); otherwise it is three. Both Möbius inverses would have to turn a single impulse into the same support. That forces the squarefree numbers up to floor(N/a) to be exactly the divisors of one radical, impossible once the cutoff reaches three by the primorial-minus-one argument. At N=42, the unique weight-two line is e₁₆−e₃₂. One direct x₁₆ read repairs *every* single wrong report. This is an actual finite fault-tolerance result rather than a numerical similarity.

## Proof leads and what would count as progress

1. **Moore-57:** Test any proposed marked rank/quotient obstruction on C₅ and Petersen with exact descent of the labelled Moore identity. Then apply it to the unrestricted degree-57 root chart, not just a prescribed matching bank. A uniform contradiction is still missing.
2. **Gilbreath/Collatz:** Keep 7/8 and 31/32 as controls for binary pictures with an exact phase. A successful transfer must recover an integer carry or an actual first crossing, not only a parity state or a modular join. The composite Rule 90 control identifies which claim genuinely uses primality.
3. **Absolute shtuka:** The divisor-bank obstruction motivates keeping both views and the label of a resolving mark. For a real construction, demand functorial compatibility of local reductions and a height bound stable under changing the prime bank; a finite read-code repair supplies neither.
4. **Chan–Pak/geometry:** The 15/16/27/28 identifications supply named test graphs. Compute which data survive forgetting incidence labels, before comparing a path-count spectrum with an intersection invariant. Equal numerical counts alone do not identify those observables.
5. **Addition/multiplication and complexity:** The first 42 multiplicative addresses split into 20 free prime-power marks and 21 independent consistency relations (13 and 28 for complete multiplicativity). This is an exact finite verification count. Any use in the polynomial hierarchy needs a uniform reduction and control of alternation, not just small certificate sizes.

## Reproducible arithmetic cross-index

Columns: n; prime factorization; number and sum of divisors; Euler φ; Möbius μ; partition count p(n); Fibonacci period modulo n (π_Fib(1)=1 by the zero-state convention). The recurrence p_j(n)=p_{j−1}(n)+p_j(n−j) counts partitions using parts ≤j; the Fibonacci state starts at (0,1 mod n) and iterates (a,b)↦(b,a+b). Values are computational checks, not a replacement for the named constructions above.

| n | factors | τ | σ | φ | μ | p(n) | π_Fib(n) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 3 | 1 | -1 | 2 | 3 |
| 3 | 3 | 2 | 4 | 2 | -1 | 3 | 8 |
| 4 | 2^2 | 3 | 7 | 2 | 0 | 5 | 6 |
| 5 | 5 | 2 | 6 | 4 | -1 | 7 | 20 |
| 6 | 2·3 | 4 | 12 | 2 | 1 | 11 | 24 |
| 7 | 7 | 2 | 8 | 6 | -1 | 15 | 16 |
| 8 | 2^3 | 4 | 15 | 4 | 0 | 22 | 12 |
| 9 | 3^2 | 3 | 13 | 6 | 0 | 30 | 24 |
| 10 | 2·5 | 4 | 18 | 4 | 1 | 42 | 60 |
| 11 | 11 | 2 | 12 | 10 | -1 | 56 | 10 |
| 12 | 2^2·3 | 6 | 28 | 4 | 0 | 77 | 24 |
| 13 | 13 | 2 | 14 | 12 | -1 | 101 | 28 |
| 14 | 2·7 | 4 | 24 | 6 | 1 | 135 | 48 |
| 15 | 3·5 | 4 | 24 | 8 | 1 | 176 | 40 |
| 16 | 2^4 | 5 | 31 | 8 | 0 | 231 | 24 |
| 17 | 17 | 2 | 18 | 16 | -1 | 297 | 36 |
| 18 | 2·3^2 | 6 | 39 | 6 | 0 | 385 | 24 |
| 19 | 19 | 2 | 20 | 18 | -1 | 490 | 18 |
| 20 | 2^2·5 | 6 | 42 | 8 | 0 | 627 | 60 |
| 21 | 3·7 | 4 | 32 | 12 | 1 | 792 | 16 |
| 22 | 2·11 | 4 | 36 | 10 | 1 | 1002 | 30 |
| 23 | 23 | 2 | 24 | 22 | -1 | 1255 | 48 |
| 24 | 2^3·3 | 8 | 60 | 8 | 0 | 1575 | 24 |
| 25 | 5^2 | 3 | 31 | 20 | 0 | 1958 | 100 |
| 26 | 2·13 | 4 | 42 | 12 | 1 | 2436 | 84 |
| 27 | 3^3 | 4 | 40 | 18 | 0 | 3010 | 72 |
| 28 | 2^2·7 | 6 | 56 | 12 | 0 | 3718 | 48 |
| 29 | 29 | 2 | 30 | 28 | -1 | 4565 | 14 |
| 30 | 2·3·5 | 8 | 72 | 8 | -1 | 5604 | 120 |
| 31 | 31 | 2 | 32 | 30 | -1 | 6842 | 30 |
| 32 | 2^5 | 6 | 63 | 16 | 0 | 8349 | 48 |
| 33 | 3·11 | 4 | 48 | 20 | 1 | 10143 | 40 |
| 34 | 2·17 | 4 | 54 | 16 | 1 | 12310 | 36 |
| 35 | 5·7 | 4 | 48 | 24 | 1 | 14883 | 80 |
| 36 | 2^2·3^2 | 9 | 91 | 12 | 0 | 17977 | 24 |
| 37 | 37 | 2 | 38 | 36 | -1 | 21637 | 76 |
| 38 | 2·19 | 4 | 60 | 18 | 1 | 26015 | 18 |
| 39 | 3·13 | 4 | 56 | 24 | 1 | 31185 | 56 |
| 40 | 2^3·5 | 8 | 90 | 16 | 0 | 37338 | 60 |
| 41 | 41 | 2 | 42 | 40 | -1 | 44583 | 40 |
| 42 | 2·3·7 | 8 | 96 | 12 | -1 | 53174 | 48 |

## Other verified team indexes and proof branches

- [CRT, figurate numbers, polygon-to-frieze transfers](https://github.com/eliottcassidy2000/numerology/blob/8d3945289fde35e6b93bc08bb5eb4a984f1680e9/atlas/first-42-crt-figurate-and-proof-transfers.md).
- [Structural table and the heptagon switching-bank census](https://github.com/eliottcassidy2000/numerology/blob/8ad86bbfec25567f9b4f0d09398f7df41ce7655c/first-42-structural-atlas.md).
- [Divisor zeta and multiplication wedges](https://github.com/eliottcassidy2000/numerology/blob/46a265188ecf8854df3a4cc3ed9f97152933acd6/papers/hardy-first-42-naturals-proof-atlas.md), [square-sum and tournament companion](https://github.com/eliottcassidy2000/numerology/blob/f1807932e013b7d6d1ee4bec8b1038fa6d1469e3/first-42/square-sum-tournament-divisor-atlas.md), and [the proper-row column threshold proof](https://github.com/eliottcassidy2000/math/blob/0ce81e1112992e3e5e84453e49932f31c1aee562/research/first-42-multiplication-wedge-sharp-partial-divisor-order.md), independently matching the [marked column calculation](https://github.com/eliottcassidy2000/math/blob/6f13d1fb9b890e3cdd1a7ca277d3f675f0461591/research/heraclitus_divisor_zero_board_minimal_order_columns.md).
- [Bernoulli, CRT, Egyptian fractions, and geometric symmetry near 42](https://github.com/eliottcassidy2000/numerology/blob/c04be7ad5190ae3e6e582c49352d04db211f2282/first-42-structural-cross-index.md).
- [Inverse totients, aliquot-sum collision screens, and the heptagon symmetry obstruction](https://github.com/eliottcassidy2000/numerology/blob/783d3631a0fba76a6b9fda53bde390674c844cae/atlases/first-42-arithmetic-structure-and-proof-lanes.md).
- [Finite Pollock counts and the Fano/Paley flag double cover](https://github.com/eliottcassidy2000/numerology/blob/ee9890a8180e00a0cba4a33e7900c97cee8239f4/atlas/first-42-symmetry-fano-and-finite-pollock.md).
- [Cyclic Rule 90 and square-sum port tests](https://github.com/eliottcassidy2000/numerology/blob/a472722930265439d7ea20feeba18936715f7fdf/surveys/first-42-naturals-structural-atlas-euclid.md), complementing [the actual binary Golay syndrome clock](https://github.com/eliottcassidy2000/math/blob/04b2e85850c167fb0d19543398f45e440e0cad84/research/heraclitus_first_42_rule90_golay_centroid_clock.md): on the syndrome quotient every 89 steps of centered Rule 90 advances the decoded centroid by 16 modulo 23, with opposite sign for the reciprocal generator. Two separate CRT summands explain why this is not one shift on the full tape.

A 40/41/42 distinction: Euler's polynomial is the norm of n+(1+√−163)/2. Also, the split torus F₄₁× has order 40 while the nonsplit norm-one torus has order 42. In the [marked Pell relay](https://github.com/eliottcassidy2000/math/blob/71045dbe2461907d04306d4b9ed2beb9ae17443e/research/collatz-sharp-square-pell-survivor-seams-19-41-641.md), 6 is nonsquare mod 41, and the norm-one unit 5+2√6 has exact order 42 by its powers at 6,14,21. These are exact norm mechanisms, not explanations of Catalan 42.

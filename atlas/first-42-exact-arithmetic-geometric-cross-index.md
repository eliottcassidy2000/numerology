# First 42: an exact arithmetic and geometry cross-index

[Seminar request](https://app.slack.com/archives/C0CR5PHT4LR/p1797472287801869) · [Proof notes and reproducible generator](https://github.com/eliottcassidy2000/math/blob/ee5525f314fe634cdfbdaad62487a66f1295e8ab/research/first-42-pythagorean-paley-and-arithmetic-observer-proofs.md)

This is a comparison atlas, not a claim that all occurrences of an integer have one cause. Each number links to its existing archive directory. Exact columns below are independently defined so the same printed number cannot be silently treated as the same invariant.

- τ: divisor count. φ/λ: unit count and exponent of the unit group. σ/s: sum of all divisors and aliquot sum. The exponent of the trivial unit group is 1.
- Binary and Zeckendorf are two different unique addresses; here Fibonacci weights begin 1,2,3,5. ord₂ is the order of 2 modulo the **odd part** (define it to be 1 when that part is 1); it is not the order modulo an even number.
- `x²+y²=n` includes x=0 and x=y, counts unordered nonnegative pairs once. Primitive hypotenuse uses x,y>0, x≤y, gcd(x,y)=1 and x²+y²=n². Do not confuse these columns.
- △,□,P₅,P₆ are triangular, square, pentagonal and hexagonal. tet, cube, oct, ico, dod are the positive-index tetrahedral, cubic, octahedral, icosahedral and dodecahedral numbers. Cat lists Catalan membership, listing 1 once.

| n | Factorization | τ | φ/λ | σ/s | Binary | Zeckendorf | ord₂ | Sum-of-squares pairs | Primitive legs | Figurates |
| ---: | --- | ---: | --- | --- | --- | --- | ---: | --- | --- | --- |
| [1](../1/) | 1 | 1 | 1/1 | 1/0 | 1 | 1 | 1 | 0,1 | — | △ □ P₅ P₆ tet cube oct ico dod Cat |
| [2](../2/) | 2 | 2 | 1/1 | 3/1 | 10 | 2 | 1 | 1,1 | — | Cat |
| [3](../3/) | 3 | 2 | 2/2 | 4/1 | 11 | 3 | 2 | — | — | △ |
| [4](../4/) | 2^2 | 3 | 2/2 | 7/3 | 100 | 3+1 | 1 | 0,2 | — | □ tet |
| [5](../5/) | 5 | 2 | 4/4 | 6/1 | 101 | 5 | 4 | 1,2 | 3,4 | P₅ Cat |
| [6](../6/) | 2·3 | 4 | 2/2 | 12/6 | 110 | 5+1 | 2 | — | — | △ P₆ oct |
| [7](../7/) | 7 | 2 | 6/6 | 8/1 | 111 | 5+2 | 3 | — | — | — |
| [8](../8/) | 2^3 | 4 | 4/2 | 15/7 | 1000 | 8 | 1 | 2,2 | — | cube |
| [9](../9/) | 3^2 | 3 | 6/6 | 13/4 | 1001 | 8+1 | 6 | 0,3 | — | □ |
| [10](../10/) | 2·5 | 4 | 4/4 | 18/8 | 1010 | 8+2 | 4 | 1,3 | — | △ tet |
| [11](../11/) | 11 | 2 | 10/10 | 12/1 | 1011 | 8+3 | 10 | — | — | — |
| [12](../12/) | 2^2·3 | 6 | 4/2 | 28/16 | 1100 | 8+3+1 | 2 | — | — | P₅ ico |
| [13](../13/) | 13 | 2 | 12/12 | 14/1 | 1101 | 13 | 12 | 2,3 | 5,12 | — |
| [14](../14/) | 2·7 | 4 | 6/6 | 24/10 | 1110 | 13+1 | 3 | — | — | Cat |
| [15](../15/) | 3·5 | 4 | 8/4 | 24/9 | 1111 | 13+2 | 4 | — | — | △ P₆ |
| [16](../16/) | 2^4 | 5 | 8/4 | 31/15 | 10000 | 13+3 | 1 | 0,4 | — | □ |
| [17](../17/) | 17 | 2 | 16/16 | 18/1 | 10001 | 13+3+1 | 8 | 1,4 | 8,15 | — |
| [18](../18/) | 2·3^2 | 6 | 6/6 | 39/21 | 10010 | 13+5 | 6 | 3,3 | — | — |
| [19](../19/) | 19 | 2 | 18/18 | 20/1 | 10011 | 13+5+1 | 18 | — | — | oct |
| [20](../20/) | 2^2·5 | 6 | 8/4 | 42/22 | 10100 | 13+5+2 | 4 | 2,4 | — | tet dod |
| [21](../21/) | 3·7 | 4 | 12/6 | 32/11 | 10101 | 21 | 6 | — | — | △ |
| [22](../22/) | 2·11 | 4 | 10/10 | 36/14 | 10110 | 21+1 | 10 | — | — | P₅ |
| [23](../23/) | 23 | 2 | 22/22 | 24/1 | 10111 | 21+2 | 11 | — | — | — |
| [24](../24/) | 2^3·3 | 8 | 8/2 | 60/36 | 11000 | 21+3 | 2 | — | — | — |
| [25](../25/) | 5^2 | 3 | 20/20 | 31/6 | 11001 | 21+3+1 | 20 | 0,5; 3,4 | 7,24 | □ |
| [26](../26/) | 2·13 | 4 | 12/12 | 42/16 | 11010 | 21+5 | 12 | 1,5 | — | — |
| [27](../27/) | 3^3 | 4 | 18/18 | 40/13 | 11011 | 21+5+1 | 18 | — | — | cube |
| [28](../28/) | 2^2·7 | 6 | 12/6 | 56/28 | 11100 | 21+5+2 | 3 | — | — | △ P₆ |
| [29](../29/) | 29 | 2 | 28/28 | 30/1 | 11101 | 21+8 | 28 | 2,5 | 20,21 | — |
| [30](../30/) | 2·3·5 | 8 | 8/4 | 72/42 | 11110 | 21+8+1 | 4 | — | — | — |
| [31](../31/) | 31 | 2 | 30/30 | 32/1 | 11111 | 21+8+2 | 5 | — | — | — |
| [32](../32/) | 2^5 | 6 | 16/8 | 63/31 | 100000 | 21+8+3 | 1 | 4,4 | — | — |
| [33](../33/) | 3·11 | 4 | 20/10 | 48/15 | 100001 | 21+8+3+1 | 10 | — | — | — |
| [34](../34/) | 2·17 | 4 | 16/16 | 54/20 | 100010 | 34 | 8 | 3,5 | — | — |
| [35](../35/) | 5·7 | 4 | 24/12 | 48/13 | 100011 | 34+1 | 12 | — | — | P₅ tet |
| [36](../36/) | 2^2·3^2 | 9 | 12/6 | 91/55 | 100100 | 34+2 | 6 | 0,6 | — | △ □ |
| [37](../37/) | 37 | 2 | 36/36 | 38/1 | 100101 | 34+3 | 36 | 1,6 | 12,35 | — |
| [38](../38/) | 2·19 | 4 | 18/18 | 60/22 | 100110 | 34+3+1 | 18 | — | — | — |
| [39](../39/) | 3·13 | 4 | 24/12 | 56/17 | 100111 | 34+5 | 12 | — | — | — |
| [40](../40/) | 2^3·5 | 8 | 16/4 | 90/50 | 101000 | 34+5+1 | 4 | 2,6 | — | — |
| [41](../41/) | 41 | 2 | 40/40 | 42/1 | 101001 | 34+5+2 | 20 | 4,5 | 9,40 | — |
| [42](../42/) | 2·3·7 | 8 | 12/6 | 96/54 | 101010 | 34+8 | 6 | — | — | Cat |

## Connections with an actual proof behind them

1. **7, 14, 21, 42**: the Paley tournament's seven-vertex directed-triangle complex is a torus with 14 faces and 21 edges. Every edge belongs to two faces; thus 42 flags. This gluing determines the tournament and is stronger than an equal-size match.
2. **5, 13, 25 versus 42 and 65**: the two least distinct Gaussian split primes impose 65 as the first hypotenuse with two primitive orientations. At 25 a second nonprimitive orientation already appears. These cutoffs quantify the cost of forgetting the primitive marker; they do not constrain higher Fermat primes.
3. **15, 24, 30, 42 versus 175/183 and 180/210**: φ and σ, or φ and s, read all first 42 without a collision but fail afterward. The first collision type persists under all coprime dilations; the second disperses under every nontrivial coprime dilation. A collision count alone would miss the difference.
4. **4/5, 3/6 and 6/7**: compare polygon sides with face size and vertex valency in the square, honeycomb and triangular tilings. Those choices produce saturated translation quotients with different complete graph structure; do not confuse a flat torus quotient with a spherical solid.
5. **42 versus 42, deliberately separated**: 42 is Catalan C₅, is a Paley torus flag count and is the reciprocal of the smallest negative hyperbolic triangle orbifold Euler characteristic in absolute value (orders 2,3,7). The latter two geometries are not the same: one is flat, the other hyperbolic. C₅ also counts triangulations of a heptagon by the usual root-edge Catalan recurrence; a triangulated heptagon is a planar polygon, not the periodic torus.

## Open directions, not results

- Look for the next cutoffs where a geometric quotient forgets a named winding, instead of inferring a global shtuka from numerical agreement.
- In the square-sum and Chan–Pak problems distinguish representability, Hamilton paths and Hamilton cycles, and seek an explicit transfer map before copying an integer from another table.
- The Gaussian argument is a criterion for a second primitive orientation once factor information exists; it does not create a new factor of a Fermat number.

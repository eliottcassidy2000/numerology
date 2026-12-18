# 114: the first common Witt vanishing weight and Bernoulli denominator 42

- **Current occurrence.** In the p=5, e=2 depth-three Witt local tests with raw order 75, [114 is the first common weight](https://github.com/eliottcassidy2000/math/blob/46c1bf9681cb1b9d13b34c960d18fb3eb461b308/research/littlewood-witt-order-75-first-weight-114.md) for all three sectors. One survivor is (xy(x−y))^38. This is a local polynomial-carrier result, not the full arithmetic certificate.
- **Unrelated archive occurrence.** The [Bernoulli denominator reflection](https://github.com/eliottcassidy2000/math/blob/1630951b1f882420a7f00ab95f660a270a702234/07-reflections/bernoulli-hurwitz.md#denominator-42-is-not-unique-to-b_6) notes that B_114 has denominator 42, the first recurrence of that denominator after B_6 in its scan. The denominator results from the von Staudt–Clausen test p−1|114, which selects exactly p=2,3,7.

## The archived 114 is the first member of an infinite progression-of-primes construction

For any prime q≡4 mod 15 with q≥19, take n=6q. Its divisors are 1,2,3,6,q,2q,3q,6q. The first four give primes 2,3,7. The other candidate primes are eliminated as follows: q+1 and 3q+1 are even; 2q+1 is divisible by 3; 6q+1 is divisible by 5. All are strictly larger than the respective divisors. Thus denom(B_(6q))=42 for every such q. Dirichlet's theorem gives infinitely many primes in the coprime progression 4 mod 15, so there are infinitely many indices with this denominator. The first prime in it is 19, giving 6·19=114.

The mechanisms remain different. The Witt weight is 3·38 from three independent line orders; the Bernoulli index is 6·19 from one index whose divisor shifts avoid extra primes. Equality of these integers does not identify their tests.

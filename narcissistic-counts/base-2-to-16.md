# Narcissistic counts in bases 2–16

**Interpretation:** a row counts positive base-b words equal to the sum of their digits to the power of their length. Counts are not a list of the numbers themselves. All 1,351 listed values were checked exactly against [Dik Winter's table](https://deimel.org/rec_math/dik2.htm). Winter is the source for completeness. The [full analysis, carry theorem, and replay](https://github.com/eliottcassidy2000/abstract-structures/blob/103703e575421b4d867128bdbe132f0f85c84cc0/abstract-concepts/armstrong-counts-carry-obstruction-and-marked-prime-correlations.md) retains the difference between a proved identity and a cross-topic occurrence.

| Count | Base | Numerological reading |
|---:|---:|---|
| 1 | 2 | Only the digit 1 survives; the separate prime-2 Gilbreath wall is also 1 in the verified chain. |
| 5 | 3 | Both the total count and the first multidigit value: 12 in base 3 equals 5. |
| 11 | 4 | Prime count; all eight multidigit entries have length 3 or 4. The prepared four-read threshold 11 is unrelated. |
| 17 | 5 | Prime count; 17 itself is 122 in base 3 and 14 in base 13. Also a separate prepared three-read threshold. |
| 30 | 6 | 2·3·5; separately the first square-sum triangle arrives at vertex 30. Base 6 has no two-digit PPDI because 37 is prime. |
| 59 | 7 | Prime count; a primitive mod-20 bank also costs 59 reads, which is a different quantity. |
| 62 | 8 | 2·31; itself 332 in base 4. The twin primes 59,61 give s(2·59)=s(61²)=62 for proper-divisor sum s. |
| 58 | 9 | 2·29; itself 37 in base 17. Also twice the base-12 fixed point 25 (decimal 29). |
| 88 | 10 | 8·11; 79 multidigit values and none of length 2. A separate frieze plane has 88 zero-pairings. |
| 134 | 11 | 2·67; itself 251 in base 7. Also a necessary raw gap cap for a distinct induced-square-sum-cycle sieve. |
| 87 | 12 | 3·29, three times its own base’s fixed point 25 (decimal 29). The count itself is not a multidigit PPDI in any base. |
| 201 | 13 | 3·67, the 3:2 partner of 134. Separately, two marked residues of a Paley tournament have 201 directed Hamilton cycles each. |
| 103 | 14 | Prime in the marked quartet 101,103,107,109. The digit string 103 is also a base-5 PPDI, with decimal value 28, not 103. |
| 202 | 15 | Positive-entry count; 2·101, where 101=10²+1 is independently why base 10 has no two-digit PPDI. |
| 203 | 15 with zero | 7·29; include zero in every base to change the convention consistently. The string 203 is itself an Armstrong numeral in base 4, with decimal value 35. |
| 293 | 16 | Prime count; itself the two-digit numeral (2,17) in base 138 as 2·138+17=2²+17². Independently, 293=21·13+20 is a marked prime-pair example. |

All cross-topic matches are **coincidences, not implications**. The useful structural comparison is different: there are no same-base multidigit PPDI pairs at distance two, due to a carry condition. Twin primes have no corresponding local prohibition. Matching digit histograms, wheel marginals, or even the total number of twin-shaped pairs does not specify their correlation at a marked separation.

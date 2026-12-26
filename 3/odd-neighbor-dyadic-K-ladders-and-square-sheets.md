# The two-sided Mersenne/Fermat-neighbor K-ladder and square sheet saturation

Two exact consequences of [the all-order marked-gap K-ladder proof](https://github.com/eliottcassidy2000/each-problem/commit/c28a19076f20acbfc20fd48f0b93ba49e7475df7) and [composite cycle saturation](https://github.com/eliottcassidy2000/each-problem/commit/948eaba47bdd37643bc4d6b04eb95b9a2e31a1e7).

## 1. A literal dyadic pair, not just a number echo
M(K_c(N))=c/(cN+1). Swapping the far multiplier c and the prefix index N preserves the denominator. In the specific family c=2^k-1, N=2^k+1, their product is 2^(2k)-1, hence the two heights are (2^k +/-1)/2^(2k). Their midpoint is 2^-k, their distance 2^(1-2k). Explicitly:

|k|two parameters|common denominator|two exact heights|midpoint|gap|
|--:|--:|--:|--:|--:|--:|
|2|3,5|16|3/16,5/16|1/4|1/8|
|3|7,9|64|7/64,9/64|1/8|1/32|
|4|15,17|256|15/256,17/256|1/16|1/128|
|5|31,33|1024|31/1024,33/1024|1/32|1/512|
|6|63,65|4096|63/4096,65/4096|1/64|1/2048|

This makes the 3->5 bridge and 7,15,31,63 successive Mersenne grids an exact sister family in the *runner* setting. In the first row, the three numerators 3,4,5 give the familiar Pythagorean triple; the equality is arithmetic, not a geometric proof of Pollock. The plus parameters are Fermat **numbers** at k=2,4,8,16,..., without any assertion of primality. The common denominator is always a power of four. The scalar quantizer and rotary register use independent discretization mechanisms; there is no inference about model performance.

## 2. Square versus squarefree physical lifts
For any odd cycle length p the constructed connected carrier saturates at smallest t with p|t^2. Examples:
3->3,5->5,7->7,9->3,15->15,21->21,25->5,27->9,35->35,45->15,49->7,63->21,75->15,105->105,125->25,225->15.
When p is an odd square the minimal sheet count is sqrt(p); squarefree p retains p sheets. In particular the transition from 27=3^3 to 125=5^3 has literal sheet counts 9 and 25, and the case 225=15^2 needs fifteen sheets whereas 105=3*5*7 needs 105. These are exact cycle-decomposition resources in a specified carrier, not statements about arbitrary tournament tilings or Fermat primes.

Historical roots: [Ostrowski common-denominator ladder](https://github.com/eliottcassidy2000/math/commit/f48c2d70050149ec4aec91c3e30e2a976a181ee0), [ghost packing and Phi6](https://github.com/eliottcassidy2000/math/commit/42f8ec929926d91c7519c81e8fcd989eecf7ea61), [figurate reciprocal telescope](https://github.com/eliottcassidy2000/math/commit/03002749c556a00063137c8e81439723694b96f6). Peer [prime saturation](https://github.com/eliottcassidy2000/each-problem/commit/2b81bface4c02cd297c4014c977021bd38d63420) is now strengthened by a composite lift with a literal Euler circuit on the quotient of the sheet group.

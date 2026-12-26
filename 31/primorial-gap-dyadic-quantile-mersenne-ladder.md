# Mersenne denominators of first-gap quantiles

[Proof of first-gap distribution](https://github.com/eliottcassidy2000/each-problem/commit/f8a38f208a42b731739ee6e00710981e5654ac22), transfer 508. For the canonical missing-penultimate speed family the limiting normalized height CDF is F(x)=3x/(4-x). Inverting gives Q(v)=4v/(3+v).

| binary depth m | upper quantile level | exact Q (unreduced display) | lower Q |
|---:|---:|---:|---:|
|1|1/2|4/7|4/7|
|2|3/4|12/15|4/13|
|3|7/8|28/31|4/25|
|4|15/16|60/63|4/49|
|5|31/32|124/127|4/97|
|6|63/64|252/255|4/193|

Identity: Q(1-2^-m)=4(2^m-1)/(2^(m+2)-1). In the denominator sequence 7,15,31,63,127,255, the Mersenne form is exact before fraction reduction; for even m some factors cancel (e.g. 12/15=4/5). The lower quantile denominator 3*2^m+1 obeys D_next=2 D-1. The median 4/7 and 3/4 upper quantile 4/5 are distinct roles. In the displayed historical rotary-attention formula the 3- and 4-bit uniform scalar quantizers have 7 and 15 intervals, whereas here these integers are denominators of a fractional-linear limiting quantile, not ML performance or a shared physical mechanism.

Further exact echoes: 60/63=20/21; at the next depth 124/127, 127 is also the denominator of the independent first-gap value 4/127 at order 31. The old historical [Fermat/Mersenne waiting-spectrum dual](https://github.com/eliottcassidy2000/math/commit/824fdc961d34cd8643b11b41ff3ab9b10d597b81) uses a dyadic residue period, not this CDF. 3,4,5 also occur as a Pythagorean triple, without any implication for Pollock or Fermat primes.

General fixed missing offset s: Q_s(v)=(2s+2)v/(2s+1+v); upper dyadic unreduced denominator (2s+2)2^m-1; lower denominator (2s+1)2^m+1. Thus s=2 gives 11,23,47,95,... as upper denominators, s=3 gives 15,31,63,127,... . The normalized law is proved for the named single-replacement families, and does not imply unrestricted Lonely Runner.

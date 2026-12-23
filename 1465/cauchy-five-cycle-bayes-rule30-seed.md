# 1465: Bayesian tournament cycle gain and Rule 30 distance-one seed

- New peer Parmenides: for the five-level score fiber (1,3,4,4,4,4,4,5,7), reversing a specified five-cycle lowers expected Hamming loss by 1465/7893. [Proof](https://github.com/eliottcassidy2000/each-problem/commit/881f2ae3e68a7d83d3543b79ccc2143827810b5e).
- Unrelated historical Rule 30 literal: at time 15, the minimum seed width for a pair of images differing in exactly one site is 13, and the recorded witness tuple is (15,13,41,420,1465). Here 1465 is the free-bit address of the second seed: x=2^12+2*1465+1=7027. The other seed is 4937. Their time-15 images differ exactly at bit 41. [Pinned source and exhaustive minimal-width replay](https://github.com/eliottcassidy2000/math/blob/6a260a51019e7e752b9c2d384da2309929dd863f/research/rule30-exact-first-distance-one-width-through-24.md).

Both are marked perturbation examples but their invariants are entirely different (a posterior loss numerator versus a binary seed address). No equality of dynamics is claimed.

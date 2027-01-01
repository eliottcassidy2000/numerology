# 109440: a domination census and a Mersenne arrival clock

The [eight-site domination census](https://github.com/eliottcassidy2000/each-problem/commit/f626e9352430e57bf3c23e293c35bada3d394bab) has **109440** labelled tournaments of domination number three. Its four score strata contribute 1920 + 13440 + 40320 + 53760. Equivalently, 8·240·64 marked Paley deletions overcount by 13440.

The unrelated [Mersenne arrival data, row 12691](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/04-computation/experiments/runcompress_20261007/mersenne_sigma_12800.txt#L12691) give (12692,61041,109440). For 2^12692−1, the shortcut trajectory takes **109440** steps to first reach 1, with 61041 odd departures. The ordinary clock instead takes 170481. Direct integer replay:

~~~python
x = (1 << 12692) - 1
odd = steps = 0
while x != 1:
    odd += x & 1
    x = (3*x+1)//2 if x & 1 else x//2
    steps += 1
assert (odd,steps) == (61041,109440)
assert steps == 8*240*64 - 13440
~~~

Numerical coincidence only. One count removes duplicated marked cards; the other contracts an obligatory halving at each odd departure.

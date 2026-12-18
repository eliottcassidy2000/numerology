# Narcissistic base tallies as four-prime separation calibrators

Companion to the [base 2–16 cross-index](https://github.com/eliottcassidy2000/numerology/commit/4498e3dafd9a4b510deeffa37d2fba392cf032f1) and the [sparse Hardy–Littlewood reduction](https://github.com/eliottcassidy2000/math/blob/cc22675d4ab5ab06063077b2088ee558c8e7b6b5/research/narcissistic-four-prime-spectral-sparse-triangle-bank.md). Here A counts the positive fixed points in base b. The 203 variant includes zero in base 15; the consistent positive series uses 202.

At separation h=6A the four-prime constellation {0,2,h,h+2} has two sites modulo p≥5 when p|A and three when p|3A±1. Otherwise it has four. The multipliers over the generic constant are (p−2)/(p−4), (p−3)/(p−4), and 1 respectively.

|Base|A|Two-site primes|Three-site primes from −|Three-site primes from +|Multiplier|
|---|---:|---|---|---|---:|
|2|1|—|—|—|1/1|
|3|5|5|7|—|4/1|
|4|11|11|—|17|18/13|
|5|17|17|5|13|100/39|
|6|30|5|89|7, 13|688/153|
|7|59|59|11|89|39216/32725|
|8|62|31|5, 37|11, 17|31552/11583|
|9|58|29|173|5, 7|2448/845|
|10|88|11|263|5, 53|234000/88837|
|11|134|67|401|13, 31|1034800/868239|
|12|87|29|5, 13|131|1536/635|
|13|201|67|7, 43|151|118400/83349|
|14|103|103|7, 11|5, 31|25856/8019|
|15|202|101|5, 11|607|106304/45493|
|16|293|293|439|5, 11|676672/293335|
|15 incl. zero|203|7, 29|19|5, 61|1856/475|

The strongest enhancement among the positive tallies is 30 (base 6), at 688/153, followed by 5 at 4. The 203 convention changes not just the count but the local test: 29 and 7 now have two-site collisions; 101 no longer does. This is a singular-series calculation, not a primality prediction for any particular p.

The proof puts all these offsets into a polylogarithmic test bank without harming its Fourier bound. The base-seven fixed suffix 113 (decimal 59) and its Prouhet fiber supply exact uniform address sampling. No digit identity determines the pooled actual-prime correlation.

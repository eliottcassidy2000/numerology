# 1620: four-dimensional direction chambers vs a phase-grid alias

The [A-type semiorder fan, §1](https://github.com/eliottcassidy2000/each-problem/commit/3dfc5a4d53cf0252565c937b2e46bc7db58ad6af) counts 1,620 unbounded strict chambers on five labels (ambient dimension four). Here is a check by block size. A connected block on 1, 2, 3, 4 named sites has respectively 1, 1, 7, 61 internal chambers. Order the blocks but not their members, then multiply by these weights:

| sizes | contribution |
|---|---:|
|4+1|2·5·61 = 610|
|3+2|2·10·7 = 140|
|3+1+1|3·10·2·7 = 420|
|2+2+1|3·5·6 = 90|
|2+1+1+1|4·10·6 = 240|
|1+1+1+1+1|120|

The sum is 1,620. The single connected block is excluded because it is bounded after centering.

In a separate [runner phase-window audit](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L22670-L22678), the progression 0,180,…,1620 plus the extra interior speed 1583 has primitive diameter 9·180 = 1620. The log reports that a fixed 9,000-point grid mismeasures its D3 statistic. The progression alone samples only 9000/gcd(9000,180) = 50 distinct phases of the base rotation on that grid; the interior coordinate must be tracked jointly with those phases.

A count in one problem and a length in another. Their numerical equality is accidental. The useful common question is whether sampling a lower-dimensional orbit can miss whole comparison regions; neither calculation transfers the other's count.

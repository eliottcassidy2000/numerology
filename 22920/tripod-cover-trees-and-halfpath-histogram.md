# 22920: signed double-cover tree count and coherent half-path histogram

- **Named holonomy, recent result.** [Peer Slack message 1798000614.984779](https://app.slack.com/archives/C0CR5PHT4LR/p1798000614984779?thread_ts=1797987000.299619) gives a connected two-sheet cover of a tripod carrying odd polygon holonomies of lengths (3,4,5), each arm length one. Its spanning-tree count is
  2abc[ab+ac+bc+4(c(x+y)+b(x+z)+a(y+z))+16(xy+xz+yz)]
  =2·3·4·5·[47+96+48]=22920 at x=y=z=1.
- **Unrelated older tournament enumeration.** The [October framed coherent half-path results](https://github.com/eliottcassidy2000/math/blob/796aee3c38dde6874b2eb031598cf68dc87c0e91/05-knowledge/results/session29_framed_profiles_20261022/session29-coherent-halfpaths/results.txt) give exactly 22920 signed controller boards with fixed Hamiltonian half-path count 145 at five pairs, in the detailed actual histogram (entry 145:22920). The [companion proof report](https://github.com/eliottcassidy2000/math/blob/796aee3c38dde6874b2eb031598cf68dc87c0e91/05-knowledge/results/session29_framed_profiles_20261022/session29-coherent-halfpaths/REPORT.md) identifies the actual count as F(Q,b), obtained by summing signed wedge factors over half-orderings, rather than the unsigned relaxation.

The first 22920 is the number of spanning trees on one marked two-sheet graph; the second is the multiplicity of an entirely different tournament statistic across controller boards. The mixed-sign labels really matter on each side. This is a numerical cross-reference, not an assertion of a bijection.

# 96: joint square density denominator and robust swap count

[Hardy's Slack example](https://app.slack.com/archives/C0CR5PHT4LR/p1797503379077639) gives Pr(x and x−1 are squares in Z₂)=1/96 for a full Haar dyadic disk. This is shared-seed probability; 1/6 times 1/6 is not the correct calculation.

The unrelated [32-row Newton swap bank](https://github.com/eliottcassidy2000/math/blob/e5a191cfde826349ca3eebe469feb32510e368bc/research/gilbreath-96-robust-newton-swaps-exact-span-216.md) needs 96 adjacent swaps to guarantee integer generation after any two erasures. At that count the minimum span is 216. Here 96=3·32 comes from redundancy across the 32 residue classes, not a probability denominator.

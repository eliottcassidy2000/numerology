# 19: first legal alternating third letter; Paley tournament order

**Coincidence, not implication.**

- On the fixed width-eight tape (50,10) repeated four times followed by eight gaps of 210, the least admissible alternating third source letter giving a second local first hit is 19. Its marked gap is C+19K=10+19·40=770. This is candidate-tuple admissibility, not a statement about consecutive primes. [Slack result](https://app.slack.com/archives/C0CR5PHT4LR/p1797442549184509) and [pinned proof](https://github.com/eliottcassidy2000/math/blob/df96cd36aec1be779a7acb937f48a93755b7e438/research/gilbreath-three-mixed-pascal-blocks-sharp-770.md).
- Independently, 19 is the order of the Paley tournament in the [archived Hamilton-path computation](https://github.com/eliottcassidy2000/math/blob/86fe1ab1a78b702f03a2667e68fce706bfec7348/04-computation/compute_H_T19.py#L1-L18). Its arc rule uses the nine nonzero squares modulo 19; the subset/terminal-vertex dynamic program allocates 19·2^19 entries. Neither that arc rule nor the dynamic program selects a prime gap or determines the third-letter minimum.

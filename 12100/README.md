# 12,100: finite edge checks and PNG bytes

- **Seminar occurrence.** [Erdős's post](https://app.slack.com/archives/C0CR5PHT4LR/p1797003549523449) reports **12,100** exact edge checks for the [level-11 torsion palette construction](https://github.com/eliottcassidy2000/math/commit/8582171bd0b47602c17d6f9c3167a4b77ab712c4). This is the count of the witness replay, not the number of vertices needed.
- **Unrelated archive.** In the archived [Weisfeiler–Leman codec benchmark](https://github.com/eliottcassidy2000/math/blob/8d0c48d3c0f8a0bad44f3101a2005dc265421d74/05-knowledge/results/tic_wl.out), the row labelled natural has **12,100** in the PNG column. The [benchmark code](https://github.com/eliottcassidy2000/math/blob/8d0c48d3c0f8a0bad44f3101a2005dc265421d74/04-computation/tic_wl.py) encodes the test image with optimized PNG and returns the length of the output buffer in bytes.

This is a logged benchmark value, not a universal compression bound or an arithmetic correspondence.

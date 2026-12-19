# 316: Rule 150 word inventory and a prior tournament-lift census

**Rule 150.** The [singleton's exact first-occurrence recursion](https://github.com/eliottcassidy2000/math/blob/941db85f0b008ee334a4fabaad3629a3303e000a/research/rule150-singleton-first-birth-of-any-spatial-word.md) gives **316** distinct width-16 words anywhere in its rows, including the exterior zero word. The [all-width cutoff](https://github.com/eliottcassidy2000/math/blob/99c14b33379c6342c0f2dfd5415157099d3d5ef2/research/hadamard-rule150-sharp-all-width-horizontal-word-cutoff.md) at radius eight covers width 17 through row 23 and so also covers width 16 by taking subwords. The following count independently reproduces 316 and last birth 23.

**Separate tournament occurrence.** The [earlier Tournament Analysis metric-lift synthesis](https://github.com/eliottcassidy2000/math/blob/30a25eab132c0f239f1fe77cfb659a52b9a01acf/07-reflections/tournament-analysis-metric-lifts-s23.md) reports **316/316** sampled continuous states giving transitive tournaments under scalar score lifts. The reason for transitivity at every tie-free state is structural: all arcs follow one scalar ranking. The sample size is not an invariant. Its role here is illustrative: decide whether a count indexes physical states, their projected types, or a test corpus before comparing it to another count.

~~~js
let a=1n;const words=new Set([0n]), M=(1n<<16n)-1n;let last=0;
for(let t=0;t<=23;t++){for(let r=a<<15n;r;r>>=1n){const w=r&M;if(!words.has(w)){words.add(w);last=t;}}a^=a<<1n^a<<2n;}
if(words.size!==316||last!==23)throw Error([words.size,last]);console.log(words.size,last);
~~~

// Exact minimum order among labelled tournaments, first 42 targets.
const expected={"1":[1,0],"3":[3,2],"5":[4,4],"9":[5,8],"11":[5,12],"13":[5,41],"15":[5,40],"17":[6,16],"19":[6,20],"23":[6,24],"25":[6,89],"27":[6,80],"29":[6,153],"31":[6,146],"33":[6,88],"35":[7,179],"37":[6,144],"39":[7,40],"41":[6,280]};
function pathCount(n,mask) {
 const end=(1<<n)-1, A=new Uint8Array(n), dp=new Uint32Array((end+1)*n);
 let bit=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++,bit++)
   if(mask>>bit&1)A[i]|=1<<j;else A[j]|=1<<i;
 for(let i=0;i<n;i++)dp[(1<<i)*n+i]=1;
 for(let s=1;s<end;s++)for(let i=0;i<n;i++)if(dp[s*n+i]){
   for(let b=A[i]&~s;b;b&=b-1){
     const k=b&-b,j=31-Math.clz32(k);
     dp[(s|k)*n+j]+=dp[s*n+i];
   }
 }
 let h=0;for(let i=0;i<n;i++)h+=dp[end*n+i];return h;
}
const found={};
for(let n=1;n<=6;n++)for(let m=0;m<(1<<(n*(n-1)/2));m++){
 const h=pathCount(n,m); if(h<=42)found[h]??=[n,m];
}
for(const h of [35,39]) {
 const [n,m]=expected[h];
 if(pathCount(n,m)!==h||found[h])throw Error("order-seven witness");
 found[h]=[n,m];
}
if(JSON.stringify(found)!==JSON.stringify(expected))throw Error("wrong minima");
function split(n){
 let min=Infinity;
 for(let a=3;a<=n/a;a++)if(n%a===0&&found[a]&&found[n/a])
   min=Math.min(min,found[a][0]+found[n/a][0]);
 return min===Infinity?null:min;
}
for(const n of [9,15,25,27,33,39])
 if(split(n)!==({9:6,15:7,25:8,27:8,33:8,39:8})[n])throw Error("split");
console.log(found);

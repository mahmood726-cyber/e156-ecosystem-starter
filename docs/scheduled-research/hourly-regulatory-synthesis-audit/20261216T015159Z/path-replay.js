// Exact conditional enumerations; executed independently in JavaScript.
const rows=[["ITT",36,57,22,57,19,58],["per_protocol",33,52,21,54,12,47],["relapse_only",32,57,19,57,11,58],["mixed_case",34,57,19,57,14,58],["complete_case",32,53,19,54,11,50]];
function C(n,k){if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=Math.min(k,n-k);i++)v=v*BigInt(n-i+1)/BigInt(i);return v}
function fisher(a,n,b,m){let s=0n;for(let i=Math.max(0,a+b-m);i<=a;i++)s+=C(n,i)*C(m,a+b-i);return Number(s)/Number(C(n+m,a+b))}
function trend(ns,xs){const k=xs.reduce((a,b)=>a+b),obs=xs[1]+2*xs[2];let s=0n;for(let i=0;i<=ns[0];i++)for(let j=0;j<=ns[1];j++){let l=k-i-j;if(l>=0&&l<=ns[2]&&j+2*l<=obs)s+=C(ns[0],i)*C(ns[1],j)*C(ns[2],l)}return Number(s)/Number(C(ns.reduce((a,b)=>a+b),k))}
for(const [id,p,np,l,nl,h,nh] of rows)console.log(JSON.stringify({id,trend:trend([np,nl,nh],[p,l,h]),p:[fisher(l,nl,p,np),fisher(h,nh,p,np),fisher(h,nh,l,nl)],RD:[l/nl-p/np,h/nh-p/np,h/nh-l/nl]}));

// Independent exact empirical bootstrap and score/Wald intervals. Node.js, no dependencies.
const z=1.959963984540054, margin=-.1;
function bin(n,p){let a=[(1-p)**n];for(let k=1;k<=n;k++)a.push(a[k-1]*(n-k+1)/k*p/(1-p));return a}
function wil(e,n){let p=e/n,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [c-h,c+h]}
function check(e,n,f,m){let p=e/n,q=f/m,d=p-q,A=bin(n,p),B=bin(m,q),mass=new Map();for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){let k=i*m-j*n;mass.set(k,(mass.get(k)||0)+A[i]*B[j])}let cum=0,lo=null,hi=null;for(let [k,v] of [...mass].sort((a,b)=>a[0]-b[0])){cum+=v;if(lo===null&&cum>=.025)lo=k/(n*m);if(hi===null&&cum>=.975)hi=k/(n*m)}let s=z*Math.sqrt(p*(1-p)/n+q*(1-q)/m),[l1,u1]=wil(e,n),[l2,u2]=wil(f,m),rr=p/q,se=Math.sqrt(1/e-1/n+1/f-1/m);let intervals={bootstrap:[lo,hi],wald:[d-s,d+s],newcombe:[d-Math.hypot(p-l1,u2-q),d+Math.hypot(u1-p,q-l2)]};return {e,n,f,m,rd:d,rr,rrCI:[rr*Math.exp(-z*se),rr*Math.exp(z*se)],intervals,passes:Object.fromEntries(Object.entries(intervals).map(([k,v])=>[k,v[0]>margin])),mass:cum}}
function run(){return {status:"HOLD; human verification pending",source:"10.3390/jcm10132753 Table 2",margin,reported:[-.076,.489],mITT:check(12,21,8,22),allRandomizedScenarios:[0,1,2].map(k=>check(12+k,23,8,22))}}

console.log(JSON.stringify(run(),null,2));

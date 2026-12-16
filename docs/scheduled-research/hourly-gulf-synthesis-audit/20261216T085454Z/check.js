const v1=[3,4,2,1,3],v2=[4,3,2,3,1],order=[1,0,2,4,3],v3=[3,4,2,1,3],ema=[3,3,2,1,3];
function rr(a,b,c,d){if(![a,b,c,d].every(Number.isInteger)||a<=0||c<=0||a>b||c>d)throw Error('Invalid or zero event counts; this illustrative method requires positive counts');const r=(a/b)/(c/d),s=Math.sqrt(1/a-1/b+1/c-1/d);return [r,Math.exp(Math.log(r)-1.95996398454*s),Math.exp(Math.log(r)+1.95996398454*s),1000*(a/b-c/d)]}
if(!v3.every((x,i)=>x===v1[i]&&x===v2[order.indexOf(i)]))throw Error('arm mismatch');
console.log(rr(10,363,3,92),rr(9,363,3,92));

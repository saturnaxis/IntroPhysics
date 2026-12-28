const assert=require('node:assert/strict'),{areas}=require('../_static/interactives/signed-area.js');
let count=0;
for(let b=-4;b<=4;b+=.5)for(let m=-2;m<=2;m+=.5)for(let i=0;i<=40;i++)for(let j=i;j<=40;j++){
 const l=i/10,r=j/10,a=areas(b,m,l,r),exact=b*(r-l)+m*(r*r-l*l)/2;
 assert(Math.abs(a.net-exact)<1e-10);assert(a.positive>=0&&a.negative<=0);assert(a.distance>=Math.abs(a.net)-1e-10);
 assert(Math.abs(a.distance-(a.positive-a.negative))<1e-10);count++;
}
assert.deepEqual([areas(4,-2,0,4).net,areas(4,-2,0,4).distance],[0,8]);
console.log(`${count} signed-area cases passed`);

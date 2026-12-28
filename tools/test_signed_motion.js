const assert=require('node:assert/strict');
const {motion,vectorGeometry}=require('../_static/interactives/signed-motion.js');
let count=0;
for(let v0=-4;v0<=4;v0+=.5)for(let a=-2;a<=2;a+=.5)for(let i=0;i<=40;i++){
 const t=i/20,{x,v,state}=motion(v0,a,t);
 assert(Math.abs(x-(v0+v)*t/2)<1e-10);
 assert(Math.abs(v-v0-a*t)<1e-10);
 assert(Math.abs(x)<=12 && Math.abs(v)<=8);
 assert(300+17*x+11*v>=0 && 300+17*x+11*v<=600);
 assert(300+17*x+36*a>=0 && 300+17*x+36*a<=600);
 if(Math.abs(v)>1e-9&&a!==0)assert.equal(state,v*a>0?'Speeding up':'Slowing down');
 for(const [n,scale] of [[v,11],[a,36]]){
  const {tip,head,visible}=vectorGeometry(300+17*x,n,scale);
  assert(tip>=0&&tip<=600);
  assert(head<=Math.abs(n*scale)*.35+1e-10);
  assert(head<=10);
  assert.equal(visible,Math.abs(n)>=1e-9);
 }
 count++;
}
assert.equal(motion(4,-2,2).state,'Momentarily at rest');
assert.equal(motion(0,0,1).state,'At rest');
console.log(`${count} signed-motion states passed`);

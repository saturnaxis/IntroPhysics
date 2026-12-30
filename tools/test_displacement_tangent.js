const assert=require('node:assert/strict');
const {r,project,state,norm}=require('../_static/interactives/displacement-tangent.js');
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-9,`${a} != ${b}`);
let previous=0;
for(let i=0;i<=400;i++){const h=Math.max(.0001,10**((i-400)/100)),s=state(h);s.d.forEach((x,j)=>close(x/h,s.avg[j]));project(s.d).forEach((x,j)=>close(x,project(s.q)[j]-project(s.p)[j]));close(s.error,1.6*h);assert.ok(s.error>previous);previous=s.error;close(norm(s.v),Math.hypot(1.7,2.8,2.4));}
assert.throws(()=>state(0));assert.throws(()=>state(NaN));assert.throws(()=>state(1.01));assert.deepEqual(r(0),[1.5,.8,2.6]);console.log('I01: 401 interval samples, projection closure, convergence, domain passed');

assert.equal(norm(state(.0001).avg).toFixed(3),norm(state(.0001).v).toFixed(3));assert.ok(state(.0001).error>0);assert.throws(()=>state(.00001));

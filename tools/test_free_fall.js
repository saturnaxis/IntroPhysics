const assert=require('node:assert/strict');
const {events,motion,vector,g}=require('../_static/interactives/free-fall.js');
let count=0;
for(let h=5;h<=20;h++) for(let v=-10;v<=10;v++){
 const e=events(h,v);
 assert(Math.abs(h+v*e.impact-.5*g*e.impact**2)<1e-10);
 assert.equal(motion(h,v,e.impact+1).y,0);
 if(v>0) assert(Math.abs(motion(h,v,e.apex).v)<1e-10);
 for(let i=0;i<=100;i++){
  const t=e.impact*i/100,s=motion(h,v,t);
  assert(s.y>=0&&s.y<=30&&s.t<=e.impact);assert.equal(s.a,-g);
  assert(Math.abs(s.v*s.v-v*v-2*g*(h-s.y))<1e-8);
  for(const [n,scale] of [[s.v,3],[s.a,3.8]]){
   const y=320-9*s.y,q=vector(y,n,scale);assert(q.tip>=0&&q.tip<=400);assert(q.head<=Math.abs(n*scale)*.35+1e-10);
  }count++;
 }
}
console.log(`${count} free-fall states passed`);

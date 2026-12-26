const assert=require('node:assert/strict');const {solve}=require('../_static/interactives/vector-addition.js');
let count=0;function near(a,b){assert.ok(Math.abs(a-b)<1e-9,`${a} != ${b}`);count++;}
for(const ma of [0,1,3,5,6])for(const mb of [0,1,3,5,6])for(let aa=-180;aa<=180;aa+=15)for(let ab=-180;ab<=180;ab+=15){const a=solve(ma,aa,mb,ab,'add'),b=solve(mb,ab,ma,aa,'add'),c=solve(ma,aa,mb,ab,'sub'),d=solve(mb,ab,ma,aa,'sub');for(let i=0;i<2;i++){near(a.r[i],b.r[i]);near(c.r[i],-d.r[i]);near(a.r[i],a.a[i]+a.b[i]);near(c.r[i],c.a[i]-c.b[i]);}near(a.magnitude**2,ma**2+mb**2+2*ma*mb*Math.cos((aa-ab)*Math.PI/180));near(c.magnitude**2,ma**2+mb**2-2*ma*mb*Math.cos((aa-ab)*Math.PI/180));if(a.magnitude===0)assert.equal(a.direction,null);}
assert.equal(solve(5,0,5,180,'add').direction,null);assert.equal(solve(5,45,5,45,'sub').direction,null);assert.equal(solve(0,0,0,0,'add').direction,null);assert.throws(()=>solve(-1,0,1,0,'add'));console.log(`${count} numerical assertions passed`);

for(let a=-180;a<=180;a++){near(solve(6,a,6,a,"add").magnitude,12);near(solve(6,a,6,a+180,"sub").magnitude,12);}
console.log(`${count} total numerical assertions passed`);

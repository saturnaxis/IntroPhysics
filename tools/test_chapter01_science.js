'use strict';
const assert=require('node:assert/strict');
const load=n=>require('../_static/interactives/'+n+'.js');
let count=0;function ok(x){assert.ok(x);count++}function near(a,b){ok(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(b)))}
const o=load('order-of-magnitude');for(let n=-12;n<=12;n++){for(const [a,k] of [[1,0],[2.5,0],[Math.sqrt(10),1],[4.5,1],[9.99,1]])ok(o.nearestExponent(a,n)===n+k)}
const f=load('falling-models');for(let h=1;h<=10;h++){for(const v of [Infinity,...Object.values(f.speeds)]){let t=f.impact(h,v);near(f.distance(t,v),h);near(f.distance(0,v),0);ok(t>=f.impact(h)-1e-12);for(let i=0;i<=100;i++){let y=f.remaining(h,t*i/100,v);ok(y>=0&&y<=h)}}}
const p=load('si-prefixes');const expected=[-30,-27,-24,-21,-18,-15,-12,-9,-6,-3,-2,-1,0,1,2,3,6,9,12,15,18,21,24,27,30];ok(JSON.stringify(p.prefixes.map(x=>x[0]))===JSON.stringify(expected));for(const a of expected)for(const b of expected)near(p.difference(a,b),a-b);
const u=load('unit-conversion');[.08,900,121.92,8046.72,2000].forEach((v,i)=>{let e=u.examples[i];near(u.convert(e).value,v);ok(u.convert(e).valid);near(u.convert(e,true).value,e.value*e.a/e.b);ok(!u.convert(e,true).valid)});
const d=load('dimensional-analysis');for(const c of d.cases)for(let i=0;i<3;i++){let r=d.check(c,i);ok(r.consistent===(i!==1));ok(r.correct===(i===0))}
const a=load('accuracy-precision');for(const b of [0,.5,1.65])for(const s of [.22,.5,.95]){let q=a.estimates(b,s);near(q.reduce((z,p)=>z+p[0],0)/6,b);near(q.reduce((z,p)=>z+p[1],0)/6,0);ok(q.every(([x,y])=>120+60*x>=8&&120+60*x<=312&&110-60*y>=8&&110-60*y<=212))}
const r=load('ruler-reading');for(const d of [10,50,100])for(let x=3500;x<=3800;x++){let z=r.reading(x,d);near(z.half,d/2);ok(z.low<=x&&x<=z.high);ok(z.rounded%d===0)}
const s=load('significant-figures');[[4,4],[2,2],[5,5],[4,4],[2,4],[2,2],[3,3],[4,4]].forEach(([lo,hi],i)=>{let z=s.classify(s.examples[i][0]);ok(z.min===lo&&z.max===hi)});
console.log(count+' science assertions passed');

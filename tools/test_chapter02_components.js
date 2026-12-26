const assert=require('node:assert/strict');const {cart,polar}=require('../_static/interactives/vector-components.js');let count=0;function near(a,b){assert.ok(Math.abs(a-b)<1e-9,`${a} != ${b}`);count++;}
for(const [x,y,a] of [[4,3,36.86989764584402],[-4,3,143.13010235415598],[-4,-3,-143.13010235415598],[4,-3,-36.86989764584402],[5,0,0],[0,5,90],[-5,0,180],[0,-5,-90]]){const s=cart(x,y);near(s.angle,a);near(s.m,5);}
assert.equal(cart(0,0).angle,null);assert.equal(polar(0,-90).angle,null);assert.throws(()=>cart(NaN,0));assert.throws(()=>polar(-1,0));assert.throws(()=>cart(8,8));
for(let a=-180;a<=180;a++)for(let m=0;m<=8;m+=.25){const s=polar(m,a);near(s.m,m);if(m){const t=polar(s.m,s.angle);near(t.x,s.x);near(t.y,s.y);}}
console.log(`${count} numerical assertions passed`);

const {fromPlot}=require('../_static/interactives/vector-components.js');
for(const [x,y] of [[0,0],[4,3],[-4,3],[-4,-3],[4,-3],[8,0],[0,-8],[12,16]]){const s=fromPlot(180+19*x,180-19*y),f=Math.min(1,8/(Math.hypot(x,y)||1));near(s.x,x*f);near(s.y,y*f);}
assert.throws(()=>fromPlot(NaN,0));console.log(`${count} total numerical assertions including pointer mapping`);

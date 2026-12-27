const assert=require('node:assert/strict');
const {f,tangent,secant}=require('../_static/interactives/kinematics-slope.js');
for(let a=0;a<4;a+=.25)for(let b=a+.25;b<=4;b+=.25){assert.equal(secant(a,b),(f(b)-f(a))/(b-a));assert.equal(secant(a,b),tangent((a+b)/2));}
assert.equal(tangent(0),4);assert.equal(tangent(2),0);assert.equal(tangent(4),-4);assert.equal(f(2,1),5);console.log('Kinematics slope fixtures passed');

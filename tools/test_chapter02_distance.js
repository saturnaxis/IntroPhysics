const assert = require('node:assert/strict');
const {routeGeometry} = require('../_static/interactives/distance-displacement.js');
const near = (a,b) => assert.ok(Math.abs(a-b)<1e-9, `${a} != ${b}`);
for(let i=-12;i<=12;i++) {
  const h=i/4, g=routeGeometry(h);
  near(g.distance,2*Math.hypot(3,h)); near(g.distance,routeGeometry(-h).distance);
  near(Math.hypot(...g.b),6); near(g.b[0],g.b[1]); near(g.magnitude,6);
  assert.ok(g.distance>=6-1e-9); near(g.excess,g.distance-6);
  near((g.waypoint[1]-g.waypoint[0])/Math.SQRT2,h);
}
near(routeGeometry(0).distance,6); near(routeGeometry(3).distance,Math.sqrt(72));
for(const x of [NaN,Infinity,-4,4,'2']) assert.throws(()=>routeGeometry(x),RangeError);
console.log('25 offsets, straight/extreme routes and invalid inputs passed');
